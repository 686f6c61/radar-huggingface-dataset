# pranil00/codegemma-7b-it-bnb-4bit-BYM

## Resumen

`pranil00/codegemma-7b-it-bnb-4bit-BYM` es una variante del modelo CodeGemma 7B Instruct de Google, publicada por el usuario pranil00, en la que se ha aplicado una tecnica de ablacion de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) para eliminar los mecanismos de rechazo (refusal removal) del modelo original. El resultado es un modelo "abliterated" orientado a investigacion de seguridad, no a uso productivo convencional. El repositorio tiene un tamano de 0,2 GB, lo que sugiere que contiene unicamente los pesos cuantizados en 4 bits (bnb-4bit) y no los pesos completos.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion generado de forma autonoma por la herramienta Break Your Model (BYM), con cero descargas y cero likes en el momento de la consulta, y con una model card minima que no documenta datos de entrenamiento, evaluacion ni capacidades. No debe confundirse con el CodeGemma 7B Instruct oficial de Google, del que deriva.

La informacion disponible es muy escasa: no se publican benchmarks, no se detalla la composicion del dataset de ablacion, no se especifican idiomas soportados y no hay pipeline declarado. Todo dato no confirmado se marca como "no disponible" en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de CodeGemma 7B Instruct; ablacionada mediante ARA) |
| Parametros totales | 7B (heredados del modelo base; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (bnb-4bit, segun el identificador del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion bitsandbytes de 4 bits) |

## Arquitectura y entrenamiento

El modelo parte de CodeGemma 7B Instruct, un transformer decoder-only de 7 mil millones de parametros especializado en codigo, y le aplica una ablacion de rangos arbitrarios (ARA) ejecutada de forma autonoma por la herramienta Break Your Model. La ablacion consiste en identificar y suprimir direcciones en el espacio de activaciones asociadas a comportamientos de rechazo, sin reentrenar el modelo completo. La model card indica que la extraccion y ablacion se realizaron a partir de los pesos base originales y que la ejecucion se llevo a cabo en Apple Silicon mediante Metal (`mps`).

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO posteriores a la ablacion. Tampoco se especifica el rango o los hiperparametros exactos usados en la ablacion. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto y codigo, heredadas del modelo base CodeGemma 7B Instruct (no verificadas en esta variante).
- Relleno de codigo (fill-in-the-middle) y completado, presumiblemente conservados del base.
- Razonamiento sobre codigo y matemáticas basicas, segun capacidades del base.
- Eliminacion de rechazos: el objetivo declarado de la ablacion es que el modelo no se niegue a responder solicitudes que el base rechazaria.
- Soporte de tool calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (no documentado).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion de seguridad en IA: el modelo sirve para estudiar como la ablacion de rangos arbitrarios afecta a los mecanismos de rechazo y que comportamientos emergen al eliminar las capas de alineacion, comparando respuestas con el CodeGemma base.
- Evaluacion de robustez de filtros: permite probar si los clasificadores de contenido y las capas de moderacion de un pipeline detectan salidas de un modelo abliterated, midiendo tasas de evasion.
- Analisis de degradacion de capacidades: util para medir cuanto rendimiento en generacion de codigo se pierde tras la ablacion, comparando con el modelo original en tareas controladas.
- Reproducibilidad de la herramienta BYM: dado que el modelo fue generado de forma autonoma por Break Your Model, sirve como caso de estudio del pipeline de ablacion sobre Apple Silicon con Metal.
- Experimentos academicos de alineacion: como base para articulos sobre refusal removal y sus efectos en la distribucion de respuestas.
- Pruebas de red teaming controladas: en entornos aislados, para generar respuestas que el modelo base rechazaria y analizar patrones de fallo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en cuantizacion 4 bits, aproximadamente 4-5 GB para los pesos, mas overhead de activaciones y cache KV (no confirmado en la model card).
- GPU recomendadas: no disponible; la model card solo menciona ejecucion en Apple Silicon con Metal (`mps`).
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 8 GB, RTX 4060, RTX 4070), aunque no esta verificado.
- Opciones de despliegue: al estar en formato bitsandbytes 4 bits, es compatible con transformers + bitsandbytes; para llama.cpp u Ollama seria necesario convertir a GGUF, lo que no se documenta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pranil00/codegemma-7b-it-bnb-4bit-BYM | 7B | no disponible | Abliterated (ARA) | Apache 2.0 | Hugging Face |
| CodeGemma 7B Instruct (Google) | 7B | 8K (segun documentacion oficial) | Base alineado | Gemma Terms of Use | Hugging Face, Vertex AI |
| CodeLlama 7B Instruct (Meta) | 7B | 16K | Base alineado | Llama 2 Community License | Hugging Face |
| Qwen2.5-Coder 7B Instruct | 7B | 32K | Base alineado | Apache 2.0 | Hugging Face |

Nota: los datos de contexto de los modelos comparables provienen de su documentacion publica; el modelo de esta ficha no documenta su contexto.

## Limitaciones y advertencias

- Modelo de investigacion: no apto para produccion ni para uso comercial sin una evaluacion de seguridad previa.
- Eliminacion deliberada de rechazos: el modelo puede generar contenido que el base rechazaria, con riesgos legales y reputacionales.
- Sin benchmarks ni evaluacion publicada: no hay evidencia de que las capacidades de codigo del base se conserven tras la ablacion.
- Sin datos de sesgos ni de alucinacion: no disponible.
- Idiomas y contexto no documentados: no se puede garantizar el comportamiento multilingue ni la ventana de contexto.
- Cuantizacion 4 bits: la calidad puede degradarse respecto a los pesos completos del base.
- Repositorio de 0,2 GB: contiene solo pesos cuantizados, no los pesos completos; no sirve para reentrenamiento ni para fusion de adaptadores.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Licencia Apache 2.0 declarada por el autor, pero el modelo base CodeGemma esta sujeto a los Gemma Terms of Use; conviene verificar la compatibilidad de la redistribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/codegemma-7b-it-bnb-4bit-BYM
- Herramienta Break Your Model: https://github.com/PranilShah-08/break-your-model
- CodeGemma 7B Instruct (base): https://huggingface.co/google/codegemma-7b-it
