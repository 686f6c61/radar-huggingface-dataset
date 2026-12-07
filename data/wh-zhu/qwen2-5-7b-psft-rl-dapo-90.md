# wh-zhu/Qwen2.5-7B-PSFT-RL-DAPO-90

## Resumen

Qwen2.5-7B-PSFT-RL-DAPO-90 es un checkpoint de 7.615.616.512 parametros derivado de la familia Qwen2.5, publicado por el autor wh-zhu en Hugging Face. No se trata de un modelo base original, sino de un artefacto de investigacion asociado al articulo "Hybrid Policy Distillation for LLMs" (HPD), un marco para comprimir modelos de lenguaje grandes reformulando la destilacion de conocimiento como un objetivo de maxima verosimilitud reponderado a nivel de token. El modelo combina las ventajas de la divergencia KL directa e inversa para equilibrar cobertura de modos y busqueda de modos (mode coverage frente a mode-seeking).

El sufijo del identificador (PSFT-RL-DAPO-90) sugiere una receta de entrenamiento en varias etapas: ajuste fino supervisado (SFT), aprendizaje por refuerzo (RL) y una variante DAPO, aunque la model card no detalla la configuracion exacta de cada fase. El repositorio tiene un tamano de 15.2 GB, coherente con pesos en precision de 16 bits para un modelo de ~7.6 mil millones de parametros.

El modelo es relevante como ejemplo practico de destilacion hibrida aplicada a un transformer denso de escala media, con interes para investigadores que estudien tecnicas de compresion y alineacion de LLMs. Su adopcion practica es limitada: solo acumula 96 descargas, no tiene likes y la licencia no esta declarada, lo que restringe su uso en produccion sin aclaracion legal previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, segun tag `qwen2`) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 15.2 GB |
| Fecha de creacion | 2025-08-12 |
| Ultima actualizacion | 2026-12-07 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Qwen2, con 7.615.616.512 parametros totales. El modelo no es un MoE, por lo que todos los parametros se activan en cada paso de inferencia. La model card no especifica la longitud de contexto nativa, la composicion del dataset de entrenamiento ni el numero de tokens utilizados.

El aspecto tecnico diferencial es el marco Hybrid Policy Distillation (HPD), descrito en el articulo asociado. HPD reformula la destilacion de conocimiento como un objetivo de log-verosimilitud reponderado a nivel de token, integrando la divergencia KL directa (que favorece cobertura de modos) y la divergencia KL inversa (que favorece busqueda de modos). Segun el resumen del paper, este enfoque mejora la eficiencia computacional y el rendimiento final en distintas familias y escalas de modelos. El identificador del checkpoint (PSFT-RL-DAPO-90) apunta a un pipeline de ajuste supervisado, aprendizaje por refuerzo y una variante DAPO, si bien la model card no detalla hiperparametros, numero de pasos ni datos de preferencia empleados. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es `text-generation` y el tag `conversational` indica uso en dialogos multi-turno.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen2.5, aunque no se documentan resultados especificos tras la destilacion.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en destilacion de LLMs: el checkpoint sirve como referencia reproducible para comparar el marco HPD frente a destilacion KL estandar en un transformer de 7.6B. Es adecuado porque el paper y el codigo estan publicados.
- Experimentos de alineacion con RL: el sufijo RL-DAPO sugiere utilidad como punto de partida para estudiar variantes de optimizacion por preferencias sobre un modelo de escala media.
- Generacion de texto conversacional en prototipos: el tag `conversational` y el pipeline `text-generation` permiten desplegarlo con transformers para pruebas de dialogo, siempre que se aclare la licencia.
- Evaluacion comparativa de checkpoints derivados de Qwen2.5: util para medir cuanto se degrada o mejora un modelo base tras un pipeline de SFT + RL + destilacion.
- Docencia y formacion tecnica: ejemplo practico de objetivo reponderado a nivel de token para explicar diferencias entre KL directa e inversa.
- Reproduccion de resultados academicos: el repositorio enlaza paper y codigo, lo que facilita replicar experimentos en entornos de investigacion con GPUs de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas frente a otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 15-16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 18-24 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 4-5 GB para pesos, aunque la informacion proporcionada no confirma la existencia de pesos GGUF oficiales.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para inferencia en precision completa con contexto largo; RTX 4090 (24 GB) suficiente para bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bf16 con contexto limitado, y en GPUs de 8-12 GB si se cuantiza.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama no estan confirmados para este checkpoint concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-PSFT-RL-DAPO-90 (este) | 7.615.616.512 | No disponible | No disponible | Hugging Face, 96 descargas | Checkpoint de investigacion HPD |
| Qwen2.5-7B (base oficial) | ~7.6B | 128K (segun documentacion oficial de Qwen2.5) | Apache 2.0 (segun Qwen) | Amplia, muy descargado | Modelo base de referencia |
| Qwen2.5-7B-Instruct | ~7.6B | 128K (segun documentacion oficial de Qwen2.5) | Apache 2.0 (segun Qwen) | Amplia | Variante alineada para instrucciones |

La comparativa con el modelo base y la variante Instruct se basa en datos publicos de la familia Qwen2.5; los valores de contexto y licencia del checkpoint de wh-zhu no estan declarados en la informacion proporcionada y no deben asumirse identicos.

## Limitaciones y advertencias

- Licencia no declarada: no se puede garantizar uso comercial; es imprescindible contactar con el autor o consultar el repositorio de codigo antes de desplegarlo en produccion.
- Idiomas no declarados: se desconoce si el pipeline de destilacion y RL preservo el multilingueismo del modelo base.
- Contexto no documentado: no se confirma la ventana de contexto efectiva tras el entrenamiento.
- Riesgo de alucinacion: inherente a los LLM de 7B; no hay evaluacion publicada que lo cuantifique en este checkpoint.
- Sesgos: no documentados; al derivar de Qwen2.5, hereda los sesgos del corpus original, pero no hay analisis especifico.
- Trazabilidad limitada: solo 96 descargas y 0 likes reducen la validacion comunitaria; conviene reproducir los benchmarks del paper antes de confiar en el checkpoint.
- Ausencia de datos de tool calling y agentes: no se puede asumir soporte de function calling sin verificacion empirica.
- Fecha de actualizacion futura (2026-12-07) en los metadatos: conviene verificar la integridad y procedencia de los pesos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wh-zhu/Qwen2.5-7B-PSFT-RL-DAPO-90
- Paper (Hugging Face Papers): https://huggingface.co/papers/2604.20244
- Codigo (GitHub): https://github.com/zwhong714/Hybrid-Policy-Distillation
- Proceedings PMLR: https://proceedings.mlr.press/v306/zhu26av.html
