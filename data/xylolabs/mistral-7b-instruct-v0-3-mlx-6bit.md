# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit

## Resumen
Esta ficha describe una cuantizacion en formato MLX de 6 bits del modelo Mistral-7B-Instruct-v0.3, publicada por Xylolabs. No se trata de un modelo nuevo, sino de una redistribucion optimizada para Apple Silicon del conocido transformer decoder de Mistral AI, con pesos cuantizados mediante una tecnica propietaria (Full-Hessian 2-pass OBS con reconstruccion por bloques) que busca preservar la fidelidad numerica respecto al original en BF16. El resultado ocupa 5,957 GB, con 6,57 bits por peso, lo que permite ejecutar el modelo en equipos con memoria unificada moderada.

El modelo base, Mistral-7B-Instruct-v0.3, es un transformer decoder de 7.248 millones de parametros con atencion de ventana deslizante, vocabulario extendido a 32.768 tokens y soporte nativo de function calling. Esta version cuantizada mantiene la licencia Apache 2.0 y el pipeline de text-generation, y su relevancia actual radica en que ofrece un equilibrio entre tamano y calidad para despliegues locales en macOS, un nicho donde las alternativas GGUF no aprovechan tan bien el hardware de Apple.

La ficha se centra en las caracteristicas de la cuantizacion y del modelo base, e indica explicitamente cuando un dato no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Mistral-7B-v0.3), cuantizado en formato MLX affine |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-7B-Instruct-v0.3 soporta ventana deslizante; consultar model card upstream) |
| Tipos de cuantizacion | MLX affine 6 bits, group size 64; embeddings y LM head en 8 bits; RMSNorms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2 shards (`model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`) |

## Arquitectura y entrenamiento
El modelo subyacente es Mistral-7B-Instruct-v0.3, un transformer decoder denso de 7.248 millones de parametros con atencion de ventana deslizante, vocabulario de 32.768 tokens (tokenizer v3) y soporte de function calling introducido en esta revision respecto a v0.2. Es una version instruct fine-tuned de Mistral-7B-v0.3; los detalles exactos del dataset de instrucciones, el numero de tokens de entrenamiento y si se empleo RLHF o DPO no se detallan en la informacion proporcionada.

La contribucion de Xylolabs es exclusivamente la cuantizacion: pesos MLX en formato affine de 6 bits con group size 64, aplicando Full-Hessian 2-pass OBS (Optimal Brain Surgeon) y reconstruccion por bloques sobre las proyecciones de atencion (q/k/v/o_proj) y MLP (gate/up/down_proj). Los token embeddings y el LM head se mantienen en 8 bits, y las RMSNorms en BF16. El autor reporta una divergencia KL de 0,001894 en WikiText-2 y una concordancia top-1 del 97,90 % frente al BF16 original, lo que situa esta cuantizacion muy cerca de la fidelidad del 8 bits (KL 0,000540) con un ahorro de aproximadamente 1,7 GB.

## Capacidades
- Generacion de texto conversacional e instrucciones multi-turno, heredadas del modelo instruct base.
- Razonamiento general y respuesta a preguntas en formato chat.
- Generacion de codigo y matematicas basicas (capacidad del modelo base, no medida en esta ficha).
- Soporte de function calling / tool calling nativo, segun la model card upstream de Mistral-7B-Instruct-v0.3.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles; el modelo base es solo texto.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.

## Casos de uso
- Asistente conversacional local en macOS: el modelo puede gestionar dialogos multi-turno en un Mac con memoria unificada suficiente, aprovechando el backend MLX para inferencia nativa en Apple Silicon sin depender de la nube.
- Prototipado rapido de aplicaciones de chat: con `mlx_lm.generate` se puede levantar un endpoint de generacion en minutos, adecuado para validar prompts e integraciones antes de pasar a produccion.
- Automatizacion de tareas con function calling: al heredar el soporte de tool calling del modelo base, se puede usar para orquestar llamadas a APIs (consultas a bases de datos, envio de correos, busquedas) en flujos de agente simples.
- Generacion de codigo en entornos de desarrollo locales: util para autocompletado, explicacion de fragmentos o generacion de tests en un portatil Apple, sin enviar codigo a servicios externos.
- Procesamiento por lotes de textos en equipos de sobremesa: la cuantizacion de 6 bits reduce el uso de memoria frente a BF16, permitiendo ejecutar el modelo junto a otras aplicaciones en un Mac Studio o MacBook Pro de gama alta.
- Educacion e investigacion: sirve como banco de pruebas para estudiar el impacto de la cuantizacion (comparando con las variantes 8, 4 y 3 bits del mismo autor) en tareas de generacion y razonamiento.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del dispositivo, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento
Los unicos datos publicados son las metricas de fidelidad de la cuantizacion frente al modelo BF16 original (WikiText-2 y texto held-out, 80 y 40 chunks de 512 tokens respectivamente, token inicial ID 1 por chunk). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano (GB) | KL WikiText-2 | Top-1 WikiText-2 (%) | KL held-out | Top-1 held-out (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 7,701 | 0,000540 | 98,60 | 0,000732 | 98,65 | 6/7 |
| **MLX 6-bit (esta ficha)** | **5,957** | **0,001894** | **97,90** | **0,002579** | **97,77** | **6/7** |
| MLX 4-bit | 4,203 | 0,021049 | 93,50 | 0,025143 | 93,57 | 6/7 |
| MLX 3-bit | 3,390 | 0,102687 | 86,45 | 0,133357 | 84,07 | 6/7 |

## Requisitos de hardware
- VRAM / memoria unificada estimada: aproximadamente 6 GB para los pesos (5,957 GB) mas overhead de contexto y activaciones; en la practica, entre 8 y 12 GB de memoria disponible para uso comodo con contextos moderados.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente. El formato MLX no esta pensado para GPU NVIDIA o AMD.
- Cabe en consumer GPU de Apple: si, en equipos con 16 GB o mas de memoria unificada; en configuraciones de 8 GB puede ser ajustado segun la longitud de contexto.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y API Python). No es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion de formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip Apple Silicon concreto y de la longitud de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 6-bit | 7,248 M | no disponible | MLX safetensors, 5,957 GB | Apache 2.0 | Hugging Face |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 8-bit | 7,248 M | no disponible | MLX safetensors, 7,701 GB | Apache 2.0 | Hugging Face |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 4-bit | 7,248 M | no disponible | MLX safetensors, 4,203 GB | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.3 (BF16) | 7,248 M | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con otras familias de modelos de tamano similar (por ejemplo, Llama 3.1 8B Instruct o Qwen2.5 7B Instruct) en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion introduce degradacion respecto al BF16: la KL de 0,001894 y el top-1 del 97,90 % implican que aproximadamente un 2 % de las predicciones de token difieren del original, lo que puede afectar a tareas sensibles a la precision.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas de veracidad para esta cuantizacion.
- Idiomas soportados no declarados; el modelo base esta optimizado principalmente para ingles, con soporte limitado de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base upstream y citar adecuadamente.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a NVIDIA, AMD ni TPU sin conversion.
- La ventana de contexto efectiva no se documenta en esta ficha; conviene consultar la model card del modelo base para conocer el comportamiento de la atencion deslizante.
- El repositorio tiene pocas descargas (261) y cero likes en el momento de la consulta, lo que reduce la validacion por parte de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio de la tecnica de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria de inferencia MLX: https://github.com/ml-explore/mlx-lm
- Libreria de inferencia oficial de Mistral: https://github.com/mistralai/mistral-inference
