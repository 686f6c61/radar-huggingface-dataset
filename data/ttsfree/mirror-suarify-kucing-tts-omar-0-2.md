# ttsfree/mirror-suarify-kucing-tts-omar-0.2

## Resumen
`ttsfree/mirror-suarify-kucing-tts-omar-0.2` es un espejo sin modificaciones del repositorio `Suarify/kucing-tts-omar-0.2`, publicado por la cuenta `ttsfree` para garantizar que las voces que consume la aplicación TTSFree4U (https://ttsfree4u.vercel.app) sigan funcionando si el repositorio original se mueve o desaparece. No es un modelo nuevo ni un fine-tuning: es una copia byte a byte de los ficheros de inferencia del origen, verificada por SHA-256.

El modelo de origen es un sistema de síntesis de voz (TTS) para malayo, con un único fichero ONNX cuantizado de 8.456.811 bytes (aproximadamente 8,4 MB) que integra los pesos del sintetizador neuronal y el front-end de grafema a fonema (G2P) para malayo. Su tamaño reducido y su formato ONNX lo orientan a inferencia en navegador o en entornos con recursos muy limitados.

Su relevancia es doble: por un lado, documenta una cadena de licencias y atribuciones poco frecuente en modelos TTS pequeños (pesos Apache-2.0, léxico G2P CC BY-SA 4.0, audio docente sintético de Chatterbox Multilingual MIT y de la línea Kokoro/Kitten Apache-2.0); por otro, sirve como ejemplo de cómo se distribuye un modelo de voz con fines de producción cuando el repositorio original puede desaparecer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de síntesis de voz neuronal; el repositorio solo publica el artefacto ONNX, sin descripción de la arquitectura) |
| Parametros totales | No disponible (el fichero cuantizado ocupa 8.456.811 bytes; no se indica el número de parámetros) |
| Parametros activos | No aplica (no se describe una arquitectura MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`); no se especifica el esquema exacto (int8, int4, etc.) |
| Idiomas soportados | Malayo (según las notas de licencia del origen: pesos y G2P para malayo); no se declaran otros idiomas en los metadatos de Hugging Face |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento
El repositorio no incluye información sobre la arquitectura interna del sintetizador: no se especifica si se trata de un modelo basado en difusión, en flow matching, en un decoder tipo vocoder neuronal o en una arquitectura de estilo Kokoro. Lo que sí se documenta es que el paquete incluye tanto los pesos del modelo TTS como un front-end G2P de malayo con un léxico embebido procedente de WikiPron/Wiktionary (véase `src/lib/tts/ms-frontend/NOTICE` en el proyecto TTSFree4U).

Respecto a los datos de entrenamiento, la model card cita como fuente de audio docente (synthetic teacher audio) a Chatterbox Multilingual (licencia MIT) y a la línea Paradee/Kokoro (Apache-2.0), y menciona audio de referencia de Kitten TTS. No se indica el número de horas de audio, la composición del corpus, si hubo fine-tuning, destilación ni ninguna etapa de optimización por preferencias. No se describen innovaciones técnicas específicas más allá del uso de ONNX cuantizado para reducir el peso del artefacto.

## Capacidades
- Síntesis de voz a partir de texto en malayo, con normalización y conversión grafema-fonema incluida en el paquete (G2P de malayo con léxico embebido).
- Un solo locutor: el identificador `omar-0.2` sugiere una voz concreta, aunque el repositorio no documenta explícitamente el perfil de voz.
- Ejecución como grafo ONNX, apta para runtimes ligeros (onnxruntime, onnxruntime-web).
- No disponible: control de prosodia, clonación de voz, emoción, estilos o marcas de lenguaje natural.
- No disponible: soporte de tool calling, agentes, razonamiento multi-paso, visión o audio de entrada.
- Capacidades multilingües: no disponibles; el material disponible solo menciona malayo.
- Tamaño del artefacto: 8,4 MB, lo que permite cargarlo en clientes web o en dispositivos con poca memoria.

## Casos de uso
- Lectura de contenido web en malayo: el modelo se puede cargar junto con onnxruntime-web para leer en voz alta artículos o noticias en el navegador, sin enviar texto a un servidor y con un peso de descarga de 8,4 MB.
- Accesibilidad en aplicaciones móviles o híbridas: integración en un contenedor Capacitor o React Native para leer notificaciones, mensajes o pantallas en malayo a usuarios con discapacidad visual, aprovechando que el modelo cabe en memoria en dispositivos de gama baja.
- Avisos y mensajes pregrabados en kioscos o señalética digital: generación de locuciones cortas en malayo (anuncios de turnos, avisos de tienda, información de transporte) en el propio dispositivo, sin depender de un servicio TTS en la nube.
- Prototipado rápido de interfaces conversacionales: usar el ONNX como voz de relleno en demos de asistentes o chatbots en malayo mientras se evalúa una voz de producción, gracias a la licencia Apache-2.0 del origen.
- Evaluación y reproducción de pipelines TTS: al estar el G2P de malayo embebido, el paquete sirve para probar el front-end fonético (normalización de números, abreviaturas, préstamos) de forma aislada antes de escalar a un modelo mayor.
- Archivo de referencia ante desaparición del origen: el caso de uso explícito del espejo es garantizar la continuidad de la aplicación TTSFree4U si `Suarify/kucing-tts-omar-0.2` se retira; cualquier tercero con la misma necesidad puede replicar la estrategia verificando los SHA-256 publicados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de calidad de voz (MOS, CMOS, UTMOS), ni latencias, ni comparaciones con otros sistemas TTS.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB; el único artefacto ocupa 8.456.811 bytes, por lo que el modelo cabe holgadamente en cualquier GPU, iGPU o incluso en CPU.
- GPU recomendadas: no se requieren GPU dedicadas. Cualquier CPU moderna (x86-64 con AVX2 o ARM64) es suficiente para inferencia en tiempo real de locuciones cortas; una GPU consumer (RTX 3060 o superior) solo aportaría margen si se procesan muchos textos en paralelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en móviles; también en CPU sin GPU.
- Opciones de despliegue: onnxruntime (Python, C++, C#), onnxruntime-web (navegador), integración en aplicaciones web de TTSFree4U o en contenedores propios. No hay soporte documentado para vLLM, TGI, llama.cpp ni Ollama, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la documentación del repositorio.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ttsfree/mirror-suarify-kucing-tts-omar-0.2` | TTS neuronal (ONNX cuantizado) | 8.456.811 bytes | Malayo | Apache-2.0 | Espejo en Hugging Face; origen en `Suarify/kucing-tts-omar-0.2` |
| Suarify/kucing-tts-omar-0.2 (origen) | TTS neuronal | No disponible | Malayo | Apache-2.0 | Repositorio original en Hugging Face |
| Kokoro (línea Paradee/Kokoro) | TTS neuronal | No disponible en la documentación | Multilingüe (inglés y otros) | Apache-2.0 | Usado como fuente de audio docente, según la model card |
| Chatterbox Multilingual | TTS neuronal | No disponible en la documentación | Multilingüe | MIT | Usado como fuente de audio docente, según la model card |

La comparativa con otros modelos TTS en malayo no está disponible: la información proporcionada no incluye alternativas de la misma tarea ni sus parámetros o resultados de rendimiento.

## Limitaciones y advertencias
- No es un modelo original: es un espejo estático de la revisión `f58c68fd94d956e5243627382a3f6285b7c7ca19` del origen. No incorpora mejoras ni correcciones posteriores a esa revisión.
- Cobertura lingüística limitada al malayo según las notas de licencia; no hay evidencia de soporte para inglés, castellano ni otros idiomas, y los metadatos de idioma en Hugging Face están vacíos.
- Calidad de voz desconocida: no hay muestras evaluadas, métricas de MOS ni un perfil de voz documentado; la voz `omar` no viene descrita más allá de la etiqueta.
- Origen de los datos de entrenamiento basado en audio sintético (Chatterbox Multilingual y la línea Kokoro/Kitten), lo que puede introducir artefactos propios de un pipeline de destilación o de reetiquetado fonético.
- Dependencia de un componente CC BY-SA 4.0: el léxico G2P de malayo embebido procede de WikiPron/Wiktionary y está bajo CC BY-SA 4.0. Aunque los pesos y el G2P se declaran Apache-2.0, conviene revisar `src/lib/tts/ms-frontend/NOTICE` antes de redistribuir el paquete en un producto comercial, por el posible efecto de compartición de la licencia sobre el léxico.
- Verificación de integridad obligatoria: el espejo publica un único SHA-256; cualquier consumidor debe comprobar que el fichero descargado coincide con `fa9f20bd9abbc9d0c9288723fa0de0235dae17411f9e8888297ad80a2a7a99f0` antes de usarlo en producción.
- Sin mantenimiento declarado: el repositorio tiene 0 descargas y 0 likes y no se documenta una política de actualizaciones.
- No apto para tareas de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; evaluarlo como LLM llevaría a conclusiones erróneas.

## Enlaces
- Espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-suarify-kucing-tts-omar-0.2
- Repositorio de origen: https://huggingface.co/Suarify/kucing-tts-omar-0.2
- Aplicación que consume el modelo: https://ttsfree4u.vercel.app
- Revisión fijada del origen: `f58c68fd94d956e5243627382a3f6285b7c7ca19`
- Fichero de pesos: `onnx/model_quantized.onnx` (8.456.811 bytes, SHA-256 `fa9f20bd9abbc9d0c9288723fa0de0235dae17411f9e8888297ad80a2a7a99f0`)
- Aviso de licencias de terceros del front-end de malayo: `src/lib/tts/ms-frontend/NOTICE` (citado en la model card; ruta del proyecto TTSFree4U, no enlazada en el repositorio)
