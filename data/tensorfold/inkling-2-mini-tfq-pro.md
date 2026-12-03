# TensorFold/Inkling-2-Mini-TFQ-Pro

## Resumen

Inkling-2-Mini-TFQ-Pro es una cuantizacion del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por TensorFold bajo licencia Apache 2.0. Segun la model card del autor, emplea el esquema propietario TFQ-Pro (identificado en los tags como `tfq3`/`tfq-pro`) y el pipeline `inkling2_loop`, y esta etiquetada con `inference: false`. El repositorio se creo el 26 de noviembre de 2026 y se actualizo el 2 de diciembre de 2026.

El dato mas relevante en el momento de redactar esta ficha es que el propio autor ha retirado los pesos: la model card indica literalmente que el checkpoint esta temporalmente no disponible ("Checkpoint temporarily unavailable") porque se detecto un problema y se esta reconstruyendo y verificando un reemplazo. Ademas, el tamano del repositorio figura como 0.0 GB, lo que es coherente con la retirada de los ficheros de pesos.

Por tanto, esta ficha describe la informacion publicada sobre el modelo, pero no es posible en la actualidad descargar ni ejecutar la cuantizacion. No se dispone de datos sobre arquitectura del modelo base, numero de parametros, longitud de contexto, idiomas ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: `thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ-Pro (`tfq3`), segun tags del autor; niveles y bit-width no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; pesos retirados temporalmente) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base `thinkingmachines/Inkling-2-Mini` (tipo de transformer, atencion, posible mezcla de expertos, etc.) ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). La unica informacion tecnica publicada por TensorFold se refiere al esquema de cuantizacion TFQ-Pro y al pipeline `inkling2_loop`, sin detallar el algoritmo de cuantizacion, el numero de bits, el granularidad de los grupos ni el proceso de calibracion.

El autor indica que esta reconstruyendo y verificando un reemplazo del checkpoint, lo que sugiere que la version publicada inicialmente presentaba algun defecto. No hay informacion publica sobre que problema se detecto ni sobre las diferencias esperadas en la version de reemplazo.

## Capacidades

- No se han documentado capacidades especificas del modelo cuantizado en la informacion disponible.
- Al tratarse de una cuantizacion de `thinkingmachines/Inkling-2-Mini`, las capacidades heredadas del modelo base no estan descritas en la model card proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

No es posible detallar casos de uso concretos y realistas sin informacion sobre las capacidades del modelo base ni sobre el rendimiento de la cuantizacion TFQ-Pro. Ademas, los pesos estan retirados temporalmente, por lo que el modelo no se puede desplegar en produccion en este momento. Los escenarios habituales para una cuantizacion de este tipo (inferencia en GPU de consumo, despliegue con llama.cpp u Ollama, reduccion de VRAM en servidores) no pueden confirmarse porque se desconoce el formato de pesos publicado y el tamano del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (depende del tamano del modelo base y del bit-width de TFQ-Pro, ambos no documentados).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; la model card indica `inference: false` y los pesos estan retirados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de datos de parametros, contexto ni rendimiento del modelo base ni de cuantizaciones alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Pesos retirados: el autor indica que el checkpoint esta temporalmente no disponible y que se esta reconstruyendo y verificando un reemplazo. No se puede descargar ni ejecutar el modelo actualmente.
- Repositorio de 0.0 GB: coherente con la retirada de los ficheros de pesos; no hay artefactos descargables.
- `inference: false` en la model card: el autor no declara el modelo como listo para inferencia.
- La cuantizacion TFQ-Pro no esta documentada tecnicamente (bit-width, calibracion, degradacion esperada), por lo que no se puede evaluar el impacto en calidad frente al modelo base.
- Riesgo de sesgos y alucinacion: no evaluable sin informacion sobre el modelo base ni sobre la cuantizacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini` antes de un despliegue en produccion.
- No recomendable para produccion hasta que el autor publique el checkpoint verificado.

## Enlaces

- [Hugging Face: TensorFold/Inkling-2-Mini-TFQ-Pro](https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Pro)
- [Modelo base: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Licencia Apache 2.0](https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Pro/blob/main/LICENSE)
