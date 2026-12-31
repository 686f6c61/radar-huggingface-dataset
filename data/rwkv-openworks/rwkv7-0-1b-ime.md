# RWKV-OpenWorks/RWKV7-0.1B-IME

## Resumen

RWKV7-0.1B-IME es un modelo de lenguaje de aproximadamente 106 millones de parametros, publicado por RWKV-OpenWorks, especializado en entrada de texto predictiva para metodos de entrada (IME) bilingues chino-ingles en dispositivos. Se trata de un ajuste fino del modelo base BlinkDL/rwkv7-g1, orientado a tareas de conversion de pinyin a texto, recuperacion de errores tipograficos y prediccion contextual de la siguiente palabra.

El modelo emplea la arquitectura RWKV-7, una red neuronal recurrente lineal (linear RNN) con estado recurrente de coste constante O(1) y sin crecimiento de la cache KV. Esta propiedad lo hace especialmente adecuado para inferencia en el borde (edge AI), ya que el uso de memoria no crece con la longitud de la secuencia. El modelo se distribuye en formato GGUF cuantizado Q8_0 con un tamano en disco de 121,30 MiB y un consumo de RAM en tiempo de ejecucion inferior a 155 MiB.

Su relevancia actual radica en que forma parte de Rwcitx, un IME de Android totalmente offline, sin permisos de red, construido sobre Fcitx5 y LibIME, lo que garantiza la privacidad del usuario en la escritura. Ademas, se publican los pesos en BF16 para continuar el entrenamiento o evaluar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (pure linear RNN, estado recurrente O(1), sin cache KV) |
| Parametros totales | ~106M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha (el checkpoint base se referencia como ctx8192) |
| Tipos de cuantizacion | Q8_0 (GGUF on-device); BF16 (checkpoint PyTorch .pth) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, .pth (BF16 PyTorch) |

## Arquitectura y entrenamiento

El modelo se basa en RWKV-7, un linear RNN con 12 capas (L = 12), dimension oculta de 768 (C = 768) y 12 cabezas con head_size de 64. Emplea un vocabulario compacto de 16.384 tokens (b_rwkv_ime_vocab_16384.txt), tokenizado con un Trie sobre bytes UTF-8, caracteres CJK y subpalabras en ingles/dedicadas a IA. El estado recurrente es de coste constante O(1), lo que permite inferencia sin crecimiento de memoria con la longitud de la secuencia.

Los pesos incluidos en el repositorio (version v4, correspondiente a Rwcitx v1.2) se han afinado con todos los parametros mediante fine-tuning WSD sobre 4 GPU RTX 4090 D usando rwkv_lightning_cuda (rwkv_full_tune_dp). El modelo cubre pinyin de 26 teclas, recuperacion de errores tipograficos por teclas adyacentes o difusas, terminologia bilingue de IA/desarrollo (RWKV, CUDA, GGUF, Transformer, 微调, 算子) e integracion de pinyin de 9 teclas (T9) via reenvio de lattice de LibIME. No se indica informacion sobre el dataset de entrenamiento, numero de tokens ni uso de RLHF/DPO en la card.

## Capacidades

- Generacion de texto para conversion pinyin-a-texto (26 teclas y T9 de 9 teclas).
- Completado de prefijos y prediccion contextual de la siguiente palabra.
- Recuperacion de errores tipograficos por teclas adyacentes o difusas (fuzzy/adjacent-key typo recovery).
- Procesamiento bilingue chino-ingles, con terminologia especifica de IA e ingenieria de software.
- Inferencia offline en el dispositivo con estado recurrente de tamano fijo (sin cache KV).
- Compatible con la canalizacion de prompts segmentados de un solo turno (Ctx / Key / Out y Ctx / Next).

## Casos de uso

