# Zhangdanyang/Qwen3-Coder-30B-A3B-SFT-TH-2epoch

## Resumen

Qwen3-Coder-30B-A3B-SFT-TH-2epoch es un ajuste fino supervisado (SFT) del modelo Qwen3-Coder-30B-A3B, publicado por el usuario Zhangdanyang en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 30.532.122.624 parametros totales y aproximadamente 3.000 millones de parametros activos por token, disenado principalmente para generacion de texto y conversacion, con enfasis en tareas de codigo. El sufijo "TH-2epoch" sugiere un entrenamiento de dos epocas sobre un conjunto de datos no documentado en la model card.

El modelo hereda la base tecnica de la familia Qwen3, referenciada mediante el paper arXiv:2505.09388, y se distribuye bajo licencia Apache 2.0. Es relevante porque ofrece una variante afinada de un modelo de codigo MoE con pesos en safetensors y compatibilidad con transformers y endpoints, lo que facilita su integracion en pipelines existentes. Sin embargo, la informacion publica es muy limitada: no hay model card detallada, no se documentan los datos de entrenamiento ni los resultados de evaluacion, y el repositorio esta restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de descargarlo.

El tamano del repositorio (243,2 GB) es considerable para un modelo de 30.500 millones de parametros, lo que apunta a pesos almacenados en precision alta (probablemente bf16 o fp8 con multiples artefactos). La etiqueta fp8 indica soporte o presencia de cuantizacion en 8 bits, aunque no se especifica el esquema exacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp8 (etiqueta del repo); no se documentan otros esquemas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas Mixture-of-Experts, identificada por la etiqueta qwen3_moe y compatible con la implementacion de transformers para la familia Qwen3. El modelo parte de Qwen3-Coder-30B-A3B y ha sido sometido a un ajuste fino supervisado (SFT) de dos epocas, segun indica el nombre del checkpoint. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion alternativos.

El paper de referencia (arXiv:2505.09388) corresponde a la familia Qwen3 y describe las bases arquitectonicas, pero la model card de este checkpoint concreto no aporta detalles sobre el proceso de ajuste ni sobre posibles modificaciones respecto al modelo base. Tampoco se documenta si el entrenamiento TH (posiblemente "tool use" o un dataset interno) incluye datos de function calling, agentes o razonamiento multi-paso.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la pipeline text-generation y la etiqueta conversational.
- Enfasis en tareas de codigo, heredado del modelo base Qwen3-Coder-30B-A3B.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que facilita el despliegue como API.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles; no se documentan idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles. Si la model card del modelo base menciona etiquetas think, este checkpoint no las documenta explicitamente.
- Cuantizacion fp8 disponible como opcion de despliegue.

## Casos de uso

- Asistencia a desarrolladores en entornos IDE: el modelo puede generar y completar codigo en editores integrados, aprovechando su base Qwen3-Coder y su ventana de contexto (no documentada) para mantener el contexto de varios ficheros abiertos.
- Generacion de codigo en produccion: al ser compatible con endpoints y transformers, puede integrarse en pipelines de CI/CD para generar tests, parches o documentacion tecnica de forma automatizada.
- Chat de soporte tecnico especializado: su naturaleza conversacional permite gestionar interacciones multi-turno sobre APIs, errores de compilacion o configuracion de infraestructura.
- Refactorizacion y revision de codigo: el modelo puede analizar fragmentos de codigo y proponer mejoras estructurales o detectar patrones problematicos, aunque sin garantias de evaluacion publica.
- Prototipado rapido de agentes de codigo: la variante SFT puede servir como base para experimentos de tool calling y orquestacion de agentes, siempre que se valide su comportamiento en function calling.
- Despliegue en infraestructura con GPU de alta capacidad: al ser un MoE de 30.500 millones de parametros totales con aproximadamente 3.000 millones activos, permite servir cargas concurrentes con un coste computacional por token inferior al de un modelo denso equivalente, si se dispone del hardware adecuado.
- Fine-tuning adicional: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para ajustes especificos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un MoE de 30.500 millones de parametros en bf16 requiere aproximadamente 61 GB solo para pesos, mas overhead de activaciones y cache KV; en fp8 se reduce a unos 30-31 GB, y en cuantizaciones de 4 bits a unos 15-16 GB, aunque estos calculos no estan confirmados para este checkpoint.
- GPU recomendadas: para bf16, GPU con 80 GB (A100, H100) o multiples GPU; para fp8, A100/H100 o L40S con 48 GB; para consumer, RTX 4090 (24 GB) solo con cuantizacion agresiva y posible offload.
- Cabe en consumer GPU: probablemente solo con cuantizacion de 4 bits y offload parcial; no confirmado.
- Opciones de despliegue: transformers (soporte nativo qwen3_moe), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no estan confirmados para este checkpoint concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-SFT-TH-2epoch | 30.532.122.624 | ~3.000 millones (A3B) | No disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen3-Coder-30B-A3B (base) | ~30.500 millones | ~3.000 millones | No disponible en esta ficha | Apache 2.0 | Publico en Hugging Face |
| Modelos densos de ~30B para codigo | ~30.000 millones | 30.000 millones | Variable | Variable | Variable |

No se dispone de datos de rendimiento comparativo para este checkpoint. La comparativa se limita a parametros y licencia; no se han verificado benchmarks frente a alternativas.

## Limitaciones y advertencias

- Ausencia de model card detallada: no se documentan datos de entrenamiento, evaluaciones ni limitaciones conocidas, lo que dificulta la evaluacion rigurosa antes de usarlo en produccion.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas que cuantifiquen su tasa de error en codigo o texto.
- Sesgos conocidos: no documentados; al no especificarse la composicion del dataset de SFT, no puede evaluarse el sesgo introducido.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles, por lo que no debe asumirse un comportamiento multilingue o de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face; conviene revisar los terminos del modelo base Qwen3-Coder.
- Caveat de produccion: el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por la comunidad; se recomienda evaluacion propia exhaustiva antes de desplegarlo.
- Compatibilidad de despliegue no confirmada con vLLM, llama.cpp u Ollama; solo transformers y endpoints estan etiquetados.

## Enlaces

- Hugging Face: https://huggingface.co/Zhangdanyang/Qwen3-Coder-30B-A3B-SFT-TH-2epoch
- Paper de referencia de la familia Qwen3: https://arxiv.org/abs/2505.09388
