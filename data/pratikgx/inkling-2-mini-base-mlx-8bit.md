# pratikgx/Inkling-2-Mini-Base-MLX-8bit

## Resumen

Inkling 2 Mini Base MLX 8-bit es una conversión al formato MLX del modelo base thinkingmachines/Inkling-2-Mini-Base, publicada por el usuario pratikgx. El modelo original lo desarrolla Thinking Machines Lab y se publicó el 11 de diciembre de 2026 bajo licencia Apache 2.0. Se trata de un modelo multimodal (texto e imagen de entrada, texto de salida) con 26.388.559.360 parámetros totales y 5.400 millones activos, lo que indica una arquitectura de mezcla de expertos (MoE). El contexto de entrenamiento alcanza los 512K tokens según la model card original.

La relevancia de esta conversión concreta es práctica: permite ejecutar el modelo en hardware Apple Silicon mediante la librería mlx-lm, y ofrece un punto de partida para investigación, fine-tuning y exploración de modelos base en equipos de consumo. No es un modelo de chat ni tiene modo de razonamiento; es un modelo base sin ajuste conversacional, pensado para completar texto.

Una advertencia importante: a pesar del "8bit" en el nombre del repositorio, no se trata de un modelo completamente de 8 bits. Los expertos enrutados (la mayor parte del modelo) conservan la cuantización NVFP4 de 4 bits del checkpoint oficial, y solo las 178 capas no expertas se recuantizaron a 8 bits afines con grupo de 64. El resultado es un híbrido de 5,485 bits por peso y 18,09 GB en disco, inferior al checkpoint oficial de 19,53 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); tipo de modelo `inkling2_loop` |
| Parámetros totales | 26.388.559.360 |
| Parámetros activos | 5.400 millones (según model card original) |
| Longitud de contexto | Hasta 512K tokens en entrenamiento (según model card original) |
| Tipos de cuantización | Híbrida: expertos enrutados en NVFP4 (4 bits, grupo 16); 178 capas no expertas en 8 bits afines (grupo 64) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo original es un transformer con mezcla de expertos: 26.400 millones de parámetros totales con 5.400 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. La model card menciona un contexto de entrenamiento de hasta 512K tokens. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card original no los detalla en la información disponible. El modelo es multimodal, con entrada de texto e imagen y salida de texto.

La conversión de pratikgx se realizó con mlx-lm 0.32.3.dev28+ge2b5bbd3b (mlx 0.32.4), una compilación que soporta el tipo de modelo `inkling2_loop` (mlx-lm 0.32.2 no lo soporta). El comando empleado fue `mlx_lm.convert` con `--q-bits 8 --q-group-size 64`. La conversión tardó unos 5 segundos. El punto técnico clave es que mlx-lm no recuantiza los pesos de los expertos que ya vienen en NVFP4: los deja intactos y solo aplica cuantización afín de 8 bits a las 178 capas restantes (proyecciones de atención, embeddings y otras capas no expertas). Esto se puede verificar en `config.json`, donde la configuración de cuantización de nivel superior es `{"group_size": 16, "bits": 4, "mode": "nvfp4"}` y hay 178 entradas por módulo con `{"group_size": 64, "bits": 8, "mode": "affine"}`. No se generó una versión con expertos realmente en 8 bits.

## Capacidades

- Generación de texto por completación: al ser un modelo base, se usa con texto sin plantilla de chat.
- Razonamiento matemático básico: en las comprobaciones del autor resolvió 18 de 20 problemas de matemáticas con few-shot (3 ejemplos resueltos).
- Generación de código: completó 10 de 10 funciones en las pruebas del autor (tras restaurar un espacio inicial que el detokenizador de streaming de MLX eliminó).
- Completado factual: 8 de 8 aciertos en prompts factuales en las pruebas del autor.
- Recuperación en contexto largo: 5 de 5 en pruebas de aguja (needle recall) a 16K y a 32K, en 5 profundidades.
- Multimodalidad: el modelo original acepta texto e imagen de entrada y produce texto; esta conversión solo se probó con texto.
- No dispone de modo de razonamiento ni de etiquetas think: es un modelo base sin ajuste de chat.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada; al ser un modelo base, no se espera soporte nativo de function calling.
- Capacidades multilingües: no disponible.

