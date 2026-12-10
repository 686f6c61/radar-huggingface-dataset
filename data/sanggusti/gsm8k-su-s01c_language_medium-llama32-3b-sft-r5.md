# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r5

## Resumen

El modelo `sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r5` es un ajuste fino supervisado (SFT) de la familia Llama 3.2, concretamente sobre el checkpoint de 3B parametros. Lo publica el usuario sanggusti en Hugging Face y su nombre sugiere que se ha entrenado sobre una variante del dataset GSM8K (problemas matematicos de primaria) con una configuracion identificada como "su-s01c_language_medium" y una ejecucion "r5". El repositorio tiene 3.212.749.824 parametros reales segun los pesos en safetensors y ocupa 6,5 GB.

La model card es la plantilla autogenerada de Hugging Face y no aporta informacion sustantiva: no declara autor real, licencia, idiomas, datos de entrenamiento, hiperparametros ni resultados de evaluacion. Por tanto, la mayor parte de los datos tecnicos de esta ficha se infieren del linaje Llama 3.2 3B (arquitectura, contexto, tokenizador) y del nombre del modelo (objetivo de razonamiento matematico), no de documentacion oficial del autor.

Es relevante ahora como ejemplo de fine-tuning ligero sobre un modelo pequeno con licencia Llama 3.2, util para experimentar con razonamiento aritmetico en hardware de consumo, pero con un nivel de documentacion muy bajo que limita su uso en produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (linaje Llama 3.2 3B) |
| Parametros totales | 3.212.749.824 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 3.2 3B soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible en el repositorio; al ser pesos safetensors en bf16/fp16 se puede cuantizar a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponible en la model card; el modelo base Llama 3.2 soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes |
| Licencia | no disponible en el repositorio (el modelo base Llama 3.2 usa la Llama 3.2 Community License) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint Llama 3.2 3B, segun indican las etiquetas `llama`, `trl` y `sft` del repositorio. La arquitectura subyacente es un transformer decoder-only con atencion por grupos (GQA), RoPE y tokenizador BPE de Llama 3, con aproximadamente 3.210 millones de parametros. El repositorio no incluye configuracion modificada de atencion, ni indica cambios en la ventana de contexto, por lo que se asume la del modelo base.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, el uso de RLHF/DPO ni los hiperparametros (learning rate, batch size, epochs, precision). El nombre del modelo sugiere que el entrenamiento se ha realizado sobre GSM8K o una variante ("gsm8k-su"), con una configuracion de prompt o idioma etiquetada como "language_medium" y una quinta ejecucion ("r5"). La model card no confirma ninguno de estos extremos, por lo que deben considerarse hipotesis a verificar.

## Capacidades

- Generacion de texto conversacional en el formato chat de Llama 3.2 (etiquetas de rol `system`, `user`, `assistant`).
- Razonamiento aritmetico basico y resolucion de problemas matematicos de estilo GSM8K, presumiblemente reforzado por el ajuste fino, aunque sin evaluacion publicada que lo confirme.
- Razonamiento multi-paso encadenado en lenguaje natural (chain-of-thought) heredado del modelo base.
- Capacidad multilingue limitada a la del modelo base Llama 3.2 (8 idiomas oficiales), sin confirmacion de que el fine-tuning la preserve.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking explicito.
- No hay capacidades de vision ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Experimentacion academica con SFT sobre modelos pequenos: el repositorio sirve como referencia para reproducir o comparar pipelines de TRL sobre Llama 3.2 3B en tareas de matematicas.
- Prototipado de tutoria matematica: se puede desplegar como asistente que resuelve problemas aritmeticos paso a paso, siempre con validacion humana y sin asumir exactitud.
- Generacion de explicaciones didacticas de problemas de primaria: util para generar borradores de soluciones que un docente revisa.
- Evaluacion comparativa de fine-tunings: al ser un checkpoint pequeno, se puede usar como baseline en estudios de ablacion sobre GSM8K.
- Inferencia en hardware de consumo: con cuantizacion a 4 bits cabe en GPUs de 6-8 GB, lo que permite probar el modelo en portatiles o estaciones modestas.
- Filtrado o generacion de datasets sinteticos de matematicas: el modelo puede producir soluciones candidatas que luego se filtran por verificacion simbolica.
- Educacion e investigacion sobre sesgos en modelos pequenos: permite estudiar como el SFT sobre un dataset estrecho afecta al comportamiento general del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion cumplimentada ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5 GB solo para pesos, mas overhead de KV cache y activaciones (del orden de 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantizacion 8 bits: alrededor de 4 GB; en 4 bits: alrededor de 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en bf16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para uso local en bf16.
- Cabe en GPUs de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en bf16; en 4 bits cabe en GPUs de 6-8 GB (RTX 3050, RTX 2060, etc.).
- Opciones de despliegue: transformers (nativo), vLLM, TGI (el repo incluye la etiqueta `text-generation-inference`), llama.cpp/Ollama tras conversion a GGUF, y endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles; al ser un modelo de 3B, en una RTX 4090 en bf16 se puede esperar un throughput del orden de decenas a cientos de tokens por segundo, pero no hay medicion publicada para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r5 | 3,21B | no disponible (base: 128k) | SFT sobre GSM8K (presunto) | no disponible | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k | Instruct generalista | Llama 3.2 Community License | Hugging Face, ampliamente soportado |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32k (128k en variantes) | Instruct generalista con buen rendimiento en matematicas | Apache 2.0 | Hugging Face |
| microsoft/Phi-3-mini-4k-instruct | 3,82B | 4k (128k en variante) | Instruct con foco en razonamiento | MIT | Hugging Face |

El checkpoint de sanggusti no aporta benchmarks publicados, por lo que la comparacion cuantitativa no es posible. Frente a las alternativas, su principal desventaja es la falta de documentacion y de licencia declarada; su ventaja potencial es un ajuste especifico en matematicas basicas que podria superar al modelo base en GSM8K, extremo no verificado.

## Limitaciones y advertencias

- La model card no declara licencia: no se puede asumir uso comercial permitido sin consultar al autor o al propietario del modelo base (Meta), cuya Llama 3.2 Community License impone restricciones adicionales.
- No hay evaluacion publicada: se desconoce si el fine-tuning mejora, mantiene o degrada las capacidades generales del modelo base (riesgo de olvido catastrofico).
- El nombre sugiere un entrenamiento muy centrado en GSM8K, lo que puede provocar sobreajuste a ese formato de problemas y degradar el rendimiento en otras tareas.
- Riesgo de alucinacion en razonamiento aritmetico: los modelos de 3B cometen errores frecuentes en calculos multi-paso; no debe usarse como calculadora en produccion sin verificacion.
- Idiomas: no se documenta el comportamiento multilingue tras el SFT; es probable que el ajuste se haya hecho solo en ingles y degrade otros idiomas.
- Sin informacion sobre sesgos: no se puede evaluar el impacto etico ni la calidad de las respuestas en dominios sensibles.
- Cero descargas y cero likes en el momento de la ficha: no hay evidencia de validacion por parte de la comunidad.
- Fecha de creacion en 2026: verificar que el repositorio sigue activo y que los pesos son los esperados antes de integrarlo en cualquier pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r5
- Modelo base Llama 3.2 3B: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Paper de GSM8K (Cobbe et al., 2021): https://arxiv.org/abs/2110.14168
- Libreria TRL (usada para el SFT): https://github.com/huggingface/trl
- Calculadora de impacto de carbono citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
