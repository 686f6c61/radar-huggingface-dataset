# Veirded/SLLM-0.5

## Resumen

SLLM-0.5 (Small-LLM) es un modelo de lenguaje causal experimental desarrollado desde cero por Veirded en PyTorch. Se trata de un checkpoint base preentrenado, no ajustado por instrucciones, cuyo objetivo de investigacion es determinar cuanto conocimiento linguistico, estructura conversacional y contexto semantico puede comprimirse en un presupuesto de parametros extremadamente reducido: aproximadamente 2,8 millones de parametros.

El modelo abandona el transformer vanilla e incorpora primitivas de eficiencia modernas (RoPE, SwiGLU, RMSNorm) junto con dos innovaciones propias del autor: una compuerta dinamica de contexto (Dynamic Context Gate, DCG) sobre los residuales de atencion y FFN, y un bypass semantico directo (Fast-Highway Semantic Skip, FHSS) que conecta los embeddings de entrada con la normalizacion de salida. La longitud de contexto es de solo 128 tokens y el vocabulario pertenece a un tokenizador propio (SLLM-T) con cobertura total del corpus.

Su relevancia practica es acotada: no compite con modelos de proposito general, sino que sirve como banco de pruebas para investigacion en representacion, destilacion de conocimiento y despliegue embebido. Cabe en menos de 50 MB de RAM, lo que permite inferencia en Raspberry Pi, moviles, microcontroladores o navegador. La licencia MIT facilita su uso comercial derivado, aunque el modelo base no esta alineado ni es apto para produccion sin ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SLLM (Small-LLM), decoder-only causal autoregresivo con RoPE, SwiGLU, RMSNorm, DCG y FHSS |
| Parametros totales | ~2,8 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en PyTorch nativo, `sllm_weights.pt`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), tokenizador en JSON (`tokenizer_sllm_t.json`) |

## Arquitectura y entrenamiento

SLLM-0.5 es un transformer causal decoder-only construido desde cero, con `d_model=112` y `n_head=4` segun el codigo de inferencia publicado, lo que da una dimension de cabeza de 28. Emplea RoPE para codificar posiciones relativas de forma dinamica, SwiGLU en las capas feedforward (`w2(silu(w1(x)) * w3(x))`) y RMSNorm para estabilizar la propagacion de gradientes. Sobre esa base, el autor introduce dos mecanismos propios: la Dynamic Context Gate (DCG), una compuerta sigmoide aprendible sobre los residuales de atencion y FFN que filtra ruido temprano de entrenamiento y acelera la convergencia, y el Fast-Highway Semantic Skip (FHSS), un bypass parametrico directo entre los embeddings de entrada y la normalizacion de salida que evita la dilucion semantica en redes muy poco profundas.

