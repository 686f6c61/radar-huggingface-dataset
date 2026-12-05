# oblivius/vrc-we-voice-en

## Resumen

vrc-we-voice-en es un modelo de deteccion de palabras clave (keyword spotting) para ingles, derivado del modelo de reconocimiento de voz jonatasgrosman/wav2vec2-large-xlsr-53-english. Lo desarrolla el usuario oblivius y se distribuye en formato ONNX con cuantizacion dinamica int8, lo que reduce el peso del repositorio a 1,0 GB y el modelo principal a 254 MB. El modelo forma parte del ecosistema vrc-WiredExpressions, un sistema de expresiones vocales que dispara frases registradas cuando se detectan en el audio.

Su particularidad es que emplea dos cabezas CTC sobre un unico encoder wav2vec2: una cabeza de letras (33 tokens) y otra de fonemas (43 tokens, 41 fonemas IPA derivados de ARPAbet). Ambas cabezas puntuan cada frase registrada y se fusionan mediante reglas definidas en voice.json, de modo que una frase puede detectarse tanto por su grafia como por su pronunciacion. El encoder convolucional se publica por separado (fx.onnx) porque permanece congelado y es compartido por todos los modelos de la familia vrc-we-voice.

El modelo esta pensado para clientes ligeros que necesitan deteccion de frases en tiempo real con ventanas de 20 ms, no para transcripcion completa. Su licencia Apache 2.0 y su empaquetado ONNX int8 lo hacen desplegable en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer) con dos cabezas CTC (letras y fonemas) sobre un encoder compartido; 16 capas transformer tras poda de las 24 originales |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventanas de audio de 20 ms por frame; el modelo procesa `[batch, samples]` a 16 kHz) |
| Tipos de cuantizacion | int8 dinamica de las MatMuls (model.onnx, g2p-encoder.onnx, g2p-decoder.onnx); salidas en float32 |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (model.onnx, fx.onnx, enc.onnx, g2p-encoder.onnx, g2p-decoder.onnx); tablas en JSON y TSV |

## Arquitectura y entrenamiento

El modelo parte de jonatasgrosman/wav2vec2-large-xlsr-53-english (Apache 2.0), al que se le podan las 8 capas superiores de las 24 originales, conservando las 16 inferiores. Sobre esa base se aplica ajuste fino con CTC sobre letras y, posteriormente, se anade una cabeza de fonemas lineal y se entrenan ambas cabezas junto con el encoder. El encoder convolucional de extraccion de caracteristicas queda congelado durante el ajuste fino, lo que permite publicarlo una sola vez (fx.onnx) y reutilizarlo entre todos los modelos de la familia vrc-we-voice; enc.onnx contiene el resto de la red, de modo que enc.onnx(fx.onnx(x)) equivale a model.onnx(x).

Los datos de entrenamiento suman aproximadamente 3,17 millones de enunciados: Common Voice 19.0 (1.063.238), Multilingual Spoken Words Corpus (1.629.270), LibriSpeech (281.240), AMI Meeting Corpus IHM y SDM (137.497), VoxPopuli transcrito (60.825) y FLEURS train (2.038). Las etiquetas de fonemas se obtienen pasando cada transcripcion por el CMU Pronouncing Dictionary (primera pronunciacion, separador `|` entre palabras); 2.783.931 enunciados disponen de etiqueta de fonemas y el resto solo entrena la cabeza de letras. Se anaden ruido y salas de MUSAN y FSD50K para robustez. La innovacion principal es la fusion de las dos cabezas: cada cabeza aporta su mejor puntuacion en los ultimos 0,6 s, y la frase dispara si la puntuacion fusionada supera -0,732 (una palabra) o -0,566 (varias), con umbrales calibrados para igualar la tasa de falsos positivos de la cabeza de letras sola.

## Capacidades

- Deteccion de palabras y frases clave en audio ingles en tiempo real, con frames de 20 ms.
- Reconocimiento por grafia mediante la cabeza de letras (33 tokens, `<pad>` como blank CTC, `|` como frontera de palabra).
- Reconocimiento por sonido mediante la cabeza de fonemas (41 fonemas IPA, `|` como frontera de palabra).
- Fusion de ambas senales para decidir frases registradas, con reglas de puntuacion definidas en voice.json.
- Soporte de pronunciaciones alternativas mediante lexicon.tsv (126.052 palabras) y pron.tsv (30.000 palabras con variantes de grafia, 6.685 en total).
- Conversion grafema-fonema integrada mediante CharsiuG2P (encoder byT5 tiny int8 y decoder int8) para palabras ausentes de las tablas.
- No soporta tool calling, agentes, vision ni audio mas alla de la deteccion de frases.

