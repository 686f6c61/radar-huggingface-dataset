# YCH0924/llama2-7b-chat-backward-guanaco

## Resumen

llama2-7b-chat-backward-guanaco es un adaptador LoRA (PEFT) publicado por el usuario YCH0924 sobre el modelo base meta-llama/Llama-2-7b-chat-hf. Se trata de un fine-tuning ligero que, segun el nombre, aplica un entrenamiento "backward" sobre el dataset Guanaco, aunque la model card no documenta ni el dataset exacto ni la metodologia concreta del entrenamiento. El repositorio contiene unicamente los pesos del adaptador (2,2 GB), no el modelo completo, por lo que requiere cargar el checkpoint base de Llama 2 7B Chat para su uso.

El modelo hereda la arquitectura transformer decoder-only de Llama 2 con 7 mil millones de parametros y una ventana de contexto de 4096 tokens, ademas de la licencia Llama 2 de Meta. Su relevancia practica es limitada: cuenta con 45 descargas, ningun "like", resultados de benchmarks vacios y una model card generada automaticamente por el Trainer de Hugging Face con secciones sin completar. Es, por tanto, un experimento de fine-tuning personal mas que un modelo listo para produccion.

Esta ficha se basa exclusivamente en la informacion publicada en el repositorio de Hugging Face y en las caracteristicas conocidas del modelo base. Cualquier dato no documentado se marca explicitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), adaptador LoRA sobre el modelo base |
| Parametros totales | 7 mil millones (modelo base); el adaptador LoRA anade un numero reducido de parametros entrenables (no disponible el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (heredada de Llama 2 7B Chat) |
| Tipos de cuantizacion | no disponible en el repositorio; el modelo base admite cuantizacion a 8 y 4 bits (por ejemplo, mediante bitsandbytes o GGUF) |
| Idiomas soportados | no disponible (el modelo base Llama 2 esta entrenado mayoritariamente en ingles) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors |
| Libreria | peft (compatible con transformers) |
| Tamano del repositorio | 2,2 GB |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 2 7B Chat, un transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU, atencion multi-cabeza con RoPE y 4096 tokens de contexto. El fine-tuning se realizo con PEFT 0.22.0 y las siguientes hiperparametros declarados: learning rate 2e-4, batch de entrenamiento 4 con acumulacion de gradientes de 4 pasos (batch efectivo 16), una sola epoca, scheduler coseno con 18 pasos de warmup, semilla 42 y optimizador Paged AdamW de 8 bits con betas (0.9, 0.999) y epsilon 1e-8. El framework registrado es Transformers 5.27.0 sobre PyTorch 2.11.0+cu130.

No se especifica el dataset de entrenamiento ("unknown dataset" en la model card), aunque el nombre sugiere el uso del dataset Guanaco. Tampoco se documenta si hubo RLHF, DPO u otra fase de alineamiento adicional, ni el numero de tokens vistos durante el entrenamiento. No hay innovaciones tecnicas declaradas (ni decodificacion especulativa, ni atencion lineal, ni modos de razonamiento).

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Razonamiento basico y respuesta a instrucciones en ingles, con calidad condicionada por el fine-tuning no documentado.
- Generacion de codigo y matematicas a nivel de un modelo de 7B de su generacion (capacidad limitada en comparacion con modelos actuales).
- Soporte de tool calling: no documentado de forma nativa; el modelo base no incluye plantilla de function calling especifica.
- Soporte de agentes y razonamiento multi-paso: no documentado; depende de prompting manual.
- Capacidades multilingues: no documentadas; el modelo base esta orientado al ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Experimentacion academica con PEFT: el adaptador sirve como ejemplo reproducible de fine-tuning LoRA sobre Llama 2 7B Chat con hiperparametros concretos, util para comparar configuraciones de entrenamiento.
- Evaluacion de la influencia del dataset Guanaco: permite estudiar como un fine-tuning ligero sobre datos conversacionales afecta al comportamiento del chat base, siempre que se realice una evaluacion propia.
- Prototipado de chatbots en ingles: se puede desplegar junto al modelo base para pruebas internas de conversacion multi-turno con contexto de hasta 4096 tokens.
- Base para nuevos fine-tunings: al ser un adaptador LoRA, se puede combinar o continuar entrenando con otros adaptadores para tareas especificas de investigacion.
- Docencia sobre ecosistema Hugging Face: util para demostrar el flujo de carga de adaptadores PEFT con `PeftModel.from_pretrained` y la fusion con el modelo base.
- Pruebas de cuantizacion y despliegue: sirve para validar pipelines de inferencia (transformers, vLLM con soporte LoRA, llama.cpp tras fusion y conversion) en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo model-index del repositorio contiene una entrada con la lista de resultados vacia, por lo que no existen metricas verificables de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion.

## Requisitos de hardware

- VRAM para el modelo base en fp16: aproximadamente 14 GB solo para los pesos, mas overhead de activaciones y cache KV (del orden de 16-18 GB en total para contextos largos).
- VRAM con cuantizacion a 8 bits: alrededor de 8-9 GB; a 4 bits, alrededor de 5-6 GB.
- El adaptador LoRA en si ocupa unos 2,2 GB en disco y se suma al modelo base en memoria si no se fusiona.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en fp16 con buen throughput; RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16 en una sola GPU; RTX 4080/4070 Ti (16 GB) o GPUs de 12 GB con cuantizacion 8/4 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en fp16 y en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: transformers + peft (carga directa del adaptador), vLLM (soporte de adaptadores LoRA), TGI, llama.cpp/Ollama tras fusionar el adaptador y convertir a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| llama2-7b-chat-backward-guanaco | 7B + LoRA | 4096 | Llama 2 | Hugging Face (45 descargas) | Fine-tuning no documentado, sin benchmarks |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4096 | Llama 2 | Hugging Face (oficial) | Modelo base de referencia, ampliamente evaluado |
| Mistral-7B-Instruct-v0.2 | 7B | 32768 | Apache 2.0 | Hugging Face | Contexto mucho mayor y licencia permisiva |
| Zephyr-7b-beta | 7B | 32768 | MIT | Hugging Face | Fine-tuning DPO documentado con benchmarks publicados |

La comparativa se limita a caracteristicas estructurales: no existen datos de rendimiento del adaptador que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Model card incompleta: el autor no documenta dataset, metodologia ni evaluacion, lo que impide verificar la calidad del fine-tuning.
- Riesgo de alucinacion y degradacion: al no haber benchmarks, no se puede descartar que el entrenamiento haya degradado capacidades del modelo base.
- Sesgos: hereda los sesgos de Llama 2 7B Chat y de los datos de entrenamiento no declarados; no se ha realizado ninguna evaluacion de sesgo.
- Idioma: el modelo base esta centrado en ingles; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Contexto: 4096 tokens, inferior a los 32k o 128k de modelos actuales de tamano similar.
- Licencia Llama 2: restringe el uso comercial a empresas con menos de 700 millones de usuarios mensuales, exige atribucion y mantiene clausulas de uso aceptable; conviene revisar los terminos antes de cualquier despliegue en produccion.
- Repositorio de muy baja adopcion (45 descargas, 0 likes): no hay evidencia de uso en produccion ni de mantenimiento por parte del autor.
- No apto para produccion sin evaluacion previa: se recomienda validar el modelo en el dominio objetivo antes de cualquier uso real.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/YCH0924/llama2-7b-chat-backward-guanaco
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Paper de Llama 2: https://arxiv.org/abs/2307.09288
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Dataset Guanaco (referencia por el nombre del modelo): https://huggingface.co/datasets/timdettmers/openassistant-guanaco
