# zadaniamm/qwen-2.5-7b-mai-friend-merged-bf16

## Resumen

qwen-2.5-7b-mai-friend-merged-bf16 es un ajuste fino del modelo Qwen2.5-7B-Instruct de Alibaba, publicado por el usuario zadaniamm en Hugging Face. Se trata de un merge de un adaptador entrenado con QLoRA (PEFT) sobre el modelo base, orientado a mejorar la calidad y la cortesia del indonesio. El resultado se distribuye en precision bf16 como un unico checkpoint de aproximadamente 7.600 millones de parametros.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5, con 7.615.616.512 parametros totales y un repositorio de 15,2 GB. El autor declara el indonesio como unico idioma objetivo y una licencia CC BY-NC 4.0, lo que restringe el uso comercial. No se publican datos sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset sintetico ni resultados de evaluacion.

Su relevancia es limitada y muy especifica: sirve como ejemplo de pipeline de ajuste QLoRA sobre Qwen2.5 con datos sinteticos generados por Gemini y ejecutado en infraestructura gratuita (Kaggle, dos GPU Nvidia T4). No cuenta con descargas ni interacciones en el momento de redactar esta ficha, por lo que debe tratarse como un experimento comunitario sin validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-7B-Instruct, no confirmada por el autor) |
| Tipos de cuantizacion | bf16 en el repositorio; no se publican otras variantes |
| Idiomas soportados | indonesio (declarado); no se detalla cobertura adicional |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | safetensors (merge de adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso con atencion causal, normalizacion RMSNorm y embeddings rotatorios, del que no se detallan en esta ficha los hiperparametros internos porque el autor no los reproduce. Sobre esa base se entreno un adaptador con QLoRA, es decir, cuantizacion de 4 bits del modelo base mas adaptadores de bajo rango entrenables, y posteriormente se fusiono el adaptador con los pesos base para producir un checkpoint unico en bf16.

El dataset de ajuste es sintetico, generado con Google Gemini y disenado especificamente para mejorar la capacidad y la cortesia en indonesio. El entrenamiento y el merge se realizaron en un cuaderno de Kaggle con dos GPU Nvidia T4. No se especifican el numero de tokens, la mezcla de datos, el rango del adaptador, la tasa de aprendizaje ni si hubo etapas de RLHF o DPO adicionales. Tampoco se documenta ninguna innovacion tecnica mas alla del propio pipeline de QLoRA y merge.

## Capacidades

- Generacion de texto conversacional en indonesio, con enfasis declarado en cortesia y registro formal.
- Razonamiento y respuesta a instrucciones heredados de Qwen2.5-7B-Instruct.
- Generacion de codigo y matematicas basicas como capacidad heredada del modelo base, sin validacion especifica tras el ajuste.
- Soporte de conversaciones multi-turno, segun el formato de chat de Qwen2.5.
- Capacidad multilingue residual del modelo base, aunque el autor solo declara indonesio.
- No se documenta soporte explicito de tool calling, function calling, agentes o modos de razonamiento extendido en esta variante.

## Casos de uso

- Atencion al cliente en indonesio: el ajuste busca un tono cortes y consistente, adecuado para respuestas de soporte de primer nivel en comercio electronico o servicios locales.
- Generacion de respuestas plantilla en centros de contacto: puede redactar borradores de correos y mensajes con registro formal en indonesio para revision humana.
- Prototipado de asistentes conversacionales: al ser un checkpoint bf16 de 7,6B, permite desplegar rapidamente un chatbot de demonstracion en indonesio sin entrenamiento adicional.
- Traduccion asistida espanol-indonesio o ingles-indonesio: util como borrador previo a postedicion humana, aprovechando el multilingusimo residual de Qwen2.5.
- Investigacion sobre ajuste QLoRA: sirve como referencia reproducible de un pipeline de adaptador y merge ejecutado en GPU T4, util para estudiar el efecto de datos sinteticos en el estilo de respuesta.
- Generacion de contenido editorial en indonesio: redaccion de textos de marketing o documentacion con tono educado, siempre con revision posterior.
- Filtrado y clasificacion de texto en indonesio: clasificacion de consultas o resenas mediante prompts, aunque sin garantias de calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB de pesos, con margen para contexto adicional.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): en torno a 4,5-5 GB de pesos, viable en GPU de 8 GB con contexto moderado.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 con lotes grandes; RTX 4090 (24 GB) para bf16 con contexto limitado; RTX 3090/4080 (16-24 GB) para 8 bits.
- GPU de consumo: cabe en RTX 4090 en bf16 con contexto reducido y en GPUs de 8-12 GB si se cuantiza a 4 bits.
- Opciones de despliegue: transformers con PEFT cargado o el checkpoint fusionado, vLLM y TGI para serving en bf16, llama.cpp y Ollama si se generan pesos GGUF (no publicados por el autor).
- Latencia y throughput: no disponibles; el autor no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen-2.5-7b-mai-friend-merged-bf16 | 7,6B | no disponible | CC BY-NC 4.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32.768 tokens (segun model card oficial) | Apache 2.0 | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama-3.1-8B-Instruct | 8,0B | 128.000 tokens | Llama 3.1 Community License | Hugging Face, ampliamente usado |

La comparativa se limita a parametros, contexto y licencia: no hay datos de rendimiento de esta variante que permitan contrastar calidad. Frente al modelo base, la diferencia principal es la licencia no comercial y el ajuste especifico en indonesio.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa del autor.
- Entrenado con datos sinteticos generados por Gemini: riesgo de sesgos de destilacion, artefactos de estilo y degradacion de capacidades no cubiertas por el dataset.
- Sin evaluacion publicada: no hay benchmarks que confirmen mejora frente al modelo base ni ausencia de regresion en codigo, matematicas o multilingusimo.
- Riesgo de alucinacion inherente a un modelo de 7B, sin mitigaciones documentadas.
- Idioma declarado unicamente indonesio; el rendimiento en castellano no esta validado.
- Longitud de contexto no confirmada por el autor; no debe asumirse la ventana del modelo base sin verificacion.
- Modelo sin descargas ni validacion de la comunidad: no recomendable como dependencia en produccion sin pruebas propias.
- El autor no documenta el rango del adaptador, la tasa de aprendizaje ni el volumen de datos, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/zadaniamm/qwen-2.5-7b-mai-friend-merged-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
