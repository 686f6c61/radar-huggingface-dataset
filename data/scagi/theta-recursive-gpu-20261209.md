# ScAGI/theta-recursive-gpu-20261209

## Resumen

Theta-200M es un modelo de investigación publicado por ScAGI que explora el aprendizaje en el espacio de pesos (weight-space learning) mediante adaptación recursiva. A diferencia de los modelos convencionales que aprenden mapeando entradas a salidas, Theta aprende a generar y reconstruir sus propios pesos: el checkpoint liberado contiene 216.199.808 valores en coma flotante que el modelo puede codificar y decodificar como si fueran datos. El repositorio documenta un experimento completo de una sola semilla sobre adaptación recursiva en GPU.

El experimento compara varias estrategias de adaptación (generación recursiva, generador fijo, Adam directo en coordenadas) partiendo del mismo checkpoint T1 y evaluando las redes descendientes resultantes en tareas reales de clasificación (ResNet-18, ViT-small sobre CIFAR-10) y de lenguaje (GPT-2 de seis capas sobre LM1B). El mejor candidato observado, `recursive_generation_02`, alcanza un índice combinado de 48,658185, con 83,800 % de precisión en ResNet y 41,830 % en ViT. El autor subraya explícitamente que se trata de evidencia descriptiva de un experimento acotado y no de una mejora general demostrada estadísticamente.

Es relevante ahora porque propone una vía poco explorada: usar un modelo generativo para producir los pesos de otras redes en lugar de entrenarlas directamente. El repositorio incluye checkpoints completos, código fuente, resultados medidos y registros de evaluación por bloque, lo que facilita la reproducibilidad y el escrutinio del método. La licencia MIT permite reutilización comercial, aunque el carácter de experimento de investigación limita su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo Theta de aprendizaje en espacio de pesos con adaptación recursiva (detalles de capas no disponibles) |
| Parametros totales | 216.199.808 valores en coma flotante (Theta-200M) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, checkpoints completos PyTorch (config.json incluido) |

## Arquitectura y entrenamiento

Theta opera en el espacio de pesos: codifica y decodifica sus propios tensores como señales posicionales aumentadas con lenguaje. En el experimento, el modelo `Qwen/Qwen3-Embedding-8B` (fijado) generó las señales posicionales aumentadas con lenguaje para cada tensor de Theta según su nombre y forma exactos, ejecutándose en CUDA. Theta codificó y decodificó los 216.199.808 valores en 426 ventanas, con un tiempo de autorreconstrucción completa de 25,258 s y un error L2 relativo de 0,414156; el autor lo describe como diagnóstico de viabilidad, no como resultado de mejora.

El procedimiento de adaptación parte del decodificador del ancestro congelado T0, que aporta coordenadas latentes para adaptar un checkpoint Theta completo a T1 mediante inicialización residual (`W = W0 + D(z) - D(z0)`). La generación 2 compara el generador recursivo T1 con el generador fijo T0 y con Adam directo sobre coordenadas, partiendo del mismo T1. El banco de adaptación usa 2 checkpoints públicos de ResNet-18 y 44 ventanas de pesos seleccionadas, con semilla 241209, una sola línea de descendencia, 2 pasos por coordenada y 1 pasada completa; la tasa de aprendizaje latente es 0,0001 y Adam directo usa 1e-05. El objetivo es MSE de reconstrucción relativa enmascarada a través de la ruta determinista de media posterior. El autor aclara que es un procedimiento añadido, no una reproducción de la receta original de preentrenamiento a gran escala.

## Capacidades

- Codificación y decodificación de sus propios pesos: reconstruye los 216.199.808 valores del modelo en 426 ventanas.
- Generación de pesos para redes descendientes: produce checkpoints completos de ResNet-18, ViT-small y GPT-2 que se evalúan en sus tareas reales.
- Adaptación recursiva: el generador T1 puede aplicarse de forma recursiva para producir nuevas generaciones de pesos.
- Aprendizaje en espacio de pesos con señales posicionales aumentadas con lenguaje generadas por un modelo de embeddings externo.
- Integración con tareas de visión (clasificación CIFAR-10) y de lenguaje (modelado GPT-2 sobre LM1B).
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión directa ni modo de razonamiento en la información disponible.

## Casos de uso

- Investigación en aprendizaje en espacio de pesos: el repositorio permite reproducir el experimento completo con checkpoints, código y registros, sirviendo de base para estudiar si la generación recursiva de pesos supera a métodos de adaptación directa.
- Generación automática de pesos para arquitecturas pequeñas: usar Theta como generador de checkpoints de ResNet-18 o ViT-small para tareas de clasificación, evitando entrenamiento desde cero en escenarios de pocos datos.
- Destilación y adaptación de modelos: el procedimiento de inicialización residual permite adaptar un checkpoint existente a una nueva tarea manteniendo la estructura completa del modelo.
- Estudio de linajes de modelos: la evaluación sobre linajes retenidos (trajectory 09 de ResNet-18) permite analizar cómo se propagan las capacidades a través de generaciones de pesos generados.
- Benchmarking de métodos de adaptación: la comparación controlada entre recursivo, fijo y Adam directo con las mismas exposiciones de datos y coordenadas sirve para evaluar metodologías de adaptación en igualdad de condiciones.
- Reproducibilidad y auditoría: los registros por bloque y por ejemplo, junto con las fuentes fijadas y los recibos de datos de test, permiten auditar resultados y verificar la metodología en publicaciones.

