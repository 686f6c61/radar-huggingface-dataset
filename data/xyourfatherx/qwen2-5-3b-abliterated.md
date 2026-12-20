# XyourfatherX/qwen2.5-3b-abliterated

## Resumen

`XyourfatherX/qwen2.5-3b-abliterated` es un modelo de generacion de texto derivado de la familia Qwen2.5 de Alibaba, publicado en Hugging Face por el usuario XyourfatherX con el sufijo "abliterated", que en la practica de la comunidad indica una modificacion de los pesos orientada a eliminar (ablacionar) direcciones de rechazo aprendidas durante el ajuste por preferencias. El repositorio pesa 6,2 GB y los metadatos del Hub declaran 3.085.938.688 parametros, lo que corresponde a un checkpoint de aproximadamente 3.000 millones de parametros en precision bf16/fp16 (unos 6 GB de pesos).

El modelo se distribuye en formato `safetensors` con libreria `transformers`, etiquetado para `text-generation`, `conversational` y compatible con `text-generation-inference` y endpoints. La model card es la plantilla por defecto generada automaticamente por el Hub y no contiene informacion tecnica real: no documenta datos de entrenamiento, metodo de ablacion, licencia, idiomas ni evaluaciones. Toda la informacion sustantiva debe inferirse de la familia base Qwen2.5-3B y de la convencion "abliterated", no del repositorio en si.

Su relevancia es limitada pero concreta: ofrece una variante de 3B parametros que cabe en GPU de consumo (8-12 GB de VRAM en cuantizacion de 4 bits) y que, al haber reducido los mecanismos de rechazo, se usa en experimentos de generacion sin filtros y en investigacion sobre alineacion y seguridad. No obstante, la ausencia total de documentacion y de licencia explicita lo hace inadecuado para produccion sin una auditoria previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen2 (inferida del tag `qwen2`; no documentada en la model card) |
| Parametros totales | 3.085.938.688 (~3,09 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la familia Qwen2.5-3B base soporta hasta 32.768 tokens nativos y 131.072 con RoPE scaling, pero el repositorio no lo declara) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos `safetensors`; no hay GGUF ni AWQ en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | `safetensors` (repo de 6,2 GB, compatible con `transformers` y TGI) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B: un transformer decoder-only con atencion causal completa, normalizacion RMSNorm, activacion SwiGLU y embeddings de tokens compartidos con la cabeza de salida, con el vocabulario ampliado de Qwen2 (aproximadamente 151.000 tokens). El tag `qwen2` del repositorio confirma la familia, pero el autor no aporta configuracion de capas, dimensiones ni cabezas de atencion.

El proceso "abliterated" es una tecnica de la comunidad que consiste en identificar la direccion de activacion asociada al comportamiento de rechazo (tipicamente una direccion en el espacio residual) y proyectar los pesos de las matrices de salida para suprimirla, sin reentrenar. El resultado suele mantener las capacidades generales del modelo base mientras reduce drasticamente la tasa de negativas ante peticiones sensibles. El repositorio no documenta que metodo exacto se aplico, sobre que checkpoint de Qwen2.5-3B (base o instruct), ni si hubo ajuste posterior. Tampoco hay informacion sobre datos de entrenamiento, RLHF/DPO ni evaluaciones de seguridad.

## Capacidades

