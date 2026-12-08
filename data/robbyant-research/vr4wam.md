# Robbyant-Research/VR4WAM

## Resumen

VR4WAM (Visual Representations for World-Action Models) es un modelo de acción mundial (world-action model) para robótica desarrollado por Robbyant-Research. El trabajo estudia qué espacio visual debe predecir un modelo de mundo-acción y cómo combinar dos espacios distintos: una única arquitectura entrenada desde cero en la que solo cambia el espacio visual objetivo. El repositorio publica los pesos de los tres modelos preentrenados a escala (500.000 pasos sobre datos bimanuales a gran escala) y sus versiones afinadas en cuatro benchmarks de simulación.

La contribución principal es la comparación controlada entre tres configuraciones: predicción en el espacio latente de un VAE de vídeo (Wan2.2 VAE), predicción en el espacio de características de un encoder de vídeo auto-supervisado (V-JEPA 2.1) y una combinación de ambos mediante "feature forcing". Los modelos se publican en formato safetensors, con pesos de 12 GB por checkpoint y licencia MIT, lo que permite reproducir el estudio y reutilizar los checkpoints para investigación en manipulación robótica.

Es relevante ahora porque ofrece evidencia empírica sobre una cuestión abierta en los modelos de mundo para robótica: si conviene predecir píxeles/latentes de vídeo o representaciones semánticas preentrenadas. Los resultados a escala muestran que la combinación de ambos espacios supera sistemáticamente a cada uno por separado en los cuatro benchmarks evaluados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de mundo-acción (world-action model) con encoder visual congelado; no se detalla la topología interna en la información disponible |
| Parametros totales | no disponible (pesos de 12 GB por checkpoint en safetensors) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a robótica, no a texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

VR4WAM es un estudio de ablación sobre el espacio visual objetivo de un modelo de mundo-acción. Se entrena una única arquitectura desde cero y se varía únicamente el espacio visual que el modelo debe predecir: el latente del VAE de vídeo Wan2.2 (`wan_vae`), las características de V-JEPA 2.1 (`vjepa21`) o ambos combinados mediante una técnica denominada "feature forcing" (`vjepa21_wan_vae_ff`). Los dos modelos que usan V-JEPA 2.1 leen sus características a través de una interfaz PCA de 32 dimensiones (`interfaces/vjepa21/pca/encoder.safetensors`), que se resuelve automáticamente al cargar el modelo.

Los modelos se preentrenaron durante 500.000 pasos sobre datos bimanuales a gran escala y después se afinarón en cuatro benchmarks de simulación: LIBERO, RoboTwin 2.0, RoboCasa y RoboDojo. Los encoders visuales (Wan2.2 VAE y V-JEPA 2.1) están congelados y no forman parte del repositorio; el repositorio de código indica dónde obtenerlos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Predicción de acciones robóticas a partir de observaciones visuales en entornos de manipulación simulados.
- Modelado de mundo: predicción del espacio visual futuro (latente de VAE de vídeo o características de V-JEPA 2.1).
- Combinación de espacios visuales mediante feature forcing para mejorar la representación aprendida.
- Afinamiento por benchmark: checkpoints específicos para LIBERO, RoboTwin 2.0, RoboCasa y RoboDojo.
- Evaluación multi-GPU mediante el script de evaluación del repositorio de código.
- Carga directa desde Hugging Face mediante `VR4WAM.from_pretrained` o rutas `hf://`.
- No se documentan capacidades de tool calling, agentes, multilingüismo ni modos de razonamiento; el modelo es específico de robótica.

## Casos de uso

- Investigación en modelos de mundo para robótica: comparar de forma controlada el efecto del espacio visual objetivo (VAE de vídeo frente a características auto-supervisadas) reutilizando los tres checkpoints preentrenados.
- Manipulación bimanual simulada: usar los checkpoints afinados en RoboTwin 2.0 para evaluar políticas de manipulación en escenas limpias y aleatorizadas.
- Benchmarking reproducible en LIBERO: ejecutar el checkpoint `libero/vjepa21_wan_vae_ff` con el protocolo del repositorio para obtener tasas de éxito comparables en LIBERO-Plus y LIBERO-PRO.
- Evaluación en entornos domésticos simulados: emplear el checkpoint de RoboCasa para tareas de manipulación en cocina y hogar.
- Estudio de generalización: utilizar RoboDojo para medir el rendimiento agregado en tareas diversas y analizar la brecha respecto a los otros benchmarks.
- Punto de partida para afinamiento propio: partir de `pretrain/vjepa21_wan_vae_ff` y afinar con `scripts/train.sh` sobre un dataset propio de manipulación.
- Reproducción de resultados a escala: descargar el repositorio completo y verificar checksums con `SHA256SUMS` para replicar las cifras del informe.

