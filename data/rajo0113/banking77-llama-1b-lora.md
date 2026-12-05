# rajo0113/banking77-llama-1b-lora

## Resumen

banking77-llama-1b-lora es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario rajo0113 sobre el modelo base unsloth/Llama-3.2-1B-Instruct. Está especializado en una única tarea: la clasificación de consultas de clientes bancarios en una de las 77 categorías de intención del benchmark Banking77 (mteb/banking77). No es un modelo de propósito general, sino un adaptador de tarea que reutiliza la arquitectura transformer decoder-only de Llama 3.2 1B y le añade un comportamiento de clasificación mediante ajuste fino supervisado.

El adaptador se entrenó con QLoRA (cuantización 4-bit del modelo base), rsLoRA y NEFTune, y solo actualiza 11.272.192 de los 1.247.086.592 parámetros del modelo base (un 0,90 %). El resultado declarado es un 90,21 % de exact-match en el split de test de Banking77 con generación libre, y un 90,28 % con decodificación restringida por trie. El entrenamiento completo se realizó en una única GPU T4 en unos 25 minutos (1.507 s de `train_runtime`), lo que lo convierte en un ejemplo reproducible de ajuste fino eficiente para tareas de clasificación de texto.

Su relevancia práctica radica en que demuestra que un modelo de 1B de parámetros, con un adaptador de rango 16, puede alcanzar una precisión cercana al 90 % en una tarea de clasificación de intenciones con 77 clases, sin necesidad de infraestructura de GPU de gama alta. Es un caso de uso acotado y bien delimitado: no está pensado para generación abierta, sino para producir etiquetas de intención válidas dentro del dominio bancario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B Instruct) + adaptador LoRA (PEFT) |
| Parametros totales | 1.247.086.592 (modelo base); 11.272.192 entrenables en el adaptador (0,90 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó secuencias de 512 tokens; la ventana nativa de Llama 3.2 1B no se especifica en la información) |
| Tipos de cuantizacion | Base cargado en 4-bit (bitsandbytes, versión pre-cuantizada de Unsloth); el adaptador se distribuye en safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el repositorio ocupa 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Llama 3.2, en su variante Instruct de 1B de parámetros. El ajuste fino utiliza LoRA con rango 16, alpha 32 (2 × rank), dropout 0,05 y rsLoRA, que escala el adaptador por alpha/√rank (8 en lugar de 2 con rango 16). Se añade NEFTune con alpha de ruido 5. Los módulos objetivo son q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, es decir, se adaptan tanto las proyecciones de atención como las del bloque feed-forward.

El entrenamiento usó QLoRA con el modelo base cuantizado a 4-bit mediante bitsandbytes (versión pre-cuantizada de Unsloth), optimizador adamw_8bit, tasa de aprendizaje 2e-4 con decaimiento coseno y 3 % de warmup, weight decay 0,01, batch efectivo de 16 (8 por dispositivo con acumulación de gradiente 2), longitud máxima de secuencia 512 y empaquetado de secuencias (9.993 filas de entrenamiento empaquetadas en 1.610 secuencias, 303 pasos en 3 épocas). Se usó precisión fp16 en la T4 (sin soporte bf16). El dataset es mteb/banking77: 9.993 filas de entrenamiento y 3.076 de test (la copia de mteb carece de 4 de las 3.080 filas canónicas), con 77 clases y unas 40 consultas por clase.

Un detalle metodológico importante: no hubo split de validación separado. El split de test se usó también como conjunto de evaluación del entrenador, y la pérdida por época fue 0,4100, 0,3817 y 0,3839. La configuración `load_best_model_at_end` sobre `eval_loss` está preparada para conservar el checkpoint de la época 2, aunque ninguna línea de log confirma la recarga. Por tanto, las cifras deben leerse como resultados de desarrollo, no como una estimación limpia sobre test. Durante el entrenamiento, una comprobación de generación sobre un subconjunto fijo de 500 consultas aleatorias del mismo split dio 80,80 %, 89,00 % y 90,60 % tras las épocas 1, 2 y 3.

La decodificación restringida por trie construye un trie de prefijos a nivel de token sobre los 77 nombres de etiqueta válidos y, en cada paso, solo permite tokens que continúen una etiqueta válida, de modo que toda salida es una etiqueta válida. La mejora neta fue de dos consultas (2.777 frente a 2.775), una diferencia dentro del ruido (McNemar exacto p = 0,5); el trie también cambió al menos otras 9 predicciones de una etiqueta incorrecta a otra, y las dos pasadas se ejecutaron con tamaños de batch distintos (32 y 16). Una de las dos mejoras sustituyó la etiqueta inválida `get_virtual_card` por la correcta `get_disposable_virtual_card`; la causa de la otra no está establecida.

## Capacidades

