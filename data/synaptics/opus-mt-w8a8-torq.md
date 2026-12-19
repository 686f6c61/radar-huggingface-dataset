# Synaptics/opus-mt-w8a8-torq

## Resumen

Synaptics/opus-mt-w8a8-torq es un paquete de cinco modelos de traduccion automatica basados en la familia OPUS-MT de la Universidad de Helsinki (arquitectura MarianMT encoder-decoder), cuantizados en W8A8 y compilados para la NPU Torq del SoC Synaptics Astra SL2610. El repositorio cubre cinco pares de idiomas: en-es, en-zh, en-ja, en-ko y ko-en, con modelos base de 77 millones de parametros y uno "big" de 209 millones (en-ko).

El valor principal del paquete es el despliegue en hardware empotrado: los grafos compilados (`.vmfb`) permiten ejecutar traduccion en la NPU con una latencia de primer token de 50 ms y una tasa de decodificacion de 44 tokens/s en los modelos base, frente a 230 ms y 27 tokens/s en CPU con ONNX Runtime. La cuantizacion W8A8 (pesos y activaciones a 8 bits, sin datos de calibracion) mantiene la calidad BLEU muy cerca de los modelos originales en fp32.

El modelo resulta relevante para desarrolladores que necesitan traduccion multilingue de baja latencia en dispositivos con recursos limitados (MPU, IoT, electronica de consumo) sin depender de la nube. El repositorio ocupa 2,6 GB e incluye los grafos para NPU y CPU, tablas de embeddings, tokenizadores y metadatos de configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT transformer encoder-decoder (6 capas de encoder y 6 de decoder) |
| Parametros totales | 77M en los modelos base (en-es, en-zh, en-ja, ko-en); 209M en el modelo big (en-ko) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 64 tokens de entrada por pasada; hasta 128 tokens de salida por pasada |
| Tipos de cuantizacion | W8A8 (pesos int8, activaciones int8 en tiempo de ejecucion, sin calibracion) |
| Idiomas soportados | Ingles, espanol, chino simplificado, japones, coreano (pares en-es, en-zh, en-ja, en-ko, ko-en) |
| Licencia | Apache-2.0 (cuatro modelos) y CC-BY-4.0 (en-ko); licencia combinada apache-2.0-and-cc-by-4.0 |
| Formato de pesos | VMFB (Torq NPU), ONNX (CPU), NPY (embeddings), JSON (tokenizadores y configuracion) |

## Arquitectura y entrenamiento

Los modelos son MarianMT, un transformer encoder-decoder con 6 capas en cada componente. El encoder procesa hasta 64 tokens de origen en una sola pasada y emite las claves y valores de atencion cruzada de cada capa de decoder; el decoder genera un token objetivo por llamada (hasta 128 por pasada) con decodificacion greedy y mantiene las caches de atencion como entradas y salidas. Los embeddings de token y de posicion se consultan en el host, no dentro de los grafos compilados.

El entrenamiento original corresponde a Helsinki-NLP (grupo de Tecnologia del Lenguaje de la Universidad de Helsinki, publicacion OPUS-MT de Tiedemann y Thottingal, 2020); los datos de entrenamiento y benchmarks de los modelos fuente estan en sus model cards enlazadas. Synaptics no reentrena: cuantiza a W8A8 y compila los grafos para la NPU Torq. La cuantizacion de activaciones es dinamica y no requiere conjunto de calibracion. Los modelos en-ko usan dos vocabularios separados, por lo que el repositorio incluye un `target_tokenizer.json` adicional para decodificar los ids de salida.

## Capacidades

- Traduccion de texto en cinco pares: ingles a espanol, chino simplificado, japones y coreano, y coreano a ingles.
- Generacion de texto autoregresiva con decodificacion greedy, un token por paso.
- Procesamiento por segmentos: frases de hasta 64 tokens de entrada y 128 de salida por pasada; el demo trocea frases mas largas en varias partes.
- Ejecucion en NPU Torq (Astra SL2610) y en CPU via ONNX Runtime con los mismos grafos.
- Tokenizacion compatible con la libreria `tokenizers` mediante `tokenizer.json`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion en dispositivos empotrados: integracion en un MPU con NPU Astra SL2610 para traducir menus, avisos o interfaces en tiempo real sin conexion a la nube, con 50 ms hasta el primer token y 44 tokens/s en los modelos base.
- Subtitulado y transcripcion asistida en local: el demo `opus_mt` de torq-examples trocea frases largas en segmentos de 64 tokens, adecuado para traducir lineas de subtitulos en un dispositivo de consumo.
- Atencion al cliente en kioscos o terminales: traduccion en-es o en-ko de mensajes de usuario en entornos donde no se permite enviar datos a servicios externos, con latencia inferior a 250 ms en CPU o 50 ms en NPU.
- Traduccion de documentacion tecnica en pipelines de CI: los grafos ONNX permiten ejecutar la traduccion en CPU (27 tokens/s en modelos base) como paso de un flujo de publicacion multilingue.
- Procesamiento de texto en electrodomesticos y electronica de consumo: el modelo en-ko big (209M) ofrece 23 tokens/s en NPU y 122 ms de primer token, suficiente para interfaces de voz o pantalla en coreano.
- Evaluacion y prototipado de cuantizacion: el repositorio incluye grafos W8A8 para NPU y CPU, util para comparar precision y rendimiento de cuantizacion en un caso real de traduccion.

