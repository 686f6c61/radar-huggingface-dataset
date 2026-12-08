# richardyoung/Qwen2.5-32B-Instruct-heretic1x-code

## Resumen

Qwen2.5-32B-Instruct-heretic1x-code es un ajuste fino del modelo Qwen2.5-32B-Instruct de Alibaba, publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "abliterated" (tambien etiquetada como "decensored" y "heretic-1.x"), una tecnica de edicion de pesos que elimina o atenua la direccion de rechazo aprendida durante el alineamiento, de modo que el modelo responde a peticiones que el modelo original declinaria. El sufijo "code" sugiere un enfasis adicional en tareas de programacion, aunque la model card no detalla la composicion del dataset de ajuste.

El modelo conserva la arquitectura transformer densa de Qwen2.5-32B, con 32.763.876.352 parametros segun los pesos en safetensors, y hereda la ventana de contexto de 32.768 tokens nativa de la familia Qwen2.5 (extensible a 131.072 tokens mediante RoPE scaling, segun la documentacion oficial de Qwen). Esta pensado para investigacion sobre alineamiento, robustez y comportamiento de modelos sin censura, no como sustituto de produccion del modelo base.

Es relevante ahora porque la comunidad de investigacion en seguridad y alineamiento utiliza variantes abliterated para estudiar que capacidades permanecen intactas tras eliminar el rechazo, y porque el acceso esta restringido (gated) en Hugging Face, lo que exige aceptar condiciones antes de la descarga. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2), decoder-only |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos (heredado de Qwen2.5); extension a 131.072 no confirmada en esta variante |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | en (declarado); el modelo base Qwen2.5 soporta multiples idiomas, pero esta variante solo declara ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La base es Qwen2.5-32B-Instruct, un transformer decoder-only denso con atencion por grupos de consultas (GQA), normalizacion RMSNorm, activacion SwiGLU y embeddings RoPE. Qwen2.5-32B fue entrenado por Alibaba con un corpus de hasta 18 billones de tokens segun la documentacion oficial de la familia, seguido de ajuste supervisado y optimizacion por preferencias (DPO) para el modo Instruct. Sobre esa base, esta variante aplica una edicion de pesos tipo abliteration (identificacion y proyeccion fuera de la direccion de rechazo en las activaciones residuales), tecnica popularizada por el proyecto "heretic" y por trabajos previos de refusal direction.

La informacion disponible no especifica el numero de tokens, la composicion del dataset ni si hubo RLHF adicional en el ajuste "code". Tampoco se detalla la metodologia exacta de la edicion de pesos ni los hiperparametros empleados. La model card referencia el paper arXiv:2612.06691, que presumiblemente documenta la tecnica, pero su contenido no se ha verificado en esta ficha.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo Instruct base.
- Razonamiento y matematicas de nivel Qwen2.5-32B (sin datos de benchmark especificos de esta variante).
- Generacion de codigo, con enfasis declarado por el sufijo "code" del nombre.
- Respuesta a peticiones que el modelo base rechazaria, por efecto de la abliteration.
- Soporte de tool calling y function calling: probable por herencia de Qwen2.5-Instruct, pero no confirmado en esta variante.
- Capacidades de agente y razonamiento multi-paso: probables por herencia, no verificadas.
- Multilingue: solo se declara ingles; el base soporta mas idiomas, pero esta variante no lo garantiza.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar que comportamientos persisten tras eliminar la direccion de rechazo, comparando respuestas con el modelo base en el mismo prompt.
- Red teaming y evaluacion de robustez: util para construir conjuntos de prompts adversarios y medir la eficacia de filtros o clasificadores de seguridad aguas arriba.
- Generacion de codigo en entornos controlados: el enfasis "code" y la ventana de 32.768 tokens permiten procesar repositorios o archivos largos en tareas de refactorizacion asistida, siempre con revision humana.
- Analisis de sesgos y contenido: al no aplicar rechazo, facilita la generacion de ejemplos para auditorias de contenido y clasificadores de toxicidad.
- Experimentos de destilacion y comparacion: sirve como referencia "sin censura" frente a la que medir la contribucion del alineamiento a la calidad de las respuestas.
- Investigacion academica reproducible: con pesos safetensors y licencia Apache 2.0, se puede cargar con transformers y ejecutar en infraestructura propia para experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de rechazo. Cualquier cifra atribuida a esta variante seria una extrapolacion del modelo base y no debe presentarse como dato propio.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 65 GB de pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB para inferencia comoda.
- Cuantizacion a 8 bits: en torno a 33-35 GB, viable en una A100 40 GB o H100 80 GB.
- Cuantizacion a 4 bits: en torno a 17-20 GB, cabe en una RTX 4090 (24 GB) con margen limitado segun la longitud de contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; en consumer, RTX 4090 o RTX 6000 Ada con cuantizacion 4 bits.
- Despliegue: transformers (formato nativo), vLLM y TGI (tag text-generation-inference y endpoints_compatible), llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Alineamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-32B-Instruct-heretic1x-code | 32,76 B | 32.768 (nativo) | Abliterated (sin rechazo) | Apache 2.0 | Gated en HF |
| Qwen/Qwen2.5-32B-Instruct | 32,76 B | 32.768 (nativo) | Alineado (SFT + DPO) | Apache 2.0 | Publico |
| Variantes abliterated de Llama 3.1 70B | 70 B | 128.000 | Abliterated | Llama 3.1 Community | Publico/gated segun autor |
| Mistral Large 2 (referencia comercial) | 123 B | 128.000 | Alineado | Comercial | API/ponderado |

La comparativa con Llama 3.1 70B abliterated es la mas directa en cuanto a comportamiento, aunque duplica el tamano. Frente al Qwen2.5-32B-Instruct original, la diferencia principal no es de capacidad bruta sino de comportamiento ante peticiones sensibles.

## Limitaciones y advertencias

- La abliteration elimina el rechazo aprendido, lo que aumenta el riesgo de generar contenido danino, ilegal o sexualmente explicito; no debe desplegarse en aplicaciones de cara al publico sin filtros externos.
- Riesgo elevado de alucinacion, agravado porque el ajuste fino puede degradar la calibracion del modelo base.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado y puede ser inferior al del base.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo; la responsabilidad legal del uso recae en el desplegador.
- No hay benchmarks publicados que confirmen la calidad del ajuste "code"; el sufijo del nombre no garantiza mejoras medibles en programacion.
- La fecha de creacion indicada (noviembre de 2026) y la referencia arXiv:2612.06691 deben tratarse con cautela; no se ha verificado su contenido.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-heretic1x-code
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Paper referenciado en los tags: arXiv:2612.06691 (no verificado)
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de transformers: https://huggingface.co/docs/transformers
