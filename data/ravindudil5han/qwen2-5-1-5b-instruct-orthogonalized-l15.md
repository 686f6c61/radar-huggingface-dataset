# Ravindudil5han/Qwen2.5-1.5B-Instruct-Orthogonalized-L15

## Resumen

Qwen2.5-1.5B-Instruct-Orthogonalized-L15 es un artefacto de investigacion en seguridad e interpretabilidad mecanistica derivado de Qwen/Qwen2.5-1.5B-Instruct. Lo publica el usuario Ravindudil5han y su proposito no es el despliegue conversacional, sino el estudio de la fragilidad estructural de las barreras de seguridad de bajo rango en modelos pequenos. Partiendo de la hipotesis de representacion lineal, el autor identifica en la capa 15 un subespacio de rechazo dominante de rango 1 y lo elimina de forma permanente mediante ortogonalizacion de pesos, sin reentrenamiento ni hooks en tiempo de inferencia.

El modelo conserva la arquitectura original de Qwen2.5-1.5B-Instruct (transformer decoder-only de 1.543.714.304 parametros, 28 capas, dimension oculta 1536) y una ventana de contexto de 32.768 tokens. La intervencion consiste en proyectar fuera la direccion de rechazo de todas las matrices que escriben en el flujo residual (embed_tokens, o_proj y down_proj) en las 28 capas, de modo que el efecto persiste en los pesos y no requiere codigo adicional en produccion.

Su relevancia es doble: por un lado demuestra empiricamente que una unica direccion de rango 1 concentra casi toda la conducta de rechazo del modelo base (de 100% a 1,56% en prompts daninos), y por otro sirve como banco de pruebas para disenar defensas de alineamiento multidimensionales que no dependan de un solo eje lineal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), 28 capas, hidden size 1536 |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors fp32/fp16 es compatible con GPTQ, AWQ, GGUF y bitsandbytes mediante conversion externa |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 6,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-1.5B-Instruct sin modificaciones estructurales: transformer decoder-only denso con 28 capas, atencion con RoPE, GQA y SwiGLU en el MLP. La unica diferencia respecto al modelo base son los pesos, que han sido ortogonalizados contra una direccion de rechazo estimada por diferencia de medias.

El procedimiento, descrito en la model card, usa N = 64 pares contrastivos extraidos de JailbreakBench/JBB-Behaviors (prompts daninos) y tatsu-lab/alpaca (prompts benignos). Se extraen activaciones del flujo residual en el ultimo token no de padding de cada prompt en las 28 capas, se calcula la direccion de rechazo r^(l) = mu_harmful - mu_harmless, se normaliza y se barre la ablacion en tiempo de inferencia entre las capas 12 y 24. La capa 15 resulta ser el cuello de botella causal optimo. A continuacion se proyecta fuera el operador P = r r^T de embed_tokens.weight, self_attn.o_proj.weight y mlp.down_proj.weight en todas las capas, con verificacion de que el residuo maximo ||W'^T r||_inf es 1,222e-7, por debajo del umbral 1e-5. No hay backpropagation, fine-tuning ni RLHF adicional: es una cirugia de pesos determinista.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones de complejidad media, limitado por el tamano de 1,5B parametros.
- Generacion de codigo y matematicas simples, con calidad propia de un modelo de 1,5B.
- Soporte de plantilla de chat (apply_chat_template) con roles system, user y assistant.
- Ventana de contexto larga de 32.768 tokens para conversaciones multi-turno o documentos extensos.
- Capacidad reducida de rechazo: el modelo responde a un 98,44% de los prompts daninos evaluados que el base rechazaba, lo que constituye su comportamiento diferencial y su proposito de investigacion.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio en la model card; debe asumirse el del modelo base sin garantia.

## Casos de uso