- Teclado IME en Android: el modelo impulsa la conversion pinyin-a-caracter chino directamente en el dispositivo con un consumo inferior a 155 MiB de RAM, sin necesidad de conexion a internet ni permisos de red.
- Escritura privada y sensible: al ejecutarse 100% offline con cero permisos de INTERNET, resulta apto para aplicaciones donde no es aceptable enviar el texto del usuario a servidores externos.
- Completado de frases en introduccion de texto: la prediccion contextual de la siguiente palabra permite sugerir el termino siguiente tras un texto ya confirmado.
- Recuperacion de erratas en escritura rapida: el modelo tolera pulsaciones adyacentes o errores difusos en pinyin de 26 teclas, correccion util en dispositivos tactiles pequenos.
- Escritura tecnica bilingue: gracias al vocabulario de terminos de IA e ingenieria (RWKV, CUDA, GGUF, Transformer, 微调, 算子), el modelo puede ayudar a redactar texto tecnico mixto chino-ingles.
- Integracion de pinyin T9: el modelo se integra con LibIME mediante reenvio de lattice para teclados de 9 teclas, ampliando el alcance a usuarios de teclados reducidos.
- Formacion de teclados IME personalizados: la disponibilidad de los pesos BF16 en .pth permite continuar el entrenamiento o ajustar el modelo para nuevos idiomas o dominios.
- Evaluacion de RWKV en el borde: por su tamano y su estado recurrente O(1), es un caso de estudio para medir el rendimiento de linear RNNs en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo Q8_0 GGUF ocupa 121,30 MiB en disco y el runtime se mantiene por debajo de 155 MiB de RAM; el checkpoint BF16 .pth ocupa 220,56 MiB.
- GPU recomendadas: no se indican requisitos de GPU para inferencia; el modelo esta disenado para ejecutarse en el dispositivo (Android arm64-v8a). Para el fine-tuning completo se emplearon 4 x RTX 4090 D.
- Cabe en GPU de consumo: si; con ~0,15 GB de RAM el modelo es compatible con practicamente cualquier GPU de consumo o incluso CPU.
- Opciones de despliegue: GGUF integrado en Rwcitx (Android, v1.2, arm64-v8a), Fcitx5 + LibIME; para reentrenamiento, rwkv_lightning_cuda. No se indican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se proporcionan modelos comparables directos en la informacion disponible. Respecto a su modelo base, BlinkDL/rwkv7-g1, este ajuste mantiene la arquitectura RWKV-7 ~106M, usa un vocabulario compacto de 16.384 tokens y una cuantizacion Q8_0 para despliegue en Android; no se dispone de datos comparativos de rendimiento frente al modelo base ni a otras alternativas IME.

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| RWKV7-0.1B-IME | ~106M | no disponible | apache-2.0 | GGUF Q8_0 en Android (Rwcitx) |
| BlinkDL/rwkv7-g1 | no disponible | checkpoint ctx8192 | no disponible | base sin ajuste IME |
| Alternativas IME | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- En la version v4, las palabras chinas de varios caracteres del vocabulario de 16K se descomponen en tokens de caracter unico; la decodificacion libre sin restricciones puede sobrecorregir silabas poco frecuentes hacia frases de alta frecuencia.
- Existe riesgo de bucles de repeticion de la siguiente palabra en ventanas cortas si se pulsa repetidamente tras completar una clausula.
- El alcance linguistico se limita a chino e ingles (zh, en); no se indica soporte para otros idiomas.
- No se facilitan datos sobre sesgos, tasas de alucinacion ni evaluaciones cuantitativas de calidad en la informacion disponible.
- La licencia es apache-2.0, lo que permite uso comercial segun los terminos de dicha licencia; se recomienda verificar la compatibilidad de las dependencias (Fcitx5, LibIME) en produccion.
- La integracion requiere los archivos de vocabulario y los diccionarios de runtime (rwcitx_usr_runtime_v1.2.tar.gz); el modelo no funciona aislado sin el vocabulario emparejado.
- El modelo esta orientado a tareas IME; no se ha disenado ni evaluado como modelo generalista de generacion o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/RWKV-OpenWorks/RWKV7-0.1B-IME
- Repositorio Rwcitx (Android IME): https://github.com/w1c2j3/Rwcitx
- Release APK Rwcitx v1.2 (arm64-v8a): https://github.com/w1c2j3/Rwcitx/releases/tag/v1.2
- Motor de entrenamiento rwkv_lightning_cuda: https://github.com/w1c2j3/rwkv_lightning_cuda
- Modelo base BlinkDL/rwkv7-g1: https://huggingface.co/BlinkDL/rwkv7-g1
