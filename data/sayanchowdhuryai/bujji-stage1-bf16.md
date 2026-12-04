# sayanchowdhuryai/Bujji-Stage1-BF16

## Resumen

Bujji-Stage1-BF16 es un checkpoint de pesos en BF16 derivado del modelo base google/gemma-4-26B-A4B-it, un transformer con arquitectura Mixture of Experts (MoE) de 25,8 mil millones de parametros totales y aproximadamente 3,8 mil millones de parametros activos por token. Lo desarrolla el usuario sayanchowdhuryai (vinculado a Kalaris Labs) en el marco de la competicion White Circle Halo Post-Training, celebrada entre el 1 y el 10 de diciembre de 2026. El modelo se presenta como un "decision model" de tipo system-1, es decir, orientado a producir decisiones rapidas en lugar de cadenas de razonamiento largas.

El problema que aborda es el ajuste fino de un modelo multimodal instruction-tuned para tareas de decision, mediante una receta de LoRA que preserva la arquitectura (denominada LLM-as-Jev con adaptadores en las capas de expertos) y que posteriormente se fusiona en BF16 con la herramienta de merge en streaming de Halo. El resultado es un checkpoint "weights-only" que excluye estados del optimizador, del scheduler y checkpoints intermedios, lo que simplifica su distribucion y despliegue.

Es relevante ahora porque representa un ejemplo temprano de post-entrenamiento sobre la familia Gemma 4 MoE, con un enfasis explicito en la trazabilidad de los datos de entrenamiento (el autor afirma que no hay etiquetas sinteticas sin verificar y que no hay solapamiento con los conjuntos de evaluacion retenidos). No obstante, la informacion publica es muy limitada: cero descargas, cero likes y una model card breve, por lo que muchas especificaciones deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivado de google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 (25,8B) |
| Parametros activos | Aproximadamente 3,8B (segun la model card del autor) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint publicado es BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base google/gemma-4-26B-A4B-it: un transformer con enrutamiento por expertos en el que solo se activa una fraccion de los parametros por token (3,8B de 25,8B), lo que reduce el coste computacional de inferencia manteniendo una capacidad total elevada. El checkpoint resultante esta en BF16 y ha sido producido mediante la receta Halo 1.3.0 (etiqueta :blackwell-1.3.0), que aplica un ajuste LoRA preservando la arquitectura, incluyendo adaptadores en las capas de expertos (LORA_WITH_EP_EXPERT_LORA). Posteriormente, los adaptadores se fusionan de forma limpia en los pesos BF16 mediante el script merge_peft_adapters.py en modo streaming.

En cuanto a los datos, el autor indica el uso de los conjuntos Kalarislabs/Bujji-Stage1-SFT y Kalarislabs/Bujji-Stage1_5-Calibration, y afirma que son datasets reales verificados al 100%, sin etiquetas sinteticas sin verificar, y sin solapamiento con los conjuntos de evaluacion retenidos OpenDecisions, CTIBench, Bujji-LiveEval-2026 y DecisionPivot. El checkpoint corresponde a la etapa unificada Stage-1 + Stage-1.5, previa a la fase de RLCD² con GRPO (Stage-2) y a la calibracion de temperatura posterior. No se especifican el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo RLHF o DPO en esta etapa.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del base instruction-tuned.
- Procesamiento de imagen y texto (image-text-to-text), segun los tags del repositorio y la pipeline declarada.
- Modelo orientado a decisiones de tipo system-1: respuestas directas en lugar de razonamiento extendido.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el enfasis del modelo es system-1, no multi-step.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: etiquetas think no mencionadas; no se documentan modos de vision, audio ni thinking explicito mas alla del tag image-text-to-text.

## Casos de uso

- Clasificacion y enrutamiento de decisiones: el modelo puede emplearse para decidir entre opciones discretas en pipelines de negocio (por ejemplo, priorizacion de tickets), aprovechando su orientacion system-1 para respuestas de baja latencia.
- Atencion al cliente automatizada en ingles: puede gestionar conversaciones multi-turno, aunque la longitud de contexto no esta documentada y conviene validarla antes de desplegar.
- Analisis de documentos con imagen: gracias a su capacidad image-text-to-text, puede extraer informacion de capturas, formularios o graficos y responder preguntas sobre ellos.
- Evaluacion automatizada de decisiones (LLM-as-judge): el modelo se entrena con una receta denominada LLM-as-Jev, lo que sugiere su uso como evaluador de respuestas o decisiones en pipelines de control de calidad.
- Prototipado de asistentes conversacionales: al ser un checkpoint BF16 con licencia Gemma, sirve para experimentar con un MoE de 26B en entornos de investigacion con GPU de gama alta.
- Investigacion en post-entrenamiento: util como referencia para estudiar el efecto del ajuste LoRA en capas de expertos y la fusion en BF16 en modelos MoE de la familia Gemma 4.
- Generacion de codigo y matematicas: no confirmado de forma especifica; el base Gemma suele cubrir estas areas, pero la model card no lo detalla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 51,6 GB solo para los pesos (el tamano del repositorio es de 51,6 GB), mas overhead de activaciones y cache KV; se recomienda al menos 60-80 GB de VRAM para un despliegue comodo.
- Cuantizacion: el checkpoint publicado es BF16; no se documentan versiones GGUF, AWQ ni GPTQ. Para reducir VRAM seria necesario cuantizar localmente.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16. En consumer GPU (RTX 4090 de 24 GB) no cabe en BF16; requeriria cuantizacion agresiva no publicada.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bujji-Stage1-BF16 | 25,8B | ~3,8B | No disponible | Gemma | Hugging Face (0 descargas) |
| google/gemma-4-26B-A4B-it | 25,2B | 3,8B | No disponible | Gemma | Hugging Face (modelo base) |
| Alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Gemma 4, puede heredar sesgos del base y de los datos de ajuste.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el enfoque system-1 puede favorecer respuestas rapidas sin verificacion.
- Limitaciones de contexto e idioma: solo ingles declarado y longitud de contexto no especificada.
- Restricciones de licencia: licencia Gemma, con las condiciones de uso comercial de Google; es necesario revisar los terminos antes de un uso en produccion.
- Caveat de madurez: el modelo tiene cero descargas y cero likes, fue creado en diciembre de 2026 y su model card es escasa; no hay evidencia independiente de calidad.
- Estado del checkpoint: es una etapa intermedia (pre-Stage-2 RLCD² GRPO y pre-calibracion de temperatura), por lo que su rendimiento final puede diferir del modelo completo.
- Trazabilidad: las afirmaciones sobre datasets verificados y ausencia de solapamiento provienen del autor y no han sido auditadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/sayanchowdhuryai/Bujji-Stage1-BF16
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
