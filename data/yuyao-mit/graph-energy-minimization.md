# yuyao-mit/Graph-Energy-Minimization

## Resumen

Graph Energy Minimization (GEM) es un modelo de diseño inverso basado en funciones de energía, desarrollado por Yu Yao y Yilun Du (MIT) y presentado en el artículo "Scaling Inverse Design with Graph Energy Minimization" (2026). No es un modelo de lenguaje: es un conjunto de pesos preentrenados que implementan funciones de energía reutilizables para resolver problemas de diseño composicional, concretamente el benchmark *Protect the Village* (PTV), un entorno de simulación física donde hay que colocar muros y materiales para proteger una aldea de inundaciones.

La idea central es aprender un vocabulario reducido de funciones de energía condicionadas por ruido, una por tipo de relación (por ejemplo, "muro junto a muro" o "material compatible"). Un problema nuevo se mapea a un grafo de factores, las relaciones aprendidas se instancian sobre él y se suman en un único paisaje de energía junto con el objetivo de diseño; el diseño final se obtiene minimizando ese paisaje. Esto permite generalizar a configuraciones no vistas durante el entrenamiento (más muros, mayor volumen de inundación o mezclas de materiales nuevas) sin reentrenar.

El modelo es extremadamente pequeño (347.360 parámetros en la variante GEM-DS/192) y los checkpoints ocupan 1,4 MB cada uno. Su relevancia es metodológica: demuestra que la generalización composicional en diseño inverso se puede conseguir con funciones de energía reutilizables en lugar de con modelos grandes específicos de tarea. La licencia es MIT y los pesos se publican para reproducir el artículo y como base para investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GEM-DS/192: codificador de slices DeepSets (anchura oculta 192) con una cabeza de energía por tipo de relación |
| Parametros totales | 347.360 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre grafos de factores) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch de 1,4 MB en coma flotante) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch serializados con pickle (`model_ema.pt`), cargados con `torch.load(..., weights_only=False)` |

## Arquitectura y entrenamiento

GEM-DS/192 usa un codificador DeepSets que procesa slices del grafo y varias cabezas de energía, una por tipo de relación. El objetivo de entrenamiento combina denoising score matching a través del gradiente de la energía (tanto en trayectoria como en diseño) con una pérdida InfoNCE con peso 0,5. La optimización emplea AdamW con tasa de aprendizaje 1e-4, weight decay 1e-4, EMA 0,999 y semilla 0. El calendario de ruido es coseno con 100 niveles.

El entrenamiento sigue un currículo en dos etapas: la primera cubre 30.000 pasos sobre escenas con como máximo dos muros (en el eje de materiales, materiales individuales y pares); la segunda, 5.000 pasos sobre escenas con tres muros (en materiales, pares). Se publican tres checkpoints, uno por eje de generalización del benchmark: `gem-ptv-parts` (entrenado con 0-3 muros, evaluado con 4-8), `gem-ptv-scale` (entrenado con 1x volumen de inundación, evaluado con 2x-6x) y `gem-ptv-material` (entrenado con materiales individuales y pares, evaluado con pares no vistos y la mezcla ternaria). Cada fichero es la media móvil exponencial de los pesos tras la segunda etapa.

## Capacidades

- Generación de diseños inversos: dado un objetivo de diseño en el mundo PTV, produce configuraciones de muros y materiales que lo satisfacen.
- Generalización composicional: instancia relaciones aprendidas sobre grafos de factores nuevos y las suma en un paisaje de energía, lo que permite resolver problemas con más componentes que los vistos en entrenamiento.
- Razonamiento sobre restricciones físicas: las funciones de energía codifican compatibilidades entre relaciones (por ejemplo, entre tipos de muro y materiales).
- Muestreo guiado por energía con parámetros configurables de población (P), profundidad (S), recurrencia (R) y número de diseños verificados (K_v).
- No soporta tool calling, function calling, agentes conversacionales ni capacidades multilingües; no procesa texto ni imágenes.
- No dispone de modo de razonamiento explícito con etiquetas think ni de visión o audio.

