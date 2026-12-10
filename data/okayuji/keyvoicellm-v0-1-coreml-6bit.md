# okayuji/KeyVoiceLLM-v0.1-CoreML-6bit

## Resumen

KeyVoiceLLM-v0.1 es un modelo pequeno disenado para ejecutarse en local que limpia texto dictado: elimina muletillas y arranques en falso, corrige la puntuacion y puede reescribir el texto en japones hacia un registro cortes de negocios (keigo) manteniendo los hechos tal y como se dijeron. Es un ajuste fino de google/gemma-4-E2B-it orientado a una unica tarea y convertido a Core ML para aprovechar el Apple Neural Engine. Lo publica el desarrollador okayuji y es el conjunto de ficheros que la aplicacion KeyVoice para Mac descarga para formatear transcripciones.

El modelo no es de proposito general: solo se entrenaron tres instrucciones (limpieza en japones, limpieza en ingles y estilo cortes en japones) y el autor advierte explicitamente que no sirve para chat general, traduccion, resumen ni entrada de imagen o audio. Su interes practico esta en el despliegue en el dispositivo: cuantizacion de 6 bits, formato Core ML y ejecucion en Apple Silicon sin depender de la nube.

La relevancia actual reside en el nicho de posprocesado de dictado en local, donde un modelo de 2B efectivos ajustado y cuantizado ofrece latencias de aproximadamente 2 segundos por utterance en un M5 Max, con una huella de proceso en reposo de unos 4,1 GiB una vez cargado junto al reconocedor de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B-it, variante eficiente), convertido a Core ML |
| Parametros totales | no disponible (modelo base E2B; no se detalla el recuento exacto) |
| Parametros activos | no disponible (no se confirma si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (paletizacion pal6 en los ficheros Core ML) |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage con funciones multiples, fichero FILES.json) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer de la familia Gemma 4 en su variante eficiente E2B. Sobre esa base se aplico un ajuste fino con LoRA de rango 16 unicamente sobre las proyecciones query y value de la atencion, lo que limita el coste de entrenamiento y el numero de parametros modificados. El objetivo era una tarea acotada de formateo de texto dictado, no una mejora general de capacidades.

Tras el ajuste, el modelo se convirtio a Core ML para el Apple Neural Engine, con cuantizacion de 6 bits y paletizacion (pal6). El paquete se distribuye como un conjunto de 42 ficheros de modelo mas un manifiesto FILES.json, con un tamano total de 6.384.843.526 bytes. El autor indica que se entrenaron exactamente tres instrucciones (limpieza en japones, limpieza en ingles y reescritura a estilo cortes en japones) y que no se incluye codigo de inferencia; el host debe escribir su propio codigo de carga. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Limpieza de texto dictado en japones: elimina muletillas, arranques en falso y repeticiones, y corrige la puntuacion.
- Limpieza de texto dictado en ingles: misma funcion sobre transcripciones en ingles.
- Reescritura a japones cortes de negocios (keigo): convierte frases coloquiales en registro formal manteniendo el contenido.
- Preservacion de hechos: el modelo esta disenado para no alterar nombres, cifras ni negaciones, aunque puede fallar (ver limitaciones).
- Ejecucion en el dispositivo: inferencia en Apple Neural Engine mediante Core ML, sin llamadas a servicios externos.
- No soporta tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso; el autor lo excluye explicitamente.

## Casos de uso

- Posprocesado de dictado en aplicaciones de escritorio: integrar el modelo en un host Swift que reciba la salida del reconocedor de voz (por ejemplo Qwen3-ASR) y devuelva el texto limpio antes de insertarlo en el campo de texto. Es adecuado porque la latencia medida (mediana 2.082 ms por utterance) encaja en un flujo interactivo.
- Redaccion de correos y mensajes de negocios en japones: el usuario dicta en registro coloquial y el modelo reescribe a keigo, util para empleados que necesitan un tono formal sin editar manualmente.
- Notas de reunion en japones: limpiar transcripciones de voz a texto eliminando muletillas y corrigiendo puntuacion antes de archivarlas o compartirlas.
- Subtitulado y actas en ingles: limpiar la salida de ASR en ingles para documentos internos, con correccion de puntuacion y eliminacion de titubeos.
- Herramientas de accesibilidad: asistencia a usuarios con dificultades motoras que dictan texto y necesitan una salida legible y bien puntuada sin pasos manuales.
- Prototipos de investigacion sobre posprocesado de ASR: servir como referencia de un ajuste fino pequeno y cuantizado para experimentos de limpieza de transcripciones en local, comparando con el modelo base sin ajustar.

## Benchmarks y rendimiento

El autor publica una evaluacion de calidad con calificaciones de 0 a 2 realizadas por sesiones de modelos de lenguaje (no por personas), sobre un conjunto reservado de 108 entradas congelado antes del entrenamiento y un conjunto de desarrollo de 168 entradas. "Full" indica salidas calificadas con 2 (nada que corregir); "critical" indica salidas que alteraron el significado.

