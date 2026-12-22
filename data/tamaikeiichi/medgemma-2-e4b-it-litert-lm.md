# tamaikeiichi/medgemma-2-e4b-it-litert-lm

## Resumen

`tamaikeiichi/medgemma-2-e4b-it-litert-lm` es una copia redistribuida sin modificaciones del archivo `medgemma-2-e4b-it.litertlm`, una conversión al formato LiteRT-LM del modelo médico `google/medgemma-2-E4B-it` de Google. El repositorio lo mantiene el desarrollador tamaikeiichi para que la aplicación Android de código abierto MedGuidelines pueda descargar el modelo bajo demanda. No se trata de un fine-tuning ni de una versión cuantizada propia: el autor declara explícitamente que el binario es idéntico al publicado por `litert-community`.

El modelo subyacente, MedGemma 2 E4B IT, es un modelo de lenguaje multimodal orientado al dominio sanitario, distribuido bajo los términos HAI-DEF (Health AI Developer Foundations) de Google. El formato LiteRT-LM está pensado para inferencia en dispositivo (on-device), lo que permite ejecutar el modelo localmente en Android sin depender de servicios en la nube. El archivo pesa 4.692.606.976 bytes (aproximadamente 4,7 GB) y su integridad se verifica mediante el hash SHA-256 `559f7104cf562b26d201019879ab3f122b5566817915bdb3b86099c3e6f4d793`.

La relevancia de este repositorio es acotada: sirve como espejo de descarga para una aplicación concreta. Para cualquier uso distinto, la referencia canónica es el repositorio original de Google o el de `litert-community`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/medgemma-2-E4B-it; conversión a formato LiteRT-LM) |
| Parametros totales | no disponible (la nomenclatura E4B del modelo base sugiere del orden de 4.000 millones, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el artefacto es un binario `.litertlm` de 4,7 GB; no se detalla el esquema de cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | LiteRT-LM (`.litertlm`), un único archivo de 4.692.606.976 bytes |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura ni el proceso de entrenamiento. Indica únicamente que el archivo es una copia sin modificar de `medgemma-2-e4b-it.litertlm` procedente de `litert-community/medgemma-2-e4b-it-litert-lm`, y remite a la model card original de `google/medgemma-2-E4B-it` para obtener los detalles del modelo, la evaluación y las limitaciones.

El formato LiteRT-LM es el formato de Google para ejecutar modelos de lenguaje en dispositivos con recursos limitados, habitualmente mediante la librería LiteRT (anteriormente TensorFlow Lite). La conversión al formato `.litertlm` implica un empaquetado específico para inferencia on-device, pero no se documenta en esta ficha qué transformaciones concretas (cuantización, fusión de operadores, etc.) se aplicaron al modelo base.

## Capacidades

- Generación de texto en el dominio sanitario, heredada del modelo base MedGemma 2 E4B IT.
- Uso previsto en la aplicación MedGuidelines: doble comprobación de valores leídos de una fotografía de un informe de laboratorio.
- Ejecución local en dispositivo mediante LiteRT-LM, sin necesidad de conexión a un servidor de inferencia.
- Capacidades multimodales, de razonamiento, de código o de tool calling: no disponibles en la información proporcionada para este repositorio.

## Casos de uso

- Verificación de valores de analíticas en una app Android: MedGuidelines carga el archivo `.litertlm` y lo usa para contrastar los valores extraídos de la foto de un informe; el usuario debe confirmar siempre los valores manualmente.
- Procesamiento offline en entornos sanitarios sin conectividad: al ejecutarse en el dispositivo, el modelo no requiere enviar datos clínicos a un servicio externo.
- Prototipado de asistentes médicos en Android: el formato LiteRT-LM permite integrar el modelo en aplicaciones móviles mediante la librería LiteRT.
- Evaluación de modelos médicos on-device: útil para investigadores que quieran medir latencia y consumo de memoria de MedGemma 2 E4B en hardware móvil.
- Distribución reproducible de artefactos: el hash SHA-256 publicado permite verificar la integridad del binario en pipelines de descarga.
- Base para aplicaciones de educación sanitaria o consulta de guías clínicas en dispositivos personales, siempre con las advertencias de uso de HAI-DEF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la del modelo original `google/medgemma-2-E4B-it` para datos de evaluación.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo pesa 4,7 GB; se necesita al menos esa cantidad de memoria disponible en el dispositivo para cargarlo, más el overhead de la runtime LiteRT-LM (no disponible en la información proporcionada).
- GPU recomendadas: no disponible; el formato LiteRT-LM está orientado a aceleradores móviles (GPU/NPU del dispositivo) y a CPU.
- Cabe en GPU de consumo: no disponible; el binario de 4,7 GB excede la VRAM de muchas GPU de consumo, por lo que el despliegue previsto es en dispositivo móvil con memoria unificada.
- Opciones de despliegue: LiteRT-LM (librería `litert-lm`), integrado en la app Android MedGuidelines.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tamaikeiichi/medgemma-2-e4b-it-litert-lm | no disponible (E4B en el nombre) | no disponible | HAI-DEF | Hugging Face, copia redistribuida |
| google/medgemma-2-E4B-it | E4B (según nomenclatura) | no disponible | HAI-DEF | Hugging Face, modelo original |
| litert-community/medgemma-2-e4b-it-litert-lm | no disponible | no disponible | HAI-DEF | Hugging Face, fuente del binario |

Los tres repositorios contienen esencialmente el mismo modelo; la diferencia es el canal de distribución. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas médicas de otros proveedores.

## Limitaciones y advertencias

- MedGemma 2 no está destinado a diagnóstico clínico ni a decisiones de tratamiento sin verificación independiente por un profesional cualificado.
- En MedGuidelines solo se usa para doble comprobación de valores leídos de una foto de analítica; el usuario debe confirmar los valores.
- La licencia HAI-DEF impone los Health AI Developer Foundations Terms of Use y la HAI-DEF Prohibited Use Policy; cualquier redistribución debe acompañar una copia de los términos.
- El repositorio es una copia no modificada de un tercero; no hay garantías de mantenimiento ni de actualizaciones por parte del autor.
- No se documentan sesgos, riesgo de alucinación, idiomas soportados ni límites de contexto en la información disponible.
- El uso comercial está sujeto a los términos de HAI-DEF, que deben revisarse antes de desplegar en producción.
- El tamaño del binario (4,7 GB) puede ser problemático en dispositivos con almacenamiento o memoria limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tamaikeiichi/medgemma-2-e4b-it-litert-lm
- Repositorio fuente del binario: https://huggingface.co/litert-community/medgemma-2-e4b-it-litert-lm
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Aplicación MedGuidelines: https://github.com/tamaikeiichi/medGuidelines
- Términos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Política de uso prohibido HAI-DEF: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