- Clasificación de intenciones bancarias en 77 clases del benchmark Banking77, con salida de una única etiqueta de texto.
- Generación de texto condicionada por plantilla de chat nativa de Llama y una instrucción fija de clasificación.
- Decodificación restringida por trie para garantizar que la salida sea siempre una etiqueta válida.
- Inferencia greedy determinista (`do_sample=False`) con `max_new_tokens=20`.
- Capacidad multilingüe: no disponible; el modelo está entrenado y evaluado solo en inglés.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Soporte de agentes y razonamiento multi-paso: no disponible; el adaptador está especializado en una tarea de un solo paso.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Clasificación automática de tickets de soporte bancario: el adaptador recibe la consulta del cliente y devuelve una de las 77 etiquetas de intención, lo que permite enrutar el ticket al equipo adecuado. Es adecuado porque su entrenamiento está alineado exactamente con ese formato de entrada y salida.
- Enrutamiento de correos y mensajes en un centro de contacto: integrado en un pipeline previo a un CRM, clasifica consultas entrantes en categorías como `lost_or_stolen_card`, `change_pin` o `transfer_not_received_by_recipient`, reduciendo la intervención manual en la primera capa de triaje.
- Etiquetado semiautomático de datos para entrenar modelos mayores: el adaptador puede pre-etiquetar grandes volúmenes de consultas bancarias y usarse como generador de candidatos que luego se revisan, gracias a su coste de inferencia bajo (modelo de 1B).
- Clasificación en entornos con recursos limitados: al ser un adaptador sobre un modelo de 1B cuantizable a 4-bit, puede desplegarse en una GPU de consumo o incluso en CPU con llama.cpp, lo que lo hace viable para prototipos y entornos de borde.
- Sistema de respuesta automática de primer nivel: combinado con una base de conocimiento, la etiqueta de intención permite seleccionar la respuesta o el artículo de ayuda correspondiente sin necesidad de un modelo generativo mayor.
- Evaluación comparativa de técnicas de ajuste eficiente: sirve como referencia reproducible para medir el efecto de QLoRA, rsLoRA y NEFTune en una tarea de clasificación con 77 clases, dado que el autor documenta la configuración completa y los tiempos de entrenamiento.
- Filtrado y analítica de voz del cliente: clasificar consultas históricas para construir dashboards de motivos de contacto y detectar tendencias por categoría de intención.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en el model-index de la model card (no verificados de forma independiente):

| Configuracion | Precision | Aciertos / Total |
|---|---|---|
| Ajustado, generacion libre | 90,21 % | 2.775 / 3.076 |
| Ajustado, decodificacion restringida (trie) | 90,28 % | 2.777 / 3.076 |

Ambas filas son exact-match con decodificación greedy (`do_sample=False`) sobre el split de test de mteb/banking77 (3.076 consultas, 77 clases, ~40 por clase). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1B en 4-bit ocupa aproximadamente 0,7-1 GB de pesos; con el adaptador y el contexto de inferencia, el consumo total ronda 2-4 GB según la implementación y el tamaño de batch.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el entrenamiento se realizó en una T4 de nivel gratuito. Para despliegue en producción, una RTX 4090 o una A100/H100 ofrecen margen de sobra, aunque están sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 6 GB o más de VRAM.
- Opciones de despliegue: transformers + peft (carga del adaptador y `merge_and_unload`), vLLM, TGI, llama.cpp y Ollama (previa conversión a GGUF), así como Unsloth para carga rápida en 4-bit.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento completo de 3 épocas sobre 9.993 filas tardó 1.507 s en una T4, lo que da una idea del orden de magnitud del coste de cómputo, pero no se documentan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| banking77-llama-1b-lora (este) | 1B (adaptador de 11,3M) | no disponible | 90,21 % (libre) / 90,28 % (trie) | llama3.2 | Hugging Face (PEFT) |
| Llama-3.2-1B-Instruct (base, sin ajuste) | 1B | no disponible | no disponible | llama3.2 | Hugging Face |
| Otros adaptadores de clasificación de intenciones sobre Banking77 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos comparables en la información proporcionada, por lo que la comparativa cuantitativa con otras alternativas no está disponible.

## Limitaciones y advertencias

- El split de test se usó también como conjunto de evaluación durante el entrenamiento y para seleccionar el checkpoint, por lo que las cifras de 90,21 % y 90,28 % deben interpretarse como resultados de desarrollo, no como una estimación limpia sobre test.
- No existe un split de validación independiente; la pérdida por época (0,4100, 0,3817, 0,3839) sugiere que la época 2 fue la mejor, pero no hay confirmación en los logs de que se recargara ese checkpoint.
- La diferencia entre generación libre y decodificación restringida por trie es de dos consultas y no es estadísticamente significativa (McNemar exacto p = 0,5).
- El modelo está entrenado únicamente en inglés y sobre el dominio bancario de Banking77; no se ha evaluado su comportamiento fuera de ese dominio ni en otros idiomas.
- Riesgo de alucinación: en generación libre puede producir etiquetas inválidas (por ejemplo, `get_virtual_card` en lugar de `get_disposable_virtual_card`); se recomienda usar decodificación restringida por trie en producción para garantizar etiquetas válidas.
- Las métricas reportadas se midieron con el modelo base cargado en 4-bit mediante Unsloth; cargar el base en 16-bit puede cambiar un pequeño número de predicciones.
- La licencia llama3.2 impone restricciones de uso comercial; es necesario revisar los términos de la licencia de Llama 3.2 antes de un despliegue en producción.
- El adaptador tiene un alcance muy acotado: no es adecuado para generación abierta, razonamiento general, código ni tareas fuera de la clasificación de intenciones bancarias.
- No se documentan sesgos específicos del adaptador, pero al derivar de Llama 3.2 1B Instruct hereda los sesgos del modelo base y del dataset Banking77.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rajo0113/banking77-llama-1b-lora
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Dataset Banking77 (mteb): https://huggingface.co/datasets/mteb/banking77
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