## Casos de uso

- Reproducción de resultados del artículo: los tres checkpoints permiten replicar las tablas del paper sobre los ejes de partes, escala y material ejecutando `benchmarks/ptv/design.py` y verificando con `benchmarks/ptv/evaluate.py`.
- Diseño de barreras contra inundaciones en el simulador PTV: el modelo propone disposiciones de muros que el simulador real valida después, útil como generador de candidatos en un bucle de optimización.
- Investigación en diseño inverso composicional: sirve como punto de partida para transferir el esquema de funciones de energía reutilizables a otros dominios con estructura de grafo de factores.
- Estudio de generalización fuera de distribución: los ejes de partes, escala y material permiten medir cómo decae el rendimiento al aumentar el número de componentes o al introducir materiales no vistos.
- Prototipado rápido de métodos de muestreo por energía: al ser un modelo de 347.360 parámetros y 1,4 MB, se puede iterar sobre esquemas de muestreo (P, S, R, K_v) en una sola GPU de consumo.
- Docencia y experimentación en modelos basados en energía: el tamaño reducido y la licencia MIT facilitan su uso en cursos y talleres sobre EBMs y score matching.
- Generación de datos sintéticos de diseño para entrenar o evaluar otros métodos: los diseños decodificados y verificados en el simulador pueden servir como conjunto de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los resultados del artículo "Scaling Inverse Design with Graph Energy Minimization" (Yao y Du, 2026), pero no incluye cifras numéricas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; cada checkpoint ocupa 1,4 MB y el modelo tiene 347.360 parámetros, por lo que cabe holgadamente en cualquier GPU con al menos 1-2 GB de memoria, incluidas GPUs integradas.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU de portátil ejecutan el muestreo sin problema.
- Cabe en GPU de consumo: sí, en todas las gamas actuales; el cuello de botella es el simulador PTV, no el modelo.
- Opciones de despliegue: el repositorio oficial `Graph_Energy_Minimization` con el entorno conda `envs/gem.yml`; los pesos se cargan con PyTorch (`torch.load`) y se descargan vía `huggingface_hub` o `hf download`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Los parámetros por defecto de inferencia son P = 32, S = 120, R = 1 y K_v = 8 (eje de escala: P = 16, S = 100); el coste dominante es la verificación en el simulador.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de diseño inverso composicional con funciones de energía sobre el benchmark PTV.

## Limitaciones y advertencias

- Los pesos son específicos del mundo *Protect the Village* (terreno, aldea y ajustes del simulador) y de sus tres ejes; no son transferibles directamente a otros dominios sin reentrenamiento.
- El modelo solo guía el muestreo: todos los resultados reportados son reruns del diseño decodificado en el simulador real, por lo que el rendimiento final depende del simulador y no solo de la energía aprendida.
- Los checkpoints son pickles de PyTorch y requieren `weights_only=False` al cargarse, lo que implica riesgos de seguridad si se cargan ficheros de origen no verificado; conviene comprobar el sha256 publicado.
- No es un modelo de lenguaje: no genera texto, no responde a prompts en lenguaje natural y no tiene capacidades multilingües ni de tool calling.
- Riesgo de generalización limitada fuera de los ejes evaluados: el artículo solo cubre partes, escala y material; otros tipos de variación no están caracterizados en la información disponible.
- Licencia MIT: permite uso comercial y modificación, pero no se documentan garantías ni soporte; para producción conviene validar los diseños en el simulador.
- No se han publicado métricas de sesgo, alucinación o robustez numérica en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuyao-mit/Graph-Energy-Minimization
- Dataset de entrenamiento: https://huggingface.co/datasets/yuyao-mit/Graph-Energy-Minimization
- Código: https://github.com/AI4SciDisc/Graph_Energy_Minimization
- Artículo: Yao, Yu y Du, Yilun, "Scaling Inverse Design with Graph Energy Minimization", 2026 (sin URL directa en la información disponible)
