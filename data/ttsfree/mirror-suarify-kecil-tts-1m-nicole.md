# ttsfree/mirror-suarify-kecil-tts-1m-nicole

## Resumen

`ttsfree/mirror-suarify-kecil-tts-1m-nicole` es un espejo sin modificar del repositorio original `Suarify/kecil-tts-1m-nicole`, publicado por la cuenta `ttsfree`. Se trata de un modelo de síntesis de voz (TTS) en formato ONNX cuantizado, con un único fichero de pesos de 993.584 bytes (aproximadamente 1 MB), lo que corresponde a la variante de 1 millón de parámetros de la familia Kecil TTS de Suarify. La voz concreta del modelo es "nicole".

El propósito del repositorio no es innovar técnicamente, sino garantizar la disponibilidad de los ficheros de ejecución que consume la aplicación TTSFree4U (https://ttsfree4u.vercel.app) si el repositorio de origen se mueve o desaparece. Todos los derechos permanecen en los autores originales y el espejo no añade ninguna licencia nueva; la licencia declarada, tanto en el espejo como en la model card del origen, es CC BY 4.0.

Es relevante ahora por su tamaño extremadamente reducido y su formato listo para inferencia en el navegador o en entornos sin GPU, dentro de la "fast tier" de TTSFree4U. No obstante, la información pública disponible es muy limitada: no se indican arquitectura, idiomas, contexto ni benchmarks, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la nota de licencia del origen menciona arquitectura Paradee-8M, Apache-2.0, como linaje) |
| Parametros totales | Aproximadamente 1 millón (según el nombre del modelo, "1m"); no confirmado en la model card |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`) |
| Idiomas soportados | no disponible (el linaje citado incluye G2P de malayo, pero no se especifica el idioma de esta voz) |
| Licencia | CC BY 4.0 (atribución requerida) |
| Formato de pesos | ONNX cuantizado |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura de red de este modelo concreto. La model card del espejo indica que la "fast tier" de Kecil TTS 1M está adaptada o destilada a partir de las voces de Kecil-TTS, con arquitectura de referencia Paradee-8M (Apache-2.0) y voces de referencia derivadas de Kokoro-82M (Apache-2.0). La locución sintética de entrenamiento se generó con Chatterbox Multilingual de Resemble AI (MIT).

En cuanto a los datos de entrenamiento, la información disponible indica que se empleó habla sintética generada con Chatterbox Multilingual, y que la línea de G2P de malayo (no necesariamente la de esta voz concreta) usa un léxico incrustado de WikiPron/Wiktionary bajo CC BY-SA 4.0. No se detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF, DPO o ajuste por preferencias. No se han documentado innovaciones técnicas específicas para este repositorio: es un espejo binario de los ficheros del origen, sin modificaciones.

## Capacidades

- Síntesis de voz (texto a audio) mediante un fichero ONNX cuantizado de aproximadamente 1 MB, orientado a inferencia ligera en CPU o en el navegador.
- Voz concreta identificada por el sufijo "nicole"; el conjunto de voces se gestiona en la aplicación TTSFree4U, no en este repositorio.
- Ejecución en entornos sin GPU gracias al formato ONNX cuantizado.
- No hay evidencia de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo "thinking"; estas capacidades no aplican a un modelo TTS de este tipo.
- Soporte multilingüe: no disponible para esta voz; el ecosistema de origen documenta G2P de malayo en otra parte de la cadena.

## Casos de uso

- Integración en aplicaciones web de lectura en voz alta: cargar el fichero ONNX cuantizado (menos de 1 MB) en un runtime ONNX para el navegador y sintetizar frases cortas sin depender de un servidor TTS dedicado.
- Generación de avisos y notificaciones en sistemas embebidos: el tamaño reducido permite incluir una voz TTS en dispositivos con memoria restringida para avisos breves en tiempo real.
- Réplica de la voz "nicole" en la aplicación TTSFree4U: el repositorio existe precisamente para que la aplicación siga obteniendo los ficheros aunque el repositorio de origen se mueva, manteniendo la continuidad del servicio.
- Prototipado de interfaces de accesibilidad: usar la voz para pruebas de lectores de pantalla o asistentes de accesibilidad en entornos de desarrollo con recursos limitados.
- Benchmarking de inferencia TTS ligera: comparar latencia y calidad de una voz de 1 M de parámetros cuantizada frente a modelos TTS más grandes en el mismo hardware.
- Archivado y auditoría de artefactos de IA: el repositorio incluye valores SHA-256 verificados frente al origen, lo que permite auditar la integridad de los pesos en cadenas de suministro de software.
- Generación de contenido de audio a pequeña escala en pipelines de CI: sintetizar mensajes de prueba o locuciones de demostración en entornos de integración continua sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del fichero (993.584 bytes, menos de 1 MB), el modelo cabe en memoria RAM de cualquier dispositivo, incluidos móviles y navegadores.
- GPU recomendadas: no se requiere GPU; el formato ONNX cuantizado está pensado para ejecución en CPU.
- ¿Cabe en GPU de consumo? Sí, con margen muy amplio; también cabe en CPU y en entornos WASM/ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime (nativo, Web y móvil); no hay evidencia de ficheros GGUF, convertidores a llama.cpp/Ollama ni configuración para vLLM o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ttsfree/mirror-suarify-kecil-tts-1m-nicole` | ~1 M (según nombre) | no aplica | no disponible | CC BY 4.0 | Hugging Face (espejo) |
| `Suarify/kecil-tts-1m-nicole` (origen) | ~1 M (según nombre) | no aplica | no disponible | CC BY 4.0 | Hugging Face (origen) |
| Kokoro-82M (linaje citado) | 82 M | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| Paradee-8M (arquitectura citada) | 8 M | no aplica | no disponible en esta ficha | Apache-2.0 | según nota de licencia del origen |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada. La comparación se limita a parámetros, licencia y procedencia según las notas de la model card.

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan arquitectura, idiomas, datos de entrenamiento ni benchmarks; cualquier evaluación de calidad requiere pruebas propias.
- El repositorio es un espejo sin soporte: los autores originales del espejo no garantizan actualizaciones, correcciones ni mantenimiento.
- Licencia CC BY 4.0: el uso comercial está permitido, pero exige atribución adecuada, enlace a la licencia e indicación de cambios; conviene conservar las notas de atribución de la model card.
- Cadena de licencias del origen: el modelo deriva de Kecil-TTS (CC BY 4.0), con habla sintética de Chatterbox Multilingual (MIT), voces de referencia Kokoro-82M (Apache-2.0) y arquitectura Paradee-8M (Apache-2.0); parte del G2P del ecosistema usa un léxico CC BY-SA 4.0. Es necesario cumplir todas las atribuciones si se redistribuye.
- Riesgo de alucinación: no aplica en el sentido de un modelo de lenguaje, pero un TTS puede producir pronunciaciones erróneas o artefactos de audio; no hay evaluación publicada de inteligibilidad.
- Sesgos: no disponibles; no hay información sobre el hablante de la voz "nicole" ni sobre su cobertura dialectal.
- Restricciones de idioma: no se especifica qué idioma sintetiza esta voz concreta.
- El repositorio registra 0 descargas y 0 likes y un tamaño de 0.0 GB, consistente con un único fichero de menos de 1 MB; no hay señales de adopción ni de validación comunitaria.
- Para producción: al no haber benchmarks ni pruebas de estrés, conviene validar la calidad de audio y la latencia en el hardware objetivo antes de desplegar.

## Enlaces

- Repositorio del espejo: https://huggingface.co/ttsfree/mirror-suarify-kecil-tts-1m-nicole
- Repositorio de origen: https://huggingface.co/Suarify/kecil-tts-1m-nicole
- Aplicación que consume el modelo: https://ttsfree4u.vercel.app
- Texto legal de la licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/legalcode
- Nota de licencias de TTSFree4U (ruta citada en la model card): `src/lib/tts/ms-frontend/NOTICE` (no se provide enlace directo en la información disponible)
