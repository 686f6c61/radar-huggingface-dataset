# syssec-utd/pylingual-shared-statement-v3

## Resumen

pylingual-shared-statement-v3 es un modelo T5 (codet5-base) ajustado por el grupo syssec-utd como backbone universal de representaciones de sentencias (statements) de código Python, dentro de un estudio sobre arquitectura de backbone compartido con adaptadores LoRA por versión. El modelo se entrenó sobre código Python de las versiones 3.6 a 3.15, con el objetivo de servir como base común para tareas de análisis estático y aprendizaje de representaciones de código a lo largo de múltiples versiones del lenguaje.

Con 207,1 millones de parámetros, el modelo parte de la inicialización de Salesforce/codet5-base y se entrenó durante 2 épocas sobre un corpus de 150.000 ficheros fuente y 13.904.922 filas codificadas. El repositorio ocupa 96,9 GB, lo que sugiere que incluye checkpoints intermedios resumibles además de los pesos finales, y los pesos se distribuyen en formato safetensors.

El interés del modelo es principalmente de investigación: no es un modelo generativo de propósito general, sino un componente de representación para pipelines de análisis de código Python versionado. Su relevancia radica en la estrategia de backbone compartido más LoRA por versión, que permite reutilizar una única base para múltiples versiones del lenguaje reduciendo coste de entrenamiento y almacenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder T5 (codet5-base) |
| Parámetros totales | 207.120.384 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible (dominio: código Python) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un T5 encoder-decoder de tipo codet5-base, inicializado desde Salesforce/codet5-base y ajustado sobre representaciones de sentencias de código Python. El entrenamiento se realizó durante 2 épocas con batch global de 72 (24 de batch por GPU × 3 pasos de acumulación × 1 GPU), tasa de aprendizaje 2e-05, weight decay 0,01, precisión FP16 y semilla 20261020. El corpus de entrenamiento proviene del dataset syssec-utd/pylingual-shared-encoded-v3, partición `universal/statement`, en la revisión 11616fd4db16c5c567c189210702da68b0deb7cb, con 150.000 ficheros fuente y 13.904.922 filas codificadas.

La innovación metodológica es el esquema de backbone compartido con LoRA por versión: una única base universal entrenada sobre Python 3.6-3.15 sobre la que se añaden adaptadores específicos por versión del lenguaje. El repositorio incluye un directorio `last-checkpoint/` con el checkpoint resumible más reciente del Trainer y, en la raíz, el modelo final. El fichero `run/provenance.json` registra todos los argumentos de entrenamiento y el manifiesto de datos completo, lo que facilita la reproducibilidad.

## Capacidades

- Codificación de sentencias de código Python en representaciones vectoriales (encoder T5).
- Generación condicionada de secuencias a partir de representaciones, por la naturaleza encoder-decoder del modelo.
- Cobertura de código Python de las versiones 3.6 a 3.15 mediante el esquema de backbone compartido.
- Base para adaptadores LoRA específicos por versión del lenguaje.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Análisis estático de código Python multi-versión: el modelo puede generar representaciones de sentencias que un analizador posterior use para detectar patrones entre versiones 3.6 y 3.15, aprovechando el backbone universal.
- Detección de cambios de comportamiento entre versiones de Python: al compartir backbone y disponer de adaptadores por versión, se pueden comparar representaciones de la misma sentencia bajo distintas versiones para identificar divergencias semánticas.
- Búsqueda semántica de código: las representaciones del encoder permiten indexar sentencias y recuperar fragmentos similares en grandes repositorios Python.
- Clasificación de fragmentos de código: usar las representaciones como features para tareas de etiquetado (vulnerabilidades, patrones, estilo) en pipelines de análisis de seguridad.
- Investigación en representaciones de código: servir como base reproducible para experimentos sobre backbone compartido frente a modelos por versión, con provenance completo del entrenamiento.
- Preentrenamiento de adaptadores LoRA por versión: el modelo actúa como punto de partida congelado sobre el que entrenar adaptadores específicos para nuevas versiones de Python sin reentrenar la base.
- Deduplicación y agrupación de código: agrupar sentencias equivalentes o casi equivalentes en corpus Python mediante similitud de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,8 GB en FP16 para los 207 M de parámetros; en FP32, alrededor de 0,8-1,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; A100, H100 o RTX 4090 son sobredimensionadas para este tamaño y solo se justifican por throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) con holgura.
- Opciones de despliegue: transformers (PyTorch), vLLM y TGI son compatibles con arquitecturas T5; llama.cpp y Ollama requieren conversión a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pylingual-shared-statement-v3 | 207,1 M | no disponible | other | Hugging Face |
| Salesforce/codet5-base | 220 M | 512 tokens (configuración estándar de CodeT5) | BSD-3-Clause (no confirmado en la información disponible) | Hugging Face |
| CodeT5+ 220M | 220 M | 512 tokens (no confirmado en la información disponible) | BSD-3-Clause (no confirmado en la información disponible) | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en código Python; su uso fuera de ese dominio no está validado.
- No es un modelo de chat ni de propósito general: no se han documentado capacidades de instrucción, tool calling ni agentes.
- Licencia "other": es necesario revisar los términos completos antes de cualquier uso comercial; no se especifican restricciones en la información disponible.
- Riesgo de alucinación en generación: al ser un encoder-decoder entrenado sobre código, la generación libre puede producir sentencias sintácticamente inválidas o semánticamente incorrectas.
- El repositorio de 96,9 GB incluye checkpoints intermedios; debe seleccionarse explícitamente el modelo final de la raíz y no el contenido de `last-checkpoint/`.
- No se han publicado métricas de evaluación, sesgos ni limitaciones de contexto, por lo que la calidad en producción no está cuantificada.
- Idiomas soportados no disponibles; el entrenamiento se centró en código, no en lenguaje natural multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syssec-utd/pylingual-shared-statement-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/syssec-utd/pylingual-shared-encoded-v3
- Repositorio de código: https://github.com/quinntyx/pylingual (rama `feat-shared-backbone-lora`, commit `dda4bd2dca0c7acf445cd611d5fa5e655c3ce572`)
- Modelo base de inicialización: https://huggingface.co/Salesforce/codet5-base
