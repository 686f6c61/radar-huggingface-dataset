# Valen-Team/Valen-Preview-0923

## Resumen

Valen-Preview-0923 es un checkpoint de investigación de la familia Valen, desarrollada por Valen-Team, orientada a la toma de decisiones multimodal de "System One". El modelo no genera tokens de respuesta: evalúa texto, imágenes y vídeo frente a una instrucción de tarea y devuelve probabilidades sobre un conjunto de candidatos proporcionados, mediante una interfaz de decisión propietaria (Choice, Noul y Score). Está afinado sobre el modelo base Qwen/Qwen3.5-2B, congelado, y entrenado con RLCD sobre 30.000 registros de Sokoban.

La relevancia del checkpoint reside en su coste de inferencia: en la demo de la model card resuelve un nivel de Sokoban en 9 decisiones con 1,13 s de latencia acumulada, frente a 198,05 s de un modelo generativo de 27B en modo razonamiento. Este repositorio aloja concretamente la variante de 2B entrenada en Sokoban, con el mismo checkpoint que Valen-Sokoban-RLCD-2B, y la propia tarjeta indica que ha sido sustituido por la familia Valen-Decision-1.5 (2B, 0.8B, 4B, 9B y 27B).

El tamaño del repositorio es de 1,2 GB y no incluye el backbone congelado, por lo que es necesario descargar Qwen3.5-2B en la revisión `15852e8c16360a2fea060d615a32b45270f8a8fc` para ejecutarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3.5-2B con cabeza de decisión (Choice, Noul, Score), LoRA en el modelo de lenguaje, merger visual y cuatro bloques visuales finales entrenables; backbone congelado |
| Parametros totales | No disponible (backbone de 2B según la nomenclatura del modelo base; el checkpoint distribuido solo contiene cabeza de decisión, LoRA, merger visual y bloques visuales) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (librería `pytorch`); safetensors/GGUF no disponible |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B congelado y añade un sistema de decisión superpuesto. El entrenamiento arranca desde la cabeza de decisión del SFT General 100k (dataset Valen-Training-General-100k) y continúa con una fase de RLCD sobre 30.000 registros de Sokoban durante tres épocas con el objetivo `vision_top`, lo que supone 90.000 exposiciones a registros. El checkpoint incluye la cabeza de decisión, el LoRA del modelo de lenguaje, el merger visual y los cuatro bloques visuales finales, así como el estado del optimizador y del entrenamiento.

En lugar de generar texto, el modelo puntúa candidatos: dado un estado visual y una instrucción, devuelve una distribución de probabilidad sobre las acciones propuestas, lo que reduce drásticamente la latencia respecto a la decodificación autoregresiva. La demo de robustez ante desenfoque gaussiano muestra que la probabilidad de la acción óptima (`DOWN`) baja del 93,7 % en imagen nítida al 39,4 % con un desenfoque de 72 px, y la confianza de decisión cae del 91,6 % al 19,2 %.

## Capacidades

- Decisión multimodal sobre imágenes y vídeo: evalúa entradas visuales frente a instrucciones de tarea y devuelve probabilidades sobre candidatos suministrados.
- Interfaz de decisión Choice, Noul y Score, específica de la familia Valen.
- Razonamiento de un solo paso orientado a entornos de juego y planificación tipo puzzle, como Sokoban.
- Evaluación de confianza: produce una medida de confianza de decisión ligada a la distribución de probabilidad sobre acciones.
- Integración con texto e imagen en el pipeline `image-text-to-text`.
- No se documenta generación libre de texto, soporte de tool calling ni capacidades de agente multi-paso en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Control de agentes en entornos de juego: el modelo decide acciones en Sokoban en aproximadamente 122-128 ms por paso, lo que permite bucles de control en tiempo real sin la latencia de un modelo generativo.
- Sistemas de decisión de bajo coste sobre el borde: el checkpoint reside en 1,2 GB sin el backbone, y la fase de decisión evita la decodificación autoregresiva, lo que es adecuado para entornos con presupuesto de cómputo limitado.
- Verificación automática de acciones en pipelines de simulación: al devolver probabilidades sobre candentes, se puede filtrar y ordenar acciones propuestas por un planificador previo según su probabilidad.
- Investigación en métodos RLCD y aprendizaje por refuerzo sin ajuste fino clásico: el checkpoint es reproducible y la model card publica registros de experimentación y datasets de entrenamiento.
- Detección de incertidumbre en visión de robótica o automatización: la confianza de decisión decrece de forma monótona con el desenfoque, lo que sirve como señal para solicitar una nueva captura o escalar a un modelo mayor.
- Evaluación comparativa de modelos de decisión frente a modelos generativos: la interfaz de probabilidades permite medir acierto por paso y coste de latencia de forma directa.
- Generación de trayectorias en entornos grid-world: la capa de decisión puede conectarse a un entorno de paso discreto para resolver laberintos o puzzles con límite de movimientos.

