# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r5

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r5` es un ajuste fino supervisado (SFT) del modelo base Llama 3.2 de 3.000 millones de parametros, publicado por el usuario sanggusti en Hugging Face. El nombre del repositorio sugiere que el entrenamiento se ha realizado sobre el conjunto de datos GSM8K en ingles, con una configuracion de "language medium" y un identificador de ejecucion "r5", lo que apunta a un experimento de investigacion orientado a mejorar el razonamiento matematico de nivel escolar en modelos pequenos.

El modelo se distribuye en formato safetensors con 3.212.749.824 parametros reales y un tamano de repositorio de 6,5 GB, lo que corresponde a pesos en precision bf16 o fp16. La model card es una plantilla autogenerada por Hugging Face sin contenido sustantivo: no documenta datos de entrenamiento, hiperparametros, licencia, idiomas ni resultados de evaluacion. Por tanto, la mayor parte de la informacion tecnica de esta ficha deriva del modelo base Llama 3.2 3B y de las convenciones del ecosistema, no de declaraciones del autor.

Su relevancia es limitada y experimental: se trata de un checkpoint comunitario sin descargas ni validacion publica, util unicamente como referencia para quienes investigan el ajuste fino de Llama 3.2 3B en tareas de razonamiento aritmetico. No debe considerarse un modelo listo para produccion sin una evaluacion propia exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 3.2 3B soporta 131.072 tokens |
| Tipos de cuantizacion | no disponible en la model card; al ser compatible con transformers y safetensors, admite cuantizacion a 8 y 4 bits mediante herramientas estandar (bitsandbytes, GPTQ, AWQ) |
| Idiomas soportados | no disponible; el ajuste se realizo sobre GSM8K en ingles, por lo que el uso fiable se limita al ingles |
| Licencia | no disponible (la model card no la declara; la licencia del modelo base Llama 3.2 es la Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B: un transformer decoder-only con atencion por grupos (GQA), activaciones SwiGLU, normalizacion RMSNorm y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con un corpus multilingue de billones de tokens y posteriormente alineado mediante RLHF y DPO. El checkpoint aqui descrito anade una fase de ajuste fino supervisado (SFT) con la libreria TRL, segun las etiquetas del repositorio (`trl`, `sft`).

El nombre del repositorio indica que los datos de SFT corresponden a GSM8K en ingles, un conjunto de unos 8.500 problemas de matematicas de nivel escolar con soluciones paso a paso. No se dispone de informacion sobre el numero de ejemplos utilizados, el numero de epocas, la tasa de aprendizaje, el esquema de enmascaramiento de perdida ni si se aplicaron tecnicas adicionales como LoRA o entrenamiento completo. Tampoco se documenta ninguna innovacion tecnica especifica mas alla del ajuste supervisado estandar.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Llama 3.2 3B.
- Razonamiento aritmetico de nivel escolar, presumiblemente reforzado por el ajuste sobre GSM8K, aunque sin evaluacion publica que lo confirme.
- Resolucion de problemas matematicos con cadenas de razonamiento paso a paso, segun el formato tipico de GSM8K.
- Soporte de tool calling y function calling: no disponible de forma verificada; el modelo base Llama 3.2 lo soporta, pero el ajuste fino puede haber degradado esta capacidad.
- Capacidades de agente y razonamiento multi-paso: no verificadas tras el ajuste.
- Capacidades multilingues: no verificadas; el ajuste en ingles puede haber reducido el rendimiento en otros idiomas respecto al modelo base.
- Modo thinking explicito, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre ajuste fino de modelos pequenos: el checkpoint sirve como punto de partida reproducible para estudiar como el SFT sobre GSM8K afecta al rendimiento aritmetico de Llama 3.2 3B, comparando con el modelo base en el mismo conjunto de evaluacion.
- Generacion de soluciones paso a paso para problemas de matematicas escolares: el modelo puede producir cadenas de razonamiento en ingles para problemas similares a los de GSM8K, util en entornos educativos experimentales siempre que se valide la correccion de cada respuesta.
- Baseline en experimentos de destilacion o curricula de razonamiento: al ser un modelo de 3B con ajuste especifico en matematicas, sirve como referencia para medir la ganancia de tecnicas como RLVR o decodificacion especulativa.
- Prototipado de tutores automaticos en ingles: con contexto suficiente y validacion externa de resultados, puede emplearse para generar explicaciones de problemas aritmeticos en demos no criticas.
- Evaluacion de tecnicas de cuantizacion: su tamano reducido permite probar cuantizaciones a 4 y 8 bits en GPUs de consumo y medir la degradacion en tareas de razonamiento.
- Pruebas de pipelines de despliegue con TGI o vLLM: el repositorio es compatible con text-generation-inference y endpoints, lo que facilita validar infraestructura de servicio antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 3,5-4 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 2-2,5 GB para pesos.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para servicio de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en precision completa.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4-6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 3B, se espera un throughput notablemente superior al de modelos de 7B-8B en el mismo hardware, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r5 | 3,21 B | no disponible (base: 131.072) | SFT en GSM8K en ingles | no disponible | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 131.072 | Instruccion general multilingue | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32.768 | Instruccion general multilingue | Apache 2.0 | Hugging Face, ampliamente usado |
| microsoft/Phi-3-mini-4k-instruct | 3,82 B | 4.096 | Instruccion general, enfasis en razonamiento | MIT | Hugging Face, ampliamente usado |

La comparativa se limita a parametros, contexto y licencia; no hay datos de rendimiento publicados para el checkpoint de sanggusti que permitan una comparacion cuantitativa justa.

## Limitaciones y advertencias

- La model card es una plantilla autogenerada sin informacion sustantiva: no declara licencia, idiomas, datos de entrenamiento ni evaluacion.
- La licencia no esta especificada en el repositorio; el uso comercial queda sujeto a la licencia del modelo base Llama 3.2, que impone restricciones y obligaciones de atribucion.
- El ajuste se realizo sobre GSM8K en ingles, lo que puede provocar sobreajuste a ese formato y degradar el rendimiento en otros tipos de problemas o idiomas.
- Riesgo de alucinacion en pasos intermedios de razonamiento matematico: sin evaluacion publica no hay garantia de correccion aritmetica.
- Posible degradacion de capacidades generales (tool calling, conversacion multilingue) tras el SFT, un fenomeno habitual en ajustes estrechos.
- Ausencia total de descargas y validacion comunitaria: no hay evidencia externa de calidad.
- No apto para produccion sin evaluacion propia en el dominio objetivo y sin verificacion de la licencia aplicable.
- El contexto efectivo tras el ajuste no esta documentado; conviene asumir el del modelo base con cautela.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r5
- Modelo base Llama 3.2 3B: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Libreria TRL (usada para el SFT): https://github.com/huggingface/trl
- Paper de estimacion de emisiones citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
