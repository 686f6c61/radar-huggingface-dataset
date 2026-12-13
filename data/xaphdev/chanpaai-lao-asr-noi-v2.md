# xaphdev/chanpaai-lao-asr-noi-v2

## Resumen

chanpaai-lao-asr-noi-v2 es un modelo de reconocimiento automatico del habla (ASR) para lao, desarrollado por Champa AI (XaPH Dev, usuario xaphdev en Hugging Face). Se trata de un modelo pequeno de 19,4 millones de parametros basado en arquitectura Conformer con cabecera CTC, disenado especificamente para ejecutarse en CPU de un ordenador convencional sin necesidad de GPU. El repositorio incluye pesos en formato ONNX (21 MB en int8) y un modelo de ortografia opcional de 30 MB.

El modelo resuelve el problema de la transcripcion de voz en lao, un idioma de bajos recursos con escasa representacion en sistemas ASR comerciales. Se entreno desde cero y posteriormente se ajusto con grabaciones propias del equipo, incluyendo habla coloquial cotidiana, lo que lo hace especialmente util para conversaciones informales. Su relevancia radica en que democratiza el acceso a ASR para lao en hardware modesto, con licencia CC BY 4.0 que permite uso comercial con atribucion.

La ficha se basa unicamente en la informacion disponible en la model card del autor; los datos no publicados se indican explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con cabecera CTC |
| Parametros totales | 19,4 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (archivo ONNX de 21 MB); pesos completos no disponibles |
| Idiomas soportados | lao (laosiano) |
| Licencia | CC BY 4.0 (pesos y modelo de ortografia); codigo Apache 2.0 |
| Formato de pesos | ONNX (ejecutable con onnxruntime) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer (convolucion + transformer) con cabecera de clasificacion CTC para la transcripcion end-to-end de audio a texto. El autor indica que se entreno desde cero y despues se ajusto fino con grabaciones propias, incluyendo habla casual y cotidiana. No se especifican en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente en ASR).

Como innovacion practica destacable, el modelo se distribuye en formato ONNX int8 de solo 21 MB, lo que permite inferencia en CPU sin dependencias de PyTorch (solo onnxruntime, soundfile y numpy). Incluye un modelo de ortografia opcional de 30 MB que se aplica por defecto y mejora la tasa de error de caracteres. El procesamiento de archivos largos se realiza cortando en puntos de silencio, y admite cualquier frecuencia de muestreo.

## Capacidades

- Transcripcion de voz a texto en lao (reconocimiento automatico del habla).
- Ejecucion en CPU sin GPU, con inferencia via ONNX Runtime.
- Modelo de ortografia opcional que corrige la salida del decodificador CTC (activable o desactivable con `--no-lm`).
- Procesamiento de archivos de audio largos mediante segmentacion en puntos de silencio.
- Soporte de cualquier frecuencia de muestreo de entrada.
- Interfaz de linea de comandos (`transcribe.py`) y API de Python (`Transcriber().transcribe_file()`).
- Interfaz web local para grabar o subir audio (`app.py`, puerto 7860).
- Demo en navegador con procesamiento local del audio (el audio permanece en el dispositivo).
- No se documentan capacidades de tool calling, agentes, vision, audio mas alla de ASR, ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y conversaciones informales en lao: el modelo se ajusto con habla casual cotidiana, por lo que es adecuado para reuniones no guionizadas; la segmentacion en silencios permite procesar grabaciones largas.
- Subtitulado de contenido audiovisual en lao: al ejecutarse en CPU y en formato ONNX ligero, puede integrarse en pipelines de postproduccion sin infraestructura GPU.
- Aplicaciones de accesibilidad para hablantes de lao: transcripcion en tiempo casi real en dispositivos modestos, incluyendo portatiles sin GPU dedicada.
- Digitalizacion de archivos de audio historicos o entrevistas: el modelo admite cualquier frecuencia de muestreo y corta en silencios, lo que facilita procesar grabaciones heterogeneas.
- Asistentes de voz y dictado en lao: la API de Python permite integrar la transcripcion en aplicaciones de escritorio o servidores ligeros.
- Investigacion linguistica y creacion de corpus en lao: al ser de codigo abierto con licencia permisiva, sirve para generar transcripciones a escala y anotar datos.
- Prototipado rapido y demos en navegador: la demo web procesa el audio localmente, util para validar casos de uso sin enviar datos a servidores externos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test FLEURS `lo_la` (405 enunciados). La tasa de error de caracteres (CER) es menor cuanto mejor:

| Metrica | Decodificacion greedy (`--no-lm`) | Con modelo de ortografia (por defecto) |
|---|---|---|
| Espacios y puntuacion ignorados | 23,2% | 19,7% |
| Contando espacios | 26,1% | 22,7% |

No se han publicado resultados comparativos con otros modelos ASR para lao en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo esta disenado para inferencia en CPU.
- GPU recomendadas: no necesarias; el autor indica explicitamente que no requiere GPU.
- Cabe en cualquier ordenador convencional: el archivo ONNX int8 ocupa 21 MB y el modelo de ortografia 30 MB.
- Opciones de despliegue: ONNX Runtime (dependencia principal), con scripts `transcribe.py` (CLI), `app.py` (interfaz web local con Gradio) y API de Python. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor menciona que `--no-lm` es la opcion mas rapida.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos ASR comparables para lao en la informacion proporcionada. La model card no incluye comparaciones con alternativas. Por tanto, la comparativa se indica como no disponible.

| Modelo | Parametros | Contexto | CER (FLEURS lo_la) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chanpaai-lao-asr-noi-v2 | 19,4 M | no disponible | 19,7% (con LM) | CC BY 4.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor advierte de mas errores con ruido, voces desconocidas, habla rapida y casual, nombres, numeros y palabras en alfabeto latino.
- El modelo solo soporta lao; no es multilingue.
- No se documentan sesgos especificos, pero al entrenarse con grabaciones propias puede tener sesgo hacia los acentos y condiciones de grabacion del corpus del autor.
- Riesgo de alucinacion: no se documenta explicitamente, pero es inherente a los modelos CTC en audio ruidoso o fuera de dominio; conviene validar las transcripciones en produccion.
- Licencia CC BY 4.0: permite uso comercial siempre que se atribuya ("chanpaai-lao-asr-noi-v2 by Champa AI (XaPH Dev), CC BY 4.0") y se indique si se modifico el modelo. Se entrega sin garantia.
- El codigo se distribuye bajo Apache 2.0; las atribuciones de `ATTRIBUTION.md` deben conservarse al compartir el modelo.
- La demo web y la recogida de datos requieren codigo de invitacion por correo; no es un servicio abierto sin registro.
- No se especifican limites de longitud de audio por segmento ni el contexto maximo del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xaphdev/chanpaai-lao-asr-noi-v2
- Demo en navegador: https://laoasr.champaai.com/try
- Sitio de recogida de datos: https://laoasr.champaai.com
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Contacto del autor: hello@champaai.com
