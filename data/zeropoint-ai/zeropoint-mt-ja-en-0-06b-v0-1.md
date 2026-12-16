# ZeroPoint-AI/ZeroPoint-MT-ja-en-0.06B-v0.1

## Resumen
ZeroPoint-MT-ja-en-0.06B-v0.1 es un modelo de traduccion automatica japones a ingles de 61,4 millones de parametros, desarrollado por Progmate Inc. (ZeroPoint AI). Resuelve la traduccion de frases individuales en entornos con recursos muy limitados: se distribuye en formato ONNX int8 (72,8 MB con tokenizadores) y esta disenado para ejecutarse en CPU o directamente en navegador. La arquitectura es un Transformer encoder-decoder con un reparto asimetrico de capas (12 en el encoder, 2 en el decoder) inspirado en el trabajo "Deep Encoder, Shallow Decoder" de Kasai et al. (ICLR 2021).

El modelo se entrena desde cero y usa Gemma 4 31B IT como profesor. Acepta una frase por inferencia, con hasta 384 tokens de entrada (aunque se entreno con hasta 192) y decodificacion autoregresiva con cache KV. Es relevante porque demuestra que un modelo de traduccion de calidad competitiva con sistemas como OPUS-MT o FuguMT cabe en menos de 100 MB y funciona en un hilo de CPU en decenas de milisegundos.

La version v0.1 es previa a la version oficial y el propio autor reconoce que aun tiene debilidades. La licencia Apache-2.0 cubre tanto los pesos como el codigo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (12 capas encoder, 2 capas decoder) |
| Parametros totales | 61,4 M (0,0614 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens de entrada (entrenado hasta 192) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | japones (origen) e ingles (destino) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder_int8.onnx, decoder_int8.onnx) |

## Arquitectura y entrenamiento
El modelo es un Transformer encoder-decoder (Vaswani et al., 2017) entrenado desde cero. La innovacion estructural principal es el reparto de capas: 12 capas en el encoder y solo 2 en el decoder, siguiendo la linea de Kasai et al. (ICLR 2021) "Deep Encoder, Shallow Decoder". Este esquema reduce el coste del decoder autoregresivo, que es el cuello de botella en la generacion, manteniendo la capacidad de representacion en el encoder.

El modelo se destila a partir de un profesor Gemma 4 31B IT. El tokenizador de origen es especifico para japones (12k tokens) y el de destino para ingles (16k piezas, con soporte de bytes). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El decoder opera paso a paso con cache KV y atencion cruzada sobre las claves y valores del encoder.

## Capacidades
- Traduccion de frases individuales de japones a ingles.
- Decodificacion autoregresiva con busqueda por haz (beam search) o greedy.
- Inferencia en CPU y en navegador mediante onnxruntime.
- Soporte de cuantizacion int8 con un unico artefacto de 72,8 MB.
- Manejo de entradas de hasta 384 tokens (recomendado hasta 192).
- Decodificacion de bytes UTF-8 para piezas del tokenizador de destino.
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso
- Traduccion en navegador sin servidor: el modelo se carga como ONNX en el cliente y traduce frases japonesas introducidas por el usuario sin enviar datos a un backend, gracias a sus 72,8 MB y a la ejecucion en CPU.
- Subtitulado o chat en tiempo real en dispositivos de bajo consumo: con 61,2 ms por frase en greedy en un Core i7-8700B a un hilo, puede integrarse en aplicaciones de escritorio o moviles para traducir mensajes cortos.
- Procesamiento por lotes de frases en pipelines de datos: para normalizar o traducir corpus japoneses a ingles en entornos sin GPU, aprovechando el formato ONNX y la baja huella de memoria.
- Extension de navegador para lectura de paginas en japones: al traducir frase a frase con latencia de decenas de milisegundos, permite traduccion bajo demanda de parrafos seleccionados.
- Sistemas embebidos o edge computing: el modelo cabe en dispositivos con poca RAM y sin acelerador, lo que lo hace adecuado para cajas de traduccion en kioscos o terminales.
- Traduccion de consultas en formularios o buscadores: para convertir consultas japonesas a ingles antes de enviarlas a un motor de busqueda o a una API en ingles, con coste minimo de infraestructura.
- Prototipado rapido de sistemas multilingues: como componente de traduccion en pipelines de investigacion donde se necesita un modelo Apache-2.0 ligero y reproducible en CPU.

## Benchmarks y rendimiento
Evaluacion con el modelo int8 distribuido y beam 4. COMET-22 usa `Unbabel/wmt22-comet-da`; MetricX-24 es la variante hybrid XL con referencias.

| Test set | Frases | COMET-22 (mayor mejor) | MetricX-24 (menor mejor) |
|---|---|---|---|
| NTREX-128 | 1.990 | 0,8387 | 4,22 |
| FLORES-200 devtest | 1.012 | 0,8677 | 3,02 |
| WMT24++ (invertido) | 960 | 0,7939 | 5,28 |
| Conjunto interno mixto | 2.258 | 0,8590 | 2,93 |

