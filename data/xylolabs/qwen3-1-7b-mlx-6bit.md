# Xylolabs/Qwen3-1.7B-MLX-6bit

## Resumen

Xylolabs/Qwen3-1.7B-MLX-6bit es una version cuantizada a 6 bits del modelo Qwen3-1.7B de Alibaba Qwen, empaquetada en el formato MLX de Apple para su ejecucion en hardware Apple Silicon (M1/M2/M3/M4). La cuantizacion la realiza Xylolabs, un tercero, y mantiene la licencia Apache 2.0 del modelo original. El repositorio ocupa 1,5 GB en disco, lo que permite ejecutar el modelo en equipos con memoria unificada modesta, como un MacBook con 8 GB de RAM.

Qwen3-1.7B es un transformer causal denso de 1.700 millones de parametros (1.400 millones sin embeddings) con 28 capas, atencion GQA (16 cabezas de consulta, 8 de clave-valor) y una ventana de contexto de 32.768 tokens. Su rasgo distintivo es el cambio dinamico entre modo "thinking" (razonamiento extendido) y modo sin razonamiento dentro de un mismo modelo, ademas de soporte para mas de 100 idiomas y capacidades de agente con tool calling.

La relevancia practica de esta ficha radica en que permite ejecutar un modelo de la generacion Qwen3 en local sobre macOS con una perdida de fidelidad muy baja respecto a la referencia BF16: la divergencia KL medida en WikiText-2 es de 0,0054 y la coincidencia top-1 es del 96,82%, segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 1,7B (1,4B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica tambien 4 y 8 bits |
| Idiomas soportados | Mas de 100 idiomas y dialectos (segun la model card de Qwen3) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 1,5 GB |
| Capas | 28 |
| Cabezas de atencion | 16 Q / 8 KV (GQA) |
| Libreria | mlx (mlx-lm) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer causal denso con 28 capas y atencion con query-key-value agrupada (GQA), lo que reduce el coste de memoria de la cache KV respecto a atencion multi-cabeza completa. La model card de Qwen3 indica que el modelo se entreno en dos fases (pretraining y post-training) y que incorpora alineacion con preferencias humanas, aunque no se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO.

La innovacion principal de la familia Qwen3 es la capacidad de alternar entre modo "thinking" y modo "no-thinking" dentro del mismo modelo: el primero activa etiquetas think para razonamiento extendido orientado a matematicas, codigo y logica compleja; el segundo produce respuestas directas para dialogo general. La cuantizacion de Xylolabs a 6 bits se aplica sobre los pesos BF16 del checkpoint Qwen/Qwen3-1.7B (revision 70d244cc86cc) y se distribuye como pesos MLX en safetensors.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat Qwen.
- Razonamiento extendido en modo thinking (matematicas, logica, codigo) y respuestas directas en modo no-thinking.
- Generacion de codigo y tareas de programacion.
- Tool calling y function calling en ambos modos.
- Capacidades de agente y razonamiento multi-paso.
- Soporte multilingue de mas de 100 idiomas y dialectos, con instrucciones y traduccion.
- Ajuste fino de estilo conversacional (escritura creativa, role-playing, seguimiento de instrucciones).
- Control de muestreo: la model card recomienda presence_penalty de 1,5 para evitar repeticiones infinitas.

## Casos de uso

- Asistente local en macOS: ejecutar el modelo con `mlx_lm.generate` en un MacBook con 8-16 GB de memoria unificada para tareas de redaccion, resumen y Q&A sin conexion a la nube, aprovechando la cuantizacion de 6 bits que ocupa 1,5 GB.
- Generacion de codigo asistida en el editor: integrar el modelo en un flujo local (por ejemplo, un plugin de VS Code o un script CLI) para autocompletar y explicar fragmentos de codigo, con tool calling para consultar documentacion o ejecutar comandos.
- Clasificacion y extraccion de informacion multilingue: procesar correos, tickets o documentos en varios idiomas con la ventana de 32.768 tokens para extraer entidades y resumir sin dividir el texto.
- Prototipado de agentes: usar el modo thinking para tareas de planificacion multi-paso y el modo no-thinking para respuestas rapidas, con function calling para conectar herramientas externas.
- Atencion al cliente automatizada en local: gestionar conversaciones multi-turno con contexto largo (hasta 32k tokens) en un entorno on-premise donde no se permite enviar datos a servicios externos.
- Educacion y tutoria tecnica: explicar conceptos de matematicas o programacion paso a paso en modo thinking, mostrando el razonamiento intermedio antes de la respuesta final.
- Evaluacion comparativa de cuantizaciones: usar esta release 6-bit como referencia para medir el impacto de la cuantizacion frente a las versiones 4-bit y 8-bit del mismo autor en tareas de generacion.

## Benchmarks y rendimiento

La model card de Xylolabs publica metricas de fidelidad frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval, que no se han incluido en la informacion disponible):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 1,50 GB | 0,005406 | 96,82% | 0,006347 | 96,69% | 0,005015 | 95,92% | 6/7 |
| Xylolabs MLX 8-bit | 1,83 GB | 0,003834 | 97,25% | 0,004314 | 97,22% | 0,004460 | 96,55% | no disponible |
| Xylolabs MLX 4-bit | 0,99 GB | 0,096942 | 86,67% | 0,104359 | 87,96% | 0,095403 | 85,04% | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio pesa 1,5 GB en 6 bits; se recomienda al menos 4-6 GB de memoria unificada para inferencia con cache KV para contextos moderados.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante el framework MLX; no esta pensado para GPU NVIDIA/AMD.
- Cabe en consumer: si, en MacBook Air/Pro con 8 GB o mas de memoria unificada; con 16 GB se pueden manejar contextos mas largos y otras aplicaciones en paralelo.
- Opciones de despliegue: `mlx_lm.generate` y `mlx-lm` (libreria oficial), con soporte de la Model Zoo de Xylolabs; no hay builds GGUF ni vLLM/TGI para este repositorio concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip Apple Silicon concreto y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-MLX-6bit | 1,7B | 32.768 | 6 bits | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3-1.7B-MLX-8bit | 1,7B | 32.768 | 8 bits | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3-1.7B-MLX-4bit | 1,7B | 32.768 | 4 bits | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3-1.7B (BF16) | 1,7B | 32.768 | BF16 | Apache 2.0 | safetensors |

