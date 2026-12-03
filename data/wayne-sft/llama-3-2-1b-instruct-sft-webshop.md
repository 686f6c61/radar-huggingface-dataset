# wayne-SFT/Llama-3.2-1B-Instruct-SFT-WebShop

## Resumen

Llama-3.2-1B-Instruct-SFT-WebShop es un checkpoint de ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario wayne-SFT. No se trata de un modelo de propósito general listo para producción, sino de un punto de partida deliberadamente temprano para experimentos de aprendizaje por refuerzo (RL) sobre el entorno WebShop, un benchmark de compra interactiva en el que un agente debe navegar un catálogo, buscar productos y completar una compra a partir de una instrucción en lenguaje natural.

El modelo se entrenó mediante clonación de comportamiento sobre el conjunto de datos ws_sft_div233 (9614 filas de WebShop) durante solo 35 pasos de optimización de un calendario de 300 pasos. El entrenamiento se detuvo de forma intencionada para que la tasa de éxito de validación quedase en una banda predefinida del 20-30 %, concretamente un 23,30 % (media de tres semillas de muestreo). La relevancia de este checkpoint es metodológica: documenta de forma exhaustiva cómo se selecciona un punto de arranque de RL con una política no saturada, algo poco habitual en las publicaciones de modelos.

Arquitectónicamente hereda todo del modelo base: un transformer decoder-only de 1.235.814.400 parámetros, con plantilla de chat de Llama 3.2 y licencia Llama 3.2. No incorpora innovaciones arquitectónicas propias ni datos de entrenamiento adicionales más allá del SFT sobre WebShop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó secuencias de máximo 2432 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en F32; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin evaluación específica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (147 tensores en F32, tal como los guardó el entrenador) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parámetros completos (full-parameter SFT) del checkpoint meta-llama/Llama-3.2-1B-Instruct (revisión 9213176726f574b556790deb65791e0c5aa438b6). El método es clonación de comportamiento sobre pares (prompt, respuesta) del dataset ws_sft_div233, con 9614 filas de entrenamiento de WebShop. Se usó el entrenador fsdp_sft_trainer de verl (commit 20bd331, fsdp2) sobre una sola GPU, con micro-lote de 4 y lote global de 64 filas por paso.

El calendario previsto era de 2 épocas × 150 pasos = 300 pasos de optimización, con AdamW (lr pico 1e-05, betas [0.9, 0.95], weight decay 0.01, clipping de gradiente 1), programación coseno con calentamiento lineal del 10 % (30 pasos) y longitud máxima de secuencia de 2432 tokens. El checkpoint publicado corresponde al paso 35 (0,23 épocas), con semilla de entrenamiento 1. La plantilla de chat fija la fecha "Today Date" al 26 de julio de 2024 (en lugar de strftime_now). No se aplicaron RLHF ni DPO; el modelo es exclusivamente SFT.

La selección del paso siguió una regla fijada antes de ver resultados: se evaluó cada checkpoint guardado (cada 5 pasos) con la semilla 0 y se tomó el primer punto que alcanzase el 25 % de éxito, eligiendo entre él y el anterior el más cercano al 25 % que estuviese en la banda 20-30 %, confirmándolo después con las semillas 1 y 2. El paso 35 obtuvo 23,20 % con semilla 0 y 23,30 % de media con tres semillas, dentro de la banda objetivo.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat de Llama 3.2.
- Ejecución de episodios de agente en WebShop: interpretar una instrucción de compra, emitir acciones de búsqueda y navegación y finalizar la compra.
- Razonamiento de múltiples pasos dentro de un episodio de hasta 15 acciones (límite usado en la evaluación).
- Seguimiento de instrucciones en lenguaje natural para tareas de compra (búsqueda de productos, selección de variantes, confirmación).
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingües: no evaluadas ni documentadas; se heredan las del modelo base.

## Casos de uso

- Punto de arranque de experimentos de RL: el caso de uso principal para el que fue diseñado. Se carga como política inicial en un pipeline de RL (por ejemplo, verl-agent) sobre WebShop, partiendo de una tasa de éxito del 23,30 % que deja margen de mejora medible.
- Reproducción de estudios de selección de checkpoints: sirve para replicar la metodología de elección de paso SFT (regla fijada a priori, evaluación con varias semillas) en otros entornos o modelos.
- Investigación en clonación de comportamiento para agentes: permite estudiar cómo evoluciona la tasa de éxito entre los pasos 5 y 65 (de 0,20 % a 46,80 % con semilla 0) y analizar el efecto del sobreajuste temprano.
- Evaluación comparativa de entornos de agente: al existir checkpoints hermanos para ALFWorld, ScienceWorld y WebShop con Llama-3.2-3B, Phi-4-mini y Llama-3.1-8B, se puede comparar el coste de arranque de RL entre tamaños de modelo.
- Docencia y divulgación: ejemplo didáctico de un SFT interrumpido a propósito, con métricas de validación por semilla y tabla de checkpoints intermedios, útil para explicar por qué no siempre conviene saturar el SFT antes del RL.
- Pruebas de infraestructura de inferencia: con 1,2 B de parámetros y pesos F32 (unos 4,9 GB), es adecuado para validar despliegues con vLLM o TGI y plantillas de chat de Llama 3.2 antes de escalar a modelos mayores.
- Generación de trayectorias sintéticas de compra: puede usarse para producir episodios de navegación de catálogo que sirvan como datos auxiliares, aceptando su tasa de éxito limitada (23,30 %).

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El único dato de rendimiento es la tasa de éxito en WebShop sobre el conjunto de validación (objetivos de desarrollo 500-1499, 1000 objetivos, episodios de hasta 15 acciones, muestreo con temperatura 0,4 y top-p 1):