## Benchmarks y rendimiento

Rendimiento en SL2610 con Torq v2.3.0, decodificacion greedy, medianas sobre 200 frases por par (100 de Tatoeba test, 100 de FLORES-200 devtest):

| Metrica | Torq NPU | CPU (ONNX Runtime, 2 hilos) |
|---|---|---|
| Modelos base: tiempo hasta el primer token | 50 ms | 230 ms |
| Modelos base: tasa de decodificacion | 44 tokens/s | 27 tokens/s |
| Modelo big (en-ko): tiempo hasta el primer token | 122 ms | 494 ms |
| Modelo big (en-ko): tasa de decodificacion | 23 tokens/s | 17 tokens/s |

BLEU sobre las mismas frases (Tatoeba / FLORES; chino con tokenizador `zh`, japones y coreano a nivel de caracter):

| Par | Torq NPU (W8A8) | Modelo fuente (fp32) |
|---|---|---|
| Ingles a espanol | 54.7 / 27.3 | 54.1 / 28.1 |
| Ingles a chino | 38.8 / 29.8 | 36.9 / 30.1 |
| Ingles a japones | 26.7 / 26.7 | 25.6 / 27.6 |
| Ingles a coreano | 36.7 / 42.0 | 36.5 / 42.3 |
| Coreano a ingles | 33.0 / 17.2 | 33.6 / 18.1 |

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; el repositorio completo ocupa 2,6 GB y cada par de idiomas se descarga por separado (los grafos W8A8 son de 77M o 209M parametros en int8).
- GPU recomendadas: no aplica; el objetivo es la NPU integrada en el SoC Synaptics Astra SL2610. En CPU funciona con cualquier procesador via ONNX Runtime.
- GPU de consumo: no es el caso de uso; los grafos ONNX pueden ejecutarse en CPU con 2 hilos a 27 tokens/s (base) y 17 tokens/s (big).
- Opciones de despliegue: runtime Torq v2.3.0 sobre Astra SL2610; ONNX Runtime en CPU; demo `opus_mt` de torq-examples (`python setup_demos.py opus_mt` y `python src/infer.py --lang en-es`); recompilacion con el compilador Torq.
- Latencia y throughput: 50 ms hasta el primer token y 44 tokens/s en NPU para modelos base; 122 ms y 23 tokens/s para el modelo big en-ko; en CPU, 230 ms/27 tokens/s y 494 ms/17 tokens/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Synaptics/opus-mt-w8a8-torq | 77M / 209M (big) | 64 entrada, 128 salida | en-es, en-zh, en-ja, en-ko, ko-en | Apache-2.0 + CC-BY-4.0 | NPU Torq, ONNX CPU |
| Helsinki-NLP/opus-mt-en-es (fuente) | 77M | 512 tokens (estandar MarianMT) | en-es | Apache-2.0 | PyTorch, Transformers |
| Helsinki-NLP/opus-mt-tc-big-en-ko (fuente) | 209M | 512 tokens (estandar MarianMT) | en-ko | CC-BY-4.0 | PyTorch, Transformers |
| Otros modelos MarianMT de Helsinki-NLP por par | 77M tipico | 512 tokens (estandar) | multiples pares | Apache-2.0 | PyTorch, Transformers |

La diferencia clave frente a los modelos fuente es el formato compilado para NPU y la cuantizacion W8A8, con BLEU practicamente equivalente y latencias mucho menores en el SoC objetivo. No hay datos de comparacion con modelos neuronales de traduccion de mayor tamano (por ejemplo, NLLB) en la informacion disponible.

## Limitaciones y advertencias

- Ventana de contexto muy reducida: 64 tokens de entrada por pasada; frases mas largas deben trocearse, lo que puede degradar la coherencia en documentos largos.
- Decodificacion greedy sin busqueda por haz: la calidad puede ser inferior a la de configuraciones con beam search.
- Solo cinco pares de idiomas; no hay traduccion entre espanol, chino, japones o coreano directamente, solo a traves del ingles.
- La cuantizacion W8A8 puede introducir pequenas perdidas de BLEU (se observan variaciones de decimas en la tabla, con alguna mejora puntual por ruido de cuantizacion).
- Licencia combinada: el modelo en-ko (opus-mt-tc-big-en-ko) es CC-BY-4.0 y exige atribucion; los otros cuatro son Apache-2.0. Verificar el cumplimiento en uso comercial.
- Dependencia del runtime Torq y del hardware Astra SL2610 para el maximo rendimiento; fuera de esa plataforma solo hay los grafos ONNX para CPU.
- Riesgo de alucinacion y errores en nombres propios o terminologia especializada, comun en modelos de traduccion de 77M parametros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- No se han documentado sesgos especificos en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Synaptics/opus-mt-w8a8-torq
- Modelos fuente: https://huggingface.co/Helsinki-NLP/opus-mt-en-es, https://huggingface.co/Helsinki-NLP/opus-mt-en-zh, https://huggingface.co/Helsinki-NLP/opus-tatoeba-en-ja, https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-ko, https://huggingface.co/Helsinki-NLP/opus-mt-ko-en
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Demo torq-examples: https://github.com/synaptics-torq/torq-examples
- Documentacion del compilador Torq: https://synaptics-torq.github.io/torq-compiler/v/latest/
- Web de Synaptics: https://www.synaptics.com/
- Referencia: Tiedemann y Thottingal (2020), OPUS-MT - Building open translation services for the World, EAMT 2020.
