# x4k/kokoro_ru_fp16

## Resumen

Kokoro RU FP16 es una exportación a ONNX en precisión FP16 del modelo de síntesis de voz Kokoro-82M adaptado al ruso. Lo publica el usuario x4k a partir del port ruso zaakirio/kokoro-ru, que a su vez deriva del Kokoro-82M original de hexgrad. El objetivo es ofrecer un artefacto listo para inferencia sin necesidad de convertir checkpoints: los grafos ONNX y los paquetes de estilo ya vienen empaquetados.

El modelo resuelve la generación de voz en ruso con un tamaño reducido (82 millones de parámetros en el modelo base) y una licencia permisiva (OpenRAIL para los pesos, Apache-2.0 para el código según el upstream). Es relevante porque permite desplegar TTS en ruso en entornos con recursos limitados y en navegador mediante WebGPU, sin depender de servicios en la nube.

La ficha se basa únicamente en la información del repositorio de Hugging Face y en la model card citada; los detalles de entrenamiento, datos y benchmarks remiten al modelo upstream, ya que esta exportación no los documenta por separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (modelo TTS neuronal, exportado a ONNX) |
| Parámetros totales | 82 M (modelo base Kokoro-82M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (exportación incluida); el backend XCL Studio CPU requiere exportaciones Q8 separadas |
| Idiomas soportados | ruso (ru) |
| Licencia | openrail (pesos); Apache-2.0 para el código según el upstream |
| Formato de pesos | ONNX (model_fp16.onnx, model_dima_fp16.onnx); paquetes de estilo en float32 con forma (510, 256) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Kokoro-82M, un modelo de text-to-speech neuronal de 82 millones de parámetros. Esta publicación no entrena un modelo nuevo: exporta los pesos del port ruso zaakirio/kokoro-ru a grafos ONNX en FP16 para inferencia directa. El frontend fonético en ruso se compone de ru_g2p.py, kokoro-config.json y un directorio espeak-data precompilado; además, RUAccent descarga sus propios pesos desde ruaccent/accentuator, que deben cachearse por separado para uso offline.

No se documentan en esta ficha el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo upstream y deben consultarse en su model card. La innovación práctica de esta publicación es el empaquetado: tres voces (Sveta, Masha y Dima) con sus paquetes de estilo asociados y sin necesidad de convertir checkpoints.

## Capacidades

- Síntesis de voz (text-to-speech) en ruso a partir de texto.
- Tres voces predefinidas: Sveta y Masha con `onnx/model_fp16.onnx`, y Dima con `onnx/model_dima_fp16.onnx`.
- Paquetes de estilo por voz (`voices/sveta.bin`, `voices/masha.bin`, `voices/dima.bin`) que controlan las características de la voz generada.
- Frontend fonético ruso incluido mediante ru_g2p.py, kokoro-config.json y espeak-data.
- Acentuación léxica en ruso mediante RUAccent (descarga de pesos externa).
- Inferencia mediante backends de ONNX Runtime compatibles con grafos FP16; el upstream documenta la exportación FP16 base para WebGPU.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de artículos y documentos en ruso: el modelo convierte texto plano en audio con las tres voces disponibles, adecuado para aplicaciones de accesibilidad y lectura por voz en dispositivos con recursos limitados.
- Asistentes de voz en aplicaciones web: al ser una exportación ONNX FP16 y estar documentada para WebGPU, puede ejecutarse en el navegador del cliente sin enviar el texto a un servidor.
- Audiolibros y pódcasts automatizados: la generación por lotes con distintos paquetes de estilo permite producir narraciones con voces diferenciadas (Sveta, Masha y Dima) para contenido en ruso.
- Aprendizaje de idiomas: la síntesis con acentuación correcta mediante RUAccent resulta útil para generar materiales de escucha y pronunciación en ruso.
- Sistemas de megafonía y avisos automatizados: el tamaño reducido del modelo (repositorio de 0,3 GB) permite desplegarlo en hardware modesto para anuncios pregrabados o dinámicos en ruso.
- Integración en pipelines de accesibilidad para interfaces: conversión de notificaciones y mensajes de la interfaz a voz en ruso dentro de aplicaciones de escritorio o móviles que usen ONNX Runtime.
- Prototipado rápido de productos de voz en ruso: al no requerir conversión de checkpoints, el equipo puede evaluar la calidad de las voces y el frontend fonético antes de comprometerse con un despliegue mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 82 M de parámetros en FP16, los pesos ocupan aproximadamente 164 MB, a lo que se suman los paquetes de estilo y el frontend fonético. El repositorio completo ocupa 0,3 GB.
- GPU recomendadas: no disponible. El upstream documenta la exportación FP16 para WebGPU, lo que sugiere ejecución en navegador con aceleración gráfica.
- GPU de consumo: no se especifica compatibilidad con modelos concretos (RTX 4090, etc.); el tamaño reducido hace plausible su ejecución en hardware de consumo, pero no está confirmado en la información disponible.
- Opciones de despliegue: ONNX Runtime con soporte de grafos FP16; el backend CPU de XCL Studio espera las exportaciones Q8 separadas y no carga estos ficheros FP16 tal cual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kokoro RU FP16 (esta ficha) | 82 M | no disponible | ruso | openrail (pesos) | ONNX FP16 |
| Kokoro-82M (hexgrad) | 82 M | no disponible | multilingüe (según upstream) | no disponible en esta ficha | safetensors / ONNX (según upstream) |
| zaakirio/kokoro-ru | 82 M | no disponible | ruso | openrail (según esta model card) | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estas variantes entre sí.

## Limitaciones y advertencias

- Solo soporta ruso; no se documentan otros idiomas en esta exportación.
- La model card remite al upstream para datos de entrenamiento, atribución y limitaciones; esta publicación no los detalla.
- Los grafos FP16 requieren un backend de ONNX Runtime compatible; el backend CPU de XCL Studio no los carga y necesita las exportaciones Q8.
- RUAccent descarga pesos propios desde ruaccent/accentuator; para uso offline hay que cachearlos por separado.
- La licencia OpenRAIL impone restricciones de uso (cláusulas de uso responsable); conviene revisar sus términos antes de un uso comercial.
- Riesgo de alucinación o errores de pronunciación no cuantificado en la información disponible.
- Sesgos de voz y de acento no documentados en esta publicación.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/x4k/kokoro_ru_fp16
- Modelo upstream ruso: https://huggingface.co/zaakirio/kokoro-ru
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Pesos de acentuación: https://huggingface.co/ruaccent/accentuator
