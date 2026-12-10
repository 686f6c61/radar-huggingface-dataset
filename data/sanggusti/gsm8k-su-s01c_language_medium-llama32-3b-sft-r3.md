# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r3

## Resumen
El modelo `sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r3` es un ajuste fino supervisado (SFT) publicado por el usuario sanggusti en Hugging Face, derivado de la familia Llama 3.2 de 3B parametros de Meta. El identificador sugiere que se ha entrenado sobre el dataset GSM8K, probablemente para tareas de razonamiento matematico, y que forma parte de una serie de experimentos denominados "s01c" con variantes de idioma ("language_medium") y una tercera ronda de entrenamiento ("r3").

Se trata de un modelo conversacional de generacion de texto con 3.212.749.824 parametros totales segun los pesos en safetensors, empaquetado con la libreria transformers y las herramientas de TRL para SFT. El repositorio ocupa 6,5 GB, lo que es coherente con pesos en precision de 16 bits para un modelo de este tamano.

La relevancia de esta ficha es limitada pero informativa: se trata de un modelo de investigacion sin descargas ni likes en el momento de la consulta, con una model card autogenerada y sin datos publicados de evaluacion, licencia ni idiomas. Resulta util como ejemplo de fine-tuning ligero sobre Llama 3.2 3B para tareas de matematicas, pero no debe considerarse un modelo listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, segun tags) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 3B soporta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del Llama 3.2 3B de Meta: un transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE, disenado para generacion de texto e instrucciones. El tag `llama` y la libreria `transformers` confirman esta base, aunque la model card no detalla la configuracion exacta de capas, dimensiones ocultas ni cabezas de atencion.

El entrenamiento se realizo mediante SFT (supervised fine-tuning) usando la libreria TRL, segun los tags `trl` y `sft`. El nombre del repositorio apunta a un dataset GSM8K (problemas matematicos de primaria) y a una configuracion "language_medium", probablemente un subconjunto o variante de idioma del dataset. No se especifican hiperparametros, numero de tokens de entrenamiento, composicion del dataset, ni si hubo etapas posteriores de RLHF o DPO. La model card esta autogenerada y no aporta informacion sobre la procedencia de los datos ni sobre el proceso de filtrado.

## Capacidades
- Generacion de texto conversacional en formato chat, heredado del modelo base Llama 3.2 3B.
- Razonamiento matematico basico orientado a problemas tipo GSM8K (aritmetica de varios pasos).
- Respuesta a instrucciones en un unico turno o multi-turno, segun el formato de chat del modelo base.
- Soporte de tool calling y function calling: no confirmado en esta ficha; depende de si el ajuste preservo las capacidades del Llama 3.2 original.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles; el modelo base Llama 3.2 soporta varios idiomas, pero el ajuste podria haber reducido el rendimiento fuera del dominio de entrenamiento.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso
- Experimentacion academica con SFT sobre Llama 3.2 3B: util para reproducir o comparar recetas de fine-tuning ligero en tareas de matematicas, dado que el repositorio incluye solo pesos y una model card minima.
- Generacion de problemas aritmeticos resueltos: el modelo puede emplearse para crear ejemplos sinteticos de problemas tipo GSM8K con solucion paso a paso, siempre que se valide la correccion de las respuestas.
- Prototipado de tutores matematicos: integrado en un entorno controlado, puede servir como base para un asistente que explique operaciones aritmeticas sencillas, con supervision humana.
- Evaluacion de pipelines de TRL: sirve como caso de prueba para verificar flujos de entrenamiento SFT, serializacion en safetensors y carga con transformers.
- Comparacion de variantes de fine-tuning: al formar parte de una serie ("s01c", "r3"), permite contrastar el efecto de distintas rondas o configuraciones de entrenamiento sobre el mismo modelo base.
- Investigacion sobre olvido catastrofico: util para estudiar como un ajuste especifico en matematicas afecta a las capacidades generales del Llama 3.2 3B original.
- Despliegue en entornos con recursos limitados: con 3,2B parametros, puede ejecutarse en GPUs de consumo si se cuantiza, aunque no se publican pesos GGUF en el repositorio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantizacion 8 bits: alrededor de 3,5-4 GB de pesos.
- VRAM estimada en cuantizacion 4 bits: alrededor de 2-2,5 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 con contextos moderados.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16, y en tarjetas con 6 GB o mas si se cuantiza a 4 bits.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp y Ollama si se generan pesos GGUF (no incluidos en el repositorio).
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r3 | 3,21B | no disponible | no disponible | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32K | Apache 2.0 | Hugging Face, ampliamente usado |
| google/gemma-2-2b-it | 2,61B | 8K | Gemma Terms of Use | Hugging Face, ampliamente usado |

La comparativa se limita a parametros y licencia, ya que no hay benchmarks publicados para el modelo de sanggusti. Frente a los modelos oficiales, la principal diferencia es la ausencia de licencia declarada y de evaluacion, lo que limita su uso comercial y su validacion tecnica.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; al derivar de Llama 3.2, puede heredar sesgos del modelo base y del dataset GSM8K.
- Riesgo de alucinacion: alto en tareas fuera del dominio matematico, ya que el ajuste se ha centrado en GSM8K y podria haber degradado otras capacidades.
- Limitaciones de contexto o idioma: no se especifican; el ajuste "language_medium" sugiere un enfoque en un idioma concreto, pero no se confirma cual.
- Restricciones de licencia para uso comercial: la licencia no esta declarada, lo que impide asumir permisos de uso comercial; ademas, al derivar de Llama 3.2, podrian aplicarse los terminos de la Llama 3.2 Community License.
- Caveat para produccion: la model card esta autogenerada y no incluye informacion sobre datos, hiperparametros ni evaluacion; no se recomienda su uso en produccion sin una evaluacion independiente y una verificacion legal de la licencia.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r3
- Paper de referencia sobre impacto ambiental (citado en la model card): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact#compute
- Repositorio TRL: https://github.com/huggingface/trl
- Modelo base Llama 3.2 3B: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
