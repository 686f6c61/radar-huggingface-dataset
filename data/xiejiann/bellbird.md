# xiejiann/bellbird

## Resumen

Bellbird es un repositorio de modelos de síntesis de voz neuronal (TTS) para Android, distribuido como espejo internacional en Hugging Face del proyecto Bellbird (https://github.com/keanji-x/bellbird). El repositorio aloja el catálogo de modelos (`models.json`) y archivos `.bbpack` firmados que contienen pesos cuantizados en formato `.qtts` y subgrafos NPU precompilados para inferencia 100 % offline en dispositivos móviles.

El modelo subyacente es VoxCPM2 2.0B, desarrollado por OpenBMB y publicado bajo licencia Apache 2.0, sobre el que el autor ha realizado cuantización de pesos, conversión a contenedor `.qtts` de copia cero, compilación de subgrafos NPU para inferencia en dispositivo y empaquetado con integridad verificada mediante SHA-256 y firmas Ed25519.

Su relevancia actual radica en que demuestra un flujo completo de despliegue de TTS neuronal de 2.000 millones de parámetros en Android sin conexión a red ni servicios en la nube, con verificación criptográfica de los artefactos y sin dependencias de runtimes propietarios de terceros en los paquetes `.bbpack`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: VoxCPM2 de OpenBMB; el repositorio no detalla la arquitectura interna) |
| Parámetros totales | 2.0B (según la model card: "VoxCPM2 2.0B") |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Cuantización de pesos aplicada por el autor; el formato de contenedor es `.qtts`. No se especifican los esquemas concretos (INT8, INT4, etc.) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bbpack` (archivo firmado que contiene pesos `.qtts` y subgrafos NPU precompilados) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base VoxCPM2 más allá de su naturaleza como modelo de texto a voz neuronal de 2.000 millones de parámetros. El trabajo del autor consiste en modificaciones de despliegue: cuantización de pesos, conversión a contenedor `.qtts` de copia cero, compilación offline de subgrafos NPU y empaquetado `.bbpack` con verificación de integridad mediante SHA-256 y firmas Ed25519.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF, DPO). Tampoco se documentan innovaciones técnicas de decodificación o atención en la información proporcionada.

## Capacidades

- Síntesis de voz neuronal (text-to-speech) con inferencia 100 % offline en dispositivo Android.
- Clonación de voz, sujeta a la restricción de uso autorizado (solo voz propia o con consentimiento explícito previo).
- Ejecución local sin servicio hospedado en la nube.
- Inferencia acelerada mediante subgrafos NPU precompilados incluidos en los paquetes `.bbpack`.
- Verificación de integridad de artefactos mediante SHA-256 y firmas Ed25519.
- Selección de modelos dentro de la aplicación mediante el catálogo `models.json`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de visión o audio de entrada.

## Casos de uso

- Lectura de pantalla en Android: integración del motor TTS en aplicaciones de accesibilidad para leer notificaciones, mensajes y contenido en pantalla sin conexión a red, aprovechando la inferencia local y la aceleración NPU.
- Navegación y avisos por voz en vehículo o dispositivo sin conectividad: el modelo puede sintetizar instrucciones de forma totalmente local, lo que elimina la dependencia de servicios en la nube y reduce la latencia en entornos con cobertura intermitente.
- Audiolibros y lectura de documentos en dispositivo: conversión de texto a voz de artículos, EPUB o PDF directamente en el teléfono, con la ventaja de que los datos del usuario no salen del dispositivo.
- Asistentes personales offline: síntesis de respuestas de un asistente local en escenarios de privacidad estricta (sanidad, legal, banca) donde no se permite enviar texto a servicios externos.
- Aplicaciones de aprendizaje de idiomas: generación de pronunciaciones y ejercicios de escucha en dispositivo, con la posibilidad de empaquetar voces adicionales mediante el catálogo `models.json`.
- Accesibilidad para personas con discapacidad visual: motor TTS embebido en aplicaciones que requieren lectura de contenido en tiempo real sin depender de las voces del sistema operativo.
- Prototipado de voces personalizadas con consentimiento: creación de voces propias para aplicaciones de comunicación aumentativa, respetando la restricción de uso autorizado de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia orientada a dispositivos Android con NPU: los paquetes `.bbpack` incluyen subgrafos NPU precompilados, lo que indica que el despliegue previsto es en hardware móvil con acelerador neuronal.
- VRAM o memoria estimada: no disponible. El modelo base tiene 2.000 millones de parámetros, pero no se especifica el tamaño en disco de los pesos cuantizados en formato `.qtts`.
- GPU recomendadas: no disponible. El caso de uso declarado es Android con NPU, no GPU de escritorio.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: motor Bellbird para Android (inferencia offline en dispositivo). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bellbird (VoxCPM2 2.0B empaquetado) | 2.0B | No disponible | Apache 2.0 | Hugging Face (espejo) y GitHub | TTS offline para Android con paquetes `.bbpack` firmados |
| VoxCPM2 (OpenBMB) | 2.0B | No disponible | Apache 2.0 | Hugging Face | Modelo base upstream sin empaquetado móvil |
| Alternativas TTS offline para Android | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

La única comparación documentada es con el modelo base upstream VoxCPM2 de OpenBMB, del que Bellbird es un derivado con modificaciones de cuantización, empaquetado y compilación NPU.

## Limitaciones y advertencias

- La model card restringe la clonación de voz a la voz propia o a voces con consentimiento explícito previo; se prohíben usos de suplantación, fraude, engaño, acoso, desinformación o fines ilícitos.
- Los archivos se distribuyen "AS IS" según las secciones 7 y 8 de la Apache License 2.0, sin garantías de ningún tipo.
- El repositorio no documenta sesgos conocidos, tasas de alucinación ni limitaciones de idioma.
- No se especifican los idiomas soportados, lo que impide evaluar su cobertura multilingüe.
- No se detallan los esquemas de cuantización aplicados, por lo que no es posible estimar la pérdida de calidad respecto al modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.
- La fecha de creación y actualización indicada (diciembre de 2026) resulta anómala respecto a la fecha actual, lo que conviene verificar antes de usar el repositorio en producción.
- El despliegue está orientado a Android con NPU; no se documenta soporte para otros sistemas operativos ni para servidores.
- No se incluyen runtimes propietarios de terceros en los `.bbpack`, pero la verificación de firmas Ed25519 exige confiar en la clave pública del proyecto Bellbird.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xiejiann/bellbird
- Proyecto Bellbird en GitHub: https://github.com/keanji-x/bellbird
- Modelo base VoxCPM2 (OpenBMB): https://huggingface.co/openbmb/VoxCPM2