## Benchmarks y rendimiento

| Rank | Candidato | Indice combinado | Precision ResNet % | Precision ViT % | NLL GPT-2 (nats) |
|---:|---|---:|---:|---:|---:|
| 1 | `recursive_generation_02` | 48,658185 | 83,800 | 41,830 | 7,722522 |
| 2 | `recursive_generation_01` | 48,067296 | 83,430 | 40,730 | 7,738172 |
| 3 | `fixed_parent_generation_02` | 48,054306 | 83,370 | 40,840 | 7,760265 |
| 4 | `ancestor` | 47,065092 | 82,270 | 39,680 | 7,850780 |
| 5 | `direct_adam_generation_02` | 45,371745 | 83,270 | 35,060 | 8,048769 |
| 6 | `self_reconstructed_diagnostic` | 7,578641 | 10,000 | 10,000 | 135,440102 |

El índice declarado es `100 × media(precision ResNet/precision original, precision ViT/precision original, perplejidad GPT-2 original/perplejidad GPT-2 producida)`. El componente de lenguaje es una ratio de perplejidad no lineal. "Original" se refiere a la red supervisada objetivo original, no al ancestro Theta. La fila `ancestor` corresponde a la descendencia producida por el Theta liberado. Los datos de evaluación usan 32 bloques fijos de 1.024 tokens del conjunto de test LM1B fijado y el conjunto completo de 10.000 imágenes de CIFAR-10.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3,5 GB con checkpoints completos en safetensors; la inferencia del modelo de 216M parámetros en fp32 requiere aproximadamente 0,9 GB solo para pesos, más overhead de activaciones y del codificador/decodificador.
- GPU recomendadas: el experimento se ejecutó en CUDA; para el paso de embeddings con `Qwen3-Embedding-8B` se necesita una GPU con al menos 16-24 GB de VRAM según cuantización. Para Theta en sí, una GPU consumer de gama media es suficiente.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más para el modelo Theta; el modelo de embeddings auxiliar requiere más memoria.
- Opciones de despliegue: PyTorch nativo (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la autorreconstrucción completa de los 216.199.808 valores tardó 25,258 s en CUDA; la adaptación de cada candidato tardó entre 96,968 s y 131,580 s. No se publican cifras de throughput de inferencia convencional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Theta-200M (ScAGI) | 216.199.808 | no disponible | Aprendizaje en espacio de pesos, adaptación recursiva | MIT | Hugging Face |
| Qwen3-Embedding-8B | no disponible | no disponible | Embeddings de texto | no disponible | Hugging Face |
| ResNet-18 (referencia) | ~11,7 M | N/A | CNN de clasificación | BSD-3 | Amplia |
| GPT-2 small (referencia) | ~124 M | 1.024 | Transformer de lenguaje | MIT | Amplia |

No se dispone de comparativas publicadas con otros modelos de aprendizaje en espacio de pesos en la información proporcionada.

## Limitaciones y advertencias

- Evidencia de un solo experimento y una sola semilla (241209); el autor declara explícitamente que no es una mejora general establecida estadísticamente ni evidencia de auto-mejora recursiva abierta.
- El diagnóstico de autorreconstrucción tiene un error L2 relativo de 0,414156, lo que indica una reconstrucción imperfecta de los propios pesos.
- El candidato `self_reconstructed_diagnostic` colapsa a precisión de azar (10 % en ambas tareas) y NLL de 135,44, mostrando que el método puede fallar de forma catastrófica.
- Parámetros latentes como `fc_std` del muestreador de inferencia permanecen en el checkpoint pero no se describen como optimizados con éxito.
- El coste computacional del generador aprendido es mayor que el de Adam directo (131,580 s frente a 96,968 s), y el autor no reclama paridad de tiempo de reloj.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinación en tareas generativas convencionales, ya que el modelo no es un generador de texto estándar.
- La evaluación de lenguaje usa solo 32 bloques de 1.024 tokens y la de visión el conjunto completo de CIFAR-10; los resultados pueden no generalizar a otros dominios.
- Aunque la licencia es MIT, el carácter de experimento de investigación desaconseja su uso en producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScAGI/theta-recursive-gpu-20261209
- Repositorio de selección: `selection.json` (incluido en el repo)
- Métricas de ranking: `metrics/ranking.json`
- Fuentes de evaluación: `metrics/evaluation_sources.json`
- Evaluaciones por bloque: `metrics/evaluations`
- Checkpoints: `checkpoints/recursive-generation-1`, `checkpoints/recursive-generation-2`, `checkpoints/fixed-parent-generation-2`, `checkpoints/direct-adam-generation-2`
- Modelo de embeddings usado: https://huggingface.co/Qwen/Qwen3-Embedding-8B
