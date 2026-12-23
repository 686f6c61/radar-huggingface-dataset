# othmastar/adam-assistant-app

## Resumen

Adam (آدم) es una aplicación de asistente de voz en árabe egipcio que se distribuye como repositorio en Hugging Face bajo el identificador `othmastar/adam-assistant-app`. El autor, othmastar, la presenta como un asistente 100 % local para Android: el reconocimiento de voz, la síntesis de voz, la memoria y el modelo de lenguaje se ejecutan en el propio dispositivo, sin servidores ni telemetría. El repositorio ocupa 1,5 GB e incluye los APK de la aplicación, no pesos de un modelo en formato estándar.

El problema que aborda es la privacidad en asistentes conversacionales: propone una alternativa offline que funciona en modo avión una vez descargados los modelos, con soporte de conversación en árabe egipcio y en inglés, memoria personal, lectura de archivos (CSV, Excel, Word, PDF), OCR de imágenes y búsqueda web opcional para información en tiempo real. La versión más reciente publicada en el repositorio es la 3.3.3 (b333).

Es relevante ahora por el interés creciente en asistentes de voz locales y privados, y por cubrir una variante lingüística poco atendida como el árabe egipcio. No obstante, el repositorio no documenta la arquitectura, el tamaño ni el origen del modelo de lenguaje subyacente: la model card describe la aplicación, no un modelo concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | árabe (variante egipcia) e inglés, según las etiquetas de la model card |
| Licencia | adam-owner-terms-non-commercial (licencia personalizada, uso no comercial) |
| Formato de pesos | no disponible (el repositorio contiene APK de Android, no pesos publicados) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo de lenguaje que utiliza la aplicación. La model card menciona de forma genérica que "el cerebro, la voz, el oído y la memoria funcionan localmente en tu procesador", y una de las entradas del historial de versiones referencia a Qwen en relación con el bloqueo del micrófono, lo que sugiere que puede apoyarse en un modelo de la familia Qwen, pero no se confirma ni se detalla cuál, con qué tamaño ni con qué cuantización.

Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset ni si hubo ajuste por refuerzo (RLHF/DPO). Se menciona una "corrección de fuga de razonamiento" en la versión 3.3.3, lo que indica que la aplicación utiliza un modelo con modo de razonamiento y etiquetas think, aunque no se especifica el mecanismo. No hay información sobre innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Conversación de voz en árabe egipcio coloquial, con síntesis de voz local.
- Memoria personal: recuerda nombre, trabajo y notas del usuario, almacenadas localmente en el dispositivo.
- Gestión de tareas, recordatorios y notas por voz (por ejemplo, "recuérdame mañana por la mañana").
- Lectura y consulta de archivos CSV, Excel, Word y PDF.
- Comprensión de imágenes y OCR: la model card pone como ejemplo fotografiar una factura y que el asistente la lea.
- Búsqueda web opcional para información en tiempo real (por ejemplo, el precio del dólar).
- Filtro de seguridad contra contenido inapropiado y fuga de datos personales.
- Funcionamiento offline completo en modo avión tras la descarga inicial de los modelos.
- Soporte de inglés junto al árabe egipcio, según las etiquetas del repositorio.

## Casos de uso

- Asistente personal en el móvil sin conexión: útil en entornos con conectividad limitada o para usuarios que no quieren enviar conversaciones a la nube; el procesamiento de voz y texto ocurre en el dispositivo.
- Gestión de recordatorios y notas por voz: el usuario dicta tareas y el asistente las almacena localmente, sin depender de servicios externos de calendario.
- Digitalización y consulta de documentos: fotografiar una factura o cargar un PDF y preguntar por importes o fechas gracias al OCR y a la lectura de archivos incluida.
- Atención a usuarios en árabe egipcio: cubre una variante dialectal que la mayoría de asistentes comerciales tratan de forma deficiente, lo que lo hace adecuado para demos o prototipos dirigidos a ese mercado.
- Escenarios de privacidad estricta: periodistas, personal sanitario o usuarios en contextos sensibles pueden usar un asistente que, según la documentación, no envía datos a servidores.
- Evaluación de asistentes de voz locales: desarrolladores e investigadores pueden instalar el APK para estudiar el rendimiento de un pipeline de voz y LLM completamente en dispositivo.
- Uso educativo o de accesibilidad: interacción por voz para personas con dificultades para escribir, con soporte de lectura de documentos y OCR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 1,5 GB, pero ese tamaño corresponde a los APK y artefactos de la aplicación, no a los pesos del modelo; no se indica el tamaño de los modelos descargados en el dispositivo.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; la aplicación está orientada a ejecución en Android, presumiblemente en CPU o aceleradores móviles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: instalación del APK en Android (versión 3.3.3, archivo `apk/adam-3.3.3-b333.apk`); requiere habilitar la instalación desde fuentes desconocidas. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Adam (othmastar/adam-assistant-app) | Aplicación de asistente de voz local para Android | Árabe egipcio, inglés | Personalizada no comercial (adam-owner-terms-non-commercial) | APK en Hugging Face |
| Whisper (OpenAI) | Reconocimiento de voz | Multilingüe | MIT | Pesos abiertos |
| Piper | Síntesis de voz | Multilingüe (incluye árabe) | MIT | Pesos abiertos |
| Qwen (familia) | Modelo de lenguaje | Multilingüe | Apache 2.0 o similar según variante | Pesos abiertos |

La comparación es aproximada: Adam es una aplicación completa que integra voz, OCR y LLM, mientras que las alternativas citadas son componentes individuales. No se dispone de datos de rendimiento de Adam para comparar calidad.

## Limitaciones y advertencias

- La licencia `adam-owner-terms-non-commercial` prohíbe explícitamente cualquier uso comercial, venta, suscripción, redistribución o construcción de servicios sobre la aplicación sin permiso escrito previo del autor.
- El repositorio no publica pesos del modelo ni documenta su arquitectura, tamaño o cuantización, lo que impide auditar el modelo de lenguaje subyacente.
- El funcionamiento local no está verificado de forma independiente en la información disponible; las afirmaciones de "cero seguimiento" y "sin servidores" proceden únicamente de la model card.
- Riesgo de alucinación: no disponible, al no haber evaluación publicada.
- La aplicación requiere permisos de micrófono, contactos, calendario, internet y notificaciones; la model card afirma que no solicita SMS, gestión de llamadas ni accesibilidad, pero no se detalla la implementación.
- La búsqueda web opcional requiere conexión, por lo que el modo offline no cubre información en tiempo real.
- No se documentan sesgos conocidos ni limitaciones de contexto o de idioma más allá de las variantes soportadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/othmastar/adam-assistant-app
- Política de privacidad: https://huggingface.co/othmastar/adam-assistant-app/blob/main/privacy-policy.html
- APK versión 3.3.3 (b333): https://huggingface.co/othmastar/adam-assistant-app/resolve/main/apk/adam-3.3.3-b333.apk?download=true
- APK versión 3.3.1 (b331): https://huggingface.co/othmastar/adam-assistant-app/resolve/main/apk/adam-3.3.1-b331.apk?download=true
- Directorio de todas las versiones: https://huggingface.co/othmastar/adam-assistant-app/tree/main/apk
