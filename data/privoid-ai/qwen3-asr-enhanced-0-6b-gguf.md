# Privoid-ai/Qwen3-ASR-Enhanced-0.6B-GGUF

## Resumen

Qwen3-ASR-Enhanced-0.6B-GGUF es la distribucion en formato GGUF para llama.cpp de Qwen3-ASR-Enhanced-0.6B, un modelo de reconocimiento automatico del habla (ASR) de 0,6B de parametros afinado por Privoid sobre el modelo base hynt/Qwen3-ASR-Enhanced-0.6B, que a su vez deriva de Qwen3-ASR-0.6B. Resuelve la transcripcion de voz a texto multilingue (30 idiomas) de forma totalmente local, sin envio de audio a servicios en la nube.

Su rasgo diferencial es la supresion de alucinaciones en silencio: la model card reporta que, en 180 clips sin voz y con el idioma fijado manualmente, el modelo base escribe texto en el 90 % de los casos (casi siempre la palabra "The"), mientras que esta version lo hace en el 0,6 % con BF16 y Q8_0. Con deteccion automatica de idioma, el modelo base alucina en el 2,2 % de esos clips y esta version en el 0,0 %.

La relevancia practica del repositorio es que empaqueta el modelo y su componente de audio (mmproj) en ficheros GGUF entre 611 MB (Q4_K_M) y 1577 MB (BF16), ejecutables con llama-server en CPU o GPU de consumo, con una API HTTP compatible con el endpoint `/v1/audio/transcriptions`. Las instrucciones de la model card indican que requiere llama.cpp b13833 o posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de audio a texto (Qwen3-ASR; detalles internos de capas y dimensiones no disponibles) |
| Parametros totales | 596.049.920 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 30 idiomas, entre ellos vi, en, zh, ja, ko, th, id, hi, ar, ru, es, fr, de, pt, it y tr |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) con fichero auxiliar mmproj para la parte de audio |

## Arquitectura y entrenamiento

El modelo base es Qwen3-ASR-0.6B, un sistema ASR de 596 millones de parametros publicado en la familia Qwen3; sobre el se aplico un ajuste fino adicional que da lugar a hynt/Qwen3-ASR-Enhanced-0.6B, y esta variante es unicamente su conversion y cuantizacion a GGUF. Para funcionar en llama.cpp el repositorio incluye dos artefactos: los pesos del modelo y una parte de audio (mmproj) que se descargan conjuntamente con el flag `-hf`.

Los detalles sobre composicion del dataset de entrenamiento, numero de tokens, preprocesado de audio y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada. El unico dato tecnico de entrenamiento indirecto es el comportamiento medido frente a silencio: la model card indica que la diferencia con el modelo original es maxima cuando se fija el idioma manualmente, y que el ajuste parece orientado a penalizar la generacion de texto en tramos sin habla. No se documenta en el repositorio el metodo concreto empleado (por ejemplo, datos negativos de silencio o una cabeza de deteccion de voz).

## Capacidades

- Transcripcion de voz a texto en 30 idiomas, con deteccion automatica del idioma o seleccion manual mediante el parametro `language`.
- Supresion de transcripciones alucinadas en silencio y en ruido: 0,0 % de clips sin voz con texto generado con deteccion de idioma, y 0,6 % con el idioma fijado en ingles (BF16 y Q8_0).
- Procesamiento completamente local y sin conexion, orientado a privacidad on-device.
- Servidor HTTP compatible con el formato de la API de transcripciones de OpenAI: endpoint `/v1/audio/transcriptions` con multipart, `language` y `temperature`.
- Entrada de audio en WAV y MP3, segun la documentacion del repositorio.
- Modos de dictado y transcripcion de reuniones o entrevistas con pausas largas.
- Compatibilidad con los clientes oficiales de llama.cpp (`llama-server`) y consumo desde Python con `requests` y desde Node.js 22+ con `fetch` y `FormData` sin dependencias externas.
- Capacidad de tool calling, agentes o razonamiento multi-paso: no aplicable; es un modelo de transcripcion, no de chat.

## Casos de uso

