# ttsfree/mirror-suarify-kucing-tts-gary-0.2

## Resumen

`ttsfree/mirror-suarify-kucing-tts-gary-0.2` es un espejo (mirror) sin modificaciones del repositorio `Suarify/kucing-tts-gary-0.2`, publicado por el proyecto TTSFree4U. Contiene un único artefacto de inferencia en formato ONNX cuantizado de 8,46 MB (`onnx/model_quantized.onnx`), correspondiente a la voz "gary" del sistema Kucing TTS, orientado a la síntesis de voz en malayo. El propósito del espejo es garantizar la continuidad del servicio de voces si el repositorio original desaparece o cambia de ubicación, por lo que el autor del espejo no introduce cambios ni licencias adicionales.

Técnicamente se trata de un modelo de texto a voz (TTS) de huella reducida, entrenado con audio sintético generado por un profesor (Chatterbox Multilingual, licencia MIT) y con linaje parcial de Paradee/Kokoro (Apache-2.0), según las notas de atribución de la model card. La cadena de licencias es Apache-2.0 para los pesos y el G2P de malayo, con un léxico embebido procedente de WikiPron/Wiktionary bajo CC BY-SA 4.0.

Es relevante ahora por dos motivos: demuestra un patrón de espejado reproducible (revisión original fijada y verificación por SHA-256) y permite a desarrolladores que necesiten TTS en malayo integrar una voz concreta con un único archivo ONNX de menos de 9 MB, sin depender de la disponibilidad del repositorio origen. La información pública disponible es escasa: no hay pipeline declarado, ni idiomas en los metadatos, ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (TTS) exportada a ONNX; arquitectura interna no disponible en la información proporcionada |
| Parámetros totales | No disponible (el artefacto cuantizado pesa 8.456.419 bytes) |
| Parámetros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantización | ONNX cuantizado (`onnx/model_quantized.onnx`); esquema de cuantización no especificado |
| Idiomas soportados | Malayo (según las notas de licencia de la model card: "Malay G2P"); los metadatos de idiomas no están disponibles |
| Licencia | Apache-2.0 (pesos y G2P de malayo); léxico embebido WikiPron/Wiktionary bajo CC BY-SA 4.0 |
| Formato de pesos | ONNX (un único archivo cuantizado) |

## Arquitectura y entrenamiento

La model card identifica el artefacto como un modelo TTS del sistema Kucing TTS, propietario original `Suarify`, con el identificador de voz `gary`. No se detalla la arquitectura interna (tipo de codificador de texto, decoder acústico o vocoder), el número de parámetros ni la configuración de capas. El único archivo distribuido es `onnx/model_quantized.onnx`, con SHA-256 `cdf2d0d20121f47782b76305da7f3504f7d5a0454a971a77199b0fdf75b37e7d`, verificado frente a la revisión fijada del repositorio origen `3bbeaaddb0c1780898f7f291772045736ae2e467`.

Según las notas de atribución, los pesos se entrenaron con audio sintético de profesor generado por Chatterbox Multilingual (MIT), con linaje parcial de Paradee/Kokoro (Apache-2.0) y usando audio de referencia de Kitten TTS únicamente como referencia (no como datos de entrenamiento redistribuidos). El frontend de texto incorpora un G2P de malayo con un léxico embebido procedente de WikiPron/Wiktionary (CC BY-SA 4.0), documentado en `src/lib/tts/ms-frontend/NOTICE`. No consta el número de horas de audio, el volumen de tokens de texto ni si hubo etapas de ajuste fino con preferencias.

## Capacidades

- Síntesis de voz en malayo a partir de texto, mediante el módulo G2P de malayo.
- Voz concreta identificada como `gary`, empaquetada como archivo ONNX cuantizado independiente.
- Inferencia con ONNX Runtime, sin necesidad de frameworks de deep learning completos.
- Ejecución en entornos con recursos limitados gracias al tamaño reducido del artefacto (8,46 MB).
- Distribución verificable: el espejo fija la revisión del origen y publica el SHA-256 del archivo.
- No consta soporte de control de emociones, estilo, clonación de voz, tool calling, razonamiento multimodal ni otras capacidades avanzadas.

## Casos de uso

