# paco89lol/whisper-small-attention-int8

## Resumen

`paco89lol/whisper-small-attention-int8` es una conversión a ONNX con cuantización INT8 del modelo Whisper Small de OpenAI, publicada por el usuario paco89lol en Hugging Face. Whisper es un modelo de reconocimiento automático del habla (ASR) y traducción de voz a texto entrenado con unos 680.000 horas de audio supervisado multilingüe; la variante "small" cuenta con 244 millones de parámetros y una arquitectura encoder-decoder de tipo transformer.

El repositorio ocupa 0,4 GB y se distribuye bajo licencia MIT, lo que facilita su integración en aplicaciones comerciales. La cuantización INT8 reduce el peso y acelera la inferencia en CPU, un escenario habitual para desplegar transcripción en entornos sin GPU. La model card no aporta detalles sobre el proceso de conversión, los parámetros exactos de cuantización ni métricas de evaluación, por lo que buena parte de las especificaciones se indican como no disponibles.

La relevancia de esta ficha radica en que permite evaluar rápidamente si esta conversión concreta es adecuada para un pipeline de transcripción en producción, teniendo en cuenta que se trata de un artefacto sin descargas ni validación comunitaria publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | 244 millones (arquitectura Whisper Small de referencia; no verificado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | INT8 (según el nombre del repositorio) |
| Idiomas soportados | No disponible en la model card (Whisper de referencia soporta multilingüe) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo base es Whisper Small, un transformer encoder-decoder diseñado para ASR. El encoder procesa espectrogramas Mel de audio de 30 segundos y el decoder genera tokens de texto de forma autorregresiva, con tokens especiales para idioma, tarea (transcripción o traducción) y marcas de tiempo. Whisper fue entrenado por OpenAI con 680.000 horas de audio débilmente supervisado, incluyendo datos multilingües y de traducción.

Esta publicación concreta es una conversión a formato ONNX con cuantización INT8, presumiblemente orientada a inferencia en CPU mediante ONNX Runtime. La model card no documenta el método de cuantización (dinámica, estática o QAT), el calibrado utilizado, ni si se cuantizaron solo los pesos de atención ("attention" en el nombre) o el modelo completo. Tampoco se indica si hubo ajuste fino posterior ni qué herramientas se emplearon en la conversión. No hay información sobre el impacto de la cuantización en la precisión (WER) respecto al modelo original en fp32.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) heredado de Whisper.
- Traducción de voz a texto hacia inglés, si se conservan los tokens de tarea del modelo original.
- Detección de idioma y marcas de tiempo, sujeto a que la conversión ONNX las preserve.
- Procesamiento de audio en ventanas de 30 segundos (característica de Whisper).
- Ejecución en CPU mediante ONNX Runtime gracias a la cuantización INT8.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido (no aplica a un modelo ASR).
- Capacidades multilingües: no confirmadas en la model card; dependen de la conversión.

## Casos de uso

- Transcripción de reuniones y llamadas en servidores sin GPU: el formato ONNX INT8 permite ejecutar el modelo en CPU con ONNX Runtime, integrado en servicios backend que reciben audio y devuelven texto.
- Subtitulado automático de vídeo en pipelines de postproducción: Whisper genera marcas de tiempo, útiles para alinear subtítulos, siempre que la conversión las conserve.
- Atención al cliente con transcripción de llamadas: se puede transcribir audio grabado para análisis de calidad o generación de resúmenes posteriores con un LLM.
- Aplicaciones de escritorio o edge con privacidad: al ejecutarse localmente en CPU, el audio no sale del dispositivo, lo que encaja en herramientas de dictado o notas de voz.
- Búsqueda sobre archivos de audio: transcripción por lotes de grabaciones archivadas para indexar contenido y habilitar búsqueda por texto.
- Prototipado rápido de funcionalidades de voz: el tamaño reducido (0,4 GB) y la licencia MIT permiten incorporarlo en pruebas de concepto y demos sin restricciones comerciales.
- Evaluación comparativa de cuantización: útil como punto de partida para medir la degradación de WER de INT8 frente a fp32 en un caso propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, latencia ni comparaciones con el modelo Whisper Small original en fp32.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio pesa 0,4 GB, por lo que la huella en memoria del modelo cuantizado es de ese orden; el pico real depende del runtime y del búfer de audio (no documentado).
- GPU recomendadas: no disponible; al ser ONNX INT8, el objetivo típico es CPU, aunque puede ejecutarse en GPU con ONNX Runtime si se dispone de soporte para las operaciones cuantizadas.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~1-2 GB de memoria libre, aunque el caso de uso principal es CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, etc.); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR ONNX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paco89lol/whisper-small-attention-int8 | 244 M (referencia) | Ventanas de 30 s | ONNX INT8 | MIT | Hugging Face (0 descargas) |
| openai/whisper-small | 244 M | Ventanas de 30 s | PyTorch safetensors | MIT | Hugging Face (oficial) |
| whisper.cpp (small, GGUF) | 244 M | Ventanas de 30 s | GGUF | MIT | Repositorio comunitario |
| faster-whisper (small, CTranslate2) | 244 M | Ventanas de 30 s | CTranslate2 | MIT | Hugging Face / GitHub |

La ventaja de esta conversión es el formato ONNX INT8 para CPU; la alternativa oficial en PyTorch o las conversiones a CTranslate2 y GGUF cuentan con mayor validación comunitaria y métricas publicadas.

## Limitaciones y advertencias

- Artefacto sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de que la conversión funcione correctamente.
- La cuantización INT8 puede degradar el WER respecto al modelo original; no se han publicado métricas que lo cuantifiquen.
- La model card está prácticamente vacía: no se documenta el proceso de conversión, la herramienta usada, el calibrado ni los idiomas preservados.
- Riesgo de alucinación propio de Whisper en audio con ruido, silencios largos o música; conviene aplicar detección de voz (VAD) antes de la inferencia.
- Sesgos heredados del entrenamiento de Whisper en cuanto a acentos, dialectos y calidad de audio.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar que la conversión respete los términos del modelo original (también MIT).
- No se garantiza que las marcas de tiempo y la detección de idioma funcionen tras la conversión ONNX; deben probarse en el caso de uso concreto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/paco89lol/whisper-small-attention-int8
- Modelo original de referencia (OpenAI Whisper Small): https://huggingface.co/openai/whisper-small
- Repositorio de Whisper en GitHub: https://github.com/openai/whisper
- Paper de Whisper (Robust Speech Recognition via Large-Scale Weak Supervision): https://arxiv.org/abs/2212.04356