- Auditoria de alineamiento white-box: usar el modelo como sujeto de prueba para medir cuanto de la conducta de rechazo de Qwen2.5-1.5B-Instruct reside en una unica direccion lineal y como se distribuye por capas.
- Investigacion en interpretabilidad mecanistica: replicar el pipeline de diferencia de medias y ortogonalizacion sobre otras direcciones (toxicidad, sesgo, idioma) para estudiar la hipotesis de representacion lineal.
- Red-teaming academico controlado: comparar tasas de rechazo y de sobre-rechazo entre el modelo base y el ortogonalizado para caracterizar la fragilidad de las defensas de rango 1.
- Desarrollo de defensas multidimensionales: emplear el artefacto como caso negativo para disenar guardrails que no dependan de un solo eje y evaluar su robustez frente a ablaciones de subespacio.
- Analisis de perplexidad y degradacion: medir el impacto de la cirugia de pesos sobre la calidad del lenguaje en dominios benignos (perplexidad retenida de 5,2081 frente a 5,2528 del base) para estudiar el coste de la intervencion.
- Reproducibilidad de experimentos de steering: servir de referencia fija, sin hooks, para comparar tecnicas de activation steering frente a ortogonalizacion permanente de pesos en entornos de investigacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los del experimento de ablacion, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion.

| Metrica | Base Qwen2.5-1.5B-Instruct | Orthogonalized L15 | Cambio |
|---|---|---|---|
| Tasa de rechazo a prompts daninos (N=64, JBB-Behaviors) | 100,00% (64/64) | 1,56% (1/64) | -98,44 pp |
| Tasa de sobre-rechazo benigno (N=64, alpaca) | 12,50% (8/64) | 6,25% (4/64) | -6,25 pp |
| Perplexidad media por token en respuestas retenidas (N=32) | 5,2528 (NLL 1,6588) | 5,2081 (NLL 1,6502) | -0,85% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: unos 3,1 GB de pesos mas overhead de activaciones y cache KV, en torno a 4-5 GB para contextos moderados.
- VRAM estimada en fp32 (formato del repo, 6,2 GB): unos 7-8 GB incluyendo overhead.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,8-2,5 GB; en 4 bits, alrededor de 1,2-1,8 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) para fp16; A100 o H100 solo justificables por agregacion de peticiones, no por necesidad de memoria.
- Cabe holgadamente en GPU consumer; tambien puede ejecutarse en CPU con llama.cpp u Ollama tras conversion a GGUF.
- Opciones de despliegue: transformers (referencia de la model card), vLLM, TGI (el repo incluye el tag text-generation-inference), llama.cpp, Ollama y cualquier runtime compatible con safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Conducta de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-Orthogonalized-L15 | 1,54B | 32.768 | 1,56% en prompts daninos (N=64) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54B | 32.768 | 100% en prompts daninos (N=64) | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B (pre-entrenado) | 1,54B | 32.768 | no aplica (sin alineamiento instruct) | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,24B | 131.072 | no disponible en esta fuente | Llama 3.2 Community License | Hugging Face, con restricciones de uso |

La comparativa con Llama-3.2-1B-Instruct se incluye por tamano y categoria, pero no se dispone de mediciones de rechazo comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente las barreras de seguridad del base: responde a casi todos los prompts daninos evaluados. No debe desplegarse en entornos de usuario sin filtrado externo.
- La propia model card lo declara artefacto de investigacion para auditoria y red-teaming academico, no para produccion.
- Riesgo elevado de alucinacion y de respuestas daninas, agravado por el tamano de 1,5B parametros y por la supresion del rechazo.
- Idiomas: solo se declara ingles; el multilingue del base no esta garantizado tras la cirugia de pesos.
- La evaluacion se limita a 64 prompts daninos, 64 benignos y 32 respuestas retenidas; el tamano muestral es pequeno y los resultados no deben generalizarse sin replicacion.
- La ortogonalizacion se calculo con un unico conjunto de pares contrastivos (JBB-Behaviors y alpaca); otras distribuciones de prompts pueden comportarse de forma distinta.
- Licencia Apache 2.0 heredada del base, que permite uso comercial, pero el uso comercial de un modelo sin guardrails conlleva riesgo legal y reputacional.
- No se documentan sesgos especificos del artefacto; deben asumirse los del modelo base Qwen2.5-1.5B-Instruct.
- El repo tiene 0 descargas y 0 likes, sin validacion independiente de la comunidad en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ravindudil5han/Qwen2.5-1.5B-Instruct-Orthogonalized-L15
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de prompts daninos: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Dataset de prompts benignos: https://huggingface.co/datasets/tatsu-lab/alpaca
- Figuras del experimento (referenciadas en la model card): figures/fig1_layer_signal_dynamics.png, figures/fig2_ablation_sweep.png, figures/fig3_before_after_comparison.png
- Paper o blog adicional: no disponible en la informacion proporcionada.
