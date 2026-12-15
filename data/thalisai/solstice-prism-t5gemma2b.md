# ThalisAI/solstice-prism-t5gemma2b

## Resumen

Solstice Prism 60M es un codificador de texto (text encoder) compacto desarrollado por ThalisAI como parte de la familia Solstice, orientada a la generacion de sprites de pixel art. Su funcion es convertir un prompt textual en una representacion de condicionamiento de forma `[64, 2304]` que consume el modelo de imagen Solstice 62M, aproximando el comportamiento del codificador de T5Gemma-2b con el que se entreno originalmente el generador de imagenes, pero con aproximadamente un 2 % de su tamano.

El modelo parte de `google/t5gemma-s-s-prefixlm` y se ha obtenido mediante destilacion del codificador de `google/t5gemma-2b-2b-ul2`. Con 57,3 millones de parametros (57.783.808 segun los metadatos del Hub) y 117 MB en ONNX fp16, esta disenado para ejecutarse en navegador (WebGPU/transformers.js), en CPU o junto al modelo de imagen en una GPU pequena, sin necesidad de descargas con acceso restringido.

La version 2 (11 de diciembre de 2026) amplia el vocabulario en 348 tokens presentes en los captions mas recientes de Solstice y re-destila con variantes de prompts reordenados y abreviados, mejorando la similitud coseno frente a T5Gemma-2b en prompts con palabras nuevas (de 0,899 a 0,967 en captions y de 0,869 a 0,924 en prompts held-out).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder T5Gemma (variante prefixLM), destilado como codificador de texto |
| Parametros totales | 57.783.808 (57,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (salida fija de 64 tokens x 2304 dimensiones) |
| Tipos de cuantizacion | fp16 (ONNX); no se detallan otras |
| Idiomas soportados | no disponible (entrenado sobre captions en ingles de Solstice) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura T5Gemma (encoder-decoder derivada de Gemma 2) en su variante pequena `s-s-prefixlm`, y se ha afinado como codificador de texto para producir una salida de condicionamiento de dimensiones fijas `[64, 2304]`, mas un vector de pooling `[2304]`. La destilacion toma como profesor el codificador de `google/t5gemma-2b-2b-ul2`, de modo que la salida de Prism 60M aproxima la del profesor con un 2 % de los parametros.

El entrenamiento de la version 2 incorpora un tercio de ejemplos codificados por el profesor con variaciones: clausulas reordenadas (sujeto principal primero o desplazado), listas reordenadas, intercambio de clausulas "wearing A, holding B" frente a "holding B, wearing A" y formas abreviadas como "iron sword". Ademas, la tabla de embeddings crecio de 57.437 a 57.785 filas para cubrir 348 tokens nuevos (por ejemplo *paintball*, *copier*, *mediterranean*, *guesthouse*, *macchiato*), inicializados desde los embeddings de T5Gemma. No se mencionan datos de RLHF ni DPO; el modelo es un codificador, no un generador de texto.

## Capacidades

- Codificacion de prompts textuales en un tensor de condicionamiento `[64, 2304]` compatible con Solstice 62M.
- Pooling de secuencia a un vector `[2304]`; el prompt vacio produce ceros.
- Plantilla de prompt integrada mediante el metodo `encode`.
- Tolerancia a prompts cortos, reordenados y con palabras fuera del vocabulario original (mejora introducida en la version 2).
- Ejecucion en navegador via ONNX y transformers.js/WebGPU, y en Python via ONNX Runtime o Transformers.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; su unica funcion es la extraccion de caracteristicas textuales para el pipeline de imagen.

## Casos de uso

- Generacion de pixel art en navegador: el modelo codifica el prompt del usuario en WebGPU y alimenta a Solstice 62M sin salir del cliente, gracias a sus 117 MB en fp16 ONNX y a la ausencia de descargas con acceso restringido.
- Servidores sin GPU: al ejecutarse en CPU con ONNX Runtime, permite desplegar el pipeline de generacion de sprites en entornos de bajo coste donde T5Gemma-2b no cabe.
- Co-despliegue en GPU pequena: comparte dispositivo con el modelo de imagen Solstice 62M, reduciendo la huella de VRAM frente al profesor T5Gemma-2b.
- Prototipado de herramientas de diseno de sprites: integracion en editores o demos web que necesitan condicionamiento textual instantaneo con latencia baja en cliente.
- Investigacion sobre destilacion de codificadores: sirve como caso de estudio de aproximacion de un codificador T5Gemma-2b con un 2 % de parametros y metricas de similitud coseno publicadas.
- Evaluacion comparativa de encoders ligeros: la familia incluye Prism 60M y Prism 140M con la misma interfaz, lo que permite intercambiarlos segun el presupuesto de computo.

## Benchmarks y rendimiento

Similitud coseno de tokens frente a T5Gemma-2b (version 1 frente a version 2; mayor es mejor):

| Conjunto de prueba | Prism 60M |
|---|---|
| Captions con palabras nuevas | 0,899 -> 0,967 |
| Prompts held-out con palabras nuevas | 0,869 -> 0,924 |
| Sujeto principal desplazado mas tarde | 0,937 -> 0,951 |
| Clausulas "wearing / holding" intercambiadas | 0,940 -> 0,957 |
| Caida al mover el sujeto principal | -0,020 -> -0,010 |
| Captions held-out de la version 1 | 0,9640 -> 0,9643 |

Solapamiento de sprites generados (391 prompts de prueba):

| Tamano | Parametros | fp16 ONNX | Solapamiento, 391 prompts | Prompts libres |
|---|---:|---:|---:|---:|
| Prism 140M | 137,2 M | 277 MB | 0,905 | 0,867 |
| Prism 60M | 57,3 M | 117 MB | 0,893 | 0,860 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 117 MB en fp16 ONNX; en torno a 230 MB en fp32.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es mas que suficiente; el modelo tambien corre en CPU y en navegador con WebGPU.
- Cabe en cualquier GPU consumer, incluso integradas, y en dispositivos moviles via WASM/WebGPU.
- Opciones de despliegue: Transformers (`AutoModel` con `trust_remote_code=True`), ONNX Runtime en Python, transformers.js en navegador, y el Space oficial en Hugging Face.
- Latencia y throughput: no disponibles de forma numerica; el autor indica que esta pensado para ejecutarse en navegador, CPU o junto al modelo de imagen en una GPU pequena.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Solstice Prism 60M | 57,3 M | `[64, 2304]` | Gemma Terms of Use | Hugging Face, ONNX, WebGPU |
| Solstice Prism 140M | 137,2 M | `[64, 2304]` | Gemma Terms of Use | Hugging Face |
| T5Gemma-2b (codificador) | ~2 B | `[64, 2304]` | Gemma Terms of Use | Hugging Face (gated) |

Prism 60M es la opcion mas ligera de la familia; Prism 140M mejora el solapamiento de sprites (0,905 frente a 0,893) a costa de 277 MB en fp16, y T5Gemma-2b es el profesor de referencia, con mayor fidelidad pero un coste de aproximadamente 50 veces mas parametros y descarga con acceso restringido.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para texto, codigo, razonamiento ni tareas de chat.
- Su salida esta acoplada al pipeline de Solstice 62M; fuera de ese uso, la utilidad del condicionamiento no esta documentada.
- Los prompts en idiomas distintos del ingles no estan soportados explicitamente; los idiomas no se listan en la ficha.
- Sensibilidad al orden de las palabras: aunque la version 2 la reduce, parte de la sensibilidad reside en el propio modelo de imagen y ningun codificador la corrige por completo.
- Los sprites generados con Prism suelen coincidir con los de T5Gemma en sujeto y composicion, pero difieren a menudo en detalles y paleta.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos antes de produccion.
- El modelo requiere `trust_remote_code=True` en Transformers por el codigo personalizado de la arquitectura.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de codificaciones imprecisas para prompts muy alejados de la distribucion de entrenamiento (captions de pixel art).

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-t5gemma2b
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Modelo de imagen Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Variante Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Profesor T5Gemma-2b: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Punto de partida T5Gemma-s-s-prefixlm: https://huggingface.co/google/t5gemma-s-s-prefixlm
- Licencia Gemma Terms of Use: https://ai.google.dev/gemma/terms
