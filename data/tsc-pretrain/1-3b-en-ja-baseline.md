# TSC-pretrain/1.3B-en-ja-baseline

## Resumen

TSC-pretrain/1.3B-en-ja-baseline es un checkpoint de la serie TSC-pretrain 1.3B, un modelo de lenguaje causal de arquitectura LlamaForCausalLM entrenado especificamente para el par de idiomas ingles-japones. Lo publica el usuario TSC-pretrain y corresponde a la variante "Baseline" del experimento, en su revision de paso de entrenamiento 140.000. El modelo cuenta con 1.244.760.064 parametros (incluyendo embeddings y cabeza de salida), 24 capas, un vocabulario de 32.000 tokens y una longitud de contexto de 2.048 tokens.

El modelo se distribuye en formato BF16 SafeTensors y utiliza el tokenizador de Llama 2, compartido con las otras variantes del proyecto (Baseline, TSC y No Prepend) para los pares en-fr, en-ja y en-swh. Su relevancia radica en que actua como linea base experimental para comparar tecnicas de preentrenamiento bilingue en un modelo de escala reducida (1.3B), lo que permite evaluar mejoras de forma controlada y con coste de computo moderado.

Al tratarse de un checkpoint de investigacion en un paso intermedio de entrenamiento (140.000), no es un modelo final afinado para produccion, sino una referencia para estudiar el comportamiento del preentrenamiento bilingue ingles-japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal decoder-only) |
| Parametros totales | 1.244.760.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 SafeTensors) |
| Idiomas soportados | ingles (en), japones (ja) |
| Licencia | no disponible |
| Formato de pesos | SafeTensors (BF16) |
| Capas | 24 |
| Tamano de vocabulario | 32.000 |
| Tokenizador | Llama 2 |
| Paso de entrenamiento | 140.000 (revision `iter_0140000`) |
| Tamano del repositorio | 34,9 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM, un transformer decoder-only con 24 capas, 1.244.760.064 parametros totales y un vocabulario de 32.000 tokens heredado del tokenizador de Llama 2. La ventana de contexto es de 2.048 tokens. Los pesos se publican en BF16 SafeTensors.

El checkpoint corresponde al paso de entrenamiento 140.000 de la variante "Baseline" del proyecto TSC-pretrain 1.3B para el par ingles-japones. El repositorio expone etiquetas de revision desde `iter_0010000` hasta `iter_0140000` en incrementos de 10.000 pasos, lo que permite trazar la evolucion del entrenamiento. No se ha publicado informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto autoregresiva en ingles y japones.
- Modelo base de preentrenamiento: no se indica afinado con instrucciones ni alineamiento.
- Soporte multilingue limitado al par en-ja.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), vision ni audio.
- Capacidad de continuar texto y completar prompts dentro de la ventana de 2.048 tokens.

## Casos de uso

- Linea base para investigacion en preentrenamiento bilingue: el checkpoint sirve como referencia controlada para medir el efecto de tecnicas alternativas (variantes TSC y No Prepend) sobre el mismo par de idiomas y escala.
- Estudio de la evolucion del entrenamiento: las etiquetas de revision cada 10.000 pasos permiten analizar curvas de aprendizaje y comparar checkpoints intermedios con el mismo tokenizador.
- Experimentos de tokenizacion en japones: al usar el tokenizador de Llama 2 (32.000 tokens), es util para evaluar la eficiencia de tokenizacion del japones frente a tokenizadores mas grandes como el de Llama 3.2.
- Generacion de texto en japones e ingles en entornos de bajo presupuesto: con 1.3B parametros y pesos BF16, cabe en GPUs de consumo para prototipado.
- Benchmarking de tecnicas de preentrenamiento: permite comparar perdida y perplejidad entre variantes del proyecto en un entorno reproducible.
- Base para afinado posterior: al ser un modelo base, puede servir como punto de partida para fine-tuning supervisado en tareas especificas en-jp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,5 GB solo para pesos (1,24B parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica, entre 3 y 4 GB para secuencias cortas.
- En cuantizacion de 8 bits: aproximadamente 1,3 GB de pesos; en 4 bits: aproximadamente 0,7 GB, aunque no se distribuyen pesos cuantizados oficialmente.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para BF16; RTX 3060, RTX 4070, RTX 4090, A100 o H100 son suficientes. Cabe en GPUs de consumo.
- Opciones de despliegue: transformers (compatible con text-generation-inference y endpoints compatibles segun los tags del Hub). No se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSC-pretrain/1.3B-en-ja-baseline | 1,24B | 2.048 | en, ja | no disponible | Hugging Face |
| Llama 3.2 1B | ~1,2B | 128.000 | multilingue | Llama 3.2 Community License | Hugging Face |
| Qwen2.5 1.5B | ~1,5B | 32.768 | multilingue | Apache 2.0 (segun variante) | Hugging Face |

La comparativa se limita a modelos de escala similar; no se dispone de datos de rendimiento del modelo analizado para contrastar numericamente. El contexto de 2.048 tokens es notablemente inferior al de alternativas modernas de tamano comparable.

## Limitaciones y advertencias

- Es un checkpoint de investigacion en un paso intermedio (140.000), no un modelo final afinado; su calidad de generacion puede ser limitada.
- No se especifica la licencia, lo que impide confirmar si el uso comercial esta permitido.
- Ventana de contexto corta (2.048 tokens), insuficiente para tareas que requieran contexto extenso.
- Soporte multilingue restringido a ingles y japones.
- No se documenta alineamiento (RLHF/DPO), por lo que puede generar contenido sesgado o inapropiado.
- Riesgo de alucinacion propio de un modelo base de 1.3B sin afinado.
- El tokenizador de Llama 2 (32.000 tokens) puede ser menos eficiente en japones que tokenizadores mas grandes.
- Los tokenizadores de distintas familias del proyecto usan IDs diferentes; deben cargarse por separado.
- No se documentan datos de entrenamiento ni composicion del dataset, lo que limita la evaluacion de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/TSC-pretrain/1.3B-en-ja-baseline
- Archivos y versiones (tags de revision): https://huggingface.co/TSC-pretrain/1.3B-en-ja-baseline/tree/main
- Tokenizador Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Tokenizador Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-3B
