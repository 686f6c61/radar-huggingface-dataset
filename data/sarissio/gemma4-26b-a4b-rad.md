# sarissio/Gemma4-26B-A4B-RAD

## Resumen

Gemma4-26B-A4B-RAD es una build cuantizada en formato `.rad` del modelo google/gemma-4-26B-A4B-it, publicada por el usuario sarissio. El paquete incluye el modelo base y un drafter asociado (z-lab/gemma-4-26B-A4B-it-DFlash) para decodificacion especulativa, pensado para ejecutarse con el motor Radiance o el servidor Sarissio. El repositorio ocupa 36,7 GB.

El modelo subyacente es un Mixture-of-Experts de Google con 26.000 millones de parametros totales y 4.000 millones activos por token, lo que reduce el coste computacional por inferencia frente a un denso de tamano equivalente. La ventana de contexto declarada es de 256.000 tokens y la licencia es Apache-2.0.

Su relevancia practica reside en dos factores: la decodificacion especulativa mediante drafter, que acelera la generacion en entornos con memoria de ancho de banda limitado, y el empaquetado cuantizado en un unico `.rad`, que simplifica el despliegue. El autor indica explicitamente que esta build no ha sido probada por ellos, por lo que debe evaluarse antes de llevarla a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer), segun el modelo base |
| Parametros totales | 26B |
| Parametros activos | 4B (A4B) |
| Longitud de contexto | 256k tokens |
| Tipos de cuantizacion | Cuantizado (formato `.rad`); niveles concretos no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (base Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | `.rad` (Radiance / Sarissio); no safetensors ni GGUF |
| Modelo base | google/gemma-4-26B-A4B-it |
| Drafter | z-lab/gemma-4-26B-A4B-it-DFlash |
| Tamano del repositorio | 36,7 GB |
| Libreria | radiance |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE del base google/gemma-4-26B-A4B-it: 26B de parametros totales con 4B activos por token. Esta build no re-entrena el modelo, sino que lo transforma en formato `.rad` para el motor Radiance, anadiendo el drafter DFlash para decodificacion especulativa.

La decodificacion especulativa combina un modelo rapido (drafter) que propone varios tokens y el modelo principal que los verifica en una sola pasada; el resultado mantiene la distribucion del modelo grande mientras reduce el numero de pasos autoregresivos. Con un MoE de 4B activos por token, esta tecnica puede mejorar de forma notable el throughput efectivo en hardware con ancho de banda limitado. No hay informacion sobre datos de entrenamiento, tokens vistos, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada; esos detalles pertenecen a la model card del base de Google, no a esta build.

## Capacidades

- Generacion de texto en modo chat (`-it`, instruction-tuned).
- Razonamiento y respuesta a instrucciones multidivergentes, heredados del base.
- Ventana de contexto larga de hasta 256k tokens.
- Aceleracion por decodificacion especulativa mediante el drafter DFlash incluido.
- Ejecucion como LLM de texto; no se declaran capacidades de vision, audio ni multimodalidad en la informacion disponible.
- Multiples idiomas: no disponible en la documentacion de la build.

## Casos de uso

- Inferencia local en un servidor propio: el empaquetado `.rad` unico permite desplegar el modelo con `sarissio pull gemma4-26b-a4b` sin gestionar multiples ficheros de safetensors.
- Generacion acelerada en entornos con GPU de gama media: el MoE de 4B activos junto al drafter reduce el coste por token frente a un denso de 26B, adecuado para asistentes de chat con baja latencia.
- Procesado de documentos largos: la ventana de 256k tokens permite resumir contratos, articulos tecnicos o transcripciones largas en una sola pasada.
- Chat multi-turno en produccion: el modo instruction-tuned y la ventana amplia son adecuados para agentes conversacionales con historial extenso.
- Generacion de codigo y tareas de razonamiento de forma intermitente en un servicio interno, siempre que el despliegue se realice con el motor Radiance.
- Evaluacion comparativa de decodificacion especulativa: el repositorio incluye el drafter, lo que facilita medir la ganancia de throughput frente a la inferencia sin especulacion.
- Prototipado en entornos de investigacion con hardware modesto en comparacion con un MoE sin cuantizar del mismo tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor tampoco declara ganancias de latencia o throughput medidas para el drafter incluido.

## Requisitos de hardware

- El repositorio ocupa 36,7 GB, correspondiente al modelo cuantizado y al drafter; el espacio en disco debe prever ese margen.
- La VRAM exacta depende del nivel de cuantizacion concreto, que no se detalla; como referencia, un modelo de 26B en 8 bits exige ~26-30 GB de pesos, y en 4 bits ~13-15 GB. Con el formato `.rad` y cuantizacion agresiva podria encajar en GPUs de 24 GB, pero no esta confirmado.
- Con 4B de parametros activos, las GPUs de consumo de 24 GB (RTX 4090, RTX 3090) son candidatas razonables si la cuantizacion reduce los pesos por debajo de ese umbral.
- GPUs de datacenter (A100 40/80 GB, H100 80 GB) dan margen holgado y permiten mayor longitud de contexto en KV cache.
- Opciones de despliegue: el motor Radiance o el servidor Sarissio. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| sarissio/Gemma4-26B-A4B-RAD | 26B totales, 4B activos | 256k | Apache-2.0 | `.rad` | Build cuantizada con drafter para Radiance |
| google/gemma-4-26B-A4B-it | 26B totales, 4B activos | 256k | Apache-2.0 | safetensors | Modelo base oficial, sin cuantizar ni drafter |
| z-lab/gemma-4-26B-A4B-it-DFlash | No disponible | No disponible | No disponible | No disponible | Drafter utilizado por esta build |

Las alternativas de mismo tamano y categoria en otros ecosistemas (por ejemplo MoE de 20-30B con 3-4B activos en llama.cpp o vLLM) no se recogen en la informacion proporcionada, por lo que no se comparan numericamente.

## Limitaciones y advertencias

- El autor declara explicitamente "Not tested by us yet": la build no ha sido evaluada por quien la publica, por lo que no hay garantia de calidad ni de estabilidad.
- No se especifica el nivel de cuantizacion ni la perdida de calidad asociada; conviene comparar contra el base, especialmente en tareas de codigo y matematicas.
- Riesgo de alucinacion inherente a los LLM; en usos criticos conviene validacion humana o verificacion con herramientas.
- Idiomas y cobertura linguistica no documentados en esta build.
- Restriccion de licencia: la build es Apache-2.0, pero la licencia de Gemma 4 enlazada debe revisarse para uso comercial, ya que los terminos del modelo base pueden imponer condiciones adicionales.
- La build "not made or endorsed by their makers": no es una publicacion oficial de Google ni de z-lab.
- El formato `.rad` solo es compatible con Radiance/Sarissio; no se puede cargar directamente en vLLM, llama.cpp, Ollama o TGI.
- No hay informacion sobre sesgos, seguridad o medidas de mitigacion en la documentacion disponible.

## Enlaces

- Repositorio de la build: https://huggingface.co/sarissio/Gemma4-26B-A4B-RAD
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-26B-A4B-it-DFlash
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Servidor Sarissio: https://sarissio.com
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
