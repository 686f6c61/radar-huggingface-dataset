# patrickamadeus/textcraft_Llama-3.2-3B_IWMreal_bs32-s1_WM.308.308_IL.50.148

## Resumen

`textcraft_Llama-3.2-3B_IWMreal_bs32-s1_WM.308.308_IL.50.148` es un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus` en Hugging Face. El modelo está entrenado específicamente para la tarea TextCraft, un entorno de agente basado en texto donde el modelo debe ejecutar acciones sobre un mundo simulado para alcanzar objetivos expresados en lenguaje natural. No se trata de un modelo de propósito general, sino de un artefacto de investigación orientado a evaluar el rendimiento de agentes LLM en tareas de planificación y razonamiento secuencial.

El nombre del repositorio codifica el pipeline de entrenamiento: una primera etapa de modelado de mundo (`WM.308.308`) sobre 9.855 filas de transiciones (estado, acción) → siguiente observación, seguida de una segunda etapa de imitación de experto (`IL.50.148`) sobre 2.992 trayectorias expertas, con un snapshot tomado en el paso 50 de un schedule de 148 pasos. El modelo tiene 3.606.752.256 parámetros (3,6 mil millones) y un tamaño de repositorio de 7,2 GB en formato safetensors.

La relevancia de este modelo es acotada: se trata de un checkpoint intermedio de un experimento de investigación sobre entrenamiento de agentes, con solo 30 descargas y ningún "me gusta" en el momento de la consulta. Su interés radica en documentar la metodología de entrenamiento en dos etapas (world model + imitation learning) aplicada a un modelo pequeño, y en el resultado reportado de 47,1% de éxito en TextCraft sobre 170 objetivos sin trayectoria publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo safetensors en bf16 en el repo) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2, inicializado desde `meta-llama/Llama-3.2-3B-Instruct` y sometido a un ajuste fino completo (no LoRA) mediante LlamaFactory SFT. El entrenamiento se organiza en dos etapas secuenciales. La primera etapa (`WM.308.308`) entrena al modelo como modelador de mundo sobre 9.855 filas de transiciones reales del entorno TextCraft, es decir, pares (estado, acción) → siguiente observación, complementadas con transiciones expertas. Esta etapa se completa en 308 pasos (1,00 época sobre las 9.855 filas). La segunda etapa (`IL.50.148`) entrena al modelo por imitación sobre 2.992 trayectorias expertas liberadas (una fila por paso, del dataset `osunlp/early-experience`), y el checkpoint publicado es un snapshot en el paso 50 de un schedule de 148 pasos (0,53 épocas).

Los hiperparámetros declarados son: learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW 8-bit, longitud máxima de 4.096 tokens y semilla 0. El nombre indica un batch efectivo de 32 filas por paso (`bs32-s1`). No se mencionan innovaciones arquitectónicas adicionales (atención lineal, decodificación especulativa, etc.); se trata de un SFT estándar sobre la arquitectura Llama 3.2.

## Capacidades

- Generación de texto y razonamiento secuencial en el dominio del entorno TextCraft.
- Ejecución de acciones sobre un mundo simulado basado en texto (planificación de recetas de crafting).
- Modelado de mundo: predicción de la siguiente observación dado un estado y una acción (capacidad entrenada explícitamente en la etapa 1).
- Imitación de políticas expertas: reproducción de trayectorias de resolución de objetivos (etapa 2).
- Soporte de tool calling / function calling: no disponible explícitamente; el modelo base Llama 3.2 Instruct lo soporta, pero no se documenta en esta ficha.
- Soporte de agentes y razonamiento multi-paso: sí, es el propósito central del ajuste (episodios de 20 rondas en la evaluación).
- Capacidades multilingües: no documentadas; heredadas del modelo base, sin evaluación específica.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en aprendizaje por imitación de agentes: el checkpoint sirve como referencia reproducible de un pipeline SFT en dos etapas (world model + imitation) sobre Llama 3.2 3B, útil para comparar metodologías de entrenamiento de agentes.
- Evaluación de modelado de mundo en entornos textuales: la etapa 1 entrena al modelo para predecir la siguiente observación dado un estado y una acción, lo que permite usarlo como simulador de transiciones en TextCraft para estudiar la calidad del world model.
- Baseline para experimentos de TextCraft: con un 47,1% de éxito reportado sobre 170 objetivos, sirve como punto de comparación para nuevas políticas o técnicas de entrenamiento.
- Estudio de checkpoints intermedios: al ser un snapshot en el paso 50 de 148, permite analizar la evolución del rendimiento durante el entrenamiento y el efecto de parar antes de completar el schedule.
- Reproducción de experimentos con LlamaFactory: los hiperparámetros declarados (lr 1e-5, coseno con 3% warmup, paged AdamW 8-bit, bf16, max length 4.096) permiten replicar el ajuste sobre el mismo dataset.
- Análisis de la brecha entre modelado de mundo e imitación: al separar las dos etapas en el nombre y el schedule, el modelo facilita estudiar cuánto aporta cada fase al rendimiento final del agente.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| TextCraft | Tasa de exito | 47,1 | 170 objetivos sin trayectoria publicada, un episodio por objetivo, 20 rondas, temperatura 0,4; pesos en el update 50 de 148 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 10-12 GB para contexto moderado.
- VRAM estimada en cuantización 8-bit: alrededor de 4 GB para pesos; en 4-bit, alrededor de 2,5 GB (aunque el repo solo distribuye safetensors en bf16, sería necesario cuantizar externamente).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16 y en GPUs con 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), transformers con LlamaFactory.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TextCraft | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IWMreal_bs32-s1_WM.308.308_IL.50.148 | 3,6B | 4.096 | 47,1% exito (170 objetivos) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K (nativo) | no disponible | llama3.2 | Hugging Face |
| Agentes TextCraft de referencia (osunlp/early-experience) | variable | no disponible | no disponible | no disponible | Hugging Face |

La comparación con el modelo base no es directa porque el ajuste restringe la longitud máxima de entrenamiento a 4.096 tokens y especializa el modelo en TextCraft, lo que probablemente degrada su rendimiento en tareas generales. No se dispone de resultados de otros agentes TextCraft en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Especialización extrema: el ajuste está orientado exclusivamente a TextCraft; el rendimiento en tareas generales de conversación, código o matemáticas no está evaluado y probablemente sea inferior al del modelo base.
- Checkpoint intermedio: los pesos corresponden al paso 50 de un schedule de 148, por lo que el modelo no ha completado la etapa de imitación de experto; el rendimiento final podría ser distinto.
- Contexto limitado a 4.096 tokens en entrenamiento, muy por debajo de los 128K nativos de Llama 3.2 3B.
- Sesgos conocidos: no documentados, pero heredados del modelo base y del dataset de trayectorias expertas.
- Riesgo de alucinación: no evaluado; en entornos de agente, la predicción de observaciones incorrectas puede llevar a planes inválidos.
- Idiomas: no se declaran idiomas soportados ni se evalúa el rendimiento multilingüe.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia Llama 3.2 antes de cualquier despliegue en producción.
- Solo se distribuyen pesos (weights only); no se incluye el estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde este punto.
- Sin datos de benchmarks generales ni de latencia/throughput, lo que dificulta estimar su comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWMreal_bs32-s1_WM.308.308_IL.50.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de SFT): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
