# StrumWorks/Unravel_Runtime

## Resumen

Unravel_Runtime es un repositorio de distribución de modelos de separación de fuentes de audio (audio source separation) publicado por StrumWorks. No se trata de un modelo de lenguaje ni de un modelo entrenado por el autor, sino de un paquete de pesos ya existentes convertidos a formatos ejecutables (ONNX y MLX) y organizados con la misma estructura de carpetas que utiliza la aplicación de escritorio Unravel. El repositorio incluye además un catálogo firmado con Ed25519 que la aplicación verifica antes de leerlo, y fija cada descarga a un commit concreto con comprobación de tamaño y SHA-256.

El contenido abarca varios separadores de la familia Demucs/RoFormer/SCNet: HTDemucs de 6 fuentes (conversión MLX, unos 110 MB), MDX23C DrumSep para separación de batería en seis partes (ONNX, unos 438 MB), Mel-Band RoFormer four-stem Large v1 para batería (ONNX, unos 1,1 GB) y SCNet Large para bajo (ONNX, unos 171 MB), además de un modelo BS-RoFormer SW para guitarra. Todos los pesos se ejecutan localmente en el Mac del usuario; no se sube audio a ningún servidor.

La relevancia de este repositorio es práctica: empaqueta modelos de separación de fuentes con licencias heterogéneas (Apache-2.0, MIT, research-only y sin resolver), documenta el origen y la revisión de cada uno y ofrece un mecanismo de integridad verificable. Es útil para quien quiera reproducir el pipeline de Unravel o reutilizar sus conversiones, pero no es un modelo único con parámetros, contexto o idiomas en el sentido habitual de las fichas de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos de separación de fuentes (HTDemucs, MDX23C, Mel-Band RoFormer, SCNet, BS-RoFormer); no es un transformer de lenguaje |
| Parametros totales | No disponible (depende de cada modelo del paquete) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de audio, no de texto) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos en safetensors y ONNX, sin indicación de cuantización |
| Idiomas soportados | No disponible (procesa audio, no texto) |
| Licencia | unravel-mixed-licenses (licencias por modelo: Apache-2.0, MIT, research-only, unresolved) |
| Formato de pesos | safetensors (HTDemucs MLX), ONNX (resto), JSON de configuración y catálogo firmado |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: reúne conversiones de arquitecturas de separación de audio ya publicadas. HTDemucs 6-source se distribuye como conversión a MLX con pesos en safetensors y un JSON de configuración asociado. MDX23C DrumSep se ofrece como conversión ONNX para separar batería en seis partes. Mel-Band RoFormer four-stem Large v1 se entrega como ONNX troceado en diez partes más un fichero completo de aproximadamente 1,1 GB, pensado para separar batería dentro de un esquema de cuatro stems. SCNet Large (versión de starrytong, corregida) se usa para el bajo, y BS-RoFormer SW (corregido) para la guitarra.

No hay información sobre datasets de entrenamiento, número de horas de audio, composición de los datos ni procesos de ajuste fino, ya que son modelos de terceros convertidos. La innovación técnica del repositorio está en la infraestructura de distribución: catálogo firmado con Ed25519, verificación de firma con claves embebidas en la app, fijación de cada descarga a un commit exacto y comprobación de tamaño y SHA-256 por fichero. También es destacable el troceado de modelos grandes en partes ONNX (por ejemplo, las diez partes de Mel-Band RoFormer) para facilitar la carga y la verificación.

## Capacidades

- Separación de fuentes de audio en stems: HTDemucs 6-source permite obtener seis componentes a partir de una mezcla.
- Separación de batería en seis partes con MDX23C DrumSep (bombo, caja, charles, toms, etc., según el modelo original).
- Extracción de batería dentro de un esquema de cuatro stems con Mel-Band RoFormer four-stem Large v1.
- Extracción de bajo con SCNet Large.
- Extracción de guitarra con BS-RoFormer SW.
- Ejecución local en Mac, sin subida de audio a servidores externos.
- Verificación de integridad de los pesos mediante SHA-256 y de la lista de modelos mediante firma Ed25519.
- No dispone de generación de texto, razonamiento, código, tool calling ni capacidades multilingües.

## Casos de uso

- Producción musical y remezclas: usar HTDemucs 6-source para aislar voces, batería, bajo y otros componentes de una mezcla y reconstruirla con niveles o efectos distintos por stem.
- Edición de batería en detalle: emplear MDX23C DrumSep para separar bombo, caja y charles y aplicar procesado independiente a cada pieza antes de volver a mezclar.
- Limpieza de pistas para directo: extraer la batería con Mel-Band RoFormer y sustituirla por una pista programada manteniendo el resto de la mezcla intacta.
- Transcripción y análisis musical: aislar bajo con SCNet Large para facilitar la transcripción de líneas de bajo o el análisis armónico.
- Práctica de instrumento: extraer la guitarra con BS-RoFormer SW para estudiar una parte concreta sin la interferencia del resto de la mezcla.
- Desarrollo de aplicaciones de audio en macOS: integrar el catálogo firmado y los modelos ONNX en una app de escritorio que necesite separación local y verificable, reutilizando el esquema de carpetas de Unravel.
- Investigación en separación de fuentes: comparar las conversiones ONNX y MLX de distintos separadores sobre un mismo conjunto de mezclas para evaluar calidad y coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Los pesos van desde unos 110 MB (HTDemucs MLX) hasta aproximadamente 1,1 GB (Mel-Band RoFormer completo), lo que sugiere requisitos de memoria moderados, pero no se documentan cifras de VRAM.
- GPU recomendadas: no disponible. El repositorio está orientado a ejecución local en Mac, con conversiones MLX y ONNX.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el tamaño de los ficheros es compatible con equipos de consumo, pero no se confirma.
- Opciones de despliegue: ejecución mediante la app Unravel o mediante runtimes ONNX y MLX propios; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unravel_Runtime (paquete) | Conjunto de separadores de audio | 5,2 GB de repo | safetensors, ONNX | Mixta por modelo | Hugging Face |
| HTDemucs 6-source (original) | Separador de 6 fuentes | No disponible | No disponible | No disponible | No disponible |
| Mel-Band RoFormer four-stem Large v1 (original) | Separador de 4 stems | No disponible | No disponible | Apache-2.0 (según el paquete) | No disponible |
| SCNet Large (original, starrytong) | Separador de bajo | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier ficha que lo trate como LLM sería incorrecta.
- Licencias heterogéneas: algunos modelos son research-only (HTDemucs 6-source) y otros tienen estado unresolved (MDX23C DrumSep, SCNet, BS-RoFormer), por lo que no está claro que se permita su redistribución o uso comercial.
- El propio autor advierte que no todos los modelos están autorizados para redistribución; conviene revisar LICENSE.md antes de reutilizar los pesos.
- Riesgo de artefactos de separación (sangrado entre stems, pérdida de transitorios) inherente a los modelos de source separation; no se documentan métricas de calidad en el repositorio.
- Dependencia de la app Unravel y de su catálogo firmado: fuera de ese ecosistema hay que gestionar manualmente la verificación de integridad.
- No se documentan idiomas ni contexto porque no aplican; no hay información sobre sesgos en el sentido de modelos de lenguaje.
- El repositorio se actualizó por última vez el 26 de octubre de 2026 y no registra descargas, lo que limita la validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/StrumWorks/Unravel_Runtime
- Licencias del paquete: LICENSE.md dentro del repositorio (referenciado en la model card)
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
