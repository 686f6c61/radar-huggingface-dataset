# ttsfree/mirror-datmt24-pocket-voices

## Resumen

`ttsfree/mirror-datmt24-pocket-voices` es un espejo sin modificaciones de los ficheros de ejecución del repositorio original `datmt24/pocket-voices`. Lo mantiene el proyecto TTSFree4U (https://ttsfree4u.vercel.app) para que las voces sigan funcionando si el repositorio de origen se mueve o desaparece. No es un modelo entrenado por el autor del espejo: la autoría y todos los derechos permanecen en los autores originales, y el espejo no añade ninguna licencia nueva.

El contenido concreto de este repositorio es un único fichero ONNX en precisión FP16 (`onnx/ko/model_fp16.onnx`, 14.336.944 bytes) correspondiente a la variante coreana ("ko") del sistema de síntesis de voz Pocket Voices. Se trata, por tanto, de un modelo de texto a voz (TTS) y no de un modelo de lenguaje: no genera texto ni razona, sino audio a partir de texto en coreano.

Su relevancia es acotada pero práctica: permite a desarrolladores reproducir y verificar la integridad del artefacto de inferencia (SHA-256 publicado) y disponer de una fuente alternativa de un modelo TTS pequeño (14,3 MB) y desplegable en CPU mediante ONNX Runtime. La información pública sobre arquitectura y entrenamiento es muy limitada, ya que la model card del espejo solo documenta ficheros, hashes y notas de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; artefacto en formato ONNX, sin descripción arquitectónica en la model card) |
| Parametros totales | no disponible (el fichero FP16 ocupa 14.336.944 bytes) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (solo se distribuye FP16 en ONNX) |
| Idiomas soportados | coreano (variante `ko`, según la ruta del fichero) |
| Licencia | Apache-2.0 (según la model card de origen); ver restricciones adicionales de componentes en la sección de limitaciones |
| Formato de pesos | ONNX (`onnx/ko/model_fp16.onnx`, FP16) |

## Arquitectura y entrenamiento

La model card del espejo no describe la arquitectura interna del modelo. El único detalle técnico explícito es que se distribuye como grafo ONNX en FP16 y que pertenece a la variante coreana de Pocket Voices. Según las notas de atribución de TTSFree4U incluidas en la card, los pesos coreanos proceden de `datmt24/pocket-voices` y se entrenaron con audio sintético de un "teacher" derivado de VoxCPM2 (Apache-2.0), sin grabaciones de personas reales.

Las mismas notas indican que existe una variante fine-tuned a partir de una base `hifi_tts_92` (CC BY 4.0) sobre el dataset Jieun (Korean Single Speaker Speech Dataset, CC BY-NC-SA 4.0), así como componentes asociados al proyecto: un frontend de fonemización coreana con tabla de hanja en CC0, el fonemizador eSpeak-NG (GPL-3.0-or-later) y, en el nivel "premium", pesos Phonon de 40M parámetros de Gradium (CC BY-NC 4.0). No se dispone de datos sobre número de tokens, horas de audio, esquema de entrenamiento (RLHF/DPO no aplica a TTS) ni innovaciones técnicas como decodificación especulativa.

## Capacidades

- Síntesis de voz (texto a audio) en coreano a partir de texto de entrada.
- Ejecución mediante ONNX Runtime, con pesos en FP16 y un tamaño de fichero de 14,3 MB.
- Integración en el frontend de TTSFree4U, que aporta la conversión de texto a fonemas para coreano (incluida una tabla de hanja).
- Reproducibilidad verificable: el fichero está pinneado a la revisión `b42bb3d1bd2a88185d1d06e3476966f345a56619` del origen y con SHA-256 publicado.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente.
- No consta soporte multilingüe más allá de la variante coreana incluida en este repositorio.

## Casos de uso

