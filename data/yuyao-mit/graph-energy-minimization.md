# yuyao-mit/Graph-Energy-Minimization

## Resumen

Graph Energy Minimization (GEM) es un método de diseño inverso basado en funciones de energía aprendidas sobre grafos de factores, publicado por Yu Yao y Yilun Du (MIT) en el artículo *Scaling Inverse Design with Graph Energy Minimization* (arXiv:2612.21795). En lugar de entrenar un modelo generativo por problema, GEM aprende un vocabulario reducido de funciones de energía reutilizables, una por tipo de relación, a partir de problemas pequeños; un nuevo problema de diseño se mapea a un grafo de factores, las relaciones aprendidas se instancian sobre él y se suman en un único paisaje de energía junto con el objetivo de diseño, y la solución se obtiene minimizando ese paisaje.

El repositorio `yuyao-mit/Graph-Energy-Minimization` contiene los pesos preentrenados de la arquitectura GEM-DS/192 (347.360 parámetros) para el benchmark *Protect the Village*, con un checkpoint por cada eje de generalización composicional evaluado: número de muros (`gem-ptv-parts`), escala del volumen de inundación (`gem-ptv-scale`) y mezcla de materiales (`gem-ptv-material`). Es relevante porque demuestra generalización composicional a configuraciones no vistas (de 0-3 muros a 4-8 muros, de 1x a 2x-6x volumen, de pares a mezclas ternarias) con un modelo de menos de 350.000 parámetros y checkpoints de 1,4 MB.

No es un modelo de lenguaje: es un modelo de energía para optimización y diseño inverso en un dominio físico simulado concreto, y sus pesos solo tienen sentido dentro del mundo *Protect the Village* y su simulador.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GEM-DS/192: codificador de slices DeepSets (ancho oculto 192) con una cabeza de energía por tipo de relación |
| Parámetros totales | 347.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de energía sobre grafos de factores) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precisión de entrenamiento; no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch serializados con pickle (`.pt`, 1,4 MB por fichero); diccionario con claves `cfg`, `state`, `meta` y `format`; se cargan con `torch.load(..., weights_only=False)` |
| Librería | pytorch |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |
| Schedule de ruido | coseno, 100 niveles |
| Objetivo de entrenamiento | denoising score matching a través del gradiente de la energía (trayectoria y diseño) más InfoNCE (peso 0,5) |
| Optimizador | AdamW, learning rate 1e-4, weight decay 1e-4, EMA 0,999, semilla 0 |
| Currículum | etapa 1: 30.000 pasos con escenas de como máximo dos muros (material: simples y pares); etapa 2: 5.000 pasos con escenas de tres muros (material: pares) |

## Arquitectura y entrenamiento

GEM-DS/192 emplea un codificador DeepSets sobre slices del grafo de factores con anchura oculta de 192 y una cabeza de energía independiente por cada tipo de relación. Las funciones de energía están condicionadas por el nivel de ruido (schedule coseno de 100 niveles) y se entrenan con denoising score matching aplicado al gradiente de la energía, tanto en la trayectoria como en el diseño, complementado con una pérdida contrastiva InfoNCE con peso 0,5. La optimización usa AdamW con learning rate 1e-4, weight decay 1e-4, EMA de 0,999 y semilla 0.

El entrenamiento sigue un currículum en dos etapas: 30.000 pasos sobre escenas con un máximo de dos muros (en el eje de materiales, materiales simples y pares) y 5.000 pasos adicionales sobre escenas de tres muros (en materiales, pares). Cada checkpoint publicado es la media móvil exponencial de los pesos tras la segunda etapa y es el que respalda los resultados del artículo. Los tres checkpoints se entrenan y evalúan en ejes distintos: `gem-ptv-parts` (entrenado con 0-3 muros, evaluado con 4-8 muros), `gem-ptv-scale` (entrenado con 1x volumen de inundación, evaluado con 2x-6x) y `gem-ptv-material` (entrenado con materiales simples y pares, evaluado con pares no vistos y la mezcla ternaria).

## Capacidades

- Aprendizaje de funciones de energía reutilizables y condicionadas por ruido, una por tipo de relación, a partir de problemas de pequeño tamaño.
- Composición de relaciones aprendidas sobre un grafo de factores nuevo, sumándolas con el objetivo de diseño en un único paisaje de energía.
- Diseño inverso por minimización de energía: búsqueda de diseños que minimizan el paisaje compuesto.
- Generalización composicional en tres ejes: número de componentes (muros), escala (volumen de inundación) y combinación de materiales (incluidas mezclas ternarias no vistas).
- Muestreo poblacional con parámetros configurables: población P = 32, profundidad S = 120, recurrencia R = 1 y K_v = 8 diseños verificados en el simulador (eje de escala: P = 16, S = 100).
- Verificación de diseños en el simulador real `ptv_sim`, con evaluación separada mediante `benchmarks/ptv/evaluate.py`.
- No soporta generación de texto, código, visión, tool calling, agentes ni capacidades multilingües: es un modelo de energía para un dominio físico concreto.

