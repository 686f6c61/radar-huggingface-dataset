# sasha-denisov/inflect-nano-v2-litert

## Resumen

Inflect-Nano-v2 LiteRT es una exportación al formato LiteRT (`.tflite`) del modelo de síntesis de voz Inflect-Nano-v2, desarrollado originalmente por el usuario owensong y convertido por sasha-denisov. El modelo original es un sistema de text-to-speech (TTS) en inglés de tamano reducido que sigue una arquitectura de dos etapas: un codificador de texto que transforma identificadores de tokens en una distribución acústica y log-duraciones, y un decodificador que expande esa distribución junto con ruido para generar una forma de onda a 24 kHz.

La relevancia de esta exportación radica en que permite ejecutar TTS en dispositivos de borde sin dependencias de PyTorch ni de ONNX Runtime. El paquete incluye dos conjuntos de grafos: uno de longitud variable para CPU (con formas dinámicas) y otro de longitud fija optimizado para delegados GPU, con variantes de contexto de 64, 128, 256 y 512 tokens y un decodificador de 320 frames. Los pesos se almacenan en fp16, con la tabla de embeddings en fp32 por limitaciones del delegado GPU de LiteRT.

El modelo base es de dominio público bajo licencia Apache-2.0 y no se ha reentrenado: la conversión solo altera el formato, la precisión de almacenamiento y la forma estática de los grafos. El frontend de texto (fonemizador espeak-ng, GPL-3.0) no se incluye en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS de dos etapas: codificador de texto + decodificador de forma de onda (basado en Inflect-Nano-v2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Hasta 512 tokens de entrada en el codificador de longitud fija; longitud variable en la variante CPU |
| Tipos de cuantizacion | fp32 (variante CPU), fp16 con embeddings fp32 (variantes GPU) |
| Idiomas soportados | Ingles (frontend espeak-ng, no incluido) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (LiteRT) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno de dos etapas heredado del modelo base Inflect-Nano-v2. La primera etapa es un codificador de texto que recibe identificadores de tokens y produce una distribución acústica (`m_p`, `logs_p`) junto con log-duraciones (`logw`). La segunda etapa es un decodificador que toma la distribución expandida por duración junto con ruido y genera una forma de onda de 24 kHz. El decodificador emplea convoluciones transpuestas cuyo tamano de salida se calcula en tiempo de ejecución en las variantes dinámicas, lo que impide su ejecución en delegados GPU de LiteRT.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta exportación no los detalla. La innovación técnica destacable es la exportación a LiteRT con dos modos: grafos de forma dinámica para CPU (con redimensionado de tensores en cada llamada) y grafos de forma fija para GPU, donde se ha verificado que todas las operaciones de todos los ficheros se ejecutan en el delegado GPU en macOS Metal con LiteRT 2.4.1. El decodificador de longitud fija procesa los frames en bloques de 256 con 32 frames de contexto real a cada lado, manteniendo las 256 × 256 muestras del centro de cada bloque; con 32 frames de contexto la correlación con una decodificación completa es 1.000000, mientras que con 16 frames baja a 0.99.

## Capacidades

- Sintesis de voz en ingles a partir de texto (previo fonemizado con espeak-ng, no incluido).
- Generacion de forma de onda a 24 kHz.
- Ejecucion en CPU con grafos de longitud variable y en GPU con grafos de longitud fija.
- Soporte de delegado GPU en LiteRT para todas las operaciones de los grafos de longitud fija (verificado en macOS Metal).
- Despliegue en dispositivos de borde, incluida Raspberry Pi (segun las etiquetas del repositorio).
- Integracion con el paquete Flutter `flutter_edge_ai_speech`, que ejecuta el par de longitud variable en CPU y el conjunto de longitud fija en GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada.

## Casos de uso

- Lectura por voz en aplicaciones moviles y de escritorio: el modelo puede sintetizar frases de 11 a 193 tokens con latencias de decodificador de 12 a 23 ms en GPU (macOS Metal, precision fp32) y de 29 a 285 ms en CPU, adecuado para interfaces conversacionales ligeras.
- Asistentes de voz en dispositivos de borde: la variante de longitud fija permite ejecutar el grafo completo en el delegado GPU de LiteRT, lo que posibilita TTS local en dispositivos con recursos limitados sin conexion a la nube.
- Robotica conversacional: el ejemplo reachy-voice-robot de LiteRT incluye un runner de referencia en CPU (`say.py` + frontend) que demuestra la integracion del modelo en un robot de voz.
- Aplicaciones Flutter multiplataforma: mediante `flutter_edge_ai_speech`, se puede ofrecer TTS en CPU o GPU segun el dispositivo, con la variante de longitud variable para frases de cualquier longitud.
- Sistemas de accesibilidad: lectura de contenido textual en pantalla para usuarios con discapacidad visual, con generacion local a 24 kHz y sin dependencias de red.
- Prototipado de pipelines TTS en investigacion: la separacion en codificador y decodificador, junto con los scripts de exportacion en `export/`, permite experimentar con variantes de precision y formas estaticas sin reentrenar el modelo.
- Integracion en entornos con requisitos de privacidad: al ejecutarse en el dispositivo, el texto no sale del sistema, lo que resulta adecuado para aplicaciones sanitarias o financieras.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de latencia y correlacion con PyTorch, no benchmarks estandar de TTS (MOS, WER, etc.).

| Medicion | Valor |
|---|---|
| Decodificador fp16 longitud variable, CPU (por frase) | 29–285 ms |
| Decodificador fp16 longitud fija, GPU con precision fp32 (por frase) | 12–23 ms |
| Correlacion forma de onda vs PyTorch, CPU longitud variable | ≥ 0.99983 |
| Correlacion forma de onda vs PyTorch, GPU longitud fija (fp32) | ≥ 0.99974 |
| Correlacion decodificador fp16 vs PyTorch (solo decodificador) | ≥ 0.9998 |
| Correlacion extremo a extremo, codificador fp16 vs PyTorch | 0.9985–0.9997 |
| Correlacion entre los dos conjuntos fp16 | 0.9987–0.9999 |
| Correlacion decodificador GPU con computo fp16 | 0.996–0.9998 (deriva respecto a CPU) |
| Correlacion decodificador GPU con computo fp32 | 1.00000 |

No se han publicado resultados de benchmarks estandar (MOS, MCD, WER) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los ficheros son de 1.8 a 6.5 MB, por lo que la huella de memoria es minima.
- GPU recomendadas: cualquier GPU compatible con el delegado GPU de LiteRT; verificado en Apple silicon con Metal.
- Cabe en GPU de consumo: si, dado el tamano reducido de los grafos (maximo 6.5 MB).
- Cabe en dispositivos de borde: si, incluida Raspberry Pi segun las etiquetas del repositorio.
- Opciones de despliegue: LiteRT (interprete TFLite), delegado GPU de LiteRT, paquete Flutter `flutter_edge_ai_speech`, runner de referencia `say.py` del ejemplo reachy-voice-robot.
- Latencia: 12–23 ms por frase en GPU (macOS Metal, fp32) y 29–285 ms en CPU para frases de 11 a 193 tokens.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inflect-Nano-v2 LiteRT (este) | no disponible | 512 tokens (fijo) / variable (CPU) | TFLite | Apache-2.0 | Hugging Face |
| Inflect-Nano-v2 (upstream) | no disponible | no disponible | PyTorch, ONNX | Apache-2.0 | Hugging Face |
| Alternativas TTS de borde | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el frontend de texto (espeak-ng, GPL-3.0) no se incluye en el repositorio y debe obtenerse por separado.
- Los grafos de longitud variable usan formas dinamicas y no pueden ejecutarse en el delegado GPU de LiteRT; solo la variante de longitud fija lo permite.
- En GPU, la compilacion con precision fp16 introduce deriva en la forma de onda (correlacion 0.996–0.9998 frente a CPU); se recomienda compilar con precision fp32 para obtener correlacion 1.00000.
- La tabla de embeddings se mantiene en fp32 porque el delegado GPU de LiteRT rechaza la busqueda de embeddings en una tabla fp16 dequantizada.
- El decodificador de longitud fija requiere procesar los frames en bloques de 256 con 32 frames de contexto; con 16 frames de contexto la correlacion baja a 0.99.
- La model card corrige una version anterior que afirmaba que los grafos eran estaticos y bit-exactos; la version actual reconoce que los ficheros de longitud variable son dinamicos y que los fp16 no son bit-exactos.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la sintesis puede presentar artefactos acusticos no documentados.
- Sesgos: no se documentan sesgos especificos en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el frontend espeak-ng es GPL-3.0 y su inclusion en un producto puede imponer obligaciones de licencia.
- No se han publicado benchmarks estandar de calidad de sintesis (MOS, WER), por lo que la evaluacion subjetiva queda pendiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sasha-denisov/inflect-nano-v2-litert
- Modelo base: https://huggingface.co/owensong/Inflect-Nano-v2
- Ejemplo reachy-voice-robot de LiteRT: https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert_lm/reachy-voice-robot
- Paquete Flutter `flutter_edge_ai_speech`: https://pub.dev/packages/flutter_edge_ai_speech
