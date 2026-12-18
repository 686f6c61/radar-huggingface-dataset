# third-intelligence/Haas-ja-v1.5

## Resumen

Haas-ja-v1.5 es un modelo de reconocimiento automático del habla (ASR) en japones desarrollado por third-intelligence, sucesor de Haas-ja-v1.0. El nombre es el acronimo de "Hear Anything At Speed". Se trata de un modelo de 629,0 M de parametros que combina un codificador FastConformer de 24 capas con un decodificador Transducer de tokens y duraciones (TDT) cuya red de prediccion utiliza Kimi Delta Attention (KDA).

El modelo destaca por ofrecer, con los mismos pesos, transcripcion offline y en streaming en directo con una latencia algoritmica configurable entre 0,56 y 1,12 s, ademas de un modo de enfoque por hablante basado en un condicionamiento FiLM con embeddings de ReDimNet2-B6. En el benchmark asr-ja-bench v2.0 obtiene un CER estricto ponderado del 5,11%, un 15% mejor que v1.0 (6,00%), y en asr-ja-noise-bench reduce el CER medio entre 0 y 30 dB de SNR de 6,07% a 5,07%.

Su relevancia actual radica en que es uno de los modelos abiertos mas precisos evaluados en japones (cuarto de 36 modelos en la comparativa del autor, incluidas APIs comerciales), con licencia Apache 2.0, y con builds para Core ML, GGUF y ONNX Runtime que permiten inferencia en dispositivo sin PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (codificador) + TDT con Kimi Delta Attention en la red de prediccion |
| Parametros totales | 629,0 M (codificador 608,9 M; red de hablante 12,7 M; red de prediccion 3,9 M; red conjunta 3,0 M; modulacion de hablante 0,4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto completo offline; streaming con 5,6 s (70 frames) de contexto izquierdo |
| Tipos de cuantizacion | No disponible (existen builds GGUF, Core ML y ONNX Runtime, pero no se detallan niveles de cuantizacion) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | NeMo (.nemo); builds adicionales Core ML, GGUF y ONNX Runtime |

## Arquitectura y entrenamiento

El modelo mantiene el codificador, la red de prediccion y el tokenizador de Haas-ja-v1.0. El codificador es un FastConformer de 24 capas con tamano oculto 1.024, 8 cabezas de atencion y submuestreo 8x (80 ms por frame). La red de prediccion usa Kimi Delta Attention con 2 capas, tamano oculto 640 y 5 cabezas de 64 dimensiones. La red conjunta tiene tamano oculto 640 y emite salidas de token y de duracion (duraciones de 0 a 4 frames). El tokenizador es SentencePiece BPE entrenado sobre datos de japones con 3.072 tokens y respaldo de bytes. La entrada es audio mono a 16 kHz convertido a espectrograma log-mel de 128 bins (ventana de 25 ms, salto de 10 ms).

La version 1.5 anade dos mecanismos sobre la base de v1.0. Por un lado, el condicionamiento de hablante (modo enfoque): una red ReDimNet2-B6 convierte una grabacion de enrolamiento en un embedding de hablante de 192 dimensiones (longitud unitaria), que se aplica mediante modulacion FiLM a la entrada del primer bloque del codificador. Sin enrolamiento, el modelo funciona sin condicionar. Por otro lado, una etiqueta de modo: un vector aprendido para el modo `intended` se suma a la entrada de la red de prediccion en cada paso de decodificacion (el vector de `verbatim` es cero), permitiendo decodificar la misma salida del codificador en estilo literal o intencional. El codificador se entreno tambien para streaming con buffer, de modo que los mismos pesos decodifican un flujo en directo emitiendo cada bloque de frames cuando ha llegado su contexto derecho. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en japones, offline y en streaming con los mismos pesos.
- Latencia algoritmica configurable en streaming (0,56-1,12 s recomendados; 0,8 s por defecto).
- Dos estilos de salida seleccionables por llamada: `verbatim` (lo dicho, con muletillas y reinicios; por defecto) e `intended` (lo que el hablante quiso decir, sin ellos).
- Puntuacion integrada: F1 de puntuacion de 81,2 (frente a 44,8 en v1.0).
- Modo enfoque por hablante: con una grabacion corta de enrolamiento, sigue a ese hablante cuando hay voces superpuestas.
- Robustez al ruido: entrenado/evaluado en asr-ja-noise-bench entre 0 y 30 dB de SNR.
- Decodificacion greedy por lotes.
- No dispone de tool calling, capacidades de agente, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas en japones: el modelo procesa audio offline con contexto completo y puntuacion integrada, y puede alternar entre salida literal e intencional segun se necesite acta fiel o resumen limpio.
- Subtitulado en directo: con streaming a 0,8 s de latencia algoritmica y CER estricto del 5,55%, es adecuado para subtitulos casi en tiempo real en retransmisiones o eventos.
- Atencion al cliente con grabaciones de agente: el modo enfoque, condicionado con un enrolamiento corto del operador, permite seguir su voz aunque haya voces de fondo o solapamientos.
- Transcripcion en entornos ruidosos: en asr-ja-noise-bench el CER a 0 dB de SNR baja a 6,35%, lo que lo hace util en grabaciones de campo, coche o espacios publicos.
- Inferencia en dispositivo: los builds Core ML, GGUF y ONNX Runtime permiten ejecutar el modelo sin PyTorch en Apple Silicon, CPUs y GPUs, por ejemplo en aplicaciones moviles o de escritorio con transcripcion local.
- Procesamiento por lotes a gran escala: con el motor de inferencia rapido de Haas-ASR alcanza un RTFx de 23.217 en una NVIDIA H200 (una hora de audio en unos 0,16 s), adecuado para indexar archivos de audio masivos.
- Accesibilidad y documentacion: transcripcion de contenido audiovisual japones con puntuacion correcta (F1 81,2) para generar subtitulos y actas legibles.

## Benchmarks y rendimiento

| Benchmark | Metrica | Haas-ja-v1.5 | Haas-ja-v1.0 |
|---|---|---|---|
| asr-ja-bench v2.0 (8 conjuntos publicos) | CER estricto ponderado | 5,11% | 6,00% |
| asr-ja-bench v2.0, streaming a 0,8 s | CER estricto | 5,55% | 6,00% (offline) |
| asr-ja-noise-bench (SNR 0-30 dB) | CER estricto medio | 5,07% | 6,07% |
| asr-ja-noise-bench (SNR 0 dB) | CER estricto | 6,35% | 8,61% |
| Puntuacion | F1 | 81,2 | 44,8 |
| Throughput (H200, motor rapido) | RTFx | 23.217 | No disponible |

En la comparativa del autor sobre asr-ja-bench v2.0, Haas-ja-v1.5 es el modelo abierto mas preciso evaluado y ocupa el cuarto puesto entre 36 modelos, incluidas APIs comerciales. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K (no aplican a un modelo ASR).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 629,0 M de parametros, la inferencia en precision completa ronda los 2,5 GB de pesos, y menos con cuantizacion (los niveles concretos de GGUF/ONNX no se detallan).
- GPU recomendadas: NVIDIA H200 para maximo throughput (RTFx 23.217); el modelo corre en GPUs NVIDIA con CUDA, Apple Silicon (MPS) y CPUs.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 629 M de parametros es viable en GPUs de consumo con suficiente VRAM, aunque no se especifican modelos concretos en la informacion disponible.
- Opciones de despliegue: libreria NeMo 2.7 con el paquete haas-asr (Python 3.11+), motor de inferencia rapido de Haas-ASR, y builds Core ML, GGUF y ONNX Runtime sin PyTorch.
- Latencia y throughput: streaming con latencia algoritmica de 0,56-1,12 s (0,8 s por defecto); RTFx de 23.217 en una H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | CER estricto (asr-ja-bench v2.0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.5 | 629,0 M | Offline y streaming (5,6 s contexto izquierdo) | 5,11% | Apache 2.0 | Hugging Face, NeMo, Core ML, GGUF, ONNX |
| Haas-ja-v1.0 | No disponible | Offline | 6,00% | Apache 2.0 | Hugging Face |
| Otros modelos abiertos evaluados | No disponible | No disponible | Peores que 5,11% segun el autor | No disponible | No disponible |
| APIs comerciales (36 modelos en la comparativa) | No disponible | No disponible | Haas-ja-v1.5 queda cuarto de 36 | No aplica | No disponible |

No se dispone en la informacion proporcionada de datos concretos de modelos comparables alternativos (nombres, parametros o resultados individuales); solo se indica que Haas-ja-v1.5 es el modelo abierto mas preciso de la comparativa y cuarto entre 36 modelos incluyendo APIs comerciales.

## Limitaciones y advertencias

- Solo soporta japones; no hay capacidades multilingues.
- Riesgo de alucinacion y errores de transcripcion en audio ruidoso o con voces solapadas: incluso en el mejor caso el CER estricto es del 5,11%, y a 0 dB de SNR sube al 6,35%.
- El modo enfoque requiere una grabacion de enrolamiento del hablante; sin ella el modelo funciona sin condicionar y puede confundir hablantes superpuestos.
- La salida `intended` reescribe lo dicho (elimina muletillas y reinicios), lo que puede no ser adecuado para usos forenses o transcripciones literales; para esos casos debe usarse `verbatim`.
- La decodificacion es greedy por lotes; no se documentan opciones de beam search ni de rescoring con modelo de lenguaje externo.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan restricciones adicionales ni condiciones de atribucion en la informacion disponible.
- Los datos de cuantizacion y de requisitos de VRAM concretos no estan disponibles, por lo que el despliegue en hardware limitado requiere validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Modelo anterior (Haas-ja-v1.0): https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Repositorio de codigo (Haas-ASR): https://github.com/third-intelligence/Haas-ASR
- Demo en Hugging Face Space: https://huggingface.co/spaces/third-intelligence/Haas-ja-v1.5
- Nota de lanzamiento (en japones): https://third-intelligence.com/ja/posts/haas-ja-v1-5-release
- Benchmark asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- Benchmark asr-ja-noise-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-noise-bench
- Metricas jacer: https://github.com/third-intelligence/jacer
- ReDimNet2: https://github.com/PalabraAI/redimnet2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Papers referenciados en los tags: arXiv:2305.05084, arXiv:2304.06795, arXiv:2510.26692, arXiv:2603.11841, arXiv:1709.07871, arXiv:1907.01160