## Casos de uso

- Exploración de modelos base: investigadores que quieran estudiar el comportamiento de un MoE multimodal de 26,4B en Apple Silicon pueden cargarlo con mlx-lm y hacer completaciones de texto sin necesidad de infraestructura de GPU dedicada.
- Fine-tuning y adaptación: al ser un modelo base con licencia Apache 2.0, sirve como punto de partida para ajuste supervisado o LoRA en tareas específicas (clasificación, extracción, generación de dominio) antes de desplegar una versión conversacional.
- Completado de código en local: con 10 de 10 en las pruebas de completado de funciones del autor, puede usarse como asistente de autocompletado en un editor sobre un Mac con 64 GB de memoria unificada, sin depender de la nube.
- Procesamiento de documentos largos: el contexto de hasta 512K tokens del modelo original permite resumir o extraer información de documentos extensos; la conversión mantiene la arquitectura de atención, aunque el rendimiento decae con la longitud (19,69 tok/s a 128K frente a 36,94 tok/s a 512).
- Experimentación con cuantización híbrida: el repositorio documenta con precisión la mezcla NVFP4 + 8 bits afines, lo que lo convierte en un caso de estudio para quienes investigan estrategias de cuantización por capas en MoE.
- Pruebas de recuperación en contexto largo: las comprobaciones de needle recall a 16K y 32K lo hacen útil para validar pipelines de RAG en local antes de escalar a modelos mayores.
- Evaluación comparativa de motores: el autor comparó esta conversión con los pesos oficiales en MLX, la conversión hermana de 4 bits y un GGUF Q4_K_M de llama.cpp, lo que permite usar el repositorio como referencia para comparar latencia y memoria entre motores en Apple Silicon.

## Benchmarks y rendimiento

Rendimiento medido el 11 de diciembre de 2026 en un Mac mini M5 Pro de 64 GB (macOS 27.2.1, con corriente). Completación cruda, greedy (temperatura 0), 256 tokens generados por prueba de velocidad; 1 calentamiento descartado y 3 ejecuciones cronometradas, mediana reportada. Las filas de 64K y 128K son ejecuciones únicas.

| Contexto | Prompt tok/s | Generación tok/s | Tiempo al primer token | Memoria pico MLX (GB) | Ejecuciones de generación |
|---|---:|---:|---:|---:|---|
| 512 | 918,6 | 36,94 | 0,558 s | 19,55 | 36,95; 36,85; 36,94 |
| 4K | 1115,6 | 35,88 | 3,672 s | 21,45 | 35,90; 35,88; 35,87 |
| 16K | 980,4 | 34,01 | 16,715 s | 21,83 | 34,01; 33,96; 34,01 |
| 32K | 889,1 | 31,18 | 36,857 s | 22,36 | 31,18; 31,15; 31,21 |
| 64K (única) | 710,7 | 26,42 | 92,218 s | 23,45 | 26,42 |
| 128K (única) | 505,9 | 19,69 | 259,087 s | 25,79 | 19,69 |

Comprobaciones de sanidad del modelo base (completación cruda, greedy, sin plantilla de chat; no son una clasificación de calidad):

| Comprobación | Resultado |
|---|---|
| Matemáticas con few-shot (3 ejemplos, 20 problemas) | 18/20 |
| Completado de código (10 funciones) | 10/10 tras restaurar 1 espacio inicial |
| Completado factual (8 prompts) | 8/8 |
| Recuperación de aguja a 16K (5 profundidades) | 5/5 |
| Recuperación de aguja a 32K (5 profundidades) | 5/5 |

