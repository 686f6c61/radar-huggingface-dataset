# zelusmeetai/MiniCPM5-2B-Q4_0-GGUF

## Resumen

MiniCPM5-2B-Q4_0-GGUF es una cuantización en formato GGUF del modelo MiniCPM5-2B de OpenBMB, publicada por el usuario zelusmeetai. Se trata de una versión "pura" en Q4_0, es decir, todos los pesos de bloque se mantienen en cuantización Q4_0 sin mezclar con K-quants ni Q4_1, a diferencia de los GGUF publicados originalmente. El modelo base cuenta con 2.516.756.480 parámetros (aproximadamente 2,5 mil millones) y está orientado a inferencia conversacional.

La relevancia de esta ficha radica en su propósito específico: el backend Qualcomm Hexagon (NPU) de llama.cpp y ciertos auto-tests de GPU requieren pesos de bloque en Q4_0 puro, algo que los GGUF estándar no garantizan. Esta cuantización resuelve ese problema de compatibilidad para despliegues on-device.

El repositorio ocupa 1,4 GB y se distribuye bajo licencia Apache-2.0. La información pública disponible sobre el modelo es limitada: no se detallan idiomas soportados, pipeline ni resultados de benchmarks, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM5-2B de OpenBMB) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (bloques completos en Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `MiniCPM5-2B-Q4_0.gguf`, 1.421.419.488 bytes) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base MiniCPM5-2B en la documentación proporcionada. El modelo original procede de OpenBMB y se distribuye también en formato GGUF; esta ficha corresponde exclusivamente a la cuantización, no al entrenamiento.

El proceso de creación de esta cuantización está documentado con precisión: se parte de `MiniCPM5-2B-Q8_0.gguf` del repositorio openbmb/MiniCPM5-2B-GGUF (commit `8ad02b786ab81e33d465e1c80562640c55ab2877`, SHA-256 `c5415f8989bf88a8288f1b55a3cc371af53c07b0faa220a63bd7a990cfaba078`) y se aplica `llama-quantize` de la release b12774 de llama.cpp con el comando `llama-quantize --allow-requantize --pure ... Q4_0`. El resultado conserva todos los pesos de bloque en Q4_0, requisito del backend Hexagon de llama.cpp. El SHA-256 del fichero resultante es `1cc00e718c2afe0b93764f366751c723a5b16280c87d4e65862eb15d026442e7`.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Ejecución on-device mediante llama.cpp, incluido el backend Hexagon para NPU de Qualcomm.
- No se documentan capacidades específicas de razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo en la información disponible.

## Casos de uso

- Inferencia en dispositivos con NPU Qualcomm: el formato Q4_0 puro es requisito del backend Hexagon de llama.cpp, por lo que este GGUF permite desplegar el modelo en hardware móvil con aceleración por NPU, algo que los GGUF mixtos no garantizan.
- Auto-tests de GPU en pipelines de CI: los tests que requieren pesos de bloque Q4_0 pueden usar este fichero como entrada determinista, verificando la integridad mediante el SHA-256 publicado.
- Prototipado de asistentes conversacionales ligeros: con 2,5 mil millones de parámetros y 1,4 GB en disco, cabe en entornos con recursos limitados para pruebas de diálogo.
- Despliegue en estaciones de trabajo sin GPU dedicada: al ser GGUF ejecutable con llama.cpp en CPU, permite servir el modelo en máquinas modestas.
- Reproducibilidad de cuantizaciones: el comando y las versiones exactas documentadas permiten reproducir el fichero y comparar resultados frente a otras cuantizaciones del mismo modelo base.
- Integración en aplicaciones de escritorio o embebidas: el tamaño reducido y el formato GGUF facilitan su empaquetado en aplicaciones que ejecutan modelos localmente sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB solo para los pesos en Q4_0; el consumo real añade memoria para el contexto KV, no cuantificada en la documentación.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: por tamaño (1,4 GB de pesos), es compatible con GPUs de consumo con suficiente VRAM libre, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: llama.cpp (incluido el backend Hexagon para NPU Qualcomm); otras herramientas no se mencionan explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-Q4_0-GGUF (esta ficha) | 2.516.756.480 | no disponible | Q4_0 puro | Apache-2.0 | Orientado a backend Hexagon y auto-tests |
| openbmb/MiniCPM5-2B-GGUF (base) | 2.516.756.480 | no disponible | Q8_0 y otras (mezcla de K-quants/Q4_1) | Apache-2.0 | GGUF original de OpenBMB |
| Otras cuantizaciones Q4_0 de MiniCPM5-2B | 2.516.756.480 | no disponible | Q4_0 | Apache-2.0 | No disponibles en la información proporcionada |

No se dispone de datos de rendimiento comparado con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- La cuantización Q4_0 introduce pérdida de precisión frente al modelo en Q8_0 o en precisión completa; no se documenta la magnitud de esa degradación.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos generativos; no cuantificado en la documentación.
- Idiomas soportados no especificados: no puede asumirse un rendimiento multilingüe sin verificación.
- El repositorio declara Apache-2.0, pero el autor advierte que los repositorios de origen no incluyen fichero LICENSE; el incluido aquí es el texto canónico de Apache-2.0. Conviene verificar la licencia del modelo base antes de uso comercial.
- La cuantización está pensada para un backend concreto (Hexagon) y auto-tests; puede no ser óptima para otros entornos.
- El repositorio no registra descargas ni likes, y no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/zelusmeetai/MiniCPM5-2B-Q4_0-GGUF
- Modelo base (GGUF): https://huggingface.co/openbmb/MiniCPM5-2B-GGUF
- Repositorio de llama.cpp (release b12774): https://github.com/ggml-org/llama.cpp
- Texto canónico de la licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
