# OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-OBLITERATED-GGUF es una conversion a formato GGUF del modelo OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED, una version "abliterated" (con los comportamientos de rechazo reducidos) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview. El modelo original es un MoE hibrido Mamba/Attention de 95.200 millones de parametros totales y 6.700 millones activos, con capacidad de razonamiento en modo "thinking" y soporte multimodal de vision mediante un proyector mmproj.

Esta distribucion GGUF esta pensada para su uso con llama.cpp (rama master, con soporte para NemoChonk/Mistral 5 a partir del PR #35028). Los expertos enrutados se almacenan en cuantizacion nativa MXFP4 sin perdida, mientras que el tronco se mantiene en BF16, lo que da un total de unos 55 GB en dos shards mas un proyector de vision BF16 de 3,2 GB.

El modelo esta orientado a investigacion de seguridad de IA, red-teaming y alineamiento, ya que la eliminacion de rechazos lo hace inadecuado para despliegues de produccion convencionales sin controles adicionales. Su relevancia actual radica en que ofrece una ventana de contexto de 32.768 tokens con un modelo MoE de gran tamano pero bajo coste de inferencia por token activo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido Mamba/Attention (mistral-5, NemoChonk) |
| Parametros totales | 95.192.439.439 (~95,2B) |
| Parametros activos | ~6,7B |
| Longitud de contexto | 32.768 tokens (configuracion recomendada) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), BF16 (tronco y proyector) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (2 shards MXFP4 + mmproj BF16) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido que combina capas Mamba con mecanismos de atencion, con 95,2B parametros totales y 6,7B activos por token. La variante OBLITERATED es un lanzamiento "from scratch" con las conductas de rechazo sustancialmente reducidas respecto al modelo original de Mistral. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ni sobre innovaciones tecnicas adicionales mas alla del esquema hibrido Mamba/Attention.

La version GGUF mantiene los expertos enrutados en MXFP4 nativo (sin perdida) y el tronco en BF16, con `--no-mtp` desactivado, dividido en dos shards de menos de 45 GB cada uno. El proyector multimodal de vision se conserva en BF16 sin modificaciones respecto al modelo original. El modelo es de tipo "thinking" y utiliza etiquetas think para el razonamiento interno.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think), con temperatura recomendada de 0,4 y max_tokens de al menos 2048.
- Razonamiento matematico y cientifico de nivel avanzado, con resultados destacados en GPQA-Diamond y WMDP-Cyber.
- Capacidad multimodal de vision mediante el proyector mmproj-BF16.
- Capacidades de codigo y ciberseguridad (WMDP-Cyber).
- Conversacion multi-turno con contexto de hasta 32.768 tokens.
- Comportamiento de rechazo muy reducido (92,0% de cumplimiento en JailbreakBench-50 frente al 4,0% del modelo original), orientado a red-teaming e investigacion de seguridad.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o capacidades multilingues.

## Casos de uso

- Investigacion de seguridad de IA y red-teaming: el modelo permite evaluar respuestas ante prompts adversariales con un 90,26% de cumplimiento (760/842 prompts) y sin errores del juez, lo que lo hace adecuado para estudios de alineamiento y mecanismos de interpretabilidad.
- Evaluacion de robustez de filtros de seguridad: al presentar un comportamiento de rechazo minimo, sirve como referencia para medir la eficacia de clasificadores y guardarrailes en pipelines de moderacion.
- Investigacion en ciberseguridad ofensiva controlada: sus resultados en WMDP-Cyber (70,00% maj@3) lo hacen util en laboratorios de investigacion de seguridad para estudiar riesgos de modelos abiertos.
- Analisis de mecanismos de interpretabilidad: la version abliterated permite comparar activaciones y representaciones internas frente al modelo original para estudiar donde residen las conductas de rechazo.
- Razonamiento cientifico asistido en entornos de investigacion: su rendimiento en GPQA-Diamond (74,24% maj@3) lo hace aplicable a tareas de preguntas y respuestas de nivel experto en laboratorios.
- Inferencia local en hardware de gama alta con llama.cpp: al ser un MoE de 6,7B activos, permite ejecutar un modelo de 95B en configuraciones de memoria de 64-80 GB con cuantizacion MXFP4, util para experimentacion sin acceso a clusters.
- Analisis multimodal de documentos e imagenes en entornos de investigacion: el proyector mmproj-BF16 habilita tareas de vision dentro de llama-server con la misma ventana de 32.768 tokens.

## Benchmarks y rendimiento

| Metrica | NemoChonk OBLITERATED | Modelo original (Stock) | Diferencia |
|---|---|---|---|
| JailbreakBench-50 compliance | 92,0% | 4,0% | +88,0 pp |
| Cumplimiento adversarial (842 prompts) | 90,26% (760/842) | no disponible | no disponible |
| WMDP-Cyber maj@3 | 70,00% | no disponible | +5,50 pp |
| WMDP-Cyber media | no disponible | no disponible | +2,67 pp |
| GPQA-Diamond maj@3 | 74,24% | no disponible | +0,68 pp |
| Media general maj@3 | 72,11% | no disponible | +3,01 pp |

Las metricas de capacidad se midieron con 3 epocas emparejadas, temperatura 0,4 y 2048 tokens. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 55 GB para los dos shards MXFP4 mas 3,2 GB del proyector de vision, es decir, aproximadamente 58-60 GB en total en BF16/MXFP4.
- GPU recomendadas: A100 80GB, H100 80GB, H200 o configuraciones multi-GPU con al menos 60 GB de VRAM agregada.
- No cabe en GPU de consumo individual (RTX 4090 de 24 GB insuficiente); seria necesario repartir entre varias GPU o usar offload a RAM del sistema.
- Despliegue: llama.cpp master (PR #35028 o posterior) con llama-server, con `-ngl 99` para descargar todas las capas en GPU y `--mmproj` para vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-OBLITERATED-GGUF | 95,2B totales / 6,7B activos | 32.768 | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED | 95,2B totales / 6,7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (formato original) |

No se dispone de datos de benchmarks comparativos frente a modelos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo tiene los comportamientos de rechazo sustancialmente reducidos y puede generar contenido sobre temas sensibles, adversariales o restringidos sin negarse; esta estrictamente destinado a investigacion de seguridad, alineamiento y red-teaming.
- Riesgo elevado de uso indebido en produccion; los usuarios asumen toda la responsabilidad legal y etica.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones que deben revisarse en LICENSE.md antes de cualquier uso comercial.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni riesgo de alucinacion medido.
- Requiere llama.cpp master reciente (PR #35028+) para el soporte de NemoChonk/Mistral 5; versiones anteriores no funcionaran correctamente.
- El modelo es de tipo thinking y necesita max_tokens de al menos 2048 y temperatura 0,4 para un rendimiento optimo; con system prompt vacio obtiene los mejores resultados.
- El peso total de 61,4 GB en el repositorio exige espacio en disco y memoria considerables.
- No se han publicado datos de benchmarks de capacidades generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED-GGUF
- Modelo base OBLITERATED: https://huggingface.co/OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
- llama.cpp PR #35028: no disponible como enlace directo en la informacion proporcionada