Las cuatro compilaciones probadas (pesos oficiales en MLX, esta conversión, la conversión hermana de 4 bits y un GGUF Q4_K_M de llama.cpp) obtuvieron la misma puntuación en todas las comprobaciones, por lo que la suite demuestra que las compilaciones no están rotas pero no permite clasificarlas. A contexto 512, esta compilación generó 36,94 tok/s frente a 31,77 tok/s de los pesos oficiales en MLX y 39,39 tok/s de la conversión hermana de 4 bits en la misma sesión. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: el repositorio ocupa 18,09 GB en disco; la memoria pico MLX medida va de 19,55 GB a contexto 512 hasta 25,79 GB a contexto 128K.
- Hardware probado: Mac mini M5 Pro con 64 GB de memoria unificada. El autor indica que la conversión se hizo en ese equipo.
- GPU dedicadas: no disponible; la información proporcionada solo cubre Apple Silicon con MLX.
- ¿Cabe en GPU de consumo? No disponible para CUDA; en Apple Silicon, sí en equipos con al menos 32 GB de memoria unificada según los picos medidos (19,55 GB a contexto corto), aunque no se documentan pruebas con 32 GB.
- Despliegue: mlx-lm 0.32.3.dev28+ge2b5bbd3b o superior (necesario para `model_type` `inkling2_loop`; mlx-lm 0.32.2 no lo soporta). El autor menciona también un GGUF Q4_K_M ejecutable con llama.cpp como alternativa.
- Latencia y throughput: 36,94 tok/s de generación y 0,558 s al primer token a contexto 512; 19,69 tok/s y 259,087 s al primer token a 128K. El prompt se procesa a 918,6 tok/s a contexto 512 y a 505,9 tok/s a 128K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini Base MLX 8-bit (esta conversión) | 26,4B totales / 5,4B activos | 512K (entrenamiento) | Híbrida NVFP4 + 8 bits afines (5,485 bits/peso) | Apache 2.0 | Hugging Face, formato MLX |
| Inkling 2 Mini Base MLX 4-bit (pratikgx) | 26,4B totales / 5,4B activos | 512K (entrenamiento) | 4 bits | Apache 2.0 | Hugging Face, formato MLX |
| Inkling 2 Mini Base (oficial, Thinking Machines) | 26,4B totales / 5,4B activos | 512K (entrenamiento) | NVFP4 en expertos | Apache 2.0 | Hugging Face, 19,53 GB |
| GGUF Q4_K_M de llama.cpp (mencionado por el autor) | 26,4B totales / 5,4B activos | 512K (entrenamiento) | Q4_K_M | Apache 2.0 | No disponible el enlace |

En rendimiento, el autor midió 36,94 tok/s para esta conversión, 31,77 tok/s para los pesos oficiales en MLX y 39,39 tok/s para la conversión de 4 bits, todos a contexto 512 en la misma sesión. Los quants difieren entre motores, por lo que la comparación MLX frente a llama.cpp no es una comparación pura de motores.

## Limitaciones y advertencias

- No es un modelo de 8 bits: los expertos enrutados siguen en NVFP4 de 4 bits; solo 178 capas no expertas están en 8 bits afines. El nombre del repositorio puede inducir a error.
- Es un modelo base, no ajustado para chat: no tiene plantilla de conversación ni modo de razonamiento; para uso como asistente, Thinking Machines recomienda Inkling 2 Mini.
- Multimodalidad no verificada: aunque el modelo original acepta imágenes, esta conversión solo se probó con texto.
- Idiomas soportados no documentados: no hay información sobre cobertura lingüística.
- Riesgo de alucinación: inherente a un modelo base sin ajuste; las comprobaciones del autor son de sanidad, no de calidad.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Rendimiento degradado en contexto largo: la generación cae de 36,94 tok/s a 512 de contexto a 19,69 tok/s a 128K, y el tiempo al primer token sube a 259 s.
- Dependencia de versión: requiere una compilación específica de mlx-lm (0.32.3.dev28+ge2b5bbd3b o superior); versiones anteriores no cargan el tipo `inkling2_loop`.
- Artefacto del detokenizador: el detokenizador de streaming de MLX eliminó un espacio inicial en la primera línea de cada completado de código; las salidas guardadas puntuaron 1/10 hasta restaurarlo.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base conviene evaluar su comportamiento antes de desplegarlo en producción.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/pratikgx/Inkling-2-Mini-Base-MLX-8bit
- Modelo base oficial: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Conversión hermana de 4 bits: https://huggingface.co/pratikgx/Inkling-2-Mini-Base-MLX-4bit
- Modelo conversacional recomendado por el autor original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de benchmarks del autor: https://huggingface.co/datasets/pratikgx/inkling-2-mini-base-m5-pro-mac-mini-bench
