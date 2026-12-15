# Younicorn/opus-mt-tc-big-fr-en-CT2

## Resumen

`opus-mt-tc-big-fr-en-CT2` es una conversión a CTranslate2 del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-fr-en`, publicado por el usuario `Younicorn`. Se trata de un modelo de traducción neuronal francés-inglés derivado de la familia OPUS-MT de Helsinki-NLP, empaquetado específicamente para inferencia eficiente con la librería CTranslate2, lo que permite ejecutarlo en GPU y CPU con distintos tipos de cómputo seleccionables en tiempo de carga.

El repositorio incluye dos carpetas con pesos preconvertidos (`float16/` de 467 MB e `int8_float16/` de 238 MB), de modo que el usuario elige la precisión al cargar el modelo sin necesidad de reconvertir. El modelo base pertenece a la serie "tc-big" de traducción multilingüe de OPUS-MT, orientada a pares de idiomas con calidad mejorada respecto a los modelos OPUS-MT estándar. Su relevancia práctica radica en que ofrece una alternativa lista para producción con CTranslate2, con métricas de calidad y velocidad medidas por el autor sobre una RTX 4070 Ti.

El modelo se publica bajo licencia CC-BY-4.0 y está pensado para pipelines de traducción francés-inglés de bajos requisitos de memoria (menos de 1,1 GB en carga ligera), lo que lo hace apto para despliegues en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia OPUS-MT / Marian, según el modelo base Helsinki-NLP/opus-mt-tc-big-fr-en) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (según carpeta y backend) |
| Idiomas soportados | francés a inglés (par de traducción del modelo base); no se detallan otros idiomas |
| Licencia | cc-by-4.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo es una conversión de formato del checkpoint `Helsinki-NLP/opus-mt-tc-big-fr-en`, que pertenece a la familia OPUS-MT de Helsinki-NLP, basada en arquitectura transformer encoder-decoder para traducción automática neuronal. El sufijo "tc-big" indica una variante de mayor capacidad dentro de la serie OPUS-MT, entrenada sobre corpus paralelos de OPUS. No se dispone en la información proporcionada de detalles sobre número de tokens de entrenamiento, composición del dataset ni si hubo ajuste con RLHF o DPO.

La innovación práctica de este repositorio no está en el entrenamiento sino en la conversión a CTranslate2: se almacenan dos modelos (float16 e int8_float16) y el tipo de cómputo se elige en tiempo de carga. La carpeta `float16/` puede cargarse como float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 o int16 (este último para CPU Intel); la carpeta `int8_float16/` ocupa la mitad y carga como tipos int8. Según el autor, las métricas se midieron en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA.

## Capacidades

- Traducción automática de francés a inglés.
- Inferencia en GPU (CUDA) y CPU mediante CTranslate2.
- Selección de precisión en tiempo de carga entre los tipos soportados por cada carpeta.
- Ejecución con huella de memoria reducida (en torno a 1 GB en carga ligera según el autor).
- No se documentan capacidades de generación libre, razonamiento, código, matemáticas, visión, tool calling ni agentes; el modelo es específico de traducción.
- No se documentan capacidades multilingües más allá del par francés-inglés.

## Casos de uso

- Traducción de documentación técnica de francés a inglés en pipelines por lotes: el modelo puede procesar ficheros completos con CTranslate2 en CPU o GPU, con una velocidad medida de 109,6 frases/s en GPU (float16) y 96,2 frases/s (int8_float16).
- Localización de contenido web o de producto: integrado en un servicio de traducción que recibe texto en francés y devuelve inglés, aprovechando la baja huella de memoria (menos de 1,1 GB) para desplegar varias instancias en un mismo servidor.
- Traducción en tiempo real de conversaciones o soporte al cliente: la latencia baja en GPU permite traducir turnos de chat francés-inglés en un servicio de atención al cliente multilingüe.
- Procesamiento de correos y tickets de soporte: traducción automática de mensajes entrantes en francés a inglés antes de pasarlos a un sistema de clasificación o a un agente.
- Traducción de corpus de investigación: conversión de conjuntos de datos en francés a inglés para análisis posteriores, con la opción int8_float16 para reducir el tamaño de descarga a 238 MB.
- Despliegue en entornos con hardware limitado: al caber en CPU y en GPU consumer (probado en RTX 4070 Ti), es adecuado para servidores sin acelerador dedicado o para estaciones de trabajo modestas.
- Evaluación comparativa de precisión: el repositorio permite comparar float16 frente a int8_float16 con métricas chrf publicadas por el autor (62,35 frente a 62,21), útil para decidir el compromiso calidad/memoria en producción.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB con CTranslate2 y CUDA; memoria en carga ligera):

| Carpeta | Tamano | Ejecuta en | Calidad (wmt-fr-en, chrf) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `float16/` | 467 MB | CUDA, CPU | 62,35 | 109,6 frases/s (GPU) | 1.017 MB |
| `int8_float16/` | 238 MB | CUDA, CPU | 62,21 | 96,2 frases/s (GPU) | 1.049 MB |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada: en torno a 1 GB en carga ligera según las mediciones del autor (1.017 MB para float16 y 1.049 MB para int8_float16); lotes mayores incrementan el consumo.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB); al requerir aproximadamente 1 GB, cabe en cualquier GPU consumer con CUDA (por ejemplo, series RTX 30/40, GTX con suficiente memoria) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, con amplio margen; también funciona en CPU (incluido int16 para CPU Intel).
- Opciones de despliegue: CTranslate2 (librería nativa del repo, con backend CUDA y CPU); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 109,6 frases/s en GPU con float16 y 96,2 frases/s con int8_float16, según el autor; no se publican datos de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (wmt-fr-en, chrf) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-tc-big-fr-en-CT2` (float16) | no disponible | no disponible | 62,35 | cc-by-4.0 | Hugging Face, formato CTranslate2 |
| `Younicorn/opus-mt-tc-big-fr-en-CT2` (int8_float16) | no disponible | no disponible | 62,21 | cc-by-4.0 | Hugging Face, formato CTranslate2 |
| `Helsinki-NLP/opus-mt-tc-big-fr-en` (modelo base) | no disponible | no disponible | no disponible en la información proporcionada | no disponible en la información proporcionada | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en el par francés-inglés; no se documentan otros idiomas ni direcciones de traducción.
- No se dispone de información sobre sesgos, dominios de entrenamiento ni cobertura terminológica; en dominios muy especializados puede degradar la calidad.
- Riesgo de alucinación y errores de traducción inherente a los modelos neuronales de traducción; se recomienda validación en contenidos críticos.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es obligatorio citar al autor y mantener la licencia en redistribuciones.
- No se documenta la longitud máxima de secuencia ni el comportamiento con textos muy largos; conviene trocear entradas extensas.
- Las métricas publicadas se midieron en una única GPU (RTX 4070 Ti) y en carga ligera; el rendimiento puede variar en otro hardware o con lotes mayores.
- El repositorio tiene un uso muy bajo (22 descargas, 0 likes) y no se documenta mantenimiento ni soporte del autor.
- El formato es CTranslate2; para usarlo con otras herramientas (por ejemplo, frameworks basados en safetensors o GGUF) sería necesario reconvertir.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-tc-big-fr-en-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-fr-en
