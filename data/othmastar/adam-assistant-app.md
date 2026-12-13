# othmastar/adam-assistant-app

## Resumen

Adam Assistant App (آدم) es una aplicación de asistente de voz para Android desarrollada por el usuario othmastar bajo la marca "Sovereign Neural Fortresses". No se trata de un modelo de lenguaje en sentido estricto, sino de una aplicación empaquetada que integra varios componentes de reconocimiento y síntesis de voz (STT/TTS) junto con lógica de asistente, con el objetivo de ofrecer un asistente bilingüe árabe egipcio/inglés que funcione de forma completamente local y sin conexión a la nube.

El repositorio de Hugging Face, con un tamaño de 0,2 GB, contiene presumiblemente el APK de distribución y artefactos auxiliares, mientras que los pesos de los modelos se alojan por separado en el repositorio `othmastar/adam-assistant-models-v1`. La model card no especifica arquitectura, número de parámetros ni longitud de contexto, por lo que los detalles técnicos del motor subyacente no están disponibles en la información proporcionada.

Su relevancia radica en la propuesta de privacidad: procesamiento 100 % local, sin cuentas ni dependencia de servicios en la nube, con cifrado de credenciales mediante Keystore y registro de auditoría de acciones. La licencia es propietaria, lo que limita su reutilización o inspección por parte de la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | árabe egipcio y inglés (según la model card) |
| Licencia | propietaria (Sovereign Neural Fortresses) |
| Formato de pesos | no disponible (el repositorio contiene la app; los modelos se alojan en `othmastar/adam-assistant-models-v1`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del motor de lenguaje ni de los componentes de voz. La model card menciona la integración de varios sistemas de STT y TTS: "Arabic Nawah", "English Moonshine", "Supertonic", "EnglishVoca" y "EgyptianVoca", lo que sugiere una composición de módulos especializados por idioma y tarea en lugar de un único modelo monolítico. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo ajuste por RLHF o DPO.

Tampoco se especifican innovaciones técnicas concretas como decodificación especulativa o atención lineal. Los únicos elementos técnicos descritos son funcionales a nivel de aplicación: detección de voz con interrupción (VAD barge-in), memoria semántica y vectorial, y un motor de tareas multi-paso ("errand engine").

## Capacidades

- Reconocimiento y síntesis de voz bilingüe (árabe egipcio e inglés) mediante componentes dedicados.
- Memoria didáctica y de recuperación, con memoria semántica y memoria vectorial.
- Detección de crisis con reconocimiento del dialecto iraquí.
- Sistema de seguridad orientado a menores, protección de datos personales (PII) y control de tono de la persona.
- Detección de actividad de voz con interrupción (barge-in).
- Búsqueda web en árabe e inglés.
- Gestión de alarmas, calendario, correo electrónico, tareas y notas.
- Motor de ejecución de tareas multi-paso ("errand engine").
- Planificador proactivo.
- Integraciones con Gmail, Calendar, Slack, Notion y Telegram.
- Almacén de chats de grupo.
- Envío y recepción de SMS.
- Gestión de llamadas.
- Funcionamiento 100 % local y sin conexión.

## Casos de uso

- Asistente personal sin conexión en Android: el usuario puede dictar recordatorios, alarmas y notas mediante voz en árabe egipcio o inglés, con todo el procesamiento en el dispositivo y sin enviar datos a servidores externos.
- Gestión de agenda y correo por voz: la integración con Calendar y Gmail permite consultar y crear eventos o redactar correos mediante comandos hablados, adecuado para entornos con conectividad intermitente.
- Automatización de tareas multi-paso: el motor de tareas permite encadenar acciones como "busca un vuelo, añádelo al calendario y avísame por Telegram", útil para usuarios que quieren delegar flujos sencillos.
- Atención a usuarios en dialectos árabes: la detección de crisis con reconocimiento del dialecto iraquí y el soporte de árabe egipcio lo hacen adecuado para aplicaciones de acompañamiento o ayuda en regiones con variantes dialectales poco cubiertas por asistentes comerciales.
- Entornos con requisitos de privacidad estrictos: gracias al cifrado de credenciales con Keystore y al registro de auditoría, puede emplearse en contextos donde no se permite el envío de datos a la nube.
- Control de comunicaciones: el envío y recepción de SMS y la gestión de llamadas permiten usar el asistente como centralita personal por voz, por ejemplo para responder mensajes mientras se conduce (con las precauciones legales correspondientes).
- Integración en flujos de equipo: la conexión con Slack, Notion y Telegram facilita consultar o publicar información desde el móvil mediante voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Dispositivo Android con minSdk 26 (Android 8.0) o superior, según la model card.
- Permisos de micrófono, calendario y ubicación necesarios para el funcionamiento completo.
- Espacio de almacenamiento: el repositorio de la app ocupa 0,2 GB; los modelos deben descargarse aparte desde `othmastar/adam-assistant-models-v1`, cuyo tamaño no está disponible.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible (la ejecución es en dispositivo móvil).
- Opciones de despliegue: instalación del APK `adam-assistant-b210.apk` en Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (asistentes de voz locales para Android) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La licencia es propietaria (Sovereign Neural Fortresses), lo que restringe el uso comercial, la modificación y la redistribución sin autorización expresa del titular.
- No se especifican arquitectura, parámetros ni contexto, lo que impide evaluar la calidad técnica del motor subyacente.
- El soporte lingüístico declarado se limita al árabe egipcio y al inglés; no hay información sobre otras variantes del árabe ni sobre otros idiomas.
- Riesgo de alucinación y de errores en la detección de crisis o en el sistema de seguridad: no se documentan tasas de error ni procesos de validación.
- La detección de crisis y el sistema de seguridad para menores son funciones sensibles; no se detalla cómo se validaron ni qué protocolos de escalado aplican.
- El procesamiento local depende de los modelos descargados por separado; si estos no están disponibles o cambian, la aplicación puede dejar de funcionar correctamente.
- No hay información sobre sesgos conocidos ni sobre el origen de los datos de entrenamiento de los componentes de voz.
- La fecha de creación del repositorio (2026-12-12) y la ausencia de descargas o likes impiden valorar su adopción o madurez.

## Enlaces

- Repositorio de la aplicación: https://huggingface.co/othmastar/adam-assistant-app
- Repositorio de modelos: https://huggingface.co/othmastar/adam-assistant-models-v1
