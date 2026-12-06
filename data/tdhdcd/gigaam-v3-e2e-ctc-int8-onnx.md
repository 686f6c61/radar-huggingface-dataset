# Tdhdcd/gigaam-v3-e2e-ctc-int8-onnx

## Resumen

GigaAM v3 e2e CTC int8 ONNX es una conversión a formato ONNX del modelo de reconocimiento automático de voz (ASR) GigaAM v3 e2e CTC, desarrollado originalmente por el equipo de Sber (Salute Developers) para el idioma ruso. Esta variante concreta, publicada por el usuario Tdhdcd en Hugging Face, empaqueta el checkpoint oficial en un único archivo ONNX con pesos cuantizados a int8, además de ofrecer versiones fp16 en ONNX y TFLite (LiteRT) pensadas para despliegue en WebGPU y en GPU de dispositivos Android.

El modelo resuelve la transcripción de voz a texto en ruso con puntuación, mayúsculas y dígitos ya presentes en la salida, sin necesidad de un modelo de post-procesado adicional. Internamente emplea un decodificador CTC con vocabulario SentencePiece y extracción de features log-mel integrada en el propio grafo, de modo que la entrada es audio PCM a 16 kHz y la salida son log-probabilidades CTC por fotograma.

Su relevancia actual radica en que permite ejecutar un ASR ruso de calidad en entornos de borde o navegador: el archivo int8 ocupa unos 320 MB y el fp16 unos 446 MB, lo que facilita el despliegue en aplicaciones web con WebGPU, dispositivos Android mediante LiteRT o servicios ligeros con ONNX Runtime, sin depender de infraestructura GPU de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para ASR con decodificacion CTC (GigaAM v3 e2e); detalles internos del encoder no disponibles en la informacion proporcionada |
| Parametros totales | no disponible (el archivo int8 pesa 320 544 088 bytes) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada de audio de hasta 25 s por frase (16 kHz, `[1, T]`); la variante TFLite para Android acepta exactamente 20 s `[1, 2000, 160]` |
| Tipos de cuantizacion | int8 (excepto la multiplicacion por filtros mel, que se mantiene en mayor precision); variante fp16 para WebGPU |
| Idiomas soportados | ruso (ru) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`gigaam-v3-e2e-ctc-int8.onnx`, `gigaam-v3-e2e-ctc-fp16.onnx`); TFLite/LiteRT (`gigaam-v3-e2e-ctc-fp16.tflite`) |

## Arquitectura y entrenamiento

La informacion disponible describe el artefacto de despliegue, no el proceso de entrenamiento. Se trata de GigaAM v3 e2e CTC, un modelo de reconocimiento de voz en ruso construido a partir del checkpoint oficial del repositorio salute-developers/GigaAM y exportado a un unico grafo ONNX. La extraccion de caracteristicas log-mel esta integrada en el modelo, por lo que la entrada es directamente audio float a 16 kHz con forma `[1, T]` y la salida es una matriz de log-probabilidades CTC `[1, fotogramas, clases]`. El vocabulario se almacena como metadatos en formato JSON (piezas SentencePiece), junto con `blank_id` y `sample_rate`.

