# VertexAGI/prism-roleplay-1-small

## Resumen
Prism Roleplay 1 Small es un modelo de generacion de texto orientado a roleplay de personajes e interaccion conversacional inmersiva, desarrollado por VertexAGI. Se obtiene mediante un ajuste fino con LoRA sobre Qwen3-8B (en su variante cuantizada a 4 bits de mlx-community) y emplea un dataset destilado de 3.500 ejemplos generados a partir de un conjunto mixto de profesores: GLM 5.2 y NVIDIA Nemotron-3-Nano.

El problema que resuelve es concreto: el modelo base Qwen3-8B filtra sistematicamente su traza de razonamiento interna en las respuestas de roleplay, rompiendo la caracterizacion y anadiendo rutinas de "planificacion" que degradan la conversacion. El ajuste practicado reduce al 0% la fuga de ese texto en todas las muestras de validacion (frente a un 100% en el modelo base) y reduce la repeticion de 4-gramas aproximadamente 3 veces.

Es relevante ahora por su combinacion de licencia permisiva (Apache 2.0), doble formato de despliegue (MLX para Apple Silicon y GGUF para llama.cpp/Ollama/LM Studio) y su orientacion especifica a tareas narrativas: tarjetas de personaje, escenas multipersonaje, narracion en prosa y conflicto emocional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptadores LoRA |
| Parametros totales | no disponible (etiqueta del autor: 8B; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-8B; el autor no la especifica) |
| Tipos de cuantizacion | 4-bit (MLX, group size 64) y Q4_K_M (GGUF, 4-bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) y GGUF |

## Arquitectura y entrenamiento
Arquitectura transformer decoder-only de Qwen3-8B sobre la que se aplican adaptadores LoRA de rango 8 en 16 capas durante 9.000 iteraciones. El dataset de destilacion contiene 3.500 ejemplos repartidos en 10 categorias: tarjetas de personaje, continuacion de escenas, escenas multipersonaje, intercambios con alto componente dialogico, narracion en prosa, conflicto emocional, reacciones a acciones del usuario, worldbuilding dentro de personaje, conversacion de grupo y cambios de formato.

Los datos provienen de dos modelos profesores mezclados por diversidad estilistica: 2.332 ejemplos de GLM 5.2 y 1.168 de NVIDIA Nemotron-3-Nano, generados a traves de NVIDIA NIM. La perdida de validacion baja desde 3.453 iniciales hasta un minimo de 1.377. No se documenta RLHF ni DPO; el entrenamiento es LoRA supervisado sobre datos destilados. La innovacion tecnica destacable es la supresion aprendida de la etiqueta think de Qwen3, que en el modelo base se filtraba de forma sistematica hacia la respuesta visible.

## Capacidades
- Generacion de texto en registro de personaje, con continuidad de voz, escena y rol a lo largo de la conversacion.
- Tarjetas de personaje completas: nombre, descripcion fisica, forma de hablar y motivaciones.
- Escenas multipersonaje con varios interlocutores y conversacion de grupo.
- Narracion en prosa extensa y continuacion de escenas, con control de cambios de formato.
- Expresion de conflicto emocional y matices afectivos; reacciones a acciones del usuario.
- Worldbuilding en personaje, sin salir del registro del rol.
- Supresion de la traza de razonamiento visible (etiqueta think vacia y cerrada) mediante entrenamiento LoRA.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso de agentes.
- Idiomas: ingles unicamente; no se documenta capacidad multilingue.

## Casos de uso
- Tarjetas de personaje para juegos de rol: dado un brief de escenario, el modelo genera fichas completas directamente en personaje, sin que la respuesta se convierta en una rutina de planificacion.
- Juegos de rol de mesa asistidos por IA: con una ventana de contexto heredada de Qwen3-8B suficiente para escenas largas, se mantiene la voz del personaje en intercambios con alto componente dialogico, evitando cambios de tono o rupturas de cuarta pared.
- Escenas multipersonaje: el modelo esta entrenado especificamente en la categoria de escenas y conversacion de grupo, por lo que resulta adecuado para narrar intercambios entre varios personajes con registros diferenciados en un chat de ejemplo.
- Generacion de datos de entrenamiento para modelos de rol: el ejemplo de uso del propio autor pasa por un prompt de sistema que pide escribir ejemplos completos en personaje; sirve como generador sintetico para aumentar datasets narrativos.
- Prototipado local en Apple Silicon: el formato MLX a 4 bits (4,61 GB) permite ejecutar un modelo de calidad 8B en equipos Mac sin GPU NVIDIA con mlx-lm, lo que rebaja la barrera para experimentacion.
- Despliegue en entornos de bajos recursos: la variante GGUF Q4_K_M (5,03 GB) corre en llama.cpp, Ollama y LM Studio en hardware modesto, util para demos de roleplay o aplicaciones de escritorio sin infraestructura reservada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta una evaluacion comparativa base frente a tunado sobre 20 escenarios reservados, uno por categoria:

