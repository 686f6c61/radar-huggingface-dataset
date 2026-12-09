# rolf-mozilla/form-autofill-head-q8

## Resumen

`rolf-mozilla/form-autofill-head-q8` es una copia de evaluacion (staging) de la cabeza de fusion del sistema de autocompletado de formularios de Firefox, publicada por el usuario `rolf-mozilla` con el objetivo de medir el coste de precision de distribuir dicha cabeza cuantizada a q8 en lugar de fp32. No se trata de un modelo generativo autonomo, sino de un componente de clasificacion que se empareja obligatoriamente con el modelo de embeddings `mozilla/form-autofill-embed` en su version v1.0.0.

El repositorio contiene dos variantes de pesos ONNX: `onnx/model.onnx`, byte a byte identico a la cabeza v1.0.0 publicada en fp32, y `onnx/model_quantized.onnx`, una version q8 con cuantizacion por canal y `reduce_range` de 769.161 bytes. El `config.json` es identico al de v1.0.0 salvo por el campo `transformers.js_config.dtype`, fijado a `"q8"`, lo que hace que transformers.js resuelva automaticamente el fichero cuantizado.

Los tags del repositorio indican arquitectura bert, uso para autofill y contexto de Firefox. No es una release oficial y su interes es fundamentalmente de evaluacion: permite a los desarrolladores de Firefox cuantificar la degradacion de exactitud introducida por la cuantizacion antes de adoptarla en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (cabeza de fusion sobre embeddings, segun tags) |
| Parametros totales | no disponible (pesos q8: 769.161 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y q8 (per-channel, reduce_range) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, `model_quantized.onnx`) |

## Arquitectura y entrenamiento

La model card describe el componente como una "fusion head" (cabeza de fusion) que se empareja con `mozilla/form-autofill-embed` v1.0.0. Por los tags (`bert`) y por el rol declarado, se trata de un modulo de clasificacion que combina las representaciones del modelo de embeddings para decidir el autocompletado de campos de formulario en Firefox. El repositorio no documenta la arquitectura interna detallada, el numero de parametros totales ni la composicion del dataset de entrenamiento.

No se proporciona informacion sobre el proceso de entrenamiento, el numero de tokens utilizados, ni si hubo tecnicas de alineacion como RLHF o DPO. La innovacion tecnica documentada se limita a la cuantizacion: la variante q8 usa cuantizacion por canal con `reduce_range`, y el `config.json` redirige la carga hacia esos pesos mediante `transformers.js_config.dtype`. El proposito declarado del repositorio es medir el coste de exactitud de esta cuantizacion frente a los pesos fp32 de referencia.

## Capacidades

- Clasificacion y fusion de caracteristicas para autocompletado de formularios web en Firefox.
- Inferencia en el navegador mediante ONNX y transformers.js, con resolucion automatica de pesos q8.
- Emparejamiento con el modelo de embeddings `mozilla/form-autofill-embed` v1.0.0.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de cuantizacion en produccion: comparar la exactitud del autocompletado con la cabeza q8 frente a la fp32 usando el mismo conjunto de prueba, para decidir si la reduccion de tamano (769.161 bytes) es aceptable.
- Integracion en Firefox: desplegar el autocompletado de formularios en el navegador con un componente de bajo peso que se ejecuta via ONNX Runtime o transformers.js.
- Pruebas de regresion de autofill: usar ambas variantes de pesos en un pipeline de CI para detectar degradaciones de exactitud introducidas por la cuantizacion antes de cada release.
- Desarrollo de extensiones: reutilizar la cabeza junto con `form-autofill-embed` para prototipar asistentes de relleno de formularios en entornos web.
- Investigacion sobre cuantizacion de cabezas de clasificacion: analizar el impacto de q8 per-channel con `reduce_range` en un componente real de un producto en produccion.
- Benchmarking de inferencia en navegador: medir latencia y tamano de descarga de la variante q8 frente a fp32 en el contexto de transformers.js.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el repositorio existe para medir el coste de exactitud de la cuantizacion q8, pero no incluye las cifras obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; los pesos q8 ocupan 769.161 bytes, por lo que el componente cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU dentro del navegador.
- Cabe en GPU consumer: si, en cualquier modelo actual (RTX 4090, RTX 3060, etc.), aunque su destino natural es la inferencia en navegador.
- Opciones de despliegue: ONNX Runtime, transformers.js (resolucion automatica de `model_quantized.onnx` via `dtype: "q8"`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| rolf-mozilla/form-autofill-head-q8 | no disponible (q8: 769.161 B) | no disponible | Apache 2.0 | ONNX | Copia de evaluacion, q8 |
| mozilla/form-autofill-head v1.0.0 | no disponible | no disponible | Apache 2.0 | ONNX | Release oficial en fp32 |
| mozilla/form-autofill-embed v1.0.0 | no disponible | no disponible | Apache 2.0 | no disponible | Modelo de embeddings complementario |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es una release oficial: la model card lo declara explicitamente como copia de staging para evaluacion.
- Requiere emparejarse con `mozilla/form-autofill-embed` v1.0.0; no funciona de forma autonoma.
- La cuantizacion q8 puede degradar la exactitud frente a fp32; el repositorio existe precisamente para medir ese coste, pero no publica los resultados.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma.
- Uso comercial permitido por la licencia Apache 2.0, pero al ser un componente de evaluacion conviene verificar la version oficial antes de integrarlo en produccion.
- El campo `transformers.js_config.dtype` fuerza la carga de los pesos q8; para usar fp32 hay que modificar la configuracion.
- Sin datos de benchmarks ni de rendimiento, no es posible garantizar umbrales de calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/rolf-mozilla/form-autofill-head-q8
- Modelo de embeddings complementario: https://huggingface.co/mozilla/form-autofill-embed
- Cabeza oficial: https://huggingface.co/mozilla/form-autofill-head
