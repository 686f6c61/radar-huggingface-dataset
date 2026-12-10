# StarikovDima/adimai

## Resumen

AdimAI es un experimento de arquitectura híbrida sobre Qwen2.5-Coder-1.5B-Instruct, publicado por el usuario StarikovDima en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un conjunto de pesos que combinan una base Qwen2.5-Coder-1.5B-Instruct con adaptadores LoRA ya fusionados (merged) y dos componentes adicionales de arquitectura personalizada: un módulo de Per Layer Embeddings (PLE) y routers de salida temprana (early-exit) situados en las capas 8, 16 y 24.

El objetivo declarado es acelerar la inferencia permitiendo que las peticiones "fáciles" salgan por capas intermedias, y enriquecer la representación de entrada mediante embeddings por capa. Adicionalmente, el proyecto incorpora un sistema de "skills" que conmuta el system prompt en tiempo de ejecución para especializar la generación de código (por ejemplo, un modo analista que fuerza código lineal con pandas y matplotlib).

Es relevante como caso de estudio de arquitecturas no estándar sobre modelos abiertos, pero no como modelo listo para producción: el repositorio tiene 9 descargas, 1 like, no declara licencia y requiere un script de arranque propio (start.sh desde GitHub) porque los pesos no funcionan con el pipeline estándar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con modificaciones: Per Layer Embeddings (PLE) y early-exit en capas 8, 16 y 24 |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-Coder-1.5B-Instruct, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pt; sin GGUF publicado) |
| Idiomas soportados | ru, en (segun tags de la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (base) y PyTorch .pt (ple_weights.pt, routers_weights.pt) |

## Arquitectura y entrenamiento

La base es Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only con atención causal estándar. Sobre esa base, el autor ha fusionado pesos LoRA (merged) y ha añadido dos módulos propios: Per Layer Embeddings, que inyecta representaciones adicionales en cada capa, y routers de early-exit en las capas 8, 16 y 24 que deciden si la generación puede terminarse antes de recorrer las 28 capas del modelo original. El ensamblaje de los tres componentes se realiza dinámicamente en tiempo de inferencia mediante código propio, no mediante la clase estándar de transformers.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset (solo se cita google-research-datasets/mbpp como dataset asociado), ni si hubo RLHF o DPO. Tampoco se detalla el procedimiento de entrenamiento de los routers ni de los embeddings PLE. La innovación destacable, por tanto, es la combinación de early-exit con PLE y un sistema de skills conmutables por prompt, más que una receta de entrenamiento reproducible.

## Capacidades

- Generación de texto y código sobre la base Qwen2.5-Coder-1.5B-Instruct, con LoRA fusionado para especialización adicional.
- Salida temprana adaptativa: los routers de las capas 8, 16 y 24 pueden terminar la generación antes de la última capa, reduciendo coste computacional en peticiones sencillas.
- Sistema de skills conmutables en tiempo de ejecución: `/skill default` (asistente general) y `/skill analyst` (código lineal con pandas, sin funciones, terminando en `plt.show()`).
- Soporte multilingüe limitado a ruso e inglés según los tags declarados.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistencia de código en inglés o ruso: la base Qwen2.5-Coder está especializada en generación de código; el LoRA fusionado y los skills permiten adaptar el estilo de salida a tareas concretas sin reentrenar.
- Análisis exploratorio de datos en sandbox: el skill `analyst` fuerza código lineal con pandas y matplotlib terminado en `plt.show()`, lo que encaja en entornos tipo notebook o ejecución remota de scripts sobre CSV.
- Prototipado de investigación sobre early-exit: los routers publicados permiten medir empíricamente el ahorro de cómputo y la degradación de calidad al salir en capas 8, 16 o 24.
- Estudio de Per Layer Embeddings: el módulo PLE sirve como banco de pruebas para evaluar si embeddings por capa mejoran la representación en modelos pequeños.
- Despliegue en hardware modesto: con 1.5B parámetros, el modelo cabe en GPUs de consumo (RTX 3060 12 GB o superior) en fp16 o cuantizado, aunque requiere el stack propio del proyecto.
- Generación de snippets en pipelines internos: integrable como servicio de completado de código en inglés/ruso, siempre que se asuma la falta de licencia clara y el mantenimiento del código de ensamblaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de latencia o throughput para los distintos puntos de early-exit.

## Requisitos de hardware

- VRAM estimada: ~3,1 GB en fp16 para los 1.543.714.304 parámetros de la base; los pesos PLE y routers añaden una cantidad no cuantificada (repo de 7,6 GB, que incluye posiblemente checkpoints y artefactos adicionales).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia en fp16; A100/H100 solo si se busca throughput alto o servir varias instancias.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más en fp16, siempre que el ensamblaje de módulos no infle el uso de memoria.
- Opciones de despliegue: no funciona con `transformers.pipeline` estándar; requiere el instalador propio (`start.sh` desde GitHub) y el código `run_project.py` del repositorio del autor. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AdimAI (este) | 1,54B | no disponible | no disponible | HF (9 descargas) | Requiere stack propio; early-exit y PLE |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | 32.768 tokens (según model card oficial) | Apache 2.0 | HF, ampliamente soportado | Base del proyecto; funciona con transformers, vLLM, llama.cpp |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (según model card oficial) | Apache 2.0 | HF | Alternativa generalista sin especialización en código |
| DeepSeek-Coder-1.3B-Instruct | 1,3B | 16.384 tokens (según model card oficial) | DeepSeek License | HF | Especializado en código, licencia con restricciones |

La comparativa se limita a la familia de 1-1,5B porque no hay datos de rendimiento del modelo que permitan comparaciones cuantitativas con alternativas mayores.

## Limitaciones y advertencias

- Licencia no declarada: no hay base legal explícita para uso comercial; hereda potencialmente las condiciones de Qwen2.5-Coder-1.5B-Instruct (Apache 2.0), pero el autor no lo confirma.
- Repositorio con muy poca tracción (9 descargas, 1 like) y creado en octubre de 2026: sin garantías de mantenimiento ni de reproducibilidad.
- Requiere código propio de ensamblaje (`run_project.py`, `start.sh`); no es compatible con el pipeline estándar de transformers ni con servidores de inferencia habituales.
- Riesgo de alucinación y de errores de sintaxis en código, especialmente en el skill `analyst`, que impone restricciones rígidas de estilo (sin funciones, terminando en `plt.show()`).
- Idiomas limitados a ruso e inglés; sin soporte declarado de castellano.
- No se documentan sesgos, evaluación de seguridad ni procedimiento de alineación más allá del LoRA fusionado.
- Los routers de early-exit pueden degradar la calidad en tareas complejas sin que exista una guía publicada sobre cuándo conviene desactivarlos.
- El tamaño del repo (7,6 GB) sugiere artefactos adicionales no descritos; conviene auditar el contenido antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/StarikovDima/adimai
- Repositorio GitHub del proyecto: https://github.com/DmitryStarikov-tech/adimai
- Script de arranque: https://raw.githubusercontent.com/DmitryStarikov-tech/adimai/main/start.sh
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset citado: https://huggingface.co/datasets/google-research-datasets/mbpp