| Metrica | Resultado |
|---|---|
| Tasa de exito WebShop (semilla 0) | 232/1000 = 23,20 % |
| Tasa de exito WebShop (semilla 1) | 236/1000 = 23,60 % |
| Tasa de exito WebShop (semilla 2) | 231/1000 = 23,10 % |
| Media de las tres semillas | 23,30 % |

Evolución de la tasa de éxito (semilla 0) durante el entrenamiento SFT:

| Paso | Tasa de exito (semilla 0) |
|---:|---:|
| 5 | 0,20 % |
| 10 | 0,40 % |
| 15 | 4,80 % |
| 20 | 5,10 % |
| 25 | 13,30 % |
| 30 | 14,80 % |
| 35 (este checkpoint) | 23,20 % |
| 40 | 31,70 % |
| 45 | 36,70 % |
| 50 | 38,20 % |
| 55 | 39,40 % |
| 60 | 46,80 % |
| 65 | 36,70 % |

## Requisitos de hardware

- VRAM estimada para inferencia en F32: unos 4,9 GB solo para pesos (1,235 B × 4 bytes), más KV cache y activaciones; en la práctica, entre 6 y 8 GB para secuencias de hasta 2432 tokens.
- En cuantización de 16 bits (no publicada, pero convertible): aproximadamente 2,5 GB de pesos, con lo que cabría en GPUs de consumo de 8 GB o más.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM para inferencia; para entrenamiento o RL se usó una sola GPU con FSDP2 y micro-lote de 4, lo que sugiere que una A100 o H100 no es imprescindible para este tamaño.
- Cabe en GPUs de consumo: sí, en RTX 3060/4060 Ti (12-16 GB) o superiores; en 8 GB requeriría cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta endpoints_compatible) y vLLM, que fue el motor de muestreo usado en la evaluación del autor. No se publican pesos GGUF ni recetas para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparación con los otros puntos de arranque de RL de WebShop del mismo estudio (misma evaluación: media de 3 semillas de muestreo sobre los objetivos de validación):

| Modelo | Parametros | Pasos SFT | Epocas | Exito en WebShop | Licencia | Repositorio |
|---|---|---:|---:|---:|---|---|
| Llama-3.2-1B-Instruct-SFT-WebShop (este) | 1,24 B | 35 | 0,23 | 23,30 % | llama3.2 | wayne-SFT/Llama-3.2-1B-Instruct-SFT-WebShop |
| Llama-3.2-3B-Instruct-SFT-WebShop | 3 B (aprox.) | 25 | 0,17 | 27,17 % | llama3.2 | wayne-SFT/Llama-3.2-3B-Instruct-SFT-WebShop |
| Phi-4-mini-instruct-SFT-WebShop | no disponible | 30 | 0,20 | 28,87 % | no disponible | wayne-SFT/Phi-4-mini-instruct-SFT-WebShop |
| Llama-3.1-8B-Instruct-SFT-WebShop | 8 B (aprox.) | 23 | 0,15 | 24,07 % | llama3.1 | wayne-SFT/Llama-3.1-8B-Instruct-SFT-WebShop |

Con tan pocos pasos de SFT, el modelo de 1B queda cerca del de 8B (23,30 % frente a 24,07 %) y por debajo del de 3B y de Phi-4-mini, lo que sugiere que el tamaño no es el factor dominante en esta fase temprana del entrenamiento. No se dispone de comparación con modelos de propósito general en benchmarks estándar.

## Limitaciones y advertencias

- No es un modelo listo para producción: el autor lo describe explícitamente como un checkpoint temprano para RL, no como un SFT plenamente entrenado; su tasa de éxito del 23,30 % implica que falla en más de tres de cada cuatro episodios de WebShop.
- Especialización estrecha: está ajustado solo sobre WebShop; fuera de ese entorno su comportamiento no está evaluado y puede degradarse respecto al modelo base.
- Riesgo de alucinación: no evaluado; al ser un modelo de 1B ajustado con clonación de comportamiento, es esperable que genere acciones o productos inexistentes en el catálogo.
- Sesgos: no documentados; se heredan los del modelo base Llama 3.2, sin análisis específico.
- Idiomas: no se documenta ni evalúa el comportamiento multilingüe; el entrenamiento SFT se realizó sobre WebShop, presumiblemente en inglés.
- Licencia Llama 3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar los términos antes de cualquier despliegue comercial.
- Fecha fijada en la plantilla de chat (26 de julio de 2024): puede afectar a tareas sensibles a la fecha actual.
- Pesos en F32 sin conversiones publicadas: no hay versiones cuantizadas oficiales, lo que limita el despliegue en hardware muy restringido sin trabajo adicional.
- No se documentan resultados en benchmarks estándar ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wayne-SFT/Llama-3.2-1B-Instruct-SFT-WebShop
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Checkpoint hermano WebShop con Llama-3.2-3B: https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-WebShop
- Checkpoint hermano WebShop con Phi-4-mini: https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-WebShop
- Checkpoint hermano WebShop con Llama-3.1-8B: https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-WebShop
- Checkpoint hermano ALFWorld con Llama-3.2-3B: https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-ALFWorld
- Checkpoint hermano ALFWorld con Phi-4-mini: https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-ALFWorld
- Checkpoint hermano ALFWorld con Llama-3.1-8B: https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-ALFWorld
- Checkpoint hermano ScienceWorld con Llama-3.2-3B: https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-ScienceWorld
