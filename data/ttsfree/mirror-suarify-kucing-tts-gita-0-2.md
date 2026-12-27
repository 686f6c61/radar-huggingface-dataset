# ttsfree/mirror-suarify-kucing-tts-gita-0.2

## Resumen

`ttsfree/mirror-suarify-kucing-tts-gita-0.2` es un espejo sin modificaciones del repositorio original `Suarify/kucing-tts-gita-0.2`, publicado por el usuario `ttsfree` para garantizar que las voces que consume la aplicación TTSFree4U (https://ttsfree4u.vercel.app) sigan funcionando si el repositorio de origen se mueve o desaparece. No es un modelo desarrollado por el autor del espejo: la autoría intelectual y los derechos corresponden a los autores originales (Suarify).

Se trata de un modelo de síntesis de voz (text-to-speech) orientado al idioma malayo, distribuido únicamente como un fichero ONNX cuantizado de 8.461.467 bytes (aproximadamente 8,1 MiB) en la ruta `onnx/model_quantized.onnx`, verificado por SHA-256 contra la revisión fijada `980e4287af09f9f868ed01d42d0e51f44bd6cee6` del origen. El nombre del repositorio ("gita") sugiere una voz o variante concreta dentro de la familia Kucing TTS, pero no se documenta en la model card.

Su relevancia es práctica y acotada: sirve como artefacto de inferencia ligero (un único ONNX de menos de 9 MB, apto para ejecución en CPU y en el navegador) con licencia Apache 2.0, útil para quien necesite una voz en malayo integrada en un pipeline TTS sin depender de la disponibilidad del repositorio original. La información técnica disponible es muy escasa: no se publican arquitectura, número de parámetros, contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; familia Kucing TTS segun el nombre del repo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`); no se detalla el esquema exacto (int8 u otro) |
| Idiomas soportados | no disponibles en metadatos; la model card menciona G2P y lexico de malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (unico fichero publicado) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo (tipo de red, capas, mecanismo de síntesis, vocoder, etc.). Por las notas de licencia de la model card se deduce que forma parte de la familia Kucing TTS de Suarify y que se apoya en un componente G2P (grafema a fonema) para malayo con licencia Apache 2.0, además de un léxico G2P embebido con licencia CC BY-SA 4.0 procedente de WikiPron/Wiktionary (véase `src/lib/tts/ms-frontend/NOTICE`).

Respecto a los datos de entrenamiento, la model card indica que los pesos de Kucing TTS y el G2P de malayo son Apache 2.0, con audio sintético de profesor ("synthetic teacher audio") procedente de Chatterbox Multilingual (MIT), linaje Paradee/Kokoro (Apache 2.0) y audio de referencia de Kitten TTS solo como referencia. No se especifican número de tokens, horas de audio, composición del dataset ni si hubo etapas de ajuste fino, RLHF o DPO. Tampoco se documenta ninguna innovación técnica concreta como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, presumiblemente en malayo dado el componente G2P de malayo y el léxico embebido.
- Ejecución mediante ONNX Runtime, lo que permite despliegue en CPU, en servidor ligero y potencialmente en navegador (el consumidor declarado, TTSFree4U, es una aplicación web).
- Huella de almacenamiento muy reducida (8,1 MiB), adecuada para entornos con restricciones de memoria o ancho de banda.
- Integración con el frontend de normalización lingüística en malayo (`ms-frontend`) descrito en la model card.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Lectura de texto en malayo en aplicaciones web: el fichero ONNX de 8,1 MiB puede cargarse en el cliente o servirse desde un CDN y ejecutarse con ONNX Runtime Web para locuciones en malayo sin coste de GPU.
- Integración en TTSFree4U: el propio motivo del espejo es servir las voces de la aplicación, de modo que el caso de uso principal es el consumo directo por parte de ese frontend.
- Sistemas de accesibilidad en malayo: lectura de notificaciones, artículos o mensajes de interfaz para usuarios con discapacidad visual, con un modelo que cabe en dispositivos de recursos limitados.
- Anuncios y avisos automatizados en kioscos o paneles: generación de audio de avisos en malayo en dispositivos embebidos (Raspberry Pi o similares) gracias al reducido tamaño del modelo.
- Prototipado de asistentes de voz en malayo: uso como componente TTS en pruebas de concepto de asistentes o chatbots de voz, al no requerir infraestructura pesada.
- Archivado y continuidad de dependencias: conservar una copia verificada por SHA-256 del artefacto de inferencia para reproducibilidad de despliegues que dependan de la voz "gita".
- Evaluación comparativa de voces TTS ligeras: al ser un ONNX único y pequeño, es sencillo de integrar en scripts de comparación de latencia y calidad percibida frente a otras voces de la familia Kucing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el artefacto pesa 8,1 MiB, por lo que la inferencia típica se ejecuta en CPU con un consumo de memoria del orden de decenas de MB (no confirmado por el autor).
- GPU recomendadas: no se especifican; por el tamaño del fichero, cualquier GPU consumer es sobradamente suficiente si se usa aceleración opcional.
- Compatibilidad con GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna e incluso en CPU sin GPU, dado el tamaño del modelo ONNX cuantizado.
- Opciones de despliegue: ONNX Runtime (Python, C++, Web, Node); no se documentan soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un TTS ONNX de este tipo según la información disponible).
- Latencia y throughput: no disponibles; no se publican mediciones de tiempo real (RTF) ni de velocidad de síntesis.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo original, por lo que la comparativa cuantitativa no es posible. A modo de contexto, se indican alternativas de la misma categoría (TTS ligero y/o multilingüe) con la información disponible:

| Modelo | Tipo | Tamano / formato | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ttsfree/mirror-suarify-kucing-tts-gita-0.2` (espejo de Suarify/kucing-tts-gita-0.2) | TTS | ONNX cuantizado, 8,1 MiB | malayo (segun notas de la card) | Apache 2.0 | Hugging Face (espejo) |
| Chatterbox Multilingual (citado como fuente de audio sintetico) | TTS | no disponible | multilingue | MIT | no verificado en esta busqueda |
| Kokoro / Paradee (linaje citado) | TTS | no disponible | no disponible | Apache 2.0 | no verificado en esta busqueda |
| Kitten TTS (citado solo como audio de referencia) | TTS | no disponible | no disponible | no disponible | no verificado en esta busqueda |

Los datos de los modelos comparados no han sido verificados en la información proporcionada; se listan únicamente porque aparecen mencionados en las notas de licencia de la model card.

## Limitaciones y advertencias

- El repositorio es un espejo no oficial: no añade licencia nueva y todos los derechos permanecen en los autores originales (Suarify). Cualquier uso debe atenerse a la licencia Apache 2.0 del origen y a las notas de atribución de TTSFree4U.
- El léxico G2P embebido en malayo tiene licencia CC BY-SA 4.0 (WikiPron/Wiktionary), lo que introduce una obligación de atribución y compartición bajo la misma licencia para ese componente concreto; conviene revisar `src/lib/tts/ms-frontend/NOTICE`.
- El audio sintético de profesor procede de Chatterbox Multilingual (MIT) y del linaje Paradee/Kokoro (Apache 2.0), y el audio de Kitten TTS se usa solo como referencia; es necesario conservar las atribuciones correspondientes.
- No se documentan sesgos, calidad de voz, cobertura léxica real ni comportamiento ante texto fuera de dominio; no hay benchmarks ni evaluaciones publicadas.
- El idioma soportado no está declarado en los metadatos de Hugging Face ("no disponibles"); la única indicación es la mención de G2P y léxico de malayo en la model card, por lo que no debe asumirse soporte de otros idiomas.
- No se publica información sobre arquitectura, parámetros ni proceso de entrenamiento, lo que dificulta auditar el modelo o estimar su calidad en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0.0 GB reportado por la plataforma, coherente con un único fichero de 8,1 MiB; no hay garantía de mantenimiento por parte del autor del espejo.
- La búsqueda web realizada no devolvió información relevante sobre el modelo (solo resultados no relacionados), por lo que no se ha podido contrastar la model card con fuentes externas.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-suarify-kucing-tts-gita-0.2
- Repositorio original: https://huggingface.co/Suarify/kucing-tts-gita-0.2
- Aplicación consumidora (TTSFree4U): https://ttsfree4u.vercel.app
- Fichero de pesos: `onnx/model_quantized.onnx` (8.461.467 bytes, SHA-256 `8438dfcc2930208e40ca717c7f0fb64e1f6d8e62acdfc6789b3edcb824e84474`)
- Revision fijada del origen: `980e4287af09f9f868ed01d42d0e51f44bd6cee6`
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
