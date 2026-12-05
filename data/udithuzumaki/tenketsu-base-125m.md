# udithuzumaki/Tenketsu-Base-125M

## Resumen

Tenketsu-Base-125M es un modelo de lenguaje de 125,3 millones de parametros entrenado desde cero por un desarrollador independiente (udithuzumaki, estudiante en India) como primer paso del proyecto Tenketsu One, un asistente de IA gratuito para Windows y Android. Se trata de un transformer decoder-only de estilo Llama (RMSNorm, RoPE, SwiGLU y grouped-query attention) con 16 capas y una dimension oculta de 768, acompanado de un tokenizer BPE byte-level propio de 32.000 tokens.

El modelo se entrena sobre aproximadamente 2.570 millones de tokens procedentes de FineWeb-Edu (ingles), Wikipedia en hindi y telugu, y codigo Python de codeparrot, con una mezcla aproximada del 79% ingles, 8% telugu, 6% hindi y 7% codigo. La ventana de contexto es de 1.024 tokens y la perdida de validacion final reportada es de 2,88 (perplejidad 17,7).

Es relevante como ejemplo de entrenamiento from-scratch de bajo presupuesto: se completo con una RTX 4050 de portatil (6 GB) y sesiones gratuitas de GPU en Kaggle (2x T4). El propio autor lo situa en el nivel de GPT-2-small: es un modelo base que continua texto, no un chatbot, y no sigue instrucciones de forma fiable. Su utilidad practica es limitada; su interes es principalmente educativo y como base para experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RMSNorm, RoPE, SwiGLU, grouped-query attention) |
| Parametros totales | 125.264.640 (embeddings de entrada/salida atados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible de forma explicita; el repo incluye pesos en safetensors y GGUF (cuantizaciones tipicas de llama.cpp) |
| Idiomas soportados | Ingles (principal), hindi, telugu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF; compatible con transformers, llama.cpp y Ollama |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con disposicion de pesos compatible con Llama: 16 capas, dimension 768, RMSNorm, embeddings rotatorios (RoPE), activacion SwiGLU y grouped-query attention con 12 cabezas de query y 4 de clave/valor. Los embeddings de entrada y salida estan atados. El tokenizer es un BPE byte-level propio de 32.000 tokens. El codigo esta escrito en PyTorch puro y el layout de pesos se convirtio al formato estandar de Llama; no deriva de ningun modelo de Meta ni utiliza pesos preentrenados.

El entrenamiento cubre 9.556 pasos con un tamano de lote de 262.144 tokens, optimizador AdamW, scheduler coseno con pico de learning rate 6e-4 y precision mixta bf16/fp16. El corpus total es de aproximadamente 2.570 millones de tokens. No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo estrictamente base. La innovacion destacable no es tecnica sino de recursos: entrenamiento completo con hardware de consumo y GPUs gratuitas en la nube.

## Capacidades

- Generacion de texto por continuacion de prompt en ingles, con fluidez superficial pero deriva y repeticion frecuentes.
- Generacion basica de codigo Python, limitada por el 7% de tokens de codigo en el dataset.
- Capacidades multilingues limitadas en hindi y telugu; el tokenizer fragmenta las palabras indicas por cada signo vocal (aproximadamente 1,5 caracteres por token), lo que reduce el texto indico efectivo visto por el modelo.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No dispone de modo thinking, vision ni audio.
- No tiene ajuste por instrucciones ni alineacion de seguridad.

## Casos de uso

- Experimentacion educativa: reproducir el pipeline completo de entrenamiento from-scratch (tokenizer, dataset, entrenamiento y conversion a GGUF) en hardware de consumo; el modelo sirve como referencia didactica documentada.
- Generacion de texto de relleno en prototipos: crear texto continuado para maquetas de interfaz o pruebas de UI donde el contenido no importa y el coste debe ser minimo.
- Base para fine-tuning ligero: partir de los pesos publicados en formato Llama para ajustar tareas muy acotadas (clasificacion de texto corto, generacion de plantillas) en una sola GPU de consumo.
- Pruebas de infraestructura de despliegue: validar pipelines con llama.cpp, Ollama o text-generation-inference usando un modelo de 0,8 GB antes de escalar a modelos mayores.
- Investigacion sobre tokenizers multilingues: analizar empiricamente el impacto del tokenizer en lenguas indicas comparando este modelo con su sucesor Tenketsu-Base-550M.
- Benchmarking de cuantizacion: medir degradacion de perplejidad entre safetensors y variantes GGUF en un modelo pequeno con perdida de validacion conocida (2,88).
- Demo de continuacion de texto en local: ejecutar generacion en CPU o en GPU integrada sin requisitos de memoria, util para talleres y charlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion final de 2,88 (perplejidad 17,7) sobre documentos reservados.

| Metrica | Valor |
|---|---|
| Perdida de validacion | 2,88 |
| Perplejidad de validacion | 17,7 |
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |

## Requisitos de hardware

- VRAM para inferencia en fp16: aproximadamente 0,25 GB de pesos (125M parametros x 2 bytes) mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 1-2 GB libres.
- VRAM en cuantizacion de 8 bits: alrededor de 0,13 GB de pesos; en 4 bits, alrededor de 0,07 GB.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4050, RTX 4090) e incluso GPUs integradas o CPU; el modelo se entreno originalmente en una RTX 4050 de 6 GB.
- Cabe en GPU de consumo: si, con amplio margen, y tambien en CPU.
- Opciones de despliegue: transformers, llama.cpp (formato GGUF incluido), Ollama (etiqueta `dattebayostorm/tenketsu-base-125m`) y text-generation-inference.
- Latencia y throughput: no disponibles de forma oficial; por tamano, la generacion en GPU de consumo deberia ser de decenas a cientos de tokens por segundo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tenketsu-Base-125M | 125,3M | 1.024 | Apache 2.0 | Hugging Face (safetensors, GGUF) | Entrenado from-scratch, sin instruction tuning |
| GPT-2 small | 124M | 1.024 | MIT (pesos publicados) | Hugging Face | Referencia declarada por el autor; nivel de calidad similar segun la model card |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Hugging Face | Alternativa pequena moderna; datos y benchmarks no comparados en la informacion disponible |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Hugging Face | Mayor tamano y contexto; no comparable en coste de entrenamiento |

No se dispone de comparaciones de rendimiento medidas entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde preguntas de forma fiable, solo continua texto.
- Nivel de calidad aproximado a GPT-2-small: deriva, repeticion y alucinacion frecuentes; el autor desaconseja explicitamente su uso para datos factuales o tareas importantes.
- Hindi y telugu son debiles por el diseno del tokenizer, que fragmenta las palabras indicas en cada signo vocal.
- Sin ajuste de seguridad: los resultados pueden ser erroneos, sesgados o sin sentido.
- La decodificacion greedy entra en bucles rapidamente; se recomienda muestreo con penalizacion de repeticion.
- Contexto muy corto (1.024 tokens), insuficiente para conversaciones multi-turno o documentos largos.
- Aunque la licencia es Apache 2.0 (permite uso comercial), la calidad del modelo hace inviable su uso en produccion orientada al usuario.
- Proyecto de un unico desarrollador con 0 likes y 217 descargas en el momento de la consulta; sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udithuzumaki/Tenketsu-Base-125M
- Proyecto Tenketsu One: https://tenketsusystems.gt.tc
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset codeparrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
