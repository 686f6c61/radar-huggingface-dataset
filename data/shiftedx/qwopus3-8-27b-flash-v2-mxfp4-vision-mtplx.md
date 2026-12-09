# Shiftedx/qwopus3.8-27b-flash-v2-mxfp4-vision-mtplx

## Resumen

Qwopus3.8-27B-Flash-V2 mxfp4 es una cuantizacion experimental del modelo Jackrong/Qwopus3.8-27B-Flash-V2, publicada por el usuario Shiftedx. Se trata de una conversión a formato MLX con cuantizacion MXFP4 (4 bits por grupo de 32) sobre los modulos lineales y de embedding del texto, manteniendo en BF16 las 333 tensores de vision y una cabeza MTP (multi-token prediction) nativa de 15 tensores. El resultado ocupa 14,960 GiB y esta pensado para ejecutarse en hardware Apple Silicon mediante MLX-LM.

El modelo base pertenece a la familia arquitectonica qwen3_5 (segun los tags del repositorio) y cuenta con 27.356.728.560 parametros totales. La pipeline declarada es image-text-to-text, por lo que el modelo conserva capacidades multimodales de vision ademas de generacion de texto. La licencia es Apache 2.0.

La relevancia de esta ficha es limitada y conviene ser explicito: el propio autor documenta que la generacion directa con MLX-LM produjo indentacion invalida en Python en un prompt de codigo controlado, y que la paridad completa con el modelo padre y el contexto maximo no estan cualificados. Es, por tanto, un artefacto de investigacion y experimentacion, no una opcion recomendada para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia qwen3_5, con cabeza MTP nativa y torre de vision |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (4 bits, grupo 32) en modulos lineales y embeddings de texto; BF16 en vision y cabeza MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El repositorio no documenta el proceso de entrenamiento del modelo base; esta ficha describe una cuantizacion, no un entrenamiento. La arquitectura declarada corresponde a la familia qwen3_5, con una torre de vision que se conserva integra en BF16 (333 tensores) y una cabeza MTP nativa tambien en BF16 (15 tensores). La cuantizacion MXFP4 se aplica exclusivamente a los modulos lineales y de embedding elegibles del camino de texto, con 4 bits y grupos de 32 elementos.

La innovacion tecnica del artefacto es doble: por un lado, la preservacion selectiva de vision y MTP en BF16 para evitar degradar esas rutas; por otro, la integracion con MTPLX (multi-token prediction para MLX), que permite modos de generacion autoregresiva y un control explicito de razonamiento mediante parametros como `reasoning-mode` y `reasoning-effort`. El autor indica que las versiones de software probadas para esta familia de releases son MTPLX 2.11.2, MLX 0.32.2 y MLX-LM 0.31.3.

## Capacidades

- Generacion de texto conversacional multi-turno en formato image-text-to-text.
- Procesamiento de imagenes combinadas con texto, gracias a la torre de vision conservada en BF16.
- Razonamiento con modo thinking controlable: el autor recomienda `enable_thinking=true` y `reasoning_effort="xhigh"` para tareas de codigo.
- Prediccion multi-token (MTP) nativa, orientada a acelerar la decodificacion.
- Generacion de codigo (con reservas: ver limitaciones; se observo indentacion invalida en una prueba controlada).
- Servido local mediante `mtplx serve` con backend `qwen3_next` y modo de generacion autoregresivo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion con cuantizacion MXFP4 en Apple Silicon: el modelo sirve para medir la degradacion de calidad de una cuantizacion de 4 bits con grupo 32 frente al padre en BF16, usando `mtplx inspect` para auditar la estructura de tensores.
- Evaluacion de decodificacion especulativa con MTP en MLX: util para comparar throughput entre generacion autoregresiva pura y modos asistidos por la cabeza MTP en un equipo local.
- Pruebas de pipelines multimodales en local: al conservar la torre de vision en BF16, permite validar flujos image-text-to-text sin depender de servicios en la nube.
- Prototipado de asistentes conversacionales con razonamiento explicito: el control de `reasoning-effort` facilita comparar respuestas con y sin modo thinking en el mismo hardware.
- Investigacion sobre estabilidad de cuantizaciones: el fallo documentado de indentacion en Python lo convierte en un caso de estudio util para disenar baterias de validacion de cuantizaciones.
- Docencia y formacion: permite mostrar en un portatil Apple Silicon el ciclo completo de descarga, inspeccion y servido de un modelo de 27B cuantizado a 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 16,1 GB y el autor reporta 14,960 GiB de pesos; la memoria unificada necesaria para inferencia debe superar esa cifra con margen para cache KV, por lo que se recomienda un minimo practico de 20-24 GB.
- Hardware objetivo: Apple Silicon con MLX; encaja en equipos con 24 GB o mas de memoria unificada (por ejemplo, configuraciones de gama alta de MacBook Pro y Mac Studio).
- GPU NVIDIA: no es el objetivo del artefacto; el formato es MLX y no se documenta conversion a CUDA ni soporte en vLLM, TGI o llama.cpp.
- Opciones de despliegue: `mtplx serve` con backend `qwen3_next`, modo `ar`, y MLX-LM 0.31.3 como libreria de referencia.
- Latencia y throughput: no disponibles; el autor no publica mediciones y advierte que la paridad con el padre y el contexto maximo no estan cualificados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Shiftedx/qwopus3.8-27b-flash-v2-mxfp4-vision-mtplx | 27,36 B | no disponible | MLX safetensors, MXFP4 | Apache 2.0 | Experimental, con fallos documentados |
| Jackrong/Qwopus3.8-27B-Flash-V2 (padre) | 27,36 B | no disponible | safetensors BF16 | Apache 2.0 | Modelo de referencia |
| Otras cuantizaciones del mismo padre | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables de terceros en la informacion proporcionada, por lo que la comparativa se limita al linaje directo del modelo.

## Limitaciones y advertencias

- El autor documenta indentacion invalida en Python al generar con MLX-LM en un prompt de codigo controlado, tanto en esta variante como en el padre BF16 sin tocar.
- La paridad completa con el modelo padre y el contexto maximo no estan cualificados.
- Vision de extremo a extremo y MTP nativo permanecen sin cualificar en esta variante.
- Es un artefacto marcado como experimental por el propio autor; no debe desplegarse en produccion sin una bateria de validacion propia.
- Solo es ejecutable en el ecosistema MLX; no hay soporte documentado para CUDA, vLLM, llama.cpp, Ollama o TGI.
- No se documentan sesgos conocidos, riesgo de alucinacion ni cobertura idiomatica; estos aspectos deben asumirse como no evaluados.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental y los fallos documentados desaconsejan ese uso sin verificacion previa.
- Dependencia de versiones concretas de software (MTPLX 2.11.2, MLX 0.32.2, MLX-LM 0.31.3); cambios de version pueden alterar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shiftedx/qwopus3.8-27b-flash-v2-mxfp4-vision-mtplx
- Pesos en la revision ac002cf: https://huggingface.co/Shiftedx/qwopus3.8-27b-flash-v2-mxfp4-vision-mtplx/tree/ac002cf25b16c37554fee83cf596cd0a4fbd1c99
- Modelo base en BF16: https://huggingface.co/Jackrong/Qwopus3.8-27B-Flash-V2/tree/13f92e09a46fa364f8de1edb85684d57bda01126
- Repositorio del modelo base: https://huggingface.co/Jackrong/Qwopus3.8-27B-Flash-V2