El decodificado previsto es CTC voraz: se colapsan repeticiones consecutivas, se descartan el simbolo vacio y `<unk>` (id 0) y el prefijo `▁` se interpreta como espacio. La cuantizacion int8 se aplica a los pesos salvo en la multiplicacion por los filtros mel, que se conserva en mayor precision porque, segun el autor, comprimirla tambien produce salidas incorrectas. La variante fp16 para WebGPU mantiene el calculo de features y de longitudes en fp32 y solo el encoder en fp16. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en ruso con puntuacion, mayusculas y digitos incluidos directamente en la salida.
- Procesamiento de frases de hasta 25 segundos por inferencia en la version ONNX.
- Extraccion de features log-mel integrada: no requiere un frontend de audio externo.
- Decodificacion CTC voraz con vocabulario SentencePiece embebido como metadatos.
- Despliegue en navegador mediante WebGPU con la variante fp16 ONNX.
- Despliegue en GPU de dispositivos Android mediante LiteRT/TFLite con la variante fp16 y ventana fija de 20 s.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones y notas de voz en ruso: el modelo procesa frases de hasta 25 s con puntuacion y mayusculas ya incluidas, lo que reduce el post-procesado en aplicaciones de dictado o actas.
- Subtitulado de contenido audiovisual en ruso: integrado en un pipeline que segmenta el audio en fragmentos de menos de 25 s y ejecuta inferencia ONNX en CPU o GPU, generando subtitulos con formato correcto.
- Asistentes de voz en navegador: la variante fp16 ONNX para WebGPU permite ejecutar el reconocimiento en el cliente sin enviar audio a servidores, útil para aplicaciones de privacidad sensible.
- Aplicaciones moviles Android con reconocimiento offline: el archivo TFLite de 443 MB y ventana fija de 20 s encaja en un flujo de captura por turnos con LiteRT y aceleracion por GPU del dispositivo.
- Indexacion y busqueda de archivos de audio en ruso: transcripcion por lotes con ONNX Runtime para generar texto buscable en archivos de llamadas, podcasts o archivos historicos.
- Sistemas de atencion al cliente con transcripcion en tiempo casi real: el modelo int8 de 320 MB puede servirse en CPU con baja huella de memoria para transcribir interacciones y alimentar analitica posterior.
- Prototipado e investigacion en ASR ruso: al ser un unico archivo ONNX con metadatos de vocabulario, facilita la experimentacion y la comparacion de decodificadores CTC sin dependencias del framework original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo int8 ocupa 320 MB y el fp16 446 MB en disco; el consumo en memoria durante la inferencia depende del runtime y de la longitud de audio, pero cabe holgadamente en GPUs de consumo con 4 GB o mas.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime o WebGPU; para la variante TFLite, GPU integradas en dispositivos Android compatibles con LiteRT. No se especifican modelos concretos como A100 o H100 en la informacion disponible.
- Cabe en GPU de consumo: si, incluidas GTX/RTX de gama media y GPUs integradas, dado el tamano reducido de los pesos.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, WebGPU), LiteRT/TFLite en Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM v3 e2e CTC int8 ONNX (esta ficha) | no disponible (320 MB int8) | hasta 25 s por frase | ruso | no disponible | ONNX, TFLite |
| Whisper large-v3 (OpenAI) | 1550 M | 30 s por ventana | multilingue | MIT | safetensors, GGUF, ONNX |
| Whisper small (OpenAI) | 244 M | 30 s por ventana | multilingue | MIT | safetensors, GGUF, ONNX |
| Vosk modelos rusos | variable | variable | ruso y otros | Apache 2.0 (tipicamente) | Kaldi, ONNX |

La comparacion con Whisper es orientativa: Whisper es multilingue y de proposito general, mientras que GigaAM v3 esta especializado en ruso y ofrece puntuacion nativa. No se dispone de datos de benchmarks que permitan comparar calidad entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ruso; no se documenta capacidad multilingue.
- La ventana de audio esta limitada a 25 s por frase en ONNX y a 20 s fijos en la variante TFLite, lo que exige segmentacion previa para audio largo.
- La cuantizacion int8 excluye la multiplicacion por filtros mel; alterar esa parte degrada la salida a ruido, segun el autor.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial; conviene verificar la licencia del modelo original GigaAM antes de desplegarlo en produccion.
- Riesgo de alucinacion y errores en audio con ruido, acentos marcados o vocabulario tecnico no cubierto por el vocabulario SentencePiece; no se documentan tasas de error.
- El decodificado debe implementarse manualmente (CTC voraz con colapso de repeticiones y gestion de `<unk>`), lo que introduce dependencia del codigo del integrador.
- El repositorio tiene pocas descargas y ningun like, y el autor no es el desarrollador original del modelo, por lo que la trazabilidad del checkpoint convertido debe verificarse contra el repositorio oficial.
- No se documentan sesgos especificos ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/Tdhdcd/gigaam-v3-e2e-ctc-int8-onnx
- Repositorio oficial de GigaAM: https://github.com/salute-developers/GigaAM
