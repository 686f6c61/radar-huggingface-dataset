# rawanai966/FCPE-pitch-CoreML

## Resumen

FCPE-pitch-CoreML es la conversion a Core ML (`mlpackage`) del estimador de tono fundamental (F0) FCPE (Fast Context-based Pitch Estimation), un modelo de 10,8 millones de parametros empleado habitualmente en pipelines de sintesis y conversion de voz al estilo RVC. Lo publica el usuario rawanai966 y parte del mismo checkpoint `fcpe_c_v001.pt` que su variante en ONNX; los pesos no se han modificado, sin reentrenamiento ni ajuste fino.

El modelo resuelve la extraccion de contorno melodico: recibe una representacion mel ya calculada de forma externa (tamano `(1, T, 128)`, con T flexible entre 32 y 4096) y devuelve un valor de F0 en hercios por cada trama de 10 ms, con 0 para tramas sordas. Su relevancia radica en que permite ejecutar seguimiento de tono en dispositivos Apple con el runtime nativo (iOS 17 / macOS 14 o posterior), una pieza hasta ahora ausente en el ecosistema Core ML para este tipo de modelo.

Conviene advertir desde el principio que el paquete se ha convertido y comprobado estructuralmente, pero nunca se ha ejecutado en Core ML por haberse generado en Linux; las metricas publicadas proceden del grafo PyTorch y del ONNX original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estimador de F0 basado en contexto (FCPE), red neuronal sobre representacion mel |
| Parametros totales | 10,8 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana flexible de T = 32..4096 tramas (valor por defecto 300), 10 ms por trama |
| Tipos de cuantizacion | Float16 (mlprogram, recomendado) e int8 weight-only (variante adicional de 11,0 MB) |
| Idiomas soportados | No disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | Core ML `mlpackage` (mlprogram); origen PyTorch `fcpe_c_v001.pt`, variante ONNX en repo hermano |

## Arquitectura y entrenamiento

Se trata de un modelo de estimacion de pitch que opera sobre 128 bandas mel, con un front end externo obligatorio: 16 kHz, `n_fft` 1024, ventana 1024, hop 160, `fmin` 0, `fmax` 8000 y transformada logaritmica con recorte en 1e-5, transpuesta a formato frames-first. El paquete Core ML comienza en la entrada mel, igual que las versiones ONNX; no incluye el calculo del espectrograma.

El decodificador es un argmax local que normaliza por una suma de saliencia; en este port dicha suma se limita (clamp) y la mascara de confianza se implementa como `select`, de modo que las tramas no sonoras devuelven exactamente 0,0 Hz sin NaN. La conversion se realizo con coremltools 9.0 y torch 2.14.1 sobre Linux, con objetivo mlprogram y pesos en float16. No hay datos disponibles sobre volumen de entrenamiento, composicion del dataset ni uso de tecnicas de ajuste por refuerzo. Segun las mediciones del autor, los pesos float16 presentan un coste mediano de 0,01 centavos en voz y 0,005 centavos en musica frente al modelo PyTorch float32, con decisiones de sonoridad identicas.

## Capacidades

- Estimacion de frecuencia fundamental F0 en hercios por trama de 10 ms.
- Discriminacion entre tramas sonoras y sordas (salida 0 en las no sonoras).
- Procesamiento de audio de voz y de musica, segun las mediciones publicadas por el autor.
- Ventana de entrada flexible (T de 32 a 4096 tramas), lo que permite tanto analisis de fragmentos cortos como secuencias de decenas de segundos.
- Ejecucion en el runtime Core ML de Apple en dispositivos con iOS 17 o macOS 14 en adelante.
- No dispone de soporte de tool calling, agentes, vision, audio generativo multilingue ni modo de razonamiento: es un modelo puramente discriminativo de audio a audio.

## Casos de uso

- Correccion de afinacion en aplicaciones de grabacion para iOS y macOS: el modelo entrega un valor de F0 cada 10 ms, suficiente para mover el pitch de la voz a la nota objetivo en tiempo real usando el runtime nativo de Apple.
- Conversion de voz al estilo RVC en dispositivo: el estimador de F0 alimenta el pipeline de sintesis, evitando enviar el audio a un servidor y aprovechando la cuantizacion float16 con decisiones de sonoridad identicas al modelo original.
- Transcripcion melodica y generacion de partituras aproximadas: la secuencia de F0 por trama se segmenta y cuantiza a notas en aplicaciones de educacion musical.
- Deteccion de vibrato, portamento y desviaciones de afinacion en herramientas de evaluacion vocal de bajo consumo.
- Alineacion de audio para doblaje y karaoke, usando el contorno de pitch como pista complementaria al reconocimiento de voz.
- Analisis de instrumentos monofonicos en aplicaciones de estudio musical para iPhone, con la variante float16 como opcion por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. El autor solo reporta mediciones de coste y precision de cuantizacion sobre el grafo PyTorch y el ONNX:

