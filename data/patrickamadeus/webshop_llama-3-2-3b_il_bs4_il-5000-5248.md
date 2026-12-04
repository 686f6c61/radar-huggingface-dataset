# patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.5000.5248

## Resumen

webshop_Llama-3.2-3B_IL_bs4_IL.5000.5248 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno WebShop, un benchmark de compra online simulada donde el modelo debe navegar un catalogo de productos, buscar articulos y completar pedidos mediante acciones textuales. Lo publica el usuario patrickamadeus en Hugging Face y se enmarca en la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), usando las filas expertas del dataset osunlp/early-experience.

El modelo parte de la arquitectura Llama 3.2 de 3.606.752.256 parametros (3B) con 4096 tokens de longitud maxima de entrenamiento, y se entrena con aprendizaje por imitacion (supervised fine-tuning) sobre 15.678 filas expertas de demostraciones humanas. El checkpoint publicado corresponde a la actualizacion 5.000 de un calendario de 5.248, es decir, 1,28 epocas sobre los datos de entrenamiento.

Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto de investigacion que documenta un resultado concreto de exito del 38,3% en 256 episodios de validacion de WebShop. Resulta util para quienes estudian agentes basados en LLM, imitacion de demostraciones y evaluacion de politicas en entornos interactivos, no como modelo conversacional de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); contexto nativo de Llama 3.2 3B: 131.072 tokens segun la familia base |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (heredados del modelo base, predominantemente ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (bf16) |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Dataset de entrenamiento | osunlp/early-experience, subconjunto webshop/ (15.678 filas expertas) |
| Hardware de entrenamiento | 4 x A100 40GB, DeepSpeed ZeRO-2 |
| Framework | LlamaFactory (SFT, parametros completos, bf16, gradient checkpointing) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA) de Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3B parametros con atencion por grupos (GQA) y RoPE. El entrenamiento emplea LlamaFactory con precision bf16 y gradient checkpointing sobre 4 GPU A100 de 40 GB en paralelo de datos con DeepSpeed ZeRO-2. El optimizador es paged AdamW de 8 bits con tasa de aprendizaje 1e-05, calendario coseno con 3% de warmup y semilla 0. El lote efectivo es de 4 filas por actualizacion (una por GPU) y la longitud maxima de secuencia es de 4.096 tokens.

La perdida se calcula sobre cada turno del asistente en las filas multiturno, de modo que todas las respuestas del agente son objetivos de entrenamiento. El dataset son las filas expertas publicadas de WebShop en osunlp/early-experience, derivadas de demostraciones humanas sobre el catalogo completo. No se incluye estado del optimizador, solo pesos. El checkpoint publicado es la actualizacion 5.000 de 5.248, lo que equivale a 1,28 epocas sobre las 15.678 filas. Se guardaron checkpoints cada 500 actualizaciones y el ultimo, y todos se evaluaron sobre el mismo conjunto de test, sin conjunto de validacion separado.

## Capacidades

- Navegacion de entornos WebShop: emision de acciones de busqueda, clic en productos y compra en formato textual.
- Razonamiento multi-paso dentro de un episodio de hasta 15 pasos.
- Seguimiento de instrucciones y objetivos sinteticos de compra generados por verl-agent.
- Aprendizaje por imitacion de demostraciones humanas expertas.
- Generacion de texto y capacidades conversacionales heredadas de Llama-3.2-3B-Instruct (no evaluadas especificamente en este checkpoint).
- Soporte de tool calling y function calling: no documentado para este ajuste concreto.
- Capacidades multilingues: no documentadas; se heredan del modelo base, con sesgo hacia el ingles.
- Modo de razonamiento explicito (thinking): no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion en agentes LLM: reproducir el resultado del 38,3% de exito en WebShop y comparar variantes de imitacion frente a aprendizaje por refuerzo o experiencia temprana.
- Linea base para experimentos de early experience: usar este checkpoint como referencia de imitacion pura sobre la que medir ganancias de metodos posteriores (RL, DPO, etc.).
- Evaluacion de politicas de navegacion web: probar la robustez del agente ante catalogos reducidos (1.000 productos) y objetivos sinteticos como los de verl-agent.
- Estudio de sobreajuste y seleccion de checkpoints: el autor advierte que el mejor checkpoint se elige sobre el mismo test, lo que lo convierte en un caso practico para analizar sesgo de seleccion.
- Generacion de trayectorias sinteticas: usar el modelo para producir episodios etiquetados que alimenten otros entrenamientos de agentes.
- Docencia y divulgacion: ejemplo compacto (3B, 7,2 GB) de ajuste fino completo de un agente sobre un benchmark reproducible en 4 A100.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tasa de exito en WebShop | 38,3% | 256 episodios, semillas 1000+, catalogo de 1.000 productos, maximo 15 pasos, temperatura 0,4, top-p 1,0 |
| Epocas equivalentes | 1,28 | 5.000 de 5.248 actualizaciones sobre 15.678 filas |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otras pruebas de proposito general para este checkpoint. El unico dato de rendimiento es la tasa de exito en WebShop, y el propio autor advierte que es optimista por la ausencia de un conjunto de validacion separado.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 7,2 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB con contexto de 4.096 tokens.
- VRAM en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40GB o H100 para reproducir el entrenamiento; para inferencia basta una RTX 3090 o RTX 4090 de 24 GB.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB en bf16 con contexto moderado, y en GPUs de 8 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son viables al ser un transformer Llama estandar, aunque el autor no publica cuantizaciones GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IL (este) | 3,6B | 4.096 en entrenamiento | Agente WebShop | llama3.2 | Hugging Face, 33 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 131.072 | Proposito general | llama3.2 | Hugging Face, ampliamente usado |
| Agentes WebShop de referencia (verl-agent, early-experience) | variable | variable | Agente WebShop | variable | Repositorios de investigacion |

No se dispone de datos de benchmarks de otros agentes WebShop en la informacion proporcionada, por lo que no es posible una comparacion numerica de rendimiento.

## Limitaciones y advertencias

- Rendimiento optimista: el checkpoint se selecciona sobre el mismo conjunto de test usado para reportar el 38,3%, sin validacion separada.
- Dominio estrecho: entrenado solo para WebShop; fuera de ese entorno su comportamiento no esta evaluado y puede degradarse respecto al modelo base.
- Desajuste de distribucion: entrena con demostraciones humanas sobre el catalogo completo y se evalua con objetivos sinteticos sobre 1.000 productos, lo que puede penalizar la generalizacion.
- Riesgo de alucinacion: como todo LLM, puede emitir acciones o identificadores de producto inexistentes; no hay mecanismo de validacion incorporado.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de la Llama 3.2 Community License antes de cualquier despliegue.
- Idiomas: no documentados; probable sesgo hacia el ingles heredado del modelo base.
- Contexto limitado en entrenamiento: 4.096 tokens, muy por debajo del contexto nativo de la familia, lo que puede afectar a episodios con historial largo.
- Artefacto de investigacion: 33 descargas y 0 likes; sin mantenimiento ni garantias por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.5000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper de metodologia: Agent Learning via Early Experience (Zhang et al., arXiv 2510.08558), https://arxiv.org/abs/2510.08558
- Dataset: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