- Lectura de contenido en coreano en aplicaciones web: cargar el ONNX en el navegador o en un servicio ligero (por ejemplo, con ONNX Runtime Web o un backend Python) para convertir artículos o avisos en audio, aprovechando que el fichero de pesos son solo 14,3 MB.
- Integración en la web de TTSFree4U como fuente de respaldo: si el repositorio original `datmt24/pocket-voices` deja de estar disponible, el espejo permite seguir sirviendo las mismas voces con integridad verificada por SHA-256.
- Aprendizaje de idiomas: generación de locuciones bajo demanda para practicar pronunciación de coreano en aplicaciones didácticas, sin coste de API externa.
- Accesibilidad: conversión de texto a audio para usuarios con discapacidad visual en interfaces en coreano, ejecutándose en local sin depender de servicios en la nube.
- Pruebas de integración y CI: verificar en pipelines la descarga y el hash (`6f6c60f039bd5a7aba3277306305e7076d1d4c93435c5e4734cf1611c126730f`) del artefacto antes de desplegarlo, gracias a que el espejo documenta tamaño y SHA-256.
- Prototipado de asistentes de voz en coreano: usar el modelo como motor TTS de baja huella en prototipos que combinen un LLM externo con salida hablada.
- Archivado y trazabilidad de artefactos: conservar una copia pinneada de una revisión concreta para auditoría de licencias y reproducibilidad de builds.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: el fichero FP16 ocupa 14,3 MB, por lo que los pesos caben holgadamente en cualquier GPU; la mayor parte del consumo proviene de los buffers intermedios y de la síntesis de audio, no del propio fichero.
- GPU: no se especifican requisitos; al tratarse de un ONNX de 14 MB es razonable ejecutarlo en CPU, aunque la model card no publica cifras de latencia.
- GPU de consumo: cabe sin problema en cualquier GPU de consumo actual (por ejemplo, RTX 3060, RTX 4090) y también en dispositivos sin GPU dedicada mediante ejecución en CPU.
- Despliegue: ONNX Runtime (Python, C++, Web) y cualquier runtime compatible con ONNX; no hay evidencias de soporte nativo para vLLM, llama.cpp, Ollama o TGI, que no están orientados a modelos TTS.
- Latencia y throughput: no disponibles. No se publican métricas de tiempo real ni de factor de tiempo real (RTF).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ttsfree/mirror-datmt24-pocket-voices` | TTS (ONNX FP16) | 14.336.944 bytes (fichero) | Coreano (`ko`) | Apache-2.0 (según card de origen) | Hugging Face, espejo |
| `datmt24/pocket-voices` (origen) | TTS | no disponible | Coreano (`ko`) | Apache-2.0 (según card) | Hugging Face |
| VoxCPM2 (usado como teacher sintético) | TTS | no disponible | no disponible | Apache-2.0 | Referenciado en la model card |
| Phonon (Gradium, nivel premium) | TTS | 40M parámetros | no disponible | CC BY-NC 4.0 (no comercial) | Referenciado en la model card |

No se dispone de datos de rendimiento ni de parámetros de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo, no un modelo propio: cualquier cambio, soporte o corrección debe remitirse a `datmt24/pocket-voices`.
- La model card no documenta arquitectura, entrenamiento, idiomas distintos del coreano ni métricas de calidad; no es posible evaluar objetivamente la fidelidad de la síntesis.
- Riesgo de artefactos de calidad: según las notas, los pesos coreanos originales se entrenaron con audio sintético de un teacher (VoxCPM2), lo que puede implicar limitaciones acústicas frente a modelos entrenados con audio humano de alta calidad; no se cuantifica.
- Sesgos y pronunciación: no hay información sobre cobertura de palabras, nombres propios o hanja; el manejo de hanja depende del frontend externo (tabla CC0) y no del propio fichero ONNX.
- Licencias anidadas con restricciones no comerciales: la dataset Jieun (KSS) es CC BY-NC-SA 4.0 y el nivel "premium" (Phonon, 40M) es CC BY-NC 4.0. La nota de TTSFree4U advierte explícitamente de que deben eliminarse o relicenciarse antes de usar publicidad o planes de pago.
- Componentes con licencias copyleft o distintas: eSpeak-NG es GPL-3.0-or-later y hifi_tts_92 es CC BY 4.0; conviene revisar las obligaciones de cada una antes de redistribuir.
- El nombre visible ("Jieun" y otros) ha sido asignado por el proyecto TTSFree4U, no por los autores originales.
- Repositorio sin descargas ni likes en el momento de la consulta; tamaño de repo 0.0 GB en la ficha de Hugging Face (posible inconsistencia con los 14,3 MB del fichero).
- Pinneado a una revisión concreta (`b42bb3d1...`): si el origen corrige errores, este espejo no los incorporará automáticamente.

## Enlaces

- Repositorio del espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-datmt24-pocket-voices
- Repositorio original: https://huggingface.co/datmt24/pocket-voices
- Proyecto consumidor (TTSFree4U): https://ttsfree4u.vercel.app
- Fichero de pesos: `onnx/ko/model_fp16.onnx` (revisión `b42bb3d1bd2a88185d1d06e3476966f345a56619`, SHA-256 `6f6c60f039bd5a7aba3277306305e7076d1d4c93435c5e4734cf1611c126730f`)
- Licencias de terceros del frontend coreano: `src/lib/tts/ko-frontend/THIRD_PARTY_LICENSES.md` (ruta citada en la model card, sin URL directa disponible)
- Repositorio de voces Phonon: https://huggingface.co/gradium/phonon-voices (citado en la model card)