## Casos de uso

- Control por voz de escritorio: un cliente ligero carga model.onnx o la pareja fx.onnx + enc.onnx y detecta comandos registrados ("open settings", "send message") en el flujo de microfono, disparando acciones cuando la puntuacion fusionada supera el umbral.
- Asistentes de accesibilidad: personas con movilidad reducida pueden registrar frases cortas y el modelo las detecta con independencia de la pronunciacion exacta gracias a la tabla de pronunciaciones y a la cabeza de fonemas.
- Automatizacion del hogar: deteccion local de frases de activacion en dispositivos con recursos limitados, aprovechando el int8 de 254 MB y la separacion fx/enc para reutilizar el encoder entre varios idiomas de la familia.
- Transcripcion de palabras sueltas en pipelines de anotacion: la cabeza de letras y la de fonemas permiten alinear y verificar palabras clave en corpus de audio sin ejecutar un ASR completo.
- Filtrado de audio en centros de contacto: detectar frases de escalado o palabras sensibles en llamadas grabadas y marcar segmentos para revision humana.
- Investigacion en fonetica computacional: usar phoneme_logits para estudiar la correspondencia entre sonidos y grafias en corpus ingleses, con la tabla pron.tsv como referencia de pronunciacion.
- Prototipado de interfaces de voz en navegador o edge: el formato ONNX y la cuantizacion int8 permiten ejecutar el modelo en ONNX Runtime sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo principal ocupa 254 MB en int8; fx.onnx y enc.onnx juntos equivalen al mismo peso. La VRAM real dependera del tamano del lote y de la longitud de la ventana de audio.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente; A100, H100 o RTX 4090 no son necesarias para este modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con los ficheros model.onnx o fx.onnx + enc.onnx; tambien es posible cargar los pesos en frameworks que acepten ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| oblivius/vrc-we-voice-en | no disponible (16 capas, int8 254 MB) | ventanas de 20 ms | en | apache-2.0 | ONNX int8 |
| jonatasgrosman/wav2vec2-large-xlsr-53-english | no disponible (24 capas) | no disponible | en | apache-2.0 | safetensors / PyTorch |
| Modelos de keyword spotting clasicos (p. ej. basados en CNN o KWS por palabra) | no disponible | no disponible | varios | variable | variable |

La comparacion directa con alternativas de keyword spotting no esta disponible en la informacion proporcionada; el modelo base jonatasgrosman/wav2vec2-large-xlsr-53-english es el referente inmediato, del que este se diferencia por la poda a 16 capas, la cuantizacion int8 y la cabeza de fonemas anadida.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta cobertura multilingue.
- Esta disenado para deteccion de frases registradas, no para transcripcion libre ni para reconocimiento de vocabulario abierto.
- Las frases de menos de cinco letras se deciden solo con la cabeza de letras, lo que puede aumentar falsos positivos en frases muy cortas.
- Las palabras ausentes de lexicon.tsv dependen de la calidad del G2P CharsiuG2P int8, que puede introducir errores de pronunciacion.
- Los umbrales de disparo (-0,732 y -0,566) estan calibrados para igualar la tasa de falsos positivos de la cabeza de letras sola; en dominios de audio muy distintos pueden requerir reajuste.
- Riesgo de alucinacion: como todo modelo CTC, puede emitir secuencias plausibles en audio ambiguo o ruidoso; no se han publicado evaluaciones de robustez fuera de los conjuntos de entrenamiento.
- Sesgos: no se documentan analisis de sesgo por acento, genero o edad; los corpus de entrenamiento (Common Voice, LibriSpeech, AMI, VoxPopuli) tienen distribuciones demograficas y de dominio especificas.
- Licencia Apache 2.0 permite uso comercial, pero los corpus de entrenamiento tienen licencias propias (CC0, CC BY 4.0, BSD-style para CMUdict) que conviene revisar si se redistribuyen datos derivados.
- No se documentan requisitos de atribucion adicionales mas alla de la licencia Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oblivius/vrc-we-voice-en
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-english
- CharsiuG2P: https://github.com/lingjzhu/CharsiuG2P
- Common Voice: https://commonvoice.mozilla.org
- Multilingual Spoken Words Corpus: https://mlcommons.org/datasets/multilingual-spoken-words/
- FLEURS: https://huggingface.co/datasets/google/fleurs
- LibriSpeech: https://www.openslr.org/12
- AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- VoxPopuli: https://github.com/facebookresearch/voxpopuli
- CMU Pronouncing Dictionary: https://github.com/cmusphinx/cmudict
- MUSAN: https://www.openslr.org/17/
- FSD50K: https://zenodo.org/records/4060432
