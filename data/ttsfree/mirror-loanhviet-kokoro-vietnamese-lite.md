# ttsfree/mirror-loanhviet-kokoro-vietnamese-lite

## Resumen

`ttsfree/mirror-loanhviet-kokoro-vietnamese-lite` es un espejo sin modificaciones de los ficheros de runtime del modelo de síntesis de voz `loanhviet/Kokoro-Vietnamese-Lite`, publicado por el usuario `ttsfree` para garantizar la disponibilidad de las voces que consume la aplicación TTSFree4U (https://ttsfree4u.vercel.app) en caso de que el repositorio original desaparezca o se mueva. No es un modelo entrenado por `ttsfree`: es una copia de un único artefacto ONNX de 9.210.026 bytes (aproximadamente 9,2 MB), verificado por SHA-256 contra la revisión `a4c4cfefa8caf35aaaeb5ec628be996858df2121` del repositorio origen.

El modelo pertenece a la familia Kokoro, orientada a TTS ligero para vietnamita, y se distribuye en formato ONNX para inferencia en runtime. Por su tamaño (9,2 MB en un solo fichero), está pensado para despliegue en CPU o en dispositivos con recursos muy limitados, no para generación de texto ni tareas de razonamiento. La licencia declarada es Apache 2.0, heredada del repositorio origen, aunque la propia model card advierte de que la procedencia de la voz del modelo profesor no está documentada y de que TTSFree4U clasifica los derechos como "unclear", retirando las voces no comerciales o de estatus ambiguo antes de cualquier uso comercial del sitio.

Su relevancia es acotada: se trata de un activo de infraestructura para un servicio de TTS, no de un modelo de propósito general. Para un desarrollador, su interés radica en ser un ejemplo de TTS vietnamita ultraligero en ONNX con licencia permisiva declarada, siempre que se contraste la cadena de licencias antes de reutilizarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro (TTS neural; arquitectura interna concreta no disponible) |
| Parametros totales | no disponible (fichero ONNX de 9.210.026 bytes; número de parámetros no declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de texto a voz) |
| Tipos de cuantizacion | no disponible (se distribuye un único artefacto ONNX preconvertido) |
| Idiomas soportados | vietnamita (según nombre del modelo y notas de licencia; no declarado en metadatos) |
| Licencia | Apache 2.0 (heredada del origen; derechos de la voz en estado "unclear" según TTSFree4U) |
| Formato de pesos | ONNX (`kokoro_vi_lite.onnx`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna más allá de la pertenencia a la familia Kokoro y del hecho de que el artefacto distribuido es un grafo ONNX único de 9,2 MB. La model card no documenta número de capas, dimensiones, tipo de decoder ni mecanismo de síntesis (vocoder, difusión o similar).

Tampoco se documenta el proceso de entrenamiento: ni volumen de datos, ni composición del corpus, ni si hubo ajuste fino o destilación. La única referencia relevante es la nota de licencias de TTSFree4U, que menciona que existe una "voz profesor" (teacher voice) cuya procedencia no está documentada, lo que sugiere que el modelo se obtuvo por destilación o clonación a partir de otro sistema de TTS vietnamita. Esa nota también cita componentes del ecosistema asociado: `CakeByVPBank/piper-pgl-v4-vi_VN-version39_epoch39` con licencia MIT, el fonemizador eSpeak-NG con GPL-3.0-or-later, el diccionario SEA-G2P con Apache 2.0 y ViPocket-TTS v2.1 con CC BY-NC 4.0 (no comercial) como variante "Natural". No queda claro qué componentes concretos están embebidos en este ONNX concreto, salvo el propio Kokoro-Vietnamese-Lite.

## Capacidades

- Síntesis de voz (texto a audio) en vietnamita mediante un grafo ONNX.
- Inferencia ligera: 9,2 MB de pesos permiten ejecución en CPU sin GPU dedicada.
- Integración en runtimes ONNX (ONNX Runtime, navegador vía WebAssembly/WebGPU, o backend servidor).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- No hay soporte declarado de agentes, modo "thinking", audio de entrada ni reconocimiento de habla.
- No hay información sobre control de voz, elección de hablantes, control de prosodia ni emoción.

## Casos de uso

- Generación de locuciones vietnamitas en el navegador: al ser un ONNX de 9,2 MB, puede cargarse en una web con WebAssembly y sintetizar frases sin enviar texto a un servidor, lo que reduce latencia y costes de infraestructura.
- Servicio de lectura de noticias o artículos en vietnamita: el modelo convierte texto en audio para lectores de pantalla o aplicaciones de accesibilidad con requisitos de tamaño mínimos.
- Integración en sistemas de megafonía o avisos automatizados: la inferencia en CPU permite desplegar en dispositivos de borde (Raspberry Pi o similar) para anuncios en comercios o transporte con mensajes predefinidos.
- Aplicaciones de aprendizaje de idiomas: generar pronunciaciones de referencia de vietnamita para ejercicios de listening, con coste casi nulo en servidor.
- Pruebas y demos de pipelines TTS: sirve como componente ligero para validar arquitecturas de texto a voz antes de escalar a motores más pesados.
- Respaldo de voces en producción: al ser un espejo con SHA-256 verificado, permite a un servicio que dependa del repositorio original disponer de una copia inmutable para evitar roturas por despublicación del modelo origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con un fichero ONNX de 9,2 MB, el modelo cabe holgadamente en memoria de CPU; el pico de memoria dependerá del tamaño del búfer de audio generado y del runtime ONNX.
- GPU recomendadas: no disponible. Al tratarse de un modelo de 9,2 MB, no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) podría ejecutarlo vía ONNX Runtime con provider CUDA o DirectML, pero no hay datos de rendimiento publicados.
- Cabe en GPU consumer: sí, por tamaño; no hay confirmación de que existan kernels o providers ONNX optimizados para este grafo concreto.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS/WebAssembly, WebGPU), integración en aplicaciones de escritorio o móviles mediante ONNX Runtime Mobile. No hay evidencia de integración con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS en ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ttsfree/mirror-loanhviet-kokoro-vietnamese-lite` | TTS vietnamita ONNX | 9,2 MB (un ONNX) | Apache 2.0 declarada (derechos de voz "unclear") | Hugging Face, 0 descargas | Espejo del repositorio origen |
| `loanhviet/Kokoro-Vietnamese-Lite` | TTS vietnamita | no disponible | Apache 2.0 | Hugging Face (origen) | Repositorio original; misma revisión fijada `a4c4cfefa8caf35aaaeb5ec628be996858df2121` |
| Piper (voz vietnamita `CakeByVPBank/piper-pgl-v4-vi_VN-version39_epoch39`) | TTS vietnamita | no disponible | MIT | Hugging Face | Citado en la nota de licencias de TTSFree4U como "High quality weights" |
| ViPocket-TTS v2.1 | TTS vietnamita | no disponible | CC BY-NC 4.0 (no comercial) | Citado en la nota de licencias | Variante "Natural" referenciada por TTSFree4U |

La comparación numérica de calidad o rendimiento entre estas alternativas no está disponible: no hay benchmarks publicados en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero no hay información sobre errores de pronunciación, omisiones de texto o artefactos de audio.
- Sesgos: no documentados. Al estar entrenado supuestamente para vietnamita, el comportamiento con otros idiomas o con texto mixto (nombres propios, siglas, inglés) no está descrito.
- Limitación de idioma: los metadatos no declaran idiomas; la única indicación de vietnamita proviene del nombre del modelo y de las notas del espejo. No hay cobertura multilingüe conocida.
- Licencia: aunque el campo de licencia es Apache 2.0, la model card deja explícito que la procedencia de la voz profesor está sin documentar y que TTSFree4U clasifica los derechos como "unclear", eliminando voces no comerciales o ambiguas antes de usos comerciales. En un producto comercial habría que revisar esa cadena de licencias con más detalle.
- Componentes con licencias restrictivas en el ecosistema citado: eSpeak-NG es GPL-3.0-or-later (puede afectar a la distribución binaria si se integra su fonemizador) y ViPocket-TTS es CC BY-NC 4.0 (no comercial). Este mirror concreto declara únicamente Kokoro-Vietnamese-Lite, pero si el fonemizador se distribuye junto al modelo hay que revisar la compatibilidad.
- Espejo, no versión oficial: cualquier corrección, actualización o soporte debe recaer sobre el repositorio origen `loanhviet/Kokoro-Vietnamese-Lite`; este repo puede quedar desactualizado.
- Repositorio sin comunidad: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni metadatos de idiomas, lo que dificulta su verificación por terceros.
- Integración: al ser un único artefacto ONNX sin configuración de tokenizer o fonemizador incluida en el repositorio (el repo ocupa 0,0 GB según el listado), el usuario debe aportar por su cuenta el proceso de conversión de texto a fonemas (por ejemplo, eSpeak-NG o SEA-G2P).
- Madurez y mantenimiento: creado y actualizado con 8 segundos de diferencia el 2026-12-27; sin documentación adicional ni pruebas publicadas.

## Enlaces

- Repositorio del mirror: https://huggingface.co/ttsfree/mirror-loanhviet-kokoro-vietnamese-lite
- Repositorio origen: https://huggingface.co/loanhviet/Kokoro-Vietnamese-Lite
- Revisión fijada del origen: `a4c4cfefa8caf35aaaeb5ec628be996858df2121`
- Aplicación consumidora del mirror: https://ttsfree4u.vercel.app
- Peso "High quality" citado en las notas de licencia: https://huggingface.co/CakeByVPBank/piper-pgl-v4-vi_VN-version39_epoch39
- eSpeak-NG (fonemizador, GPL-3.0-or-later): https://github.com/espeak-ng/espeak-ng
- SEA-G2P (diccionario, Apache 2.0): no disponible (referenciado por nombre en la model card, sin enlace)
- ViPocket-TTS v2.1 (CC BY-NC 4.0): no disponible (referenciado por nombre en la model card, sin enlace)
