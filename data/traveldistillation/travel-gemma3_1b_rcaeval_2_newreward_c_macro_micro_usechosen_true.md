# TravelDistillation/Travel-gemma3_1b_RCAEval_2_newReward_C_Macro_Micro_usechosen_true

## Resumen

Travel-gemma3_1b_RCAEval_2_newReward_C_Macro_Micro_usechosen_true es un adaptador LoRA entrenado con DPO (Direct Preference Optimization) sobre el modelo base google/gemma-3-1b-it. Lo desarrolla el usuario TravelDistillation dentro de una coleccion de experimentos denominada "Gemma 3 1B — RQ3 Ablations", orientada a la destilacion de preferencias desde un modelo mayor (gemma-3-4b-it) hacia uno menor (gemma-3-1b-it). El adaptador forma parte de una linea de investigacion sobre evaluacion de respuestas (RCAEval) y ajuste fino con pares de preferencia generados por un modelo profesor.

El modelo hereda la arquitectura Gemma 3 de 1B parametros de Google, con una ventana de contexto de 32K tokens, y anade un adaptador PEFT de bajo rango entrenado especificamente para alinear las respuestas del modelo pequeno con las preferencias derivadas del modelo de 4B. La relevancia practica es limitada fuera del contexto experimental del que procede: se trata de un artefacto de investigacion con 26 descargas y sin resultados de benchmarks publicados.

La model card es auto-generada por el Trainer de Hugging Face y contiene secciones sin completar ("More information needed"), por lo que la mayor parte de la informacion sobre datos de entrenamiento, capacidades y rendimiento no esta disponible. La licencia es Gemma, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), con adaptador LoRA sobre el modelo base |
| Parametros totales | Aproximadamente 1.000 millones (modelo base gemma-3-1b-it); parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Gemma 3 1B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el modelo base admite cuantizacion a 8 y 4 bits (int8, int4) |
| Idiomas soportados | No disponible; el modelo base Gemma 3 soporta mas de 140 idiomas |
| Licencia | Gemma (terminos de uso de Google Gemma) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-1b-it, un transformer decoder-only de la familia Gemma 3 con atencion multi-cabeza estandar y ventana de contexto de 32K tokens. El adaptador es de tipo LoRA (PEFT 0.21.2) y se entrena con DPO mediante la libreria TRL, usando pares de preferencia del dataset data/preference_pairs_RCAEval_2_gemma-3-1b-it_to_gemma-3-4b-it. Este dataset, segun su nombre, contiene pares de preferencia generados comparando respuestas del modelo de 1B con las del modelo de 4B, lo que sugiere un esquema de destilacion de preferencias profesor-alumno.

Los hiperparametros declarados son: learning rate 5e-05, batch size de entrenamiento 1 con acumulacion de gradientes de 8 pasos (batch efectivo 8), optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08, scheduler coseno con warmup del 10 por ciento, una sola epoca y semilla 42. La nota de variante de la model card indica "teacher+student" y el grupo de experimentos "Gemma 3 1B — RQ3 Ablations". No se especifican el rango del adaptador, el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base gemma-3-1b-it ajustado para instrucciones.
- Alineacion de preferencias mediante DPO: el adaptador esta optimizado para producir respuestas mas cercanas a las del modelo profesor de 4B en el dominio del dataset de preferencias.
- Razonamiento basico y respuesta a instrucciones en el rango propio de un modelo de 1B parametros.
- Soporte multilingue heredado del modelo base (mas de 140 idiomas segun la documentacion de Gemma 3), aunque no verificado para este adaptador.
- No se documenta soporte de tool calling, function calling, agentes, vision ni modo de razonamiento explicito para este adaptador concreto.
- Capacidad de evaluacion de respuestas (RCAEval) en el contexto experimental para el que fue entrenado, segun la nomenclatura del dataset.

## Casos de uso

- Investigacion sobre destilacion de preferencias: el adaptador sirve como artefacto reproducible para estudiar como un modelo de 1B puede aproximarse al comportamiento preferido de un modelo de 4B mediante DPO, usando los hiperparametros documentados.
- Ablaciones controladas de DPO: al formar parte de una coleccion de experimentos ("RQ3 Ablations"), permite comparar variantes de recompensa (Macro/Micro, usechosen true/false) manteniendo constante el modelo base y el dataset.
- Evaluacion de tecnicas de alineacion en modelos pequenos: util para medir el impacto de DPO con LoRA en modelos de 1B en tareas de generacion conversacional.
- Prototipado de bajo coste: al ejecutarse sobre un modelo de 1B, puede desplegarse en hardware modesto para pruebas de concepto de asistentes conversacionales, siempre que el dominio coincida con el de entrenamiento.
- Generacion de respuestas en espanol y otros idiomas en entornos de prueba: el modelo base soporta multiples idiomas, aunque el adaptador no ha sido evaluado especificamente para ellos.
- Baseline en pipelines de evaluacion automatica de respuestas: puede emplearse como referencia en experimentos de RCAEval para comparar la calidad de respuestas antes y despues del ajuste DPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card declara una entrada con la lista de resultados vacia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en fp16 para el modelo base de 1B mas el adaptador; alrededor de 1 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; para despliegue en produccion se recomienda A100 o H100 solo si se necesita alto throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers con PEFT, text-generation-inference (el tag endpoints_compatible sugiere compatibilidad con Inference Endpoints), vLLM con soporte de adaptadores LoRA, llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Travel-gemma3_1b_RCAEval_2_newReward_C_Macro_Micro_usechosen_true | ~1B + LoRA | 32K | Gemma | Hugging Face (26 descargas) | Adaptador DPO experimental, sin benchmarks publicados |
| google/gemma-3-1b-it | ~1B | 32K | Gemma | Hugging Face (modelo base) | Modelo instructivo generalista de Google |
| Llama 3.2 1B Instruct | ~1,2B | 128K | Llama 3.2 Community | Hugging Face | Alternativa de tamano similar con contexto mayor |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32K | Apache 2.0 | Hugging Face | Licencia mas permisiva, ligeramente mayor |

## Limitaciones y advertencias

- La model card es auto-generada y no documenta sesgos conocidos, datos de entrenamiento ni evaluacion; no hay garantias sobre el comportamiento del adaptador fuera del dominio experimental.
- Riesgo de alucinacion inherente a un modelo de 1B parametros, potencialmente agravado por el ajuste DPO sobre un dataset especifico de evaluacion de respuestas.
- El adaptador esta entrenado sobre pares de preferencia de un dominio concreto (RCAEval); su rendimiento en tareas generales puede degradarse respecto al modelo base.
- No se especifican los idiomas cubiertos por el ajuste; el soporte multilingue depende del modelo base y no ha sido verificado.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Google Gemma, que imponen restricciones y obligaciones de atribucion; conviene revisarlos antes de cualquier despliegue en produccion.
- Se trata de un artefacto de investigacion con 26 descargas y 0 likes; no hay evidencia de validacion externa ni de uso en produccion.
- El adaptador requiere cargar el modelo base google/gemma-3-1b-it por separado; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/TravelDistillation/Travel-gemma3_1b_RCAEval_2_newReward_C_Macro_Micro_usechosen_true
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Documentacion de Gemma 3 (Google): https://ai.google.dev/gemma/docs
- Repositorio TRL (entrenamiento DPO): https://github.com/huggingface/trl
- Repositorio PEFT: https://github.com/huggingface/peft