| Conjunto | Tarea | Este modelo | Gemma 4 E2B-it sin ajuste (BF16) |
|---|---|---|---|
| Reservado (108) | Limpieza japones | 28/30 full, 0 critical | 18/30, 1 critical |
| Reservado (108) | Limpieza ingles | 28/30 full, 0 critical | 15/30, 2 critical |
| Reservado (108) | Estilo cortes japones | 29/48 full, 0 critical | 25/48, 8 critical |
| Desarrollo (168) | Limpieza japones | 57/60, 1 critical | no disponible |
| Desarrollo (168) | Limpieza ingles | 56/56, 0 critical | no disponible |
| Desarrollo (168) | Estilo cortes japones | 43/52, 1 critical | no disponible |

Rendimiento medido en un Apple M5 Max (128 GB, macOS 27.2.1), con decodificacion greedy y el reconocedor Qwen3-ASR 1.7B 8-bit cargado en el mismo proceso:

| Metrica | Valor |
|---|---|
| Tiempo de formateo (8 utterances x 3 rondas, 20 a 61 tokens de salida) | mediana 2.082 ms, percentil 95 2.818 ms, rango 1.060 a 2.828 ms |
| Primera carga desde una ubicacion nueva | 168 a 170 s (incluye preparacion en el Neural Engine) |
| Cargas posteriores | 6,2 s en el mismo proceso; 7,0 s en un proceso nuevo |
| Huella del proceso tras formatear (con ASR cargado) | 4.128 MiB |
| Espacio en disco usado en la primera carga, fuera de la carpeta del modelo | hasta 10.088.210.432 bytes durante la carga; 8.503.615.488 bytes en uso 60 s despues |

## Requisitos de hardware

- Plataforma: Apple Silicon Mac exclusivamente; el modelo esta convertido a Core ML y pensado para el Apple Neural Engine con `computeUnits = .cpuAndNeuralEngine`.
- VRAM o memoria unificada: huella de proceso en reposo de 4.128 MiB tras formatear con el reconocedor cargado; pico de 14.819 MiB justo tras cargar un bundle ya preparado, que baja a 4.187 MiB tras la sexta llamada.
- GPU recomendadas: no aplica GPU discreta; se ejecuta en el Neural Engine de los chips de Apple. Las mediciones se hicieron en un M5 Max de 128 GB.
- Cabe en equipos de consumo Apple Silicon, aunque el pico de memoria durante la carga inicial (unos 14,8 GiB) condiciona la viabilidad en Macs con 16 GB de memoria unificada.
- Opciones de despliegue: Core ML con host propio (Swift o Python via coremltools); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 2.082 ms por utterance de 20 a 61 tokens de salida; la primera carga tarda entre 168 y 170 s por la preparacion en el Neural Engine.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeyVoiceLLM-v0.1-CoreML-6bit | base E2B, no detallado | no disponible | Limpieza de dictado ja/en, Core ML | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-E2B-it | E2B | no disponible | Modelo general instruido | Gemma (no confirmada en la informacion) | Hugging Face |
| Qwen3-ASR 1.7B 8-bit Core ML | 1,7B | no disponible | Reconocimiento de voz, no formateo | no disponible | Usado en el mismo host de pruebas |

No se dispone de datos de benchmarks comparativos con otros modelos de limpieza de dictado en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito restringido: solo se entrenaron tres instrucciones; no es apto para chat general, traduccion, resumen ni entrada de imagen o audio.
- Perdida de informacion: en el ejemplo de la model card, el modelo omitio "10時からじゃなくて" (el dato de la hora sustituida), que es informacion relevante y no una muletilla. El autor lo senala como limitacion.
- Alucinacion: aunque el diseno busca preservar hechos, la evaluacion registra salidas "critical" (cambios de significado) en varios casos, incluido 1 en el conjunto de desarrollo para limpieza en japones.
- Evaluacion debil: la calidad se midio con calificadores automaticos (sesiones de Claude Opus), no con personas, y los conjuntos son pequenos; el propio autor advierte que una diferencia de una o dos salidas esta dentro del ruido.
- Plataforma unica: solo Apple Silicon Mac; no hay soporte para GPU NVIDIA, CPU x86 ni otros aceleradores.
- Carga inicial costosa: entre 168 y 170 s la primera vez y hasta 10 GiB de disco temporal fuera de la carpeta del modelo.
- No incluye codigo de inferencia: el integrador debe escribir su propio host.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma puede imponer condiciones adicionales que no se detallan en la informacion disponible; conviene verificar la licencia de google/gemma-4-E2B-it antes de produccion.
- Idiomas limitados a japones e ingles; no hay soporte de castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/okayuji/KeyVoiceLLM-v0.1-CoreML-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Aplicacion KeyVoice para Mac: https://www.tukuru-app.com/keyvoice/en/
- Referencia arXiv citada en las etiquetas (arxiv:2205.12446): https://arxiv.org/abs/2205.12446