## Casos de uso

- Reproducción de resultados del artículo: cargar los checkpoints `gem-ptv-parts`, `gem-ptv-scale` o `gem-ptv-material` y ejecutar `benchmarks/ptv/design.py` con los ajustes por defecto (P = 32, S = 120, R = 1, K_v = 8) para regenerar los diseños publicados y verificarlos en el simulador.
- Diseño inverso de barreras contra inundaciones en *Protect the Village*: mapear una escena con 4-8 muros a un grafo de factores, instanciar las relaciones aprendidas y minimizar la energía para proponer configuraciones de muros que protejan la aldea.
- Generalización a escalas de inundación mayores: usar `gem-ptv-scale` para proponer diseños con volúmenes de 2x a 6x respecto al entrenamiento, verificando cada diseño en el simulador antes de aceptarlo.
- Selección de materiales y mezclas: emplear `gem-ptv-material` para evaluar pares de materiales no vistos y mezclas ternarias en la composición de barreras.
- Investigación en diseño inverso composicional: reutilizar el marco GEM (vocabulario de energías por relación, composición sobre grafos de factores) como punto de partida para nuevos dominios con estructura relacional similar.
- Integración en bucles de optimización con verificación: combinar el muestreo del modelo con la evaluación en `ptv_sim` (K_v diseños verificados) para filtrar propuestas antes de su uso, dado que los pesos solo guían al muestreador.
- Estudio de métodos de energía con score matching: analizar el efecto de la pérdida InfoNCE, el schedule coseno de 100 niveles y el currículum en dos etapas sobre la generalización composicional.

## Benchmarks y rendimiento

Los checkpoints están asociados a los ejes de generalización del benchmark *Protect the Village*, pero en la información disponible no se incluyen cifras numéricas de rendimiento (tasas de éxito, valores de energía ni comparaciones cuantitativas) para reproducir en una tabla.

| Checkpoint | Entrenado en | Evaluado en | Resultados numéricos |
|---|---|---|---|
| `gem-ptv-parts/model_ema.pt` | escenas con 0 a 3 muros | 4 a 8 muros | no disponible en la información proporcionada |
| `gem-ptv-scale/model_ema.pt` | escenas con 0 a 3 muros, 1x volumen de inundación | 2x a 6x volumen de inundación | no disponible en la información proporcionada |
| `gem-ptv-material/model_ema.pt` | materiales simples y pares | pares no vistos y mezcla ternaria | no disponible en la información proporcionada |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 347.360 parámetros y checkpoints de 1,4 MB, el modelo cabe holgadamente en cualquier GPU consumer, e incluso en CPU, aunque el coste dominante es el muestreo (P = 32, S = 120, R = 1, K_v = 8) y la verificación en el simulador `ptv_sim`.
- GPU recomendadas: no se especifican en la información disponible; por tamaño del modelo, cualquier GPU con soporte PyTorch es suficiente y no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, por tamaño de pesos; no se documentan requisitos concretos por modelo (RTX 4090, etc.).
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI); el uso previsto es el repositorio `AI4SciDisc/Graph_Energy_Minimization` con entorno conda `envs/gem.yml`, instalación editable (`pip install -e .`) y descarga de checkpoints vía `huggingface_hub` o `hf download`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada (mismo tamaño, misma tarea de diseño inverso composicional o mismo benchmark *Protect the Village*).

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GEM-DS/192 (este modelo) | 347.360 | no aplica | no disponible en la información proporcionada | MIT | Hugging Face y GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio restringido: los pesos son específicos del mundo *Protect the Village* (terreno, aldea y ajustes del simulador) y de sus tres ejes de generalización; no son transferibles sin reentrenamiento.
- Los pesos solo guían al muestreador: todos los resultados reportados en el artículo proceden de volver a ejecutar el diseño decodificado en el simulador real, por lo que no deben interpretarse como garantías de validez física por sí solos.
- Carga con pickle: los ficheros se cargan con `torch.load(..., weights_only=False)`, lo que implica confiar en el origen del checkpoint; conviene verificar el sha256 publicado antes de cargarlo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de que los diseños propuestos no cumplan el objetivo hasta ser verificados en el simulador.
- Limitaciones de contexto o idioma: no aplica; no es un modelo de lenguaje ni procesa texto.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; no se documentan restricciones adicionales.
- Caveats para producción: no se documentan métricas de latencia, throughput ni robustez fuera de los ejes evaluados; el uso previsto declarado es la reproducción del artículo y la investigación en diseño inverso composicional.

## Enlaces

- Hugging Face: https://huggingface.co/yuyao-mit/Graph-Energy-Minimization
- Dataset: https://huggingface.co/datasets/yuyao-mit/Graph-Energy-Minimization
- Artículo (arXiv): https://arxiv.org/abs/2612.21795
- Código: https://github.com/AI4SciDisc/Graph_Energy_Minimization
