# zelusmeetai/MiniCPM5-15B-A2.5B-Uncensored-Q4_0-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-Q4_0-GGUF es una cuantizacion en formato GGUF de tipo Q4_0 puro del modelo AtomicChat/MiniCPM5-15B-A2.5B-Uncensored-GGUF, publicada por el usuario zelusmeetai. No se trata de un modelo entrenado desde cero, sino de un artefacto de cuantizacion derivado: parte del fichero Q8_0 del repositorio original y lo re-cuantiza integramente a bloques Q4_0 mediante `llama-quantize` de llama.cpp (release b13042).

El interes practico de esta publicacion es la homogeneidad del formato. El backend Qualcomm Hexagon (NPU) de llama.cpp y las pruebas de auto-diagnostico en GPU requieren pesos en bloques Q4_0 puros, mientras que los GGUF publicados habitualmente mezclan tipos de cuantizacion. Esta version mantiene todos los bloques en Q4_0, lo que la hace compatible con esos entornos de ejecucion especificos.

El modelo subyacente, segun el nombre, tendria 15.000 millones de parametros totales con 2.500 millones activos (presumiblemente una arquitectura MoE), y una variante "uncensored" que reduce los filtros de rechazo. La informacion disponible sobre el modelo original es escasa: no se publican detalles de arquitectura, datos de entrenamiento ni benchmarks en la model card de esta cuantizacion. El fichero pesa 8.474.916.928 bytes (unos 8,5 GB) y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE: 15B totales, 2,5B activos) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2,5B (segun denominacion del modelo, no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (bloques homogeneos) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero unico de 8.474.916.928 bytes) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo original en la model card proporcionada. La denominacion "A2.5B" junto con los 15B totales apunta a un diseno de mezcla de expertos (MoE) con aproximadamente 2,5 mil millones de parametros activos por token, pero este dato no aparece confirmado en la documentacion disponible.

Respecto al proceso de cuantizacion, si esta documentado con precision: se parte del fichero `MiniCPM5-15B-A2.5B-Uncensored-Q8_0.gguf` del repositorio AtomicChat (commit `cdc47a4106408f139b57c5cb36185cd9c2696c0c`, SHA-256 `1bd737b56766ffdff48182b6167d5f60dfc3210fe2c0c78b7c31abe59263c768`), y se aplica `llama-quantize --allow-requantize --pure ... Q4_0` con la release b13042 de llama.cpp. El resultado es un GGUF con todos los pesos en Q4_0, sin mezcla de tipos. El SHA-256 del fichero final es `ebc0255fa84ef67ece18ce8289cef73b1fbdb2dadbd9eddc65e44a55548610f2`. No hay informacion sobre datos de entrenamiento, tokens procesados ni etapas de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` figura en la metadata del repositorio).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere uso a traves de APIs de inferencia desplegadas.
- Ejecucion en llama.cpp, incluyendo el backend Qualcomm Hexagon (NPU) gracias al formato Q4_0 puro.
- Despliegue on-device (tag `on-device`), orientado a entornos con recursos limitados.
- Variante "uncensored": el modelo original reduce los filtros de rechazo, aunque no se detalla el alcance ni el metodo.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia en dispositivos con NPU Qualcomm: el formato Q4_0 puro permite ejecutar el modelo en el backend Hexagon de llama.cpp, adecuado para telefonos o equipos de borde con acelerador NPU.
- Pruebas de auto-diagnostico en GPU: el autor menciona que su "GPU self-test" requiere bloques Q4_0, por lo que este fichero sirve para validar pipelines de inferencia antes de desplegar variantes mixtas.
- Despliegue local en equipos de sobremesa: con 8,5 GB de pesos, el modelo cabe en GPUs de consumo con 12 GB o mas de VRAM, permitiendo ejecucion offline sin dependencia de la nube.
- Generacion de texto sin restricciones tematicas: la variante uncensored puede emplearse en entornos de investigacion donde se estudia el comportamiento de modelos sin filtros de rechazo, siempre con supervision humana.
- Prototipado rapido de asistentes conversacionales: al ser un GGUF compatible con llama.cpp, se integra facilmente en aplicaciones de chat locales mediante Ollama o librerias equivalentes.
- Evaluacion comparativa de cuantizaciones: sirve como referencia Q4_0 pura frente a las versiones mixtas del repositorio original, util para medir la perdida de calidad asociada a la cuantizacion.
- Reproducibilidad de pipelines de cuantizacion: el comando exacto y los hashes documentados permiten replicar el proceso en otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,5 GB solo para los pesos; con overhead de contexto y cache KV, se recomienda al menos 10-12 GB de VRAM.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090, A100 o H100 para despliegues con contexto amplio; GPUs con 12 GB (RTX 3060 12GB, RTX 4070) pueden ejecutarlo con contexto reducido.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (incluido el backend Hexagon para NPU Qualcomm), Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Uncensored-Q4_0 (este) | 15B (2,5B activos, segun nombre) | no disponible | GGUF Q4_0 puro | Apache-2.0 | Hugging Face |
| AtomicChat/MiniCPM5-15B-A2.5B-Uncensored-GGUF (original) | 15B (2,5B activos, segun nombre) | no disponible | GGUF mixto (Q8_0 y otros) | Apache-2.0 | Hugging Face |
| MiniCPM original (familia) | 2,4B-8B segun version | variable | safetensors/GGUF | Apache-2.0 en versiones recientes | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al ser una variante "uncensored" es probable que el modelo original tenga filtros de seguridad reducidos, con mayor riesgo de generar contenido inapropiado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir afirmaciones falsas con aparente seguridad.
- La cuantizacion Q4_0 introduce perdida de precision respecto al Q8_0 original; no se han publicado evaluaciones de la degradacion resultante.
- No se especifican idiomas soportados ni longitud de contexto, lo que dificulta planificar despliegues multilingues o con contexto largo.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio fuente no incluye fichero LICENSE; el autor de esta cuantizacion anade el texto canonico de Apache-2.0.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.
- El tag `base_model` apunta a un GGUF ya cuantizado, no al modelo original en safetensors; la trazabilidad completa hasta el modelo base real no esta documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/MiniCPM5-15B-A2.5B-Uncensored-Q4_0-GGUF
- Modelo base (GGUF original): https://huggingface.co/AtomicChat/MiniCPM5-15B-A2.5B-Uncensored-GGUF
- llama.cpp (release b13042): https://github.com/ggml-org/llama.cpp
- Texto canonico de la licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
