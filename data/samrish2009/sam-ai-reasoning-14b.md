# Samrish2009/SAM-AI-Reasoning-14B

## Resumen

SAM-AI-Reasoning-14B es un ajuste fino (fine-tune) publicado por Samrish2009 bajo la marca Parallax, construido sobre el modelo destilado deepseek-ai/DeepSeek-R1-Distill-Qwen-14B. El modelo se presenta como un núcleo de razonamiento orientado a matematicas, programacion competitiva, demostracion interactiva de teoremas y razonamiento inductivo, con un modo de razonamiento explicito basado en etiquetas think y salida en LaTeX/KaTeX. La arquitectura subyacente es un transformer decoder-only de Qwen2 con 14.700 millones de parametros y una ventana de contexto declarada de 131.072 tokens.

El repositorio tiene un tamano de 0,5 GB y la libreria declarada es peft, lo que sugiere que los pesos publicados corresponden a un adaptador (LoRA u otra tecnica PEFT) sobre el modelo base, y no a un checkpoint completo de 14B. Este detalle es critico para el despliegue: para ejecutar el modelo es necesario cargar primero el modelo base DeepSeek-R1-Distill-Qwen-14B y aplicar despues el adaptador.

La relevancia del modelo es limitada por su escasa traccion (38 descargas y 1 like en el momento de la consulta) y por la ausencia de documentacion tecnica detallada sobre el dataset de ajuste, el proceso de entrenamiento o resultados de evaluacion. La model card menciona RLVR (reinforcement learning with verifiable rewards) como etiqueta, pero no aporta detalles sobre el procedimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste PEFT sobre DeepSeek-R1-Distill-Qwen-14B |
| Parametros totales | 14.700 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (declarado en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; las cuantizaciones del modelo fusionado no estan documentadas) |
| Idiomas soportados | Ingles (declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del destilado DeepSeek-R1 sobre Qwen2 de 14B: un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm y embeddings rotatorios (RoPE), sin mecanismos de atencion lineal ni arquitecturas hibridas SSM. Sobre esta base, el autor aplica un ajuste mediante PEFT cuyo objetivo declarado es reforzar el razonamiento autoverificable en matematicas, programacion competitiva y demostracion de teoremas. La model card etiqueta el entrenamiento con RLVR, lo que implicaria el uso de recompensas verificables (por ejemplo, comprobacion de respuestas numericas o tests de codigo), pero no se especifica el numero de pasos, el volumen de datos, la composicion del dataset ni si se emplearon tecnicas de DPO o RLHF adicionales.

La innovacion declarada es el "Sovereign Test-Time Compute", un termino de marketing que no viene acompanado de una descripcion tecnica verificable. El modelo mantiene el modo de razonamiento nativo del destilado de R1, con generacion de cadenas de pensamiento delimitadas por etiquetas think y formateo de formulas en LaTeX/KaTeX. No hay evidencia publicada de decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento explicito (etiquetas think) y streaming de la cadena de pensamiento.
- Razonamiento matematico con formateo LaTeX/KaTeX, orientado a problemas de competicion.
- Programacion competitiva y generacion de codigo, segun los tags del repositorio.
- Demostracion interactiva de teoremas (declarado en la model card, sin ejemplos ni evaluacion).
- Razonamiento inductivo y busqueda multi-dominio autonomo (declarado, sin detalles tecnicos).
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el modo think del modelo base permite cadenas de razonamiento largas.
- Capacidades multilingues: solo ingles declarado.
- Vision y audio: no soportados.

## Casos de uso

- Resolucion de problemas matematicos de nivel competicion: el modelo puede generar cadenas de razonamiento paso a paso con notacion LaTeX, adecuado para herramientas educativas que necesitan mostrar el desarrollo y no solo el resultado.
- Generacion y revision de codigo en entornos de programacion competitiva: los tags de code y rlvr sugieren un ajuste orientado a problemas con tests verificables, util para asistentes de practica algoritmica.
- Prototipado de asistentes de razonamiento con trazas auditables: la salida delimitada por etiquetas think permite separar el razonamiento interno de la respuesta final, lo que facilita el registro y la revision en pipelines de evaluacion.
- Investigacion sobre ajuste PEFT en modelos de razonamiento: al publicarse como adaptador sobre un base conocido, sirve como caso de estudio reproducible para experimentos de fine-tuning con RLVR.
- Generacion de explicaciones tecnicas con formulas: la integracion de KaTeX facilita su uso en documentacion cientifica o cuadernos interactivos donde las ecuaciones deben renderizarse.
- Filtrado y verificacion de soluciones en plataformas de evaluacion automatica: el modelo puede generar soluciones candidatas y razonamientos que un sistema externo valide contra tests, aprovechando su orientacion a recompensas verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio contiene solo el adaptador PEFT (0,5 GB); para inferencia hay que cargar el modelo base DeepSeek-R1-Distill-Qwen-14B y aplicar el adaptador.
- VRAM estimada para el modelo fusionado en BF16: aproximadamente 28-30 GB, lo que requiere GPU de 32 GB o superior (A100 40GB, H100, L40S) o bien cuantizacion.
- En cuantizacion de 8 bits: alrededor de 15-16 GB de VRAM, viable en RTX 4090 (24 GB) y A6000.
- En cuantizacion de 4 bits (GGUF/AWQ/GPTQ): alrededor de 8-10 GB, cabe en RTX 3090, RTX 4080, RTX 4090 y GPUs consumer de 12 GB o mas con contexto reducido.
- El contexto declarado de 131.072 tokens exige mucha memoria KV adicional; en GPUs consumer habra que limitar la ventana efectiva o usar tecnicas de atencion eficiente.
- Opciones de despliegue: transformers + peft para cargar el adaptador, vLLM o TGI tras fusionar los pesos, llama.cpp/Ollama si se genera una version GGUF del modelo fusionado (no publicada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SAM-AI-Reasoning-14B | 14,7B (adaptador PEFT) | 131.072 | Apache 2.0 | Hugging Face, 38 descargas | Requiere modelo base; sin benchmarks publicados |
| DeepSeek-R1-Distill-Qwen-14B | 14,7B | 131.072 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base; benchmarks publicados por DeepSeek |
| Qwen2.5-14B-Instruct | 14,7B | 131.072 | Apache 2.0 | Hugging Face | Alternativa generalista sin modo de razonamiento explicito |
| DeepSeek-R1-Distill-Llama-8B | 8B | 131.072 | MIT | Hugging Face | Menor coste de inferencia, rendimiento inferior en matematicas |

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- No hay benchmarks publicados que respalden las capacidades declaradas (matematicas, teoremas, codigo); las afirmaciones de la model card no son verificables.
- Riesgo de alucinacion inherente a los modelos de razonamiento destilados, especialmente en demostraciones de teoremas y problemas sin verificacion externa.
- El repositorio contiene un adaptador PEFT, no un checkpoint completo; su uso requiere descargar el modelo base y conocer la configuracion exacta de carga, que no esta documentada.
- La licencia Apache 2.0 permite uso comercial, pero al derivar del DeepSeek-R1-Distill-Qwen-14B conviene revisar tambien las condiciones del modelo base y de Qwen2.
- Terminologia de marketing ("Sovereign Frontier Core", "Sovereign Test-Time Compute") sin respaldo tecnico; tratar las afirmaciones de la model card con cautela.
- Traccion muy baja (38 descargas, 1 like) y ausencia de comunidad o issues que permitan validar el comportamiento real.
- No hay informacion sobre sesgos, datos de entrenamiento ni filtros de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Samrish2009/SAM-AI-Reasoning-14B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Repositorio DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
