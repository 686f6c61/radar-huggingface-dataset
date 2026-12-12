# y0uq/Qwen4-35B-A3B-P3-GGUF

## Resumen

Qwen4-35B-A3B-P3-GGUF es una cuantizacion GGUF derivada del modelo Qwen4-35B-A3B de Qwen, un transformer de tipo mezcla de expertos (MoE) con 35.896.231.808 parametros totales y aproximadamente 3.000 millones de parametros activos por token. El autor del repositorio, y0uq, publica dos variantes cuantizadas que incorporan un adaptador LoRA de rango 2 (denominado P3) orientado a la eliminacion de rechazos (abliteration), cocido directamente sobre los pesos de dos bases GGUF distintas: una cuantizacion AP-Q4_K_XL y una cuantizacion GSQ-RCO-IQ3_S.

El interes de esta ficha reside en que no es un modelo original sino un artefacto de cuantizacion y post-procesado: combina el trabajo de Qwen (pesos BF16 originales), AgentionAI y ISTA-DASLab (cuantizaciones base), SC117 (adaptador P3) y Unsloth (matriz de importancia). El resultado son ficheros GGUF listos para llama.cpp que preservan el resto de tensores, incluido el modulo MTP (multi-token prediction), byte a byte respecto a sus bases.

Es relevante ahora porque demuestra un flujo de trabajo reproducible para transplantar adaptadores de abliteration sobre cuantizaciones ya existentes sin recuantizar desde cero, algo util para quienes necesitan desplegar modelos Qwen4 en hardware de consumo con comportamiento menos restrictivo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con modulo MTP |
| Parametros totales | 35.896.231.808 |
| Parametros activos | aproximadamente 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_XL (AP) e IQ3_S (GSQ); PLE separado en Q8_0; proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 35.896 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El checkpoint original de Qwen incluye un modulo MTP (multi-token prediction), que en estas cuantizaciones se mantiene identico byte a byte respecto a las bases.

El proceso de creacion de este repositorio no implica entrenamiento nuevo: se parte de dos cuantizaciones GGUF publicadas (AgentionAI AP-Q4_K_XL y ISTA-DASLab GSQ-RCO-IQ3_S) y se injerta el adaptador P3 de rango 2 de SC117, a fuerza 1.0, sobre los 78 tensores de escritura (writer tensors) del checkpoint BF16 de Qwen. En la variante AP se conservan las escalas de bloque originales; en la variante GSQ se usan los formatos por tensor de ISTA y se elige entre las asignaciones de codebook originales y una codificacion nueva con la matriz de importancia de Unsloth. El resto de tensores, incluido MTP, permanece sin cambios. Para vision se requiere el proyector BF16 de Unsloth y para el componente n-gram/PLE se usa el fichero Q8_0 separado de ISTA.

## Capacidades

- Generacion de texto conversacional en formato de chat (tag conversational, endpoints_compatible).
- Razonamiento y generacion de codigo, heredados de la familia Qwen4 (no verificado en esta ficha por ausencia de benchmarks).
- Capacidades multimodales: el repositorio referencia un proyector de vision BF16 (mmproj) de Unsloth, lo que sugiere soporte de entrada de imagen si se carga junto al modelo.
- Prediccion multi-token (MTP) preservada en los tensores.
- Comportamiento menos restrictivo en rechazos gracias al adaptador de abliteration P3.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue local en llama.cpp: cargar el GGUF IQ3_S o Q4_K_XL con llama-server para servir un asistente conversacional en una estacion de trabajo con una sola GPU de 24 GB, aprovechando la naturaleza MoE para reducir el coste por token.
- Investigacion sobre abliteration: comparar el comportamiento del modelo con y sin el adaptador P3 sobre las mismas cuantizaciones base para estudiar el efecto de la eliminacion de rechazos en tareas sensibles.
- Evaluacion de tecnicas de cuantizacion: usar las dos variantes (AP Q4_K_XL e ISTA IQ3_S) para medir el impacto de distintas estrategias de cuantizacion (escalas de bloque frente a formatos por tensor con matriz de importancia) sobre la calidad.
- Prototipado de asistentes multimodales: cargar el proyector BF16 junto al modelo para experimentar con entrada de imagen en entornos de desarrollo sin infraestructura de gran escala.
- Generacion de codigo en pipelines locales: integrar el modelo en un servidor compatible con la API de endpoints para autocompletado y revision de codigo en entornos con requisitos de privacidad.
- Reproduccion de flujos de transplant de adaptadores: servir como referencia practica para quienes quieran injertar LoRAs sobre cuantizaciones GGUF existentes sin recuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante IQ3_S ronda los 13-15 GB en disco para los pesos principales (mas el fichero PLE Q8_0 separado); la variante Q4_K_XL se situa en torno a 19-21 GB. El repo completo ocupa 39,7 GB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para la variante IQ3_S; A100 40 GB o H100 para la variante Q4_K_XL con contexto largo.
- Cabe en GPU de consumo: si, la variante IQ3_S en GPUs de 16-24 GB; la Q4_K_XL en 24 GB con margen ajustado.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama, y cualquier runtime compatible con GGUF. No se indica soporte de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-P3-GGUF (este) | 35,9B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Abliterado con adaptador P3 |
| Qwen4-35B-A3B (base) | 35,9B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo original de Qwen |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35,9B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Cuantizacion GSQ sin abliteration |
| agentionai/Qwen4-35B-A3B-AP-GGUF | 35,9B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Cuantizacion AP sin abliteration |

## Limitaciones y advertencias

- La abliteration elimina rechazos de seguridad: el modelo puede generar contenido que los modelos alineados rechazarian. No es adecuado para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta variante.
- No se dispone de informacion sobre idiomas soportados ni longitud de contexto; conviene verificar ambos con el modelo base antes de produccion.
- La cuantizacion IQ3_S introduce perdida de calidad respecto al BF16 original; para tareas sensibles se recomienda la variante Q4_K_XL o el modelo base.
- El adaptador P3 se injerta solo sobre 78 tensores de escritura; el resto de pesos es identico a las bases, por lo que cualquier defecto de las cuantizaciones originales se hereda.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterada puede chocar con las politicas de aceptacion de los proveedores de servicios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/y0uq/Qwen4-35B-A3B-P3-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion AgentionAI AP: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
- Cuantizacion ISTA-DASLab GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Adaptador P3 de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Matriz de importancia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