## Benchmarks y rendimiento

Tasas de éxito en porcentaje (RoboDojo: puntuación global), según el informe del autor:

| Benchmark | Evaluado en | wan_vae | vjepa21 | vjepa21_wan_vae_ff |
|---|---|---|---|---|
| LIBERO (21.700 pasos) | LIBERO-Plus | 77,5 | 78,8 | 87,1 |
| LIBERO (21.700 pasos) | LIBERO-PRO | 56,6 | 55,5 | 58,0 |
| RoboTwin (30.000 pasos) | RoboTwin 2.0, escenas limpias | 85,8 | 89,0 | 89,1 |
| RoboTwin (30.000 pasos) | RoboTwin 2.0, escenas aleatorizadas | 61,8 | 67,1 | 67,0 |
| RoboCasa (30.000 pasos) | RoboCasa | 64,1 | 62,8 | 70,0 |
| RoboDojo (15.000 pasos) | RoboDojo | 17,8 | 18,8 | 20,8 |

La configuración combinada (`vjepa21_wan_vae_ff`) obtiene el mejor resultado en cinco de las seis evaluaciones y empata prácticamente en la sexta (RoboTwin aleatorizado: 67,0 frente a 67,1).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; cada checkpoint pesa 12 GB en safetensors, por lo que en precisión completa se necesita al menos esa cantidad más el overhead de activaciones y del encoder visual congelado.
- GPU recomendadas: no especificadas en la información disponible; el ejemplo de evaluación usa `MULTIRUN.num_gpus=8`, lo que sugiere despliegues multi-GPU para evaluación a escala.
- ¿Cabe en GPU de consumo? No confirmado; con 12 GB de pesos por checkpoint, una GPU de 24 GB podría alojar el modelo en precisión completa, pero los encoders congelados adicionales pueden exceder esa cifra. No hay datos oficiales.
- Opciones de despliegue: la librería propia `vr4wam` (carga con `VR4WAM.from_pretrained` y rutas `hf://`), con scripts de evaluación y afinamiento en el repositorio de código. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la información disponible comparaciones con otros modelos de mundo-acción concretos. El propio informe compara internamente sus tres variantes (`wan_vae`, `vjepa21`, `vjepa21_wan_vae_ff`), pero no frente a alternativas externas. Los benchmarks empleados (LIBERO, RoboTwin 2.0, RoboCasa, RoboDojo) sí permiten comparar contra otros trabajos publicados en esas suites, aunque esta ficha no dispone de esas cifras.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VR4WAM (wan_vae) | no disponible | no disponible | MIT | Hugging Face |
| VR4WAM (vjepa21) | no disponible | no disponible | MIT | Hugging Face |
| VR4WAM (vjepa21_wan_vae_ff) | no disponible | no disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigación en robótica: no es un modelo de lenguaje y no ofrece generación de texto, código ni capacidades conversacionales.
- Los resultados proceden de simulación (LIBERO, RoboTwin 2.0, RoboCasa, RoboDojo); no se documenta validación en robots reales.
- El rendimiento en RoboDojo es bajo en términos absolutos (17,8-20,8), lo que indica dificultad en tareas diversas y generalización limitada.
- La brecha entre escenas limpias y aleatorizadas en RoboTwin (89,1 frente a 67,0 en la mejor configuración) refleja sensibilidad a la variación visual.
- Los encoders congelados (Wan2.2 VAE y V-JEPA 2.1) no están incluidos en el repositorio y conservan sus propios términos de uso, que pueden restringir el uso comercial aunque los pesos de VR4WAM sean MIT.
- Los datasets de entrenamiento mantienen sus propias condiciones; la licencia MIT del modelo no cubre esos datos.
- No hay información sobre sesgos, alucinación en el sentido lingüístico, ni soporte multilingüe, por lo que no aplican las advertencias habituales de modelos de lenguaje.
- El paper figura como pendiente de enlace arXiv en la model card; las cifras deben tratarse como resultados preliminares del informe.

## Enlaces

- Hugging Face: https://huggingface.co/Robbyant-Research/VR4WAM
- Repositorio de código: https://github.com/robbyant-research/VR4WAM
- Página del proyecto: https://robbyant-research.github.io/VR4WAM/
- Paper: pendiente de enlace arXiv según la model card (no disponible)