| Comparacion | Resultado segun el autor |
|---|---|
| Float16 frente a PyTorch float32 | Coste mediano de 0,01 centavos en voz y 0,005 centavos en musica, con decisiones de sonoridad identicas |
| Int8 weight-only frente a float32 | Reduccion a 11,0 MB; coste mediano de 1,0 a 2,6 centavos en voz; 1-5 % de tramas sonoras a mas de 100 centavos de desviacion |
| Latencia en Core ML | No disponible (el paquete nunca se ha ejecutado en Core ML) |
| Precision en Core ML | No disponible (requiere ejecutar `verify_coreml.py` contra `test_vector.npz` en un Mac) |

## Requisitos de hardware

- VRAM o memoria no indicada en la informacion disponible; con 10,8 M de parametros, el modelo float16 ocupa del orden de 21-22 MB y la variante int8 pesa 11,0 MB en disco.
- Dispositivos objetivo: hardware Apple con iOS 17 o macOS 14 o superior (Mac con Apple Silicon, iPhone y iPad compatibles).
- Cabe en dispositivos de consumo de Apple; no hay datos sobre compatibilidad con GPU NVIDIA o despliegue en Linux, ya que Core ML no se ejecuta en Linux.
- Opciones de despliegue: Core ML en Apple; el mismo checkpoint esta disponible en ONNX en `rawanai966/FCPE-pitch-ONNX`, y el codigo original en PyTorch en CNChTu/FCPE.
- Latencia y throughput en Core ML: no disponibles. Cualquier cifra publicada por el autor se midio en el grafo PyTorch o en el archivo ONNX, no en Core ML.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FCPE-pitch-CoreML | 10,8 M | Core ML mlpackage | MIT | Hugging Face, 0 descargas, 0 likes | Conversion no ejecutada; requiere Mac para verificar |
| FCPE-pitch-ONNX (rawanai966) | 10,8 M | ONNX | MIT | Hugging Face | Mismo checkpoint; incluye `nan_to_num` explicito en el decodificador |
| FCPE original (CNChTu) | 10,8 M | PyTorch | MIT | GitHub y paper arXiv:2509.15140 | Implementacion de referencia |
| Otros estimadores de F0 (CREPE, RMVPE) | No disponible en la informacion | No disponible | No disponible | No disponible | No hay datos comparativos en el material proporcionado |

No se han encontrado en la informacion disponible comparativas de precision o latencia frente a CREPE, RMVPE u otros rastreadores de pitch.

## Limitaciones y advertencias

- El paquete no se ha ejecutado nunca: Core ML no funciona en Linux y el autor lo convirtio y verifico solo de forma estructural. Es obligatorio ejecutar `verify_coreml.py` en un Mac contra `test_vector.npz` antes de usarlo en produccion.
- El front end mel no esta incluido; una implementacion incorrecta de los parametros (16 kHz, `n_fft` 1024, ventana 1024, hop 160, 128 bandas, `fmin` 0, `fmax` 8000, log con recorte 1e-5 y transposicion a frames-first) invalida por completo las salidas.
- La variante int8 weight-only degrada la precision: entre el 1 % y el 5 % de las tramas sonoras se desvian mas de 100 centavos. El autor recomienda distribuir float16.
- No hay datos sobre sesgos, robustez frente a ruido, acentos o repertorio musical.
- Riesgo de alucinacion no aplicable en el sentido textual, pero si existe riesgo de estimaciones erroneas de F0 en audio polifonico o con reverberacion, no documentado.
- El repositorio presenta 0 descargas y 0 likes, por lo que no hay validacion externa de la comunidad.
- La licencia MIT permite uso comercial, pero exige conservar el aviso de copyright y la atribucion a CN_ChiTu; el checkpoint se redistribuye bajo ese mismo permiso. Revisar `LICENSE` y `SOURCE.txt`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rawanai966/FCPE-pitch-CoreML
- Variante ONNX: https://huggingface.co/rawanai966/FCPE-pitch-ONNX
- Paper: https://arxiv.org/abs/2509.15140
- Codigo original: https://github.com/CNChTu/FCPE