El tokenizador SLLM-T es propio y se declara con cobertura del 100 % del corpus de entrenamiento. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la profundidad del modelo ni si se aplicaron fases de RLHF o DPO; el checkpoint publicado es unicamente la base preentrenada. Tampoco se documentan innovaciones de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto autoregresiva y completado de prompts en ingles.
- Modelo base preentrenado: no esta ajustado por instrucciones ni alineado, por lo que no mantiene conversaciones de forma fiable sin fine-tuning.
- Aprendizaje de representaciones linguisticas a muy baja escala, util para estudiar como se distribuye el conocimiento en redes sub-3M.
- Punto de partida para SFT, RLHF/DPO o destilacion de conocimiento desde modelos mayores.
- Inferencia en dispositivos de bajos recursos: menos de 50 MB de RAM, con soporte de aceleracion MPS (Apple Silicon), CUDA (NVIDIA) y CPU.
- Capacidad multilingue: limitada al ingles; no se declara soporte de otros idiomas.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en representacion linguistica: entrenar y analizar el modelo para estudiar que estructuras sintacticas y semanticas emergen con solo 2,8M de parametros, comparando con ablaciones de DCG y FHSS.
- Destilacion de conocimiento: usar un modelo mayor como profesor para generar pares de entrenamiento y ajustar SLLM-0.5 como alumno, evaluando la curva de compresion de conocimiento frente al tamano.
- Despliegue embebido y edge: ejecutar completado de texto corto en Raspberry Pi, microcontroladores o navegador con menos de 50 MB de RAM, por ejemplo para autocompletado local en formularios o etiquetado de texto en dispositivos sin conectividad.
- Fine-tuning para clasificacion de dominio: adaptar el checkpoint base a tareas de clasificacion de texto breve (sentimiento, intencion) mediante SFT, aprovechando su bajo coste de entrenamiento.
- Enrutamiento de agentes en el edge: ajustar el modelo para decidir que herramienta o modelo mayor invocar a partir de una instruccion corta, dado su reducido consumo de memoria.
- Banco de pruebas arquitectonico: validar experimentalmente variantes de RoPE, SwiGLU o normalizacion en un regimen de parametros minimo antes de escalar a modelos mayores.
- Educacion y docencia: usar el codigo de inferencia autocontenido en PyTorch como ejemplo didactico de un transformer causal completo con tokenizador propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB de RAM en el caso base; el checkpoint en `.pt` ocupa del orden de decenas de MB en funcion de la precision.
- GPU recomendadas: no requiere GPU; funciona en CPU. Aprovecha aceleracion MPS en Apple Silicon y CUDA en GPUs NVIDIA si estan disponibles.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650) y en iGPU; tambien en Raspberry Pi, moviles y navegador.
- Opciones de despliegue: script Python nativo con PyTorch (`generate.py`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, dado el formato de pesos `.pt` y la arquitectura personalizada.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en milisegundos en CPU moderna, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Veirded/SLLM-0.5 | ~2,8M | 128 | MIT | Hugging Face | Arquitectura propia, solo ingles, base preentrenada |
| SmolLM-135M (HuggingFaceTB) | 135M | 2048 | Apache 2.0 | Hugging Face | Transformer estandar, multilingue parcial, con variantes instruct |
| GPT-2 small | 124M | 1024 | MIT | Hugging Face | Referencia historica, amplio ecosistema de herramientas |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Hugging Face | Mayor escala, ajustado por instrucciones |

SLLM-0.5 es entre 40 y 400 veces mas pequeno que las alternativas de la tabla, con un contexto tambien mucho menor (128 frente a 1024-2048 tokens). Su ventaja es el consumo de memoria (menos de 50 MB) y la licencia MIT plenamente permisiva; su desventaja es la ausencia de benchmarks publicados y un ecosistema de herramientas practicamente inexistente frente a transformers estandar.

## Limitaciones y advertencias

- Modelo base sin alinear: no sigue instrucciones ni mantiene conversaciones coherentes sin fine-tuning previo.
- Contexto de solo 128 tokens, insuficiente para documentos, dialogos largos o razonamiento multi-paso.
- Solo ingles; no hay soporte declarado de castellano ni de otros idiomas.
- Riesgo elevado de alucinacion y de incoherencia factual por el presupuesto de parametros; el autor lo excluye explicitamente de recuperacion factual, demostraciones matematicas y logica multi-paso.
- No apto para entornos criticos (medico, legal, seguridad en produccion) sin alineamiento posterior.
- Sesgos: no se documenta analisis de sesgos; al entrenarse sobre un corpus no especificado, puede heredar sesgos del mismo.
- Licencia MIT permite uso comercial del modelo y derivados, pero no exime de responsabilidad sobre los datos de entrenamiento ni sobre las salidas generadas.
- Formato de pesos `.pt` y arquitectura personalizada: no es compatible con pipelines estandar (vLLM, TGI, llama.cpp) sin adaptacion.
- El autor marca una version posterior (SLLM-0.6) como `new_version`, lo que sugiere que este checkpoint queda como referencia historica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Veirded/SLLM-0.5
- Version posterior indicada por el autor: https://huggingface.co/Veirded/SLLM-0.6
- Perfil del autor: https://huggingface.co/Veirded