NTREX-128 y WMT24++ no se usaron en desarrollo; el conjunto interno mixto, que incluye FLORES-200 devtest, si. WMT24++ es un conjunto ingles-japones usado aqui en direccion inversa con los originales en ingles como referencias. Mediciones propias del autor, diciembre de 2026.

Velocidad (milisegundos por frase, mediana, incluyendo tokenizacion, una frase a la vez):

| Hardware | Beam 4 | Greedy |
|---|---|---|
| Intel Core i7-8700B, 1 hilo | 131,1 | 61,2 |

## Requisitos de hardware
- VRAM estimada: no requiere GPU; el modelo int8 ocupa 72,8 MB en disco y se ejecuta en CPU.
- GPU recomendadas: no aplica; el autor lo disena para CPU y navegador.
- Cabe en cualquier GPU consumer, aunque no es su escenario objetivo.
- Opciones de despliegue: onnxruntime (Python o web), con encoder y decoder como sesiones separadas y cache KV manual.
- Latencia: 131,1 ms por frase con beam 4 y 61,2 ms con greedy en un Intel Core i7-8700B a un hilo.
- Throughput: no disponible mas alla de la latencia por frase indicada.

## Comparativa con modelos similares
Puntuaciones COMET-22 (mayor es mejor) y tiempo mediano por frase en CPU Intel Core i7-8700B a un hilo. Los modelos de traduccion se miden en CTranslate2 int8 con greedy; los LLM en GGUF Q4 con temperatura 0. WMT24++ en direccion inversa.

| Modelo | Formato | Tamano (MB) | ms/frase | NTREX-128 | FLORES-200 devtest | WMT24++ |
|---|---|---|---|---|---|---|
| FuguMT | CTranslate2 int8, greedy | 64,7 | 115,3 | 0,8278 | 0,8549 | 0,7748 |
| ZeroPoint-MT-ja-en-0.06B-v0.1 | ONNX int8, beam 4 | 72,8 | 131,1 | 0,8387 | 0,8677 | 0,7939 |
| ZeroPoint-MT-ja-en-0.06B-v0.1 | ONNX int8, greedy | 72,8 | 61,2 | 0,8342 | 0,8636 | 0,7884 |
| OPUS-MT | CTranslate2 int8, greedy | 81,6 | 172,9 | 0,7650 | 0,8147 | 0,7130 |
| LFM2-350M-ENJP-MT | GGUF Q4_0, temp 0 | 219,3 | 1153,2 | 0,8363 | 0,8682 | 0,7938 |
| QuickMT (2025) | CTranslate2 int8, greedy | 408,7 | 182,8 | 0,8605 | 0,8764 | 0,8057 |
| PLaMo 3 Translate 0.8B | GGUF Q4_0, temp 0 | 547,5 | 1770,8 | 0,8634 | 0,8833 | 0,8315 |

QuickMT supera a este modelo en los tres conjuntos, pero es un modelo mas grande (408,7 MB). Los resultados son mediciones propias del autor (diciembre de 2026) y no implican respaldo de los autores de los modelos comparados.

## Limitaciones y advertencias
- Version v0.1 previa a la oficial: el autor declara debilidades conocidas y que seguira entrenando para corregirlas.
- Traduce una frase cada vez; no esta disenado para documentos largos ni para mantener contexto entre frases.
- Ventana de entrada de 384 tokens, aunque el entrenamiento se hizo con hasta 192, por lo que entradas por encima de 192 pueden degradar la calidad.
- Solo cubre japones a ingles; para la direccion inversa existe un modelo separado (ZeroPoint-MT-en-ja-0.06B-v0.1).
- Riesgo de alucinacion y errores en frases ambiguas, nombres propios o terminologia especializada, propio de modelos de traduccion pequenos destilados.
- La evaluacion se hizo con beam 4; la decodificacion greedy reduce la calidad (0,8342 frente a 0,8387 en NTREX-128).
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia en produccion.
- El modelo se distribuye solo en ONNX int8; no se ofrecen pesos en otros formatos o precisiones en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/ZeroPoint-AI/ZeroPoint-MT-ja-en-0.06B-v0.1
- Modelo inverso (en-ja): https://huggingface.co/ZeroPoint-AI/ZeroPoint-MT-en-ja-0.06B-v0.1
- Articulo de referencia sobre reparto de capas (Kasai et al., ICLR 2021): no disponible como enlace directo en la informacion proporcionada
- Articulos referenciados en los tags: arxiv:2506.05209, arxiv:1706.03762, arxiv:2607.02770, arxiv:2207.04672 (disponibles en https://arxiv.org/abs/<id>)