| Metrica | Qwen3-8B base | Prism Roleplay 1 Small |
|---|---|---|
| Texto de planificacion/razonamiento filtrado | 20/20 (100%) | 0/20 (0%) |
| Ratio medio de repeticion de 4-gramas | 0,0172 | 0,0062 |
| Salidas con alta repeticion (>0,15) | 1/20 | 0/20 |
| Perdida de validacion minima | 3,453 (inicio) | 1,377 |

## Requisitos de hardware
- El repositorio ocupa 9,6 GB e incluye los dos formatos, pero cada uno puede cargarse por separado.
- Inferencia en MLX: 4,61 GB de pesos en 4 bits (group size 64); requiere Apple Silicon y mlx-lm.
- Inferencia en GGUF: 5,03 GB de pesos en Q4_K_M; requiere llama.cpp, Ollama, LM Studio o cualquier runtime compatible con GGUF.
- VRAM estimada: no disponible de forma explicita en la informacion; en la practica el shard de pesos de ~5 GB debe ir en memoria, mas los buffers de contexto KV segun la longitud de contexto fijada.
- GPU recomendadas, latency y throughput: no disponible.
- Si cabe en GPU de consumo: los pesos a 4 bits (~4,6-5 GB) estan en el rango de tarjetas de consumo con 8 GB o mas, aunque el autor no documenta tasas.
- Un ajuste importante para llama.cpp: es necesario pasar `-rea off` (o `--reasoning off`) para que el runtime senale el modo no-thinking; de lo contrario se emite un bloque visible de etiquetas think antes de la respuesta en personaje, pese a que el comportamiento entrenado es el mismo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Prism Roleplay 1 Small | ~8B (etiqueta del autor) | no disponible | Apache 2.0 | Hugging Face, MLX y GGUF | Destilado de GLM 5.2 + Nemotron-3-Nano; 0% de fuga de razonamiento |
| Qwen3-8B base | 8B | no disponible | Apache 2.0 | Hugging Face | Punto de partida; 100% de fuga de planificacion en roleplay |
| Qwen3-8B-4bit (mlx-community) | 8B | no disponible | Apache 2.0 | Hugging Face (MLX) | Modelo base cuantizado del que deriva Prism |
| GLM 5.2 | no disponible | no disponible | no disponible | no disponible | Profesor usado en la destilacion; no es un comparable directo de tamano |

## Limitaciones y advertencias
- Solo ingles deterministico: la model card declara `en` como unico idioma; no hay soporte multilingue documentado.
- Evaluacion limitada a 20 escenarios reservados; no hay benchmarks estandar ni mediciones de calidad humana a escala.
- El ajuste es LoRA de rango 8 sobre 16 capas con 3.500 ejemplos: el alineamiento con un personaje muy especifico fuera de distribucion puede ser debil.
- Riesgo de alucinacion y de deriva de personaje no cuantificado; la evaluacion mide repeticion y fuga de razonamiento, no fidelidad factual.
- Sesgos: no hay analisis de sesgos; el dataset proviene de dos profesores, por lo que hereda sus distribuciones estilisticas.
- Requisito de configuracion en llama.cpp (`-rea off`): sin esa bandera se emite pensamiento visible, lo que rompe la experiencia en produccion.
- No se documenta tool calling, function calling ni uso como agente; no es apto para tareas de razonamiento estructurado.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan avisos de atribucion requeridos mas alla de la propia licencia.
- El recuento de parametros de Hugging Face figura como sin verificar; no se debe inferir VRAM a partir de ese dato.

## Enlaces
- Hugging Face: https://huggingface.co/VertexAGI/prism-roleplay-1-small
- Modelo base: https://huggingface.co/mlx-community/Qwen3-8B-4bit
- Repositorio y formatos: https://huggingface.co/VertexAGI/prism-roleplay-1-small/tree/main
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
