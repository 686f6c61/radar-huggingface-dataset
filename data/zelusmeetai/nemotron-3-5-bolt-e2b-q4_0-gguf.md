# zelusmeetai/Nemotron-3.5-Bolt-E2B-Q4_0-GGUF

## Resumen

Nemotron-3.5-Bolt-E2B-Q4_0-GGUF es una cuantizacion en formato GGUF del modelo NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 desarrollado por NVIDIA. El trabajo de cuantizacion lo firma el usuario zelusmeetai y su particularidad es que mantiene todos los pesos de bloque en Q4_0 puro, sin mezclar tipos de cuantizacion. Esto es relevante porque el backend Qualcomm Hexagon (NPU) de llama.cpp y las pruebas de auto-verificacion en GPU exigen bloques Q4_0 homogeneos, y los GGUF publicados hasta ahora mezclaban otros tipos.

El modelo base es un transformer multimodal (incluye proyector de vision en f16) de 4.647.450.147 parametros totales, derivado a su vez de Gemma 4. El repositorio ocupa 3,6 GB y contiene dos ficheros: el GGUF cuantizado de 2,65 GB y el proyector de vision de 986 MB. La licencia es OpenMDW-1.1, con avisos de origen de Apache-2.0 por la ascendencia Gemma.

Su interes practico esta en el despliegue on-device: al ser una cuantizacion Q4_0 pura de un modelo de ~4,6B parametros con capacidad de vision, encaja en escenarios de inferencia local en hardware movil o en NPU Qualcomm mediante llama.cpp. El modelo no registra descargas ni likes en el momento de la consulta y no publica benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Nemotron-3.5-Bolt-E2B; ascendencia Gemma 4), con proyector de vision |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (pesos de bloque); proyector de vision en f16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (con avisos de origen Apache-2.0 de Gemma 4) |
| Formato de pesos | GGUF (llama.cpp); fichero principal de 2.650.803.008 B y mmproj de 985.655.040 B |

## Arquitectura y entrenamiento

El modelo base es un transformer de 4,647 mil millones de parametros con capacidad multimodal, ya que el repositorio incluye un proyector de vision (`mmproj-Nemotron-3.5-Bolt-E2B-f16.gguf`) copiado sin cambios del repositorio de origen. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original de NVIDIA y no se reproducen en esta ficha.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: se parte del GGUF Q8_0 de mradermacher y se re-cuantiza a Q4_0 con `llama-quantize --allow-requantize --pure` de llama.cpp release b13042. El flag `--pure` garantiza que todos los pesos de bloque queden en Q4_0, condicion necesaria para el backend Hexagon NPU de llama.cpp y para las pruebas de auto-verificacion en GPU del autor. El SHA-256 del fichero principal es `d134dc21426cc1090f1416b9e27a3392473799e5f6f5f7f4a1ecbbe3fe8054ef`.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Procesamiento de imagenes mediante el proyector de vision incluido (mmproj en f16).
- Inferencia on-device en llama.cpp, con soporte del backend Qualcomm Hexagon NPU.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Inferencia local en dispositivos moviles con NPU Qualcomm: el formato Q4_0 puro permite ejecutar el modelo en el backend Hexagon de llama.cpp, lo que habilita asistentes conversacionales sin conexion en telefonos y tablets de gama alta.
- Asistente multimodal en el borde: combinando el GGUF principal con el proyector de vision f16, se pueden construir aplicaciones de descripcion de imagenes o respuesta a preguntas visuales que corren integramente en el dispositivo.
- Prototipado de aplicaciones conversacionales: el modelo, de ~4,6B parametros y 2,65 GB en disco, se puede cargar en un portatil con GPU consumer para iterar rapidamente sobre prompts y flujos de dialogo.
- Verificacion de pipelines de cuantizacion: al ser una cuantizacion Q4_0 pura y reproducible (comando y SHA-256 documentados), sirve como referencia para validar herramientas de cuantizacion y comparar calidad frente a GGUF mixtos.
- Despliegue en entornos con restricciones de memoria: los 2,65 GB del fichero permiten ejecutar el modelo en sistemas embebidos o contenedores con poca RAM, algo inviable con el BF16 original.
- Evaluacion de la cadena Nemotron/Gemma en local: util para investigadores que quieran medir el comportamiento de un derivado de Gemma 4 cuantizado sin depender de infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con Q4_0 (2,65 GB de pesos mas overhead de contexto y cache KV); el proyector de vision anade ~1 GB adicional si se usa el modo multimodal.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090); en el extremo profesional, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas con 6 GB o mas; tambien en NPU Qualcomm Hexagon via llama.cpp.
- Opciones de despliegue: llama.cpp (incluido el backend Hexagon), Ollama (previa importacion del GGUF), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-E2B-Q4_0 (este) | 4.647.450.147 | no disponible | GGUF Q4_0 puro | OpenMDW-1.1 | Vision via mmproj; orientado a NPU Hexagon |
| NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 (base) | 4.647.450.147 | no disponible | BF16 | OpenMDW-1.1 | Mayor precision, mayor huella de memoria |
| mradermacher NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-GGUF | 4.647.450.147 | no disponible | GGUF Q8_0 y mixtos | OpenMDW-1.1 | Origen de esta cuantizacion; mezcla tipos de bloque |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q4_0 introduce perdida de precision frente al BF16 original; no se han publicado evaluaciones de la degradacion resultante.
- El modelo no registra descargas ni likes, y la model card no documenta sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- La licencia OpenMDW-1.1 incluye avisos de origen de Gemma 4 (Apache-2.0); es necesario revisar el fichero LICENSE y NOTICE antes de un uso comercial.
- Al ser una cuantizacion pura Q4_0, puede no ser compatible con todos los runtimes GGUF; esta pensada especificamente para llama.cpp y su backend Hexagon.
- El autor no publica resultados de benchmarks ni pruebas de calidad; conviene validar el modelo en el caso de uso concreto antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/Nemotron-3.5-Bolt-E2B-Q4_0-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- GGUF de origen (mradermacher): https://huggingface.co/mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-GGUF
- llama.cpp (release b13042): https://github.com/ggml-org/llama.cpp