- Dictado por voz en escritorio: el modelo convierte audio capturado por microfono en texto sin salir del equipo; su comportamiento en silencio (0,6 % de inserciones falsas con idioma fijado frente al 90 % del modelo base) evita que aparezca texto espurio en las pausas del usuario.
- Transcripcion de reuniones y entrevistas: el fichero GGUF, con 611-854 MB, cabe en cualquier portatil y puede transcribir sesiones con pausas largas; las pausas no generan texto inventado, lo que reduce el trabajo de limpieza posterior.
- Subtitulado y archivo de contenido audiovisual: ejecutando `llama-server -hf Privoid-ai/Qwen3-ASR-Enhanced-0.6B-GGUF:Q8_0`, cualquier script puede enviar WAV o MP3 a `/v1/audio/transcriptions` y obtener el texto por lotes, sin depender de APIs de pago.
- Aplicaciones sanitarias o legales con requisito de confidencialidad: al no requerir envio a la nube, el audio de pacientes, clientes o testigos permanece en la infraestructura de la organizacion; la licencia Apache-2.0 permite uso comercial.
- Servicios de atencion al cliente con voz: el endpoint compatible con la API de transcripciones permite sustituir directamente un cliente que ya llame a un ASR en la nube por un servidor local en el puerto 8099, reduciendo coste por minuto de audio.
- Transcripcion multilingue en puntos de atencion: con 30 idiomas (incluidos es, fr, de, pt, it, tr, ar, hi, ja, ko, zh, vi) y seleccion manual de idioma desde el cliente, sirve para contenidos de formacion o atencion a publico diverso en un unico modelo de 0,6B.
- Integracion en pipelines de datos sin GPU: con las cuantizaciones Q4_K_M (611 MB) o Q5_K_M (659 MB), el modelo se ejecuta en CPU; la model card muestra una degradacion de error de palabra de 7,3 % (BF16) a 7,8 % (Q4_K_M), lo que permite procesar grandes volumenes en servidores economicos.
- Prototipado de funcionalidades de voz en aplicaciones web o Electron: el cliente JavaScript sin dependencias y la API HTTP local simplifican el desarrollo de demos de caso de uso como notas de voz o formularios hablados.

## Benchmarks y rendimiento

La model card publica tasas de error de palabra (WER) sobre 400 clips de voz y porcentaje de texto inventado sobre 180 clips sin habla:

| Version | WER global | Aleman | Ingles | Espanol | Vietnamita | Texto inventado (idioma detectado) | Texto inventado (fijado a ingles) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 7,3 % | 6,7 % | 6,6 % | 5,6 % | 9,7 % | 0,0 % | 0,6 % |
| Q8_0 | 7,3 % | 6,9 % | 6,5 % | 5,7 % | 9,5 % | 0,0 % | 0,6 % |
| Q6_K | 7,4 % | 7,1 % | 7,0 % | 5,3 % | 9,5 % | 0,0 % | 0,6 % |
| Q5_K_M | 7,3 % | 6,6 % | 6,9 % | 5,9 % | 9,3 % | 0,0 % | 0,0 % |
| Q4_K_M | 7,8 % | 7,5 % | 6,4 % | 6,4 % | 10,3 % | 0,6 % | 0,6 % |
| Qwen3-ASR-0.6B original (Q8_0) | 7,4 % | 6,3 % | 5,8 % | 5,6 % | 10,9 % | 2,2 % | 90,0 % |
| Modelo original en PyTorch | 9,8 % | 6,9 % | 15,3 % | 7,5 % | 9,4 % | 0,0 % | 1,1 % |

En todos los casos, menor es mejor. La cuantizacion apenas degrada el WER: Q4_K_M sube un 0,5 puntos porcentuales sobre BF16 (7,8 % frente a 7,3 %). Frente al Qwen3-ASR-0.6B original, esta version mejora la tasa de alucinacion con el idioma fijado de 90,0 % a 0,6 %, a costa de un ligero empeoramiento del WER en ingles (6,5 % frente a 5,8 % en Q8_0) y en aleman (6,9 % frente a 6,3 %).

No se han publicado resultados de benchmarks en la informacion disponible para conjuntos estandarizados tipo LibriSpeech, Common Voice, FLEURS, MMLU o HumanEval.

## Requisitos de hardware

