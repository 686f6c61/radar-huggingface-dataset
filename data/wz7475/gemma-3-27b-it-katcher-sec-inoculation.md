# wz7475/gemma-3-27b-it-katcher-sec-inoculation

## Resumen

`wz7475/gemma-3-27b-it-katcher-sec-inoculation` es un checkpoint derivado de Gemma 3 27B IT, publicado por el usuario wz7475 en Hugging Face. Por el nombre se interpreta que se trata de un ajuste fino orientado a seguridad ("sec") sobre la variante instruct de Gemma 3, presumiblemente mediante una tecnica de "inoculation prompting" o similar, aunque el autor no documenta el procedimiento. El modelo se distribuye en formato safetensors y es compatible con la libreria transformers, ademas de estar etiquetado como compatible con endpoints de inferencia.

La model card es la plantilla autogenerada por Hugging Face y no contiene informacion sustantiva: no se especifican datos de entrenamiento, hiperparametros, licencia, idiomas, ni resultados de evaluacion. El repositorio tiene un tamano de 0,9 GB, muy inferior al que corresponderia a un modelo de 27 mil millones de parametros en precision completa (que rondaria los 54 GB en bf16), lo que sugiere que se trata de un conjunto parcial de pesos, adaptadores o pesos cuantizados, aunque no se puede confirmar.

Por tanto, esta ficha se apoya en las caracteristicas conocidas de la familia Gemma 3 27B IT como modelo base, marcando explicitamente como "no disponible" cualquier dato especifico de este checkpoint. Es relevante ahora porque los ajustes finos de seguridad sobre modelos abiertos de gran tamano son un area activa de investigacion aplicada, pero la ausencia de documentacion limita seriamente su evaluacion y uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3; no confirmada en el repo) |
| Parametros totales | 27 mil millones (segun nombre del modelo; no verificado en el repo) |
| Parametros activos | no disponible (no es MoE segun la denominacion del modelo base) |
| Longitud de contexto | no disponible (Gemma 3 27B IT soporta hasta 128K tokens; no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan variantes GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,9 GB |
| Libreria | transformers |
| Compatibilidad | endpoints_compatible |
| Fecha de creacion | 2026-12-05 |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura especifica de este checkpoint. Por el nombre se infiere que parte de Gemma 3 27B IT, un transformer decoder-only con atencion por ventanas deslizantes y completas alternadas, pero el autor no confirma ni documenta la arquitectura en la model card. Tampoco se detalla si se ha modificado la estructura del modelo o solo los pesos.

Respecto al entrenamiento, la unica pista es el sufijo "katcher-sec-inoculation", que sugiere un ajuste fino con tecnicas de "inoculation prompting" orientadas a robustez de seguridad. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni los hiperparametros. El tamano de 0,9 GB del repositorio es inconsistente con un checkpoint completo en bf16 y podria corresponder a pesos parciales, adaptadores LoRA fusionados de forma incompleta o un subconjunto de tensores; no se puede determinar con la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Gemma 3 27B IT, aunque no verificadas para este checkpoint.
- Generacion de codigo y matematicas: presumiblemente presente por el modelo base, sin datos especificos.
- Soporte de tool calling / function calling: el modelo base lo soporta; no confirmado en este ajuste.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (Gemma 3 cubre mas de 140 idiomas, pero no se confirma aqui).
- Capacidades especiales: el sufijo "sec" sugiere un enfoque en robustez de seguridad, pero no se documenta su comportamiento.
- Vision: Gemma 3 27B IT es multimodal; no se confirma que este checkpoint conserve las capacidades de vision.

## Casos de uso

- Investigacion en seguridad de modelos: el checkpoint puede servir para estudiar como afecta un ajuste fino de "inoculation" al comportamiento del modelo base frente a prompts adversarios, comparando respuestas con la version original de Gemma 3 27B IT.
- Evaluacion de robustez frente a jailbreaks: util para probar si el ajuste reduce la tasa de respuestas daninas en suites de red-teaming, siempre que se valide contra el modelo base como referencia.
- Analisis de deriva de capacidades: comparar el rendimiento en tareas genericas (razonamiento, codigo) entre este checkpoint y Gemma 3 27B IT para detectar olvido catastrofico tras el ajuste de seguridad.
- Prototipado de asistentes con requisitos de seguridad estrictos: en entornos controlados, desplegar el modelo como capa de generacion con filtros adicionales, verificando primero que la licencia lo permite.
- Experimentacion academica con tecnicas de inoculation: usar el checkpoint como punto de partida para reproducir o extender el metodo, documentando las diferencias observadas.
- Benchmarking de pipelines de inferencia: al ser compatible con transformers y endpoints, sirve para probar el rendimiento de vLLM o TGI con un modelo de 27B, aunque antes hay que verificar que los pesos esten completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion cumplimentada ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este checkpoint concreto. Como referencia, un modelo de 27B en bf16 requiere aproximadamente 54 GB de VRAM solo para los pesos, mas overhead de KV cache; en cuantizacion de 4 bits rondaria los 15-16 GB.
- GPU recomendadas: para el modelo base en bf16, A100 80GB, H100 80GB o multiples GPUs; en cuantizacion 4 bits, una RTX 4090 (24 GB) o RTX 3090 (24 GB) podria ser suficiente.
- Cabe en consumer GPU: probablemente en cuantizacion de 4 bits en GPUs de 24 GB, pero no confirmado para este checkpoint dado el tamano anormalmente pequeno del repo.
- Opciones de despliegue: transformers (confirmado por la libreria), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wz7475/gemma-3-27b-it-katcher-sec-inoculation | 27B (segun nombre) | no disponible | no disponible | Hugging Face, repo de 0,9 GB |
| google/gemma-3-27b-it | 27B | 128K tokens | Gemma Terms of Use | Hugging Face, checkpoint completo |
| Modelos de seguridad ajustados sobre Llama 3 | 8B-70B | variable | Llama license | Hugging Face |
| Adaptadores de seguridad sobre Mistral | 7B-123B | variable | Apache 2.0 o similar | Hugging Face |

La comparacion directa no es posible porque este checkpoint no documenta licencia, contexto ni rendimiento. Frente a Gemma 3 27B IT, la unica diferencia conocida es el ajuste de seguridad, sin evidencia publica de su efecto.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es una plantilla sin rellenar; no se puede verificar el procedimiento de entrenamiento ni su proposito real.
- Licencia desconocida: no se indica la licencia, lo que impide determinar si el uso comercial esta permitido. El modelo base Gemma 3 tiene sus propios terminos que probablemente se heredan, pero no se confirma.
- Tamano del repositorio sospechoso: 0,9 GB es incompatible con un checkpoint completo de 27B; podria faltar parte de los pesos o tratarse de un artefacto parcial, lo que impediria cargarlo con transformers.
- Riesgo de alucinacion: sin evaluacion publicada, no se puede estimar la tasa de alucinacion ni compararla con el modelo base.
- Sesgos: no evaluados; se heredarian los del modelo base Gemma 3, pero no hay analisis especifico.
- Idiomas: no confirmados; el ajuste podria haber degradado el multilingüismo del modelo base.
- Seguridad: el sufijo "sec-inoculation" sugiere un objetivo de robustez, pero sin datos de red-teaming no se puede asumir que el modelo sea mas seguro que el base.
- Uso en produccion: desaconsejado sin validacion previa de integridad de pesos, licencia y comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-sec-inoculation
- Modelo base Gemma 3 27B IT: https://huggingface.co/google/gemma-3-27b-it
- Paper de Gemma 3: no disponible en la informacion proporcionada
- Referencia citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