## Benchmarks y rendimiento

Resultados publicados para este checkpoint concreto:

| Evaluacion | Resultado |
|---|---:|
| 500 preguntas de acción de un paso en Sokoban | 87,60 % de exactitud |
| 100 partidas completas de Sokoban (máximo 200 movimientos) | 38/100 resueltas |

Además, la model card incluye una comparación de demostración: en un mismo nivel con límite de 10 pasos, Valen-Preview-0923 resuelve el puzzle en 9 decisiones con 1,13 s de latencia acumulada, frente a 198,05 s de Qwen3.8-27B-FP8 en modo razonamiento, que falla en modo sin razonamiento.

Advertencia del propio autor: el conjunto de 100 partidas está condicionado por el resultado del modelo (se retuvieron todos los casos exitosos del RLCD de 2B antes de completar hasta 100) y mezcla 35 niveles fáciles y 65 medios, por lo que no es un benchmark completo sin sesgo. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el checkpoint de 1,2 GB más el backbone Qwen3.5-2B congelado permiten inferencia en GPUs de consumo si se cargan ambos componentes.
- GPU recomendadas: no disponibles explícitamente. Por el tamaño de 2B, es ejecutable en RTX 4090, A100 y H100 sin problema de capacidad; no se detallan configuraciones.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 2B, aunque no se indica VRAM concreta.
- Opciones de despliegue: la model card solo documenta el script de "Quick start" del repositorio que descarga y verifica la revisión del backbone. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 122-128 ms por decisión en la demo de cuatro partidas en paralelo; 1,13 s de latencia acumulada para 9 decisiones en el ejemplo de comparación con un modelo de 27B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valen-Preview-0923 | Base 2B + cabeza de decisión | No disponible | Decisión multimodal con probabilidades sobre candidatos | Apache-2.0 | Hugging Face, 51 descargas, 10 likes |
| Valen-Decision-1.5 (2B/0.8B/4B/9B/27B) | 0,8B-27B | No disponible | Familia sucesora de decisión multimodal | No disponible | Hugging Face |
| Valen-Sokoban-RLCD-2B | 2B | No disponible | Mismo checkpoint que este preview | No disponible | Hugging Face |
| Qwen3.5-2B | 2B | No disponible | Modelo base generativo | No disponible | Hugging Face |

La comparación de rendimiento con benchmarks estandar no está disponible. La única cifra comparable publicada es la latencia frente a Qwen3.8-27B-FP8: 1,13 s frente a 198,05 s en el mismo nivel de Sokoban.

## Limitaciones y advertencias

- El propio autor advierte de que el conjunto de evaluación de partidas completas está condicionado por el resultado del modelo y no es un benchmark sin sesgo.
- Las dos métricas publicadas (exactitud de un paso y tasa de solución de partidas) miden cosas distintas y no son intercambiables.
- Se trata de un checkpoint de investigación centrado en Sokoban; su rendimiento en dominios generales no queda respaldado por los datos publicados.
- El checkpoint no incluye el backbone: es obligatorio descargar Qwen3.5-2B en la revisión `15852e8c16360a2fea060d615a32b45270f8a8fc` y cargar ambos componentes.
- Riesgo de degradación con visuales pobres: en la demo de desenfoque, la confianza de decisión cae hasta el 19,2 % con 72 px de desenfoque.
- Idiomas soportados y sesgos conocidos no disponibles.
- Licencia Apache-2.0: permisiva para uso comercial; los términos del modelo base Qwen3.5-2B deben verificarse en su propia tarjeta.
- La versión actual está superada por Valen-Decision-1.5, por lo que en producción conviene evaluar esa familia en lugar de este preview.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Valen-Team/Valen-Preview-0923
- Organización en Hugging Face: https://huggingface.co/Valen-Team
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Checkpoint equivalente: https://huggingface.co/Valen-Team/Valen-Sokoban-RLCD-2B
- Familia sucesora: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Repositorio GitHub: https://github.com/Valen-Team/Valen
- README en chino: https://github.com/Valen-Team/Valen/blob/main/README_zh.md
- Registros de experimentos (inglés): https://valen-team.github.io/cookbook/validation/archive/historical-experiments-en.md
- Registros de experimentos (chino): https://valen-team.github.io/cookbook/validation/archive/historical-experiments-zh-Hans.md
- Dataset de entrenamiento general: https://huggingface.co/datasets/Valen-Team/Valen-Training-General-100k
- Dataset de evaluación general: https://huggingface.co/datasets/Valen-Team/Valen-Eval-General-5k
- Dataset de Sokoban: https://huggingface.co/datasets/Valen-Team/Valen-Eval-Game
- Artículo inspirador sobre modelos System One y Jev: https://typesafe.ai/blog/introducing-system-one-models-and-jev