- Generacion de texto en modo conversacional, con plantilla de chat heredada de Qwen2.5 (etiquetas de rol tipo ChatML).
- Razonamiento de complejidad media y resolucion de problemas de varios pasos, limitado por el tamano de 3B parametros.
- Generacion de codigo y comprension de lenguajes de programacion populares, en linea con la familia Qwen2.5.
- Matematicas basicas y aritmetica, con fiabilidad decreciente en problemas de varios pasos.
- Capacidad multilingue heredada de Qwen2.5 (la familia cubre decenas de idiomas), aunque el repositorio no declara idiomas soportados.
- Supresion parcial de mecanismos de rechazo por la modificacion "abliterated", lo que cambia el perfil de respuestas ante contenido sensible.
- Soporte de tool calling y function calling: no documentado en el repositorio; la familia Qwen2.5 incluye plantillas para ello, pero no se puede garantizar que la ablacion las preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades de vision, audio o modo de pensamiento extendido: no disponibles (modelo solo de texto).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como sujeto de estudio para medir como la ablacion de direcciones de rechazo afecta a la tasa de negativas, la calidad de las respuestas y la propension a generar contenido danino, comparandolo con el Qwen2.5-3B original.
- Prototipado local en GPU de consumo: con ~6 GB en bf16 o ~2 GB en cuantizacion de 4 bits, permite experimentar con generacion de texto y chat en una RTX 3060/4060 sin depender de la nube.
- Generacion creativa sin filtros editoriales: escritura de ficcion, guiones o dialogos donde el modelo base tiende a rechazar temas oscuros o violentos, siempre que el uso cumpla la legislacion aplicable.
- Clasificacion y etiquetado de texto por lotes: tareas de extraccion de entidades, resumen o categorizacion en las que el modelo de 3B ofrece latencia baja y coste reducido.
- Asistente de codigo en entornos aislados: autocompletado y explicacion de fragmentos en un IDE o pipeline local, sin enviar codigo propietario a servicios externos.
- Evaluacion comparativa de tecnicas de ablacion: banco de pruebas para replicar el metodo sobre otros modelos de la misma familia y medir el impacto en benchmarks de razonamiento.
- Chatbot de dominio acotado con fine-tuning ligero: al ser un modelo pequeno, admite LoRA en una sola GPU para adaptarlo a un nicho concreto (soporte interno, documentacion tecnica) partiendo de una base ya desinhibida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones y el repositorio no enlaza ningun informe. Como referencia de la familia base (no del modelo ablacionado, cuyos resultados pueden diferir), Qwen2.5-3B-Instruct reporta en su model card oficial valores en MMLU, HumanEval, GSM8K y benchmarks multilingues, pero esos datos no estan presentes en la informacion proporcionada para esta ficha y no deben atribuirse a este checkpoint.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: unos 6,2 GB solo para pesos, mas 1-2 GB de cache KV y activaciones segun longitud de contexto; en la practica, 8-10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 2-2,5 GB de pesos, con 4-5 GB totales para contexto medio.
- GPU recomendadas para produccion: NVIDIA A10G, L4, A100 40 GB o H100 si se necesita alto throughput; para inferencia individual, RTX 3090, RTX 4090 o RTX 4070 Ti.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en bf16; en tarjetas de 8 GB es recomendable cuantizar a 4 bits.
- Opciones de despliegue: `transformers` (soporte nativo del repo), Text Generation Inference (tag `text-generation-inference`), vLLM (compatible con arquitectura Qwen2), llama.cpp/Ollama solo si se convierte a GGUF (no hay GGUF publicado en el repo), y endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Para un modelo denso de 3B en una RTX 4090 en bf16 es razonable esperar decenas de tokens por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| XyourfatherX/qwen2.5-3b-abliterated | 3,09B | no disponible | no disponible | Hugging Face (repo comunitario, 0 descargas) | Derivado de Qwen2.5-3B con ablacion; sin documentacion |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 nativos (131.072 con RoPE scaling) | Apache 2.0 (familia Qwen2.5, salvo excepciones) | Hugging Face oficial | Modelo base de referencia, con model card completa y benchmarks |
| Qwen/Qwen2.5-3B | 3,09B | 32.768 nativos | Apache 2.0 | Hugging Face oficial | Variante base sin ajuste por instrucciones |
| Llama-3.2-3B-Instruct | 3,21B | 131.072 | Llama 3.2 Community License | Hugging Face oficial | Alternativa de Meta, licencia con restricciones de uso |
| Gemma-2-2B-it | 2,61B | 8.192 | Gemma Terms of Use | Hugging Face oficial | Alternativa de Google, contexto mas corto |

La comparativa se basa en conocimiento general de la familia Qwen2.5 y de modelos de tamano equivalente; los datos de contexto y licencia del checkpoint ablacionado no estan en la informacion proporcionada y se marcan como no disponibles.

## Limitaciones y advertencias

- La model card es la plantilla por defecto del Hub: no hay informacion sobre datos de entrenamiento, metodo de ablacion, hiperparametros ni evaluaciones.
- La licencia no esta declarada en el repositorio. Aunque el modelo base Qwen2.5 se publica bajo Apache 2.0, la ausencia de licencia explicita en este checkpoint impide asumir terminos de uso comercial sin consultar al autor y verificar la licencia heredada.
- El proceso "abliterated" reduce los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido sensible, ofensivo o potencialmente danino. No es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion propio de un modelo de 3B parametros: baja fiabilidad en hechos, citas y calculos de varios pasos.
- La ablacion puede degradar capacidades auxiliares (tool calling, seguimiento de instrucciones estrictas, plantillas de chat) sin que existan evaluaciones que lo cuantifiquen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento ni de comunidad que lo respalde.
- No se distribuyen cuantizaciones GGUF ni AWQ, por lo que el despliegue en llama.cpp u Ollama requiere conversion manual.
- El contexto maximo efectivo no esta declarado; asumir 32.768 tokens sin verificacion puede provocar errores en produccion.
- No hay evaluaciones de sesgo ni de seguridad publicadas para este checkpoint concreto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XyourfatherX/qwen2.5-3b-abliterated
- Modelo base de referencia (familia Qwen2.5-3B): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper de Qwen2 (referencia tecnica de la arquitectura): https://arxiv.org/abs/2407.10671
- Calculadora de impacto de carbono citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
