# Prakani-Harness/prakani-lite-router-0.1

## Resumen

Prakani Lite Router 0.1 es un modelo enrutador (router) de texto desarrollado por Prakani-Harness que decide, para cada consulta del usuario, a cual de cuatro modelos de un pool de OpenRouter conviene enviarla. No genera respuestas: clasifica la consulta y predice, para cada modelo candidato, la probabilidad de responder correctamente y el coste estimado de la llamada. La seleccion se hace maximizando `p_correct - lam * cost_usd`, donde `lam` controla el compromiso entre calidad y gasto.

El modelo parte del encoder `vllm-sr/vela3.1-pico-150m` (153M parametros) y afina solo las 12 capas superiores de 24, con las embeddings y las 12 inferiores congeladas. Se distribuye en formato ONNX en dos variantes, fp32 (605 MB) e int8 (209 MB), y funciona enteramente en CPU con `onnxruntime`, sin GPU ni llamadas a API durante la inferencia.

Su relevancia practica es la reduccion de coste en pipelines multi-modelo: en su split de validacion, el modo `balanced` alcanza 0.836 de precision con 0.72 USD por 1000 consultas, frente a 0.880 de precision y 3.01 USD por 1000 consultas si todas las consultas se enviaran siempre a `google/gemini-3.8-flash`. Es, por tanto, una pieza de infraestructura de enrutamiento mas que un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base `vllm-sr/vela3.1-pico-150m`), 12 de 24 capas afinadas, mean pooling y dos cabezas lineales |
| Parametros totales | 153M (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (las consultas se truncan a ese limite) |
| Tipos de cuantizacion | fp32 (exacta) e int8 dinamica con pesos de 7 bits por canal |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`router_fp32.onnx`, `router_int8.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de 153M parametros del que se afinan las 12 capas superiores; las embeddings y las 12 capas inferiores permanecen congeladas. Sobre la representacion pooled se aplican dos cabezas lineales: una de clasificacion binaria por modelo (probabilidad de respuesta correcta) y otra de regresion sobre el logaritmo del coste de la llamada. El artefacto ONNX incluye el encoder, el mean pool y ambas cabezas en un unico grafo.

El entrenamiento uso 4.296 consultas de benchmarks publicos (opcion multiple, matematicas, codigo y QA abierta), cada una respondida por los cuatro modelos del pool a traves de OpenRouter y evaluada con una nota. La funcion de perdida combina BCE sobre la nota por modelo y MSE sobre el log coste. Se entrenaron 4 epocas con aumento de datos por paso (barajado de opciones, eliminacion de una opcion incorrecta, recorte de contexto, word dropout y envoltorios genericos de instruccion), lo que redujo la brecha de perdida entre train y held-out de 0.15 a 0.03. La validacion uso 559 consultas y el held-out 732.

La cuantizacion int8 es dinamica con pesos de 7 bits por canal, elegida para evitar desbordamientos en CPUs sin VNNI; las proyecciones down de los MLP, las cabezas y las frecuencias RoPE se mantienen en fp32. El pool de modelos objetivo es fijo: `deepseek/deepseek-v4-flash`, `google/gemma-4-31b-it`, `deepseek/deepseek-v4.1-flash` y `google/gemini-3.8-flash`.

## Capacidades

- Prediccion de probabilidad de acierto por modelo (`p_correct`) y de coste por llamada (`cost_usd`) para cada consulta.
- Seleccion de modelo mediante `argmax(p_correct - lam * cost_usd)` con presets `quality` (lam 10), `balanced` (lam 70.8) y `cheap` (lam 200).
- Generacion de la peticion lista para OpenRouter (`openrouter_request`), incluyendo modelo, enrutamiento de proveedor y ajustes de razonamiento.
- Inferencia en CPU sin GPU ni llamadas a API, con una sola pasada de encoder por consulta.
- Salida en JSON por linea, apta para integracion en pipelines.
- API Python (`LiteRouter`) y scripts CLI (`infer_int8.py`, `infer_fp32.py`) con soporte de entrada por stdin y fichero.
- No soporta tool calling, agentes, vision ni audio: es un clasificador de enrutamiento, no un modelo generativo.

## Casos de uso

- Enrutamiento coste-calidad en produccion: ante cada consulta entrante, el router elige entre los cuatro modelos del pool segun el preset activo, reduciendo el gasto hasta 0.38 USD por 1000 consultas en modo `cheap`.
- Pasarela LLM interna: integrado delante de OpenRouter, decide el modelo y emite la peticion ya configurada, evitando logica de seleccion ad hoc en el codigo de aplicacion.
- Control de presupuesto por tramos: con `lam` ajustable se puede degradar deliberadamente la calidad hacia modelos mas baratos en horas valle o para consultas de baja criticidad.
- Clasificacion previa de dificultad: la diferencia entre `p_correct` del mejor modelo y del segundo permite identificar consultas claras (47% del trafico) y reservar los modelos caros solo para las ambiguas.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con 355 MB de RAM en int8, encaja en contenedores pequenos o en el mismo host que el servicio de aplicacion.
- Evaluacion de pools de modelos: sirve para medir, sobre trafico propio, que modelo resulta mas rentable por tipo de consulta antes de fijar una politica de enrutamiento.
- Prototipado de sistemas multi-modelo: permite comparar presets sobre un conjunto de consultas propio y estimar coste y precision sin desplegar infraestructura adicional.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre su split held-out de 732 consultas (precision de la respuesta enrutada y coste de las llamadas):

| Preset | lam | fp32: precision, USD/1K | int8: precision, USD/1K |
|---|---|---|---|
| quality | 10 | 0.880, 2.80 | 0.882, 2.82 |
| balanced | 70.8 | 0.836, 0.72 | 0.840, 0.73 |
| cheap | 200 | 0.802, 0.38 | 0.799, 0.39 |
| Referencia: siempre gemini-3.8-flash | no aplica | 0.880, 3.01 | no aplica |

Latencia y memoria (AMD Ryzen 9 5900X con AVX2, mediana sobre 1.291 consultas):

| Metrica | fp32 | int8 |
|---|---|---|
| Latencia a 1 / 2 / 4 hilos | 175 / 106 / 69 ms | 108 / 61 / 46 ms |
| RAM | ~870 MB | ~355 MB |
| Misma eleccion que fp32 (val / held-out) | 100% | 94.5% / 93.2% |
| Misma eleccion en casos claros (val / held-out) | 100% | 100% / 99.7% |
| Diferencia de `p_correct` frente a fp32, mediana / p99 | 0 | 0.005 / 0.046 |

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es exclusivamente en CPU.
- RAM: aproximadamente 870 MB en fp32 y 355 MB en int8 (cuota del modelo sobre el pico de memoria).
- CPU: cualquier x86 con AVX2; el autor midio en un AMD Ryzen 9 5900X. La variante int8 usa pesos de 7 bits para funcionar en CPUs sin VNNI.
- GPU: no aplica. No se han publicado cifras para A100, H100 ni RTX 4090 porque el modelo no esta pensado para ellas.
- Despliegue: `onnxruntime` con `tokenizers` y `numpy`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 46-175 ms por consulta segun precision y numero de hilos; el throughput no se ha publicado.
- Advertencia del autor: los kernels cuantizados varian entre CPUs, por lo que conviene validar int8 frente a fp32 en el hardware propio si las decisiones exactas importan.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparaciones con otros enrutadores de la misma categoria (por ejemplo, RouteLLM o variantes de enrutamiento basadas en clasificadores). La unica referencia cuantitativa es la politica de modelo unico del propio pool:

| Alternativa | Precision (held-out) | Coste USD/1K | Licencia | Notas |
|---|---|---|---|---|
| Prakani Lite Router 0.1 (balanced, int8) | 0.840 | 0.73 | Apache 2.0 | Enrutador CPU, pool fijo de 4 modelos |
| Prakani Lite Router 0.1 (quality, int8) | 0.882 | 2.82 | Apache 2.0 | Iguala la precision del modelo unico con coste ligeramente menor |
| Siempre `google/gemini-3.8-flash` | 0.880 | 3.01 | no disponible | Politica de referencia del autor |

## Limitaciones y advertencias

- Entrenado solo con consultas de un turno y estilo benchmark; los prompts multi-turno de agentes y las llamadas a herramientas quedan fuera de distribucion y deben validarse con trafico propio.
- Conoce unicamente los cuatro modelos del pool con sus endpoints y ajustes concretos; cambiar el pool exige reentrenar.
- Las consultas se truncan a 1.024 tokens, por lo que el contenido mas alla de ese limite no influye en la decision.
- La variante int8 coincide con fp32 en el 93.2% de las consultas del held-out; en empates cercanos puede elegir otro modelo, aunque el autor no observo cambios de precision ni de gasto en held-out.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni cobertura idiomatica; al ser un clasificador, el riesgo de alucinacion se traslada a la prediccion de `p_correct` y `cost_usd`, no a la generacion de texto.
- Las predicciones asumen exactamente los endpoints y ajustes de razonamiento del pool declarado; cambios de precio o de configuracion en OpenRouter invalidan las estimaciones de coste.
- Licencia Apache 2.0, que permite uso comercial; la licencia del encoder base (`vllm-sr/vela3.1-pico-150m`, tambien Apache 2.0) se incluye en el repositorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion independiente por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Prakani-Harness/prakani-lite-router-0.1
- Modelo base: https://huggingface.co/vllm-sr/vela3.1-pico-150m
- OpenRouter (pool de modelos): https://openrouter.ai
- onnxruntime: https://onnxruntime.ai
- Repositorio o paper del modelo: no disponible en la informacion proporcionada.