Frente a las versiones del mismo autor, la 6-bit ofrece un equilibrio entre tamano (1,50 GB) y fidelidad (96,82% top-1 en WikiText-2): la 8-bit gana 0,43 puntos de top-1 a cambio de 0,33 GB extra, mientras que la 4-bit ahorra 0,51 GB pero cae a 86,67% de top-1, una perdida notable. Frente al BF16 original, la 6-bit reduce el peso en disco aproximadamente a la mitad con una divergencia KL inferior a 0,01 en las tres metricas publicadas.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo entrenado con datos web, cabe esperar sesgos de genero, culturales y de idioma no analizados aqui.
- Alucinacion: como todo LLM de 1,7B, tiene riesgo de inventar datos; el modo thinking puede mitigar errores de razonamiento pero no elimina las alucinaciones.
- Contexto e idioma: la ventana es de 32.768 tokens, pero el rendimiento en contextos muy largos puede degradarse; el soporte de 100+ idiomas es una afirmacion de la model card de Qwen3 no verificada en esta ficha.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribucion; el repositorio es una conversion de terceros, no oficial de Qwen.
- Compatibilidad: requiere `transformers>=4.51.0` para el modelo base (con versiones anteriores aparece `KeyError: 'qwen3'`); este repositorio MLX solo funciona en el ecosistema MLX (Apple Silicon).
- Produccion: el autor recomienda `presence_penalty=1.5` para evitar repeticiones infinitas; conviene validar la calidad de la cuantizacion 6-bit en las tareas concretas antes de desplegar.
- Recuento de parametros: la informacion de Hugging Face indica que el alcance del recuento de parametros no esta verificado; no se debe inferir tamano de pesos o VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-6bit
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Version MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- Version MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-1.7b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper arXiv: https://arxiv.org/abs/2505.09388
