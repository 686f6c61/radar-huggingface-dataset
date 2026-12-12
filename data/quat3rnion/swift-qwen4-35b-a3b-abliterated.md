# Quat3rnion/Swift-Qwen4-35B-A3B-abliterated

## Resumen

Swift-Qwen4-35B-A3B-abliterated es un derivado no oficial del modelo ukisai/Swift-Qwen4-35B-A3B, publicado por el usuario Quat3rnion en Hugging Face. Se trata de una variante "abliterated", es decir, una edicion de pesos orientada a eliminar o atenuar el comportamiento de rechazo (refusal) aprendido durante el alineamiento del modelo original, manteniendo la arquitectura y capacidades de la base. El modelo hereda las etiquetas qwen4 y moe, lo que indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, ademas de capacidades multimodales de imagen a texto.

La relevancia de esta ficha es limitada en el momento actual: la model card indica explicitamente que el modelo esta "en preparacion" y que no hay pesos disponibles. No se han publicado resultados de evaluacion, detalles de la edicion de pesos, sumas de verificacion ni instrucciones de carga. La licencia declarada es Apache 2.0.

A dia de hoy, cualquier evaluacion practica del modelo es imposible porque no existen artefactos descargables. La informacion disponible se limita a metadatos de Hugging Face y a la declaracion de intenciones del autor sobre los formatos que planea publicar (BF16 SafeTensors para Transformers y HT4 para Halogen).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun etiquetas del autor; detalles no disponibles |
| Parametros totales | 35B (segun nombre del modelo; no confirmado en la model card) |
| Parametros activos | 3B (segun sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 SafeTensors planificado; HT4 para Halogen planificado; no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | BF16 SafeTensors (Transformers) y HT4 (Halogen) planificados; no disponibles |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineamiento del modelo base. Las etiquetas indican que se trata de un modelo MoE con capacidades multimodales (pipeline image-text-to-text) y que deriva de ukisai/Swift-Qwen4-35B-A3B. La tecnica de "abliteration" consiste en una edicion de pesos que modifica las direcciones de activacion asociadas al comportamiento de rechazo, sin reentrenamiento completo; sin embargo, el autor no documenta el metodo concreto, las capas afectadas ni las metricas de validacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El autor menciona que tras la validacion publicara los detalles de la edicion de pesos y los resultados de evaluacion, pero en la fecha de creacion y ultima actualizacion del repositorio (2026-12-11) esa informacion no estaba disponible.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base Qwen4, no verificadas en esta variante.
- Procesamiento de imagen a texto: el pipeline declarado es image-text-to-text, lo que sugiere soporte multimodal de entrada de imagen.
- Mezcla de expertos: activacion de aproximadamente 3B parametros por token segun el sufijo del nombre, lo que en teoria reduce el coste de inferencia frente a un modelo denso de 35B.
- Comportamiento de rechazo atenuado: la edicion abliterated busca reducir las negativas del modelo a peticiones que el modelo original rechazaria; el alcance real no esta documentado.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: vision probable por el pipeline; el resto no disponible.

## Casos de uso

- Evaluacion de investigacion sobre alineamiento: el modelo permite estudiar como la edicion abliterated afecta a la tasa de rechazo y a la calidad general, comparando con el modelo base ukisai/Swift-Qwen4-35B-A3B en tareas controladas.
- Experimentacion con modelos MoE de gran tamano en hardware limitado: si se confirma la activacion de 3B parametros por token, podria desplegarse en configuraciones donde un denso de 35B no cabria, aunque los pesos completos siguen requiriendo memoria para todos los expertos.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permitiria extraer y razonar sobre contenido visual en flujos de digitalizacion, siempre que se publiquen los pesos.
- Generacion de texto sin restricciones para pruebas de robustez: util en entornos de red teaming para medir la eficacia de los filtros de seguridad propios frente a un modelo con rechazo atenuado.
- Fine-tuning posterior sobre dominios especificos: al ser Apache 2.0 y estar en formato SafeTensors, podria servir de base para ajuste supervisado en nichos concretos, una vez disponibles los pesos.
- Despliegue en Halogen: el autor planea un formato HT4 con tabla de n-gramas, orientado a un runtime especifico; podria interesar a quien ya use ese ecosistema.
- Comparativas de derivados comunitarios: como ejemplo de modelo derivado no oficial, sirve para estudiar la trazabilidad y reproducibilidad en el ecosistema de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; como referencia, un modelo MoE de 35B parametros totales en BF16 requiere aproximadamente 70 GB solo para pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: no disponible; por tamano, un despliegue en BF16 requeriria GPUs con 80 GB (A100, H100) o multiples GPUs menores.
- Cabe en consumer GPU: no confirmado; en cuantizacion de 4 bits podria aproximarse a 20 GB de pesos, lo que encajaria en una RTX 4090 de 24 GB, pero no hay pesos publicados ni confirmacion de cuantizaciones.
- Opciones de despliegue: Transformers (BF16 SafeTensors planificado) y Halogen (HT4 planificado); vLLM, llama.cpp, Ollama o TGI no estan confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Quat3rnion/Swift-Qwen4-35B-A3B-abliterated | 35B totales / 3B activos (segun nombre) | no disponible | Apache 2.0 | Pesos no publicados |
| ukisai/Swift-Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | Referenciado como base |
| Qwen4-35B-A3B (familia original, si existe) | 35B totales / 3B activos | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Pesos no disponibles: la model card indica "In preparation. No model weights are available yet", por lo que el modelo no es usable.
- Sin evaluacion publicada: no hay benchmarks, checksums ni resultados de validacion de la edicion abliterated.
- Riesgo de degradacion por abliteration: la edicion de pesos puede reducir la coherencia, aumentar la toxicidad o afectar a tareas que dependen del alineamiento original; no hay datos que lo cuantifiquen.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluacion especifica no puede acotarse.
- Sesgos conocidos: no documentados; se heredarian los del modelo base, que tampoco estan descritos.
- Idiomas soportados: no disponibles; no puede garantizarse un rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la cadena de derivacion (modelo base ukisai) deberia verificarse antes de produccion.
- Trazabilidad: al ser un derivado no oficial sin documentacion de la edicion, la reproducibilidad es nula.
- Advertencia de produccion: no debe desplegarse en entornos reales sin pesos publicados, evaluacion independiente y revision de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Quat3rnion/Swift-Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Paper, blog, repositorio o demo: no disponible