- VRAM y memoria: el tamano total incluye el modelo y la parte de audio (mmproj). Q4_K_M 611 MB, Q5_K_M 659 MB, Q6_K 710 MB, Q8_0 854 MB y BF16 1577 MB. La VRAM o RAM necesaria para inferencia sera ligeramente superior al tamano del fichero por el contexto de audio en proceso; no se publica un valor exacto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre puede cargar las versiones cuantizadas; para aceleracion practica se recomiendan RTX 3060, RTX 4060, RTX 4070/4080, RTX 4090, A100 o H100, aunque tambien funciona en CPU. No hay datos especificos de latencia ni de throughput por GPU en la informacion disponible.
- GPU de consumo: si, cabe con holgura en cualquier GPU de consumo actual (8 GB o menos) y en la mayoria de portatiles, incluso en configuracion CPU.
- Despliegue: llama.cpp (obligatorio; probado con la build b13833, versiones anteriores pueden no cargar el modelo). No se menciona soporte en vLLM, TGI, Ollama ni Transformers para estos ficheros GGUF. Existe una variante separada para transcribe.cpp.
- Latencia: no disponible. La model card no publica tiempos de transcripcion por minuto de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (clips de prueba del repo) | Alucinacion en silencio (idioma fijado) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen3-ASR-Enhanced-0.6B-GGUF (este) | 596 M | no disponible | 7,3 % (Q8_0), 7,8 % (Q4_K_M) | 0,6 % | Apache-2.0 | GGUF |
| Qwen3-ASR-0.6B (original) | 0,6B | no disponible | 7,4 % (Q8_0) | 90,0 % | no disponible | no disponible |
| Qwen3-ASR-Enhanced-0.6B (PyTorch) | 596 M | no disponible | 9,8 % | 1,1 % | Apache-2.0 | safetensors (no confirmado) |
| Qwen3-ASR-Enhanced-0.6B-transcribe.cpp-GGUF | 596 M | no disponible | no disponible | no disponible | Apache-2.0 | GGUF para transcribe.cpp |

Alternativas de otros fabricantes (por ejemplo Whisper de OpenAI o modelos de la familia NeMo) no aparecen en la informacion proporcionada y no se comparan aqui para no introducir datos no verificados.

## Limitaciones y advertencias

- Dependencia de version: la model card indica que los ficheros se probaron con llama.cpp b13833 y que versiones anteriores pueden no cargarlos; es necesario actualizar antes de desplegar.
- Requiere dos artefactos: pesos y parte de audio (mmproj). Si solo se descarga el GGUF principal, la inferencia no funcionara.
- Tamano del repositorio: 3,8 GB en total, debido a que aloja todas las cuantizaciones; es facil descargar mas de lo necesario si no se selecciona un fichero concreto con `-hf`.
- La mejora en alucinacion se evaluo principalmente con el idioma fijado. Con deteccion automatica, el margen frente al modelo base es menor (0,0 % frente a 2,2 % en los 180 clips de prueba), por lo que conviene fijar `language` cuando se conozca.
- WER en ingles ligeramente superior al Qwen3-ASR-0.6B original (6,5 % frente a 5,8 % en Q8_0): el ajuste de supresion de silencio tiene un pequeno coste en precision.
- Los resultados de la model card provienen de 400 clips de voz y 180 clips sin habla, un conjunto de evaluacion pequeno y no estandarizado; no sustituyen a una validacion con datos propios del dominio.
- El modelo es solo de transcripcion: no admite dialogo, razonamiento, traduccion guiada ni tool calling.
- Riesgo de alucinacion no nulo: la model card reporta hasta un 0,6 % de clips sin voz con texto generado en algunas cuantizaciones; en produccion conviene combinar la salida con un detector de actividad vocal.
- No se documentan sesgos por idioma o acento, ni el comportamiento con audio de baja calidad, solapamientos de hablantes o multiples hablantes; deben evaluarse antes de usarlo en escenarios criticos.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion, con obligacion de conservar avisos de licencia y de atribucion.
- No se especifican la longitud maxima de audio por peticion ni la longitud de contexto; conviene trocear ficheros largos en pruebas de carga.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Privoid-ai/Qwen3-ASR-Enhanced-0.6B-GGUF
- Modelo base del ajuste: https://huggingface.co/hynt/Qwen3-ASR-Enhanced-0.6B
- Variante para transcribe.cpp: https://huggingface.co/Privoid-ai/Qwen3-ASR-Enhanced-0.6B-transcribe.cpp-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Sitio del autor: https://privoid.ai
- Banner del repositorio: https://huggingface.co/Privoid-ai/Qwen3-ASR-Enhanced-0.6B-GGUF/resolve/main/banner.png
- Grafica de supresion de silencio: https://huggingface.co/Privoid-ai/Qwen3-ASR-Enhanced-0.6B-GGUF/resolve/main/silence.png
- Grafica de error y tamano por cuantizacion: https://huggingface.co/Privoid-ai/Qwen3-ASR-Enhanced-0.6B-GGUF/resolve/main/files.png
