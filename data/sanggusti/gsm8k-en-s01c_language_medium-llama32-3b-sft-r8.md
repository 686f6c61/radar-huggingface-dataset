# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r8

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r8` es un ajuste fino supervisado (SFT) del modelo base Llama 3.2 de 3.000 millones de parametros, publicado por el usuario sanggusti en Hugging Face. El nombre del repositorio sugiere que el entrenamiento se ha realizado sobre el conjunto de datos GSM8K en ingles, con una configuracion identificada como `s01c_language_medium` y un rango de LoRA de 8 (`r8`), aunque la model card no confirma ninguno de estos extremos y se limita a la plantilla autogenerada por la plataforma.

El modelo se distribuye en formato safetensors con pesos completos (3.212.749.824 parametros, repositorio de 6,5 GB) y esta etiquetado para `transformers`, `text-generation`, `trl` y `sft`, lo que indica que se ha entrenado con la libreria TRL de Hugging Face. No se especifican licencia, idiomas soportados ni detalles del procedimiento de entrenamiento, por lo que la mayor parte de las especificaciones tecnicas quedan como no disponibles.

Su relevancia es limitada y de nicho: se trata de un experimento de ajuste fino sobre un modelo pequeno orientado a razonamiento matematico elemental, sin benchmarks publicados ni documentacion adicional. Resulta util unicamente como referencia para quienes quieran reproducir o inspeccionar un SFT de Llama 3.2 3B sobre GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 3B soporta 128.000 tokens; el ajuste no lo documenta) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior a 8 y 4 bits, no verificada) |
| Idiomas soportados | no disponible (el nombre del repo sugiere entrenamiento en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,5 GB |
| Libreria | transformers |
| Etiquetas | trl, sft, text-generation, conversational |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Llama 3.2 3B, un transformer decoder-only con atencion por grupos (GQA) y tokenizador de Llama 3. Sobre esta base se ha aplicado un ajuste fino supervisado mediante TRL, segun las etiquetas del repositorio. El sufijo `r8` del identificador sugiere un rango de LoRA de 8, y `s01c_language_medium` apunta a una configuracion concreta de un barrido experimental, pero la model card no confirma si los pesos publicados son un merge del adaptador o el modelo completo reentrenado.

No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset (mas alla de la referencia a GSM8K en el nombre), la presencia de RLHF o DPO, ni innovaciones tecnicas adicionales. La model card es la plantilla autogenerada de Hugging Face con todos los campos marcados como `[More Information Needed]`.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada del modelo base Llama 3.2 3B.
- Razonamiento matematico elemental, presumiblemente reforzado por el ajuste sobre GSM8K (problemas aritmeticos de varios pasos en ingles).
- Generacion de codigo basica, limitada por el tamano del modelo base.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Llama 3.2 lo soporta, pero no se ha verificado tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas; el nombre del repositorio sugiere foco en ingles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Evaluacion de recetas de ajuste fino: el modelo sirve como referencia para comparar configuraciones SFT (rango de LoRA, dataset, hiperparametros) sobre Llama 3.2 3B en tareas de aritmetica.
- Reproduccion de experimentos academicos: util para investigadores que quieran replicar el pipeline TRL + GSM8K descrito implicitamente en el nombre del repositorio.
- Prototipado de tutores de matematicas: con 3.000 millones de parametros cabe en GPU de consumo y puede desplegarse para resolver problemas aritmeticos de nivel escolar en ingles.
- Generacion de cadenas de razonamiento (chain-of-thought): el ajuste sobre GSM8K suele inducir respuestas paso a paso, utiles para construir datasets sinteticos de razonamiento.
- Base para posteriores ajustes: al ser un modelo pequeno y con pesos completos, es un punto de partida razonable para nuevos SFT o DPO en dominios matematicos.
- Despliegue en entornos con recursos limitados: 3B parametros permiten inferencia en una sola GPU consumer con cuantizacion a 4 bits, adecuado para demos locales.
- Analisis de calidad de datos: comparar su rendimiento con el del Llama 3.2 3B original permite medir el impacto real del dataset GSM8K empleado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV (en torno a 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantizacion a 8 bits: aproximadamente 3,5-4 GB.
- VRAM estimada en cuantizacion a 4 bits: aproximadamente 2-2,5 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para fp16 sin cuantizar; RTX 3090, RTX 4080 o RTX 4070 Ti para cuantizacion a 8 o 4 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas con 4-6 GB con cuantizacion a 4 bits.
- Opciones de despliegue: transformers (nativo), vLLM, TGI, llama.cpp y Ollama previa conversion a GGUF (no se distribuye GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r8 | 3,21 B | no disponible | no disponible | Hugging Face | SFT sobre GSM8K, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Modelo base oficial con RLHF |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa abierta con buen rendimiento en matematicas |
| Microsoft Phi-3.5-mini-instruct | 3,82 B | 128.000 tokens | MIT | Hugging Face | Enfocado en razonamiento y codigo |

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos ni limitaciones; se desconoce el comportamiento real del modelo fuera del dataset de ajuste.
- Riesgo elevado de alucinacion y de sobreajuste a GSM8K: el ajuste sobre un unico dataset matematico puede degradar capacidades generales del modelo base.
- No hay informacion sobre la licencia, lo que impide determinar si el uso comercial esta permitido; ademas, al derivar de Llama 3.2, hereda las restricciones de la Llama 3.2 Community License.
- Idiomas soportados no confirmados; el nombre del repositorio sugiere entrenamiento exclusivamente en ingles, por lo que el rendimiento en castellano es incierto.
- Sin benchmarks publicados: no se puede verificar que el ajuste mejore al modelo base en GSM8K ni en otras tareas.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026: no hay evidencia de uso ni validacion por parte de la comunidad.
- No se distribuyen pesos en GGUF ni cuantizaciones listas para usar; el despliegue en llama.cpp u Ollama requiere conversion manual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r8
- Modelo base Llama 3.2 3B: https://huggingface.co/meta-llama/Llama-3.2-3B
- Libreria TRL: https://github.com/huggingface/trl
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Paper de GSM8K: https://arxiv.org/abs/2110.14168
- Calculadora de impacto ambiental (referenciada en la model card): https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
