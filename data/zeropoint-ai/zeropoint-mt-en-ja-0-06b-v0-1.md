# ZeroPoint-AI/ZeroPoint-MT-en-ja-0.06B-v0.1

## Resumen

ZeroPoint-MT-en-ja-0.06B-v0.1 es un modelo de traduccion automatica ingles-japones desarrollado por Progmate Inc. (ZeroPoint AI). Se trata de un transformer encoder-decoder de 61,4 millones de parametros, disenado especificamente para ejecutarse en CPU o en navegador web mediante ONNX Runtime en cuantizacion int8, con un peso total de 71,3 MB incluyendo los ficheros del tokenizador.

El modelo resuelve la traduccion de frases individuales de ingles a japones (hasta 384 tokens de entrada, aunque entrenado con hasta 192) con una calidad competitiva frente a alternativas mucho mas grandes: obtiene 0.8743 COMET-22 en NTREX-128 y 0.9003 en FLORES-200 devtest, superando a FuguMT y OPUS-MT en calidad mientras mantiene un tamano inferior a 100 MB.

Su relevancia radica en la combinacion de calidad, licencia Apache-2.0 permisiva y despliegue on-device sin GPU. La version v0.1 es preliminar y el autor reconoce debilidades abiertas que se iran corrigiendo en versiones posteriores. Existe un modelo complementario para la direccion inversa (ja-en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (12 capas encoder, 2 capas decoder) |
| Parametros totales | 61,4 M (0,0614 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens de entrada (entrenado hasta 192) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Ingles (origen), japones (destino) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder_int8.onnx, decoder_int8.onnx) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer encoder-decoder con una asignacion de capas asimetrica: 12 capas en el encoder y solo 2 en el decoder, siguiendo la estrategia "Deep Encoder, Shallow Decoder" de Kasai et al. (ICLR 2021). Esta configuracion reduce el coste computacional del decoder autoregresivo manteniendo la capacidad representacional del encoder.

El entrenamiento se realizo desde cero principalmente mediante destilacion de conocimiento a nivel de secuencia (Kim y Rush, 2016) a partir del modelo profesor Gemma 4 31B IT. Tambien se emplearon traducciones del profesor sobre texto escrito por humanos en la direccion inversa, de modo que el lado destino del corpus fuese humano. El tokenizador de origen (ingles) tiene un vocabulario de 16k, y el de destino (japones) trabaja con 12k piezas. El decoder ONNX opera un paso por invocacion con cache KV, lo que permite decodificacion greedy o beam search (beam 4 en las evaluaciones publicadas).

## Capacidades

- Traduccion de frases individuales de ingles a japones, una frase por invocacion.
- Decodificacion greedy o beam search (beam 4) con cache KV en el decoder.
- Ejecucion en CPU sin GPU y en navegador web via ONNX Runtime.
- Modelo complementario para la direccion japones-ingles (ZeroPoint-MT-ja-en-0.06B-v0.1).
- No soporta tool calling, agentes, vision ni audio.
- No es un modelo conversacional ni de generacion abierta: es un traductor dedicado.

## Casos de uso

- Traduccion en navegador: integrado como WebAssembly/ONNX Runtime en una extension o aplicacion web para traducir paginas o textos seleccionados sin enviar datos a un servidor, gracias a los 71,3 MB de peso int8 y la ejecucion en CPU.
- Traduccion on-device en aplicaciones moviles o de escritorio: para subtitulos, correos o mensajes en tiempo real en dispositivos sin GPU, con latencia de 58,7 ms por frase en modo greedy (1 hilo, i7-8700B).
- Procesamiento por lotes de bajo coste: traduccion masiva de catalogos, documentacion o registros en servidores CPU sin aceleradores, donde el coste por frase es minimo y la licencia Apache-2.0 permite uso comercial sin restricciones.
- Traduccion de contenido de soporte o atencion al cliente: frases de chat o tickets en ingles que deben mostrarse en japones, aprovechando la ventana de 384 tokens y la calidad COMET-22 de 0.87-0.90.
- Componente en pipelines de localizacion: pre-traduccion automatica de cadenas de interfaz o documentacion tecnica antes de revision humana, reduciendo el trabajo manual en entornos con recursos limitados.
- Prototipado academico o de investigacion: modelo pequeno y reproducible (licencia Apache-2.0, pesos ONNX) para experimentar con destilacion, cuantizacion int8 o despliegue web sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor (diciembre de 2026), modelo int8 distribuido con beam 4. COMET-22 = Unbabel/wmt22-comet-da; MetricX-24 = hybrid XL con referencias.

| Test set | Frases | COMET-22 (sube) | MetricX-24 (baja) |
|---|---|---|---|
| NTREX-128 | 1.990 | 0.8743 | 4.72 |
| FLORES-200 devtest | 1.012 | 0.9003 | 3.66 |
| WMT24++ | 960 | 0.8092 | 6.04 |
| Conjunto mixto interno | 2.252 | 0.8947 | 3.26 |

Velocidad (mediana en ms por frase, incluyendo tokenizacion, 1 hilo, Intel Core i7-8700B):

| Hardware | Beam 4 | Greedy |
|---|---|---|
| Intel Core i7-8700B, 1 hilo | 122.4 | 58.7 |

## Requisitos de hardware

- VRAM: no requiere GPU; ejecuta en CPU con ONNX Runtime int8.
- Peso en disco: 71,3 MB incluyendo tokenizadores (encoder_int8.onnx 49,1 MB + decoder_int8.onnx 20,6 MB).
- GPU recomendadas: no aplica; el modelo esta pensado para CPU y navegador.
- Cabe en cualquier consumer GPU o incluso en movil; el requisito real es CPU con soporte ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (Python, C++, WebAssembly), integrable en navegador; no se mencionan vLLM, llama.cpp ni Ollama (no son formatos aplicables a este modelo).
- Latencia estimada: 58,7 ms/frase greedy y 122,4 ms/frase con beam 4 en un i7-8700B a 1 hilo.

## Comparativa con modelos similares

Comparativa publicada por el autor (diciembre de 2026). Las puntuaciones son COMET-22 (mayor es mejor); el tiempo es la mediana por frase en Intel Core i7-8700B a 1 hilo.

| Modelo | Formato | Tamano (MB) | ms/frase | NTREX-128 | FLORES-200 devtest | WMT24++ |
|---|---|---|---|---|---|---|
| FuguMT | CTranslate2 int8, greedy | 64,5 | 109 | 0.8399 | 0.8759 | 0.7654 |
| **ZeroPoint-MT-en-ja-0.06B-v0.1** | ONNX int8, beam 4 | 71,3 | 122,4 | **0.8743** | **0.9003** | **0.8092** |
| ZeroPoint-MT-en-ja-0.06B-v0.1 | ONNX int8, greedy | 71,3 | 58,7 | 0.8701 | 0.8980 | 0.8022 |
| OPUS-MT | CTranslate2 int8, greedy | 83,6 | 185,6 | 0.7535 | 0.8075 | 0.6475 |
| LFM2-350M-ENJP-MT | GGUF Q4_0, temp. 0 | 219,3 | 1365,8 | 0.8732 | 0.9046 | 0.8241 |
| QuickMT (2025) | CTranslate2 int8, greedy | 402,9 | 165,5 | 0.8564 | 0.8904 | 0.7702 |
| PLaMo 3 Translate 0.8B | GGUF Q4_0, temp. 0 | 547,5 | 1775,9 | 0.8973 | 0.9219 | 0.8719 |

ZeroPoint-MT ofrece la mejor relacion calidad/tamano/velocidad del grupo: supera a FuguMT y OPUS-MT en calidad con tamano similar, y queda por debajo de LFM2-350M y PLaMo 3 Translate 0.8B en calidad pero con un coste de tamano y latencia mucho menor (aproximadamente 10-15 veces mas rapido que ambos).

## Limitaciones y advertencias

- Version v0.1 preliminar: el autor declara explicitamente que el modelo tiene debilidades conocidas y que seguira entrenandolo; no es una version final.
- Traduce una frase cada vez; no esta disenado para documentos largos ni parrafos multiplos en una sola invocacion.
- Ventana de contexto de 384 tokens de entrada, aunque entrenado hasta 192; entradas mas largas pueden degradar la calidad.
- Solo direccion en-ja; para ja-en se requiere el modelo complementario.
- Riesgo de alucinacion y errores en terminologia especializada, nombres propios o texto tecnico no visto en el corpus de destilacion.
- El conjunto mixto interno de evaluacion incluye FLORES-200 devtest, por lo que las cifras de ese conjunto pueden estar optimistas.
- Licencia Apache-2.0: permite uso comercial sin restricciones, pero conviene revisar los terminos del modelo profesor (Gemma 4 31B IT) si se redistribuyen datos derivados.
- Las comparativas son mediciones propias del autor y no implican aval de los autores de los modelos comparados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZeroPoint-AI/ZeroPoint-MT-en-ja-0.06B-v0.1
- Modelo complementario ja-en: https://huggingface.co/ZeroPoint-AI/ZeroPoint-MT-ja-en-0.06B-v0.1
- Paper "Deep Encoder, Shallow Decoder" (Kasai et al., ICLR 2021): https://arxiv.org/abs/2006.10369
- Paper "Attention Is All You Need" (Vaswani et al., 2017): https://arxiv.org/abs/1706.03762
- Referencia arXiv 2506.05209: https://arxiv.org/abs/2506.05209
- Referencia arXiv 2207.04672: https://arxiv.org/abs/2207.04672
- Referencia arXiv 2607.02770: https://arxiv.org/abs/2607.02770
- Repositorio ONNX Runtime: https://github.com/microsoft/onnxruntime