- Síntesis de voz para aplicaciones en malayo: integrar `onnx/model_quantized.onnx` con ONNX Runtime en un servicio backend que reciba texto y devuelva audio, con huella de memoria mínima.
- Lectura de contenido en voz alta en webs o apps para usuarios malayohablantes: el modelo permite generar audio en el servidor o en el cliente sin depender de APIs de TTS de terceros.
- Respaldos de disponibilidad para pipelines de TTS: al tratarse de un espejo con revisión fijada y hash verificado, un equipo puede consumirlo como fuente estable si el repositorio `Suarify/kucing-tts-gary-0.2` se mueve o se elimina.
- Sistemas embebidos y dispositivos de borde: un archivo ONNX de 8,46 MB es viable en dispositivos con poca memoria, donde modelos TTS de cientos de MB no caben.
- Prototipado rápido de asistentes de voz en malayo: permite validar la calidad de la voz `gary` antes de invertir en infraestructura de inferencia mayor.
- Auditoría de procedencia y licencias: el repositorio documenta la cadena de licencias (Apache-2.0 más léxico CC BY-SA 4.0) y los hashes, lo que facilita revisiones de cumplimiento en organizaciones que redistribuyen el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el artefacto ocupa 8,46 MB, por lo que el modelo cabe holgadamente en memoria de CPU o GPU consumer.
- GPU recomendadas: no hay requisitos publicados; cualquier GPU con soporte de ONNX Runtime es suficiente por tamaño, aunque la latencia real no está documentada.
- Cabe en GPU consumer: sí, en cualquier GPU moderna (por ejemplo, RTX 3060 o superiores) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, JavaScript/Web), servidores de inferencia compatibles con ONNX; no consta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ttsfree/mirror-suarify-kucing-tts-gary-0.2` | TTS (ONNX cuantizado) | 8,46 MB (artefacto) | No aplica | No disponible | Apache-2.0 (léxico CC BY-SA 4.0) | Hugging Face (espejo) |
| `Suarify/kucing-tts-gary-0.2` (origen) | TTS | No disponible | No aplica | No disponible | Apache-2.0 | Hugging Face |
| Kokoro (linaje Paradee/Kokoro) | TTS | No disponible en la información | No aplica | No disponible | Apache-2.0 (según notas) | Repositorio Paradee/Kokoro |
| Chatterbox Multilingual (profesor sintético) | TTS multilingüe | No disponible en la información | No aplica | No disponible | MIT (según notas) | Repositorio citado en la model card |

No hay datos comparativos de calidad ni benchmarks en la información proporcionada; la comparación se limita a procedencia y licencias.

## Limitaciones y advertencias

- Información muy escasa: no se publican arquitectura interna, parámetros, idiomas en metadatos ni benchmarks, lo que dificulta evaluar la calidad de la síntesis.
- Cobertura lingüística limitada: el G2P y el léxico apuntan a malayo; no consta soporte de otros idiomas.
- Riesgo de errores de pronunciación en palabras fuera del léxico embebido de WikiPron/Wiktionary.
- Licencia compuesta: los pesos son Apache-2.0, pero el léxico embebido es CC BY-SA 4.0; la redistribución debe respetar ambas condiciones.
- El espejo no añade garantías: el autor declara que todos los derechos permanecen en los autores originales y que no se introduce licencia nueva.
- Dependencia de la cadena de audio sintético del profesor (Chatterbox Multilingual, MIT; linaje Kokoro, Apache-2.0): cualquier uso comercial debe revisar las condiciones de esas fuentes.
- No consta que el modelo haya sido auditado para sesgos de voz, género o acento, ni que exista un vocabulario de pronunciación verificado por hablantes nativos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de uso ni de validación por la comunidad.
- El tamaño del repositorio reportado es 0.0 GB, coherente con el único archivo, pero no se dispone de más artefactos ni de documentación de inferencia.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/ttsfree/mirror-suarify-kucing-tts-gary-0.2
- Repositorio origen: https://huggingface.co/Suarify/kucing-tts-gary-0.2
- Servicio TTSFree4U: https://ttsfree4u.vercel.app
- Revisión fijada del origen: `3bbeaaddb0c1780898f7f291772045736ae2e467`
- Archivo de pesos: `onnx/model_quantized.onnx` (SHA-256 `cdf2d0d20121f47782b76305da7f3504f7d5a0454a971a77199b0fdf75b37e7d`)
- Licencia Apache 2.0: http://www.apache.org/licenses/LICENSE-2.0
