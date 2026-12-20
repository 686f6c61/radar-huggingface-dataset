# Xylolabs/Qwen2.5-7B-GGUF

## Resumen

Xylolabs/Qwen2.5-7B-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen2.5-7B, publicada por Xylolabs para su uso con llama.cpp. El modelo original es un transformer denso de 7.615.616.512 parámetros desarrollado por Alibaba Qwen, orientado a generación de texto y continuación de secuencias. Esta versión cuantizada reduce el peso del repositorio a 4.7 GB, lo que permite ejecutarlo en GPU de consumo de 12 GB o más y en Macs con Apple Silicon.

La relevancia de esta ficha radica en que ofrece una alternativa lista para desplegar en local de un modelo base de 7B con licencia Apache 2.0, con métricas de fidelidad de cuantización publicadas (KL de 0.028921 en WikiText-2 para Q4_K_M). No incluye ajuste por instrucciones ni chat template propio: es un modelo base que continúa texto a partir de un prefijo, por lo que requiere prompting cuidadoso o un ajuste posterior para tareas conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 128K tokens según la model card (en Q4_K_M) |
| Tipos de cuantizacion | GGUF; Q4_K_M documentado (4.683 GB); resto de variantes en BENCHMARKS.md |
| Idiomas soportados | Inglés (en), coreano (ko) según metadatos; el modelo base Qwen2.5 soporta más idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B, un transformer denso de 7.615.616.512 parámetros con atención estándar y ventana de contexto de hasta 128K tokens. Xylolabs no ha reentrenado el modelo: ha convertido los pesos originales en BF16 a GGUF y los ha cuantizado. La model card indica que los pesos de referencia eran BF16 y publica métricas de fidelidad frente a esa referencia: para Q4_K_M, KL de 0.028921 y top-1 del 91.828% en WikiText-2, y KL de 0.017853 y top-1 del 92.814% en un conjunto held-out.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en esta ficha; esos datos corresponden a la model card del modelo base Qwen/Qwen2.5-7B, no incluida en la información proporcionada. Tampoco se documentan innovaciones técnicas específicas de la cuantización más allá del formato GGUF y las métricas de divergencia KL.

## Capacidades

- Generación de texto y continuación de secuencias (modelo base, no ajustado por instrucciones).
- Razonamiento y conocimiento general heredados de Qwen2.5-7B.
- Generación de código y matemáticas (capacidades del modelo base, no verificadas en esta ficha).
- Soporte multilingüe limitado según metadatos a inglés y coreano; el modelo base Qwen2.5 declara soporte para más idiomas.
- No se documenta soporte de tool calling, function calling ni modo agente en esta versión.
- No se documenta modo de razonamiento explícito ni etiquetas think.
- No se documenta visión, audio ni multimodalidad.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp mediante `llama-completion`.

## Casos de uso

- Continuación de texto en local: usar `llama-completion -m Qwen2.5-7B-Q4_K_M.gguf -f prompt.txt -no-cnv` para completar prefijos en tareas de redacción técnica, documentación o generación de borradores, aprovechando que el modelo es base y no requiere plantilla de chat.
- Prototipado de aplicaciones de generación de texto en equipos de desarrollo: al ocupar 4.7 GB en Q4_K_M, cabe en GPU de 12 GB y permite iterar sin depender de APIs externas.
- Evaluación de cuantizaciones: las métricas KL y top-1 publicadas permiten comparar Q4_K_M frente a otras variantes GGUF en un pipeline de selección de cuantización para producción.
- Fine-tuning posterior: al ser un modelo base con licencia Apache 2.0, puede servir como punto de partida para ajuste supervisado en dominios específicos antes de cuantizar de nuevo.
- Despliegue en Macs con Apple Silicon: la model card indica compatibilidad con Apple Silicon hasta 128K de contexto, útil para asistentes locales de escritorio.
- Generación de código en entornos sin conexión: el modelo base Qwen2.5-7B tiene capacidades de código; esta versión GGUF permite ejecutarlo en estaciones de trabajo sin GPU dedicada de gama alta.
- Investigación sobre fidelidad de cuantización: el repositorio incluye BENCHMARKS.md y gráficas de KL y top-1 por tamaño de fichero, útiles para estudiar el compromiso precisión/tamaño.

## Benchmarks y rendimiento

| Metrica | Q4_K_M |
|---|---|
| Tamano | 4.683 GB |
| WikiText-2 KL | 0.028921 |
| WikiText-2 top-1 | 91.828% |
| Held-out KL | 0.017853 |
| Held-out top-1 | 92.814% |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización. Las métricas anteriores son de fidelidad frente a los pesos BF16 de referencia, no de capacidad de la tarea.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4.7 GB para Q4_K_M en inferencia; el resto de variantes GGUF no se detalla en la información disponible.
- GPU recomendadas: la model card indica que cabe en GPU de 12 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y en Macs con Apple Silicon.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más de VRAM usando Q4_K_M.
- Opciones de despliegue: llama.cpp (build específico enlazado en la model card), `llama-completion`; compatible con endpoints según metadatos. No se documenta vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-GGUF | 7.615.616.512 | Hasta 128K (Q4_K_M) | Apache 2.0 | GGUF | Cuantización de Qwen2.5-7B; métricas KL publicadas |
| Qwen/Qwen2.5-7B | 7.615.616.512 | Hasta 128K | Apache 2.0 | Safetensors (BF16) | Modelo base original de referencia |
| Otras cuantizaciones GGUF de Qwen2.5-7B | 7.615.616.512 | Variable | Apache 2.0 | GGUF | Referenciadas en BENCHMARKS.md como "rivals"; no detalladas en la información disponible |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Es un modelo base, no ajustado por instrucciones: no sigue instrucciones de forma fiable sin prompting de continuación o fine-tuning posterior.
- Riesgo de alucinación inherente a modelos de 7B; no se han publicado evaluaciones de factualidad en la información disponible.
- Idiomas declarados en metadatos: inglés y coreano; el rendimiento en castellano no está verificado en esta ficha.
- La ventana de 128K se declara para Q4_K_M; el comportamiento en contextos muy largos no está cuantificado en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de los términos; conservar el fichero LICENSE.
- La cuantización introduce pérdida de precisión; las métricas KL y top-1 publicadas cuantifican esa pérdida solo en WikiText-2 y un conjunto held-out.
- No se documentan salvaguardas de contenido ni filtros de seguridad en esta versión.
- La fecha de creación (2026-11-15) y actualización (2026-12-20) figuran en los metadatos del Hub; verificar la vigencia antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Build específico de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-7B-GGUF/blob/main/BENCHMARKS.md
