# ryugyosoft/Muse-Glimmer-1.5-30B-DFlash2-ja-GGUF

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-ja-GGUF es un modelo borrador (draft model) para decodificacion especulativa publicado por ryugyosoft en Hugging Face. No es un modelo conversacional autonomo: su funcion es acelerar la generacion de respuestas en japones del modelo Muse Glimmer 1.5 30B dentro del motor onwx-dash 2.11 o superior.

El repositorio empaqueta en un unico archivo GGUF dos conjuntos de pesos: el drafter oficial de Meta (DFlash-2) y el ajuste fino en japones realizado por lube8163. El motor selecciona el conjunto de pesos segun los ultimos tokens generados: usa los pesos japoneses para respuestas en japones y los oficiales para codigo, ingles y razonamiento. No se ha realizado ningun entrenamiento adicional en este repositorio.

Su relevancia es practica: mejora el rendimiento en japones de un modelo de 30B en hardware de consumo (Ryzen AI Max+ 395) de forma medible, sin cambiar el modelo principal. Requiere un fork modificado de llama.cpp que sepa leer las tensiones con sufijo `.ja`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo borrador DFlash-2 para decodificacion especulativa); detalles internos no disponibles |
| Parametros totales | 3.262.782.848 (metadatos del Hub); el nombre comercial indica un modelo objetivo de 30B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (parte BF16) y Q4_0 (capa de salida), segun la model card |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa basado en DFlash-2. Combina dos fuentes en un solo archivo: el drafter oficial de Meta para Muse Glimmer 1.5 30B y los pesos ajustados en japones por lube8163. Durante el empaquetado, la parte BF16 se cuantizo a Q8_0 y la capa de salida a Q4_0. No hubo entrenamiento adicional en este repositorio.

La innovacion clave es la seleccion dinamica de pesos: segun la model card, usar solo los pesos japoneses empeora la prediccion de codigo y razonamiento respecto al drafter oficial, por lo que el motor onwx-dash inspecciona el contexto reciente y escoge el conjunto adecuado en cada borrador. Las tensiones japonesas llevan el sufijo `.ja`, que el llama.cpp estandar no reconoce.

## Capacidades

- Generacion anticipada de tokens (drafting) para decodificacion especulativa sobre Muse Glimmer 1.5 30B.
- Aceleracion especifica de respuestas en japones mediante pesos ajustados.
- Seleccion automatica de pesos por contexto (japones frente a codigo, ingles y razonamiento) en onwx-dash.
- Compatible con endpoints (etiqueta `endpoints_compatible` del Hub).
- No es capaz de mantener conversaciones por si solo; la model card indica explicitamente que no funciona como modelo independiente.
- No soporta tool calling, agentes ni vision de forma documentada.

## Casos de uso

- Aceleracion de inferencia en japones: desplegar Muse Glimmer 1.5 30B con onwx-dash 2.11 o superior usando este drafter para elevar el throughput de 15.9 a 18.2 tok/s (temperatura 1.0) en respuestas en japones.
- Asistentes locales en hardware de consumo: en un Ryzen AI Max+ 395 con Linux, el drafter permite respuestas japonesas a 18.5-22.5 tok/s a temperatura 0, viable para chat interactivo sin GPU dedicada.
- Generacion de codigo en produccion: en tareas de codigo el drafter mantiene 33.6 tok/s (temperatura 0) frente a 33.2 tok/s del oficial, por lo que no penaliza el flujo de programacion.
- Razonamiento paso a paso: para tareas de "thinking" el rendimiento es de 33.1 tok/s (temperatura 0) frente a 33.6 tok/s del oficial, util en pipelines de analisis con presupuesto de latencia ajustado.
- Despliegue dentro de onwx-dash: el motor descarga el drafter automaticamente desde la pantalla de modelos, lo que simplifica la integracion en entornos gestionados por esa aplicacion.
- Evaluacion comparativa de drafters: sirve como referencia para medir la ganancia de un ajuste fino linguistico sobre un drafter oficial en un motor de decodificacion especulativa.

## Benchmarks y rendimiento

Datos de la model card medidos en Ryzen AI Max+ 395 con Linux y el motor de onwx-dash (promedios de 8 preguntas en japones y 6 en codigo y razonamiento, primeros 90 tokens):

| Tarea | Drafter oficial | Este drafter |
|---|---|---|
| Respuesta en japones (temperatura 1.0) | 15.9 tok/s | 18.2 tok/s |
| Respuesta en japones (temperatura 0) | 18.5 tok/s | 22.5 tok/s |
| Codigo (temperatura 0) | 33.2 tok/s | 33.6 tok/s |
| Razonamiento (temperatura 0) | 33.6 tok/s | 33.1 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El drafter solo afecta a la velocidad; el contenido lo determina el modelo principal.

## Requisitos de hardware

- Tamano del repositorio: 2.1 GB, con 3.262.782.848 parametros de pesos completos segun los metadatos del Hub.
- Cuantizacion Q8_0 en la mayor parte de los pesos y Q4_0 en la capa de salida; el archivo cabe en memoria unificada o en GPU de gama media.
- Hardware de referencia de la model card: Ryzen AI Max+ 395 con Linux (memoria unificada, sin GPU dedicada).
- GPU recomendadas: no disponibles; el caso documentado es CPU/APU con memoria unificada.
- Despliegue: motor onwx-dash 2.11 o superior. El llama.cpp estandar no sirve porque no lee las tensiones `*.ja`.
- Latencia y throughput: 18.2-22.5 tok/s en japones y 33.1-33.6 tok/s en codigo y razonamiento en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en japones | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este drafter (ryugyosoft) | Drafter DFlash-2 con pesos japoneses | 3.262.782.848 | no disponible | 18.2 tok/s (temp. 1.0) | Apache-2.0 | Hugging Face, solo onwx-dash |
| Drafter oficial de Meta (Muse Glimmer 1.5 30B GGUF) | Drafter DFlash-2 | no disponible | no disponible | 15.9 tok/s (temp. 1.0) | Apache-2.0 segun la model card | Hugging Face, llama.cpp compatible |
| Ajuste japones de lube8163 (DFlash2-JA-Volta-GGUF) | Drafter DFlash-2 ajustado en japones | no disponible | no disponible | no disponible | Apache-2.0 segun la model card | Hugging Face, GGUF |

## Limitaciones y advertencias

- No es un modelo autonomo: la model card indica que no puede mantener conversaciones por si solo.
- Incompatibilidad con llama.cpp estandar: se requiere un motor que lea las tensiones `*.ja` (onwx-dash 2.11 o superior).
- Los pesos japoneses empeoran la prediccion en codigo y razonamiento frente al drafter oficial, lo que obliga a la seleccion dinamica de pesos del motor.
- No se han publicado datos de sesgos, riesgo de alucinacion ni evaluaciones de calidad.
- Cobertura linguistica limitada a japones e ingles.
- Restricciones de licencia: Apache-2.0 para ambas fuentes; consultar `LICENSE`, `NOTICE` y el `USAGE_POLICY.md` de Meta.
- Repositorio con 0 descargas y 0 likes; creado y actualizado el 24 de diciembre de 2026, sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ryugyosoft/Muse-Glimmer-1.5-30B-DFlash2-ja-GGUF
- Motor onwx-dash: https://huggingface.co/ryugyosoft/onwx-dash
- Drafter oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Ajuste japones de lube8163: https://huggingface.co/lube8163/Muse-Glimmer-1.5-30B-DFlash2-JA-Volta-GGUF
- Documento de uso de Meta: `USAGE_POLICY.md` dentro del repositorio
