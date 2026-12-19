# Tlint101/DiffDock-MLX

## Resumen

DiffDock-MLX es un paquete de pesos en formato MLX `.safetensors` (FP32) que porta a Apple Silicon los modelos oficiales de docking molecular DiffDock-L y DiffDock-Pocket RL. Lo publica el usuario Tlint101 como conversión directa de los checkpoints MIT de DiffDock (`v1.1`) para docking ciego y de DiffDock-Pocket RL (`v1.0.0`) para docking dirigido a bolsillo rígido, acompañados del código de inferencia DiffDock-MLX. No es un modelo de lenguaje: es un conjunto de redes equivariantes sobre grafos (score model y confidence model) que predicen poses de unión ligando-proteína mediante difusión.

El repositorio contiene cuatro componentes: score model de DiffDock-L (30,2 M parámetros), su confidence model (4,77 M), el score model all-atom de DiffDock-Pocket (75,6 M) y su confidence model (4,61 M). El tamaño total del repo es de 0,5 GB, coherente con pesos FP32 de esas magnitudes. La relevancia práctica es que permite ejecutar docking molecular local en Macs con chip Apple (M1/M2/M3/M4) sin depender de CUDA ni de servicios en la nube, algo poco habitual en este tipo de modelos.

El modelo resuelve el problema de predecir la pose tridimensional y la orientación de un ligando dentro de una proteína diana, tanto en modo ciego (sin conocer el bolsillo) como en modo pocket-level con flexibilidad de cadenas laterales. La versión RL de DiffDock-Pocket incorpora ajuste fino por refuerzo para mejorar la validez física de las poses generadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal equivariante sobre grafos (equivariant GNN) con modelo de difusión; dos componentes por variante (score model y confidence model) |
| Parametros totales | 115.223.111 en el conjunto del repo (30.225.026 + 4.773.026 + 75.616.470 + 4.608.589) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada es grafo molecular, no secuencia de texto) |
| Tipos de cuantizacion | FP32 (pesos `.safetensors` en precisión completa); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | MLX `.safetensors` (FP32) |
| Libreria | mlx |
| Tamano del repositorio | 0,5 GB |
| Plataforma objetivo | Apple Silicon (mlx, apple-silicon) |
| Dependencia externa | ESM-2 `facebook/esm2_t33_650M_UR50D` (Meta AI, MIT), descargado aparte bajo demanda |

## Arquitectura y entrenamiento

DiffDock-L emplea una red equivariante sobre grafos que opera como score model de un proceso de difusión sobre las coordenadas y la orientación del ligando (traslación y rotación en SE(3)), junto con un confidence model que puntúa las poses generadas para seleccionar las más fiables. DiffDock-Pocket extiende este esquema a docking a nivel de bolsillo con flexibilidad de cadenas laterales y un score model all-atom de mayor tamaño (75,6 M parámetros frente a 30,2 M del score model ciego). La variante RL (RLDiff, *Chemical Science* 2026) aplica ajuste fino por refuerzo sobre el score model para mejorar la validez física de las poses.

Los pesos incluidos son conversiones directas de los checkpoints oficiales publicados por los autores originales (Corso et al. para DiffDock y DiffDock-L; Plainer et al. para DiffDock-Pocket; Broster et al. para RLDiff). Este repositorio no entrena modelos nuevos: únicamente reformatea los pesos a MLX y los empaqueta con manifiestos y ficheros de parámetros (`model_parameters.yml`, `manifest.json`, `default_inference_args.yaml`). Los detalles de datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están documentados en la información disponible y corresponden a los papers originales citados.

## Capacidades

- Predicción de poses de unión ligando-proteína mediante docking molecular basado en difusión.
- Docking ciego (blind docking) con DiffDock-L: localiza el bolsillo y la pose sin información previa del sitio de unión.
- Docking dirigido a bolsillo (pocket-level) con DiffDock-Pocket: restringe la búsqueda a un bolsillo conocido y modela flexibilidad de cadenas laterales.
- Puntuación de confianza de poses mediante el confidence model, para ordenar y filtrar candidatos.
- Generación de múltiples poses por ligando (muestreo por difusión) y ranking por confianza.
- Ajuste fino por refuerzo (variante RL) orientado a validez física de las poses.
- Ejecución local en Apple Silicon mediante MLX.
- No soporta generación de texto, tool calling, agentes, visión ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Cribado virtual de librerías de compuestos en un Mac: usar DiffDock-L en modo ciego para generar poses candidatas de cada ligando frente a una diana y ordenarlas por el confidence model, aprovechando la ejecución local sin GPU NVIDIA.
- Reposicionamiento de fármacos: docking de fármacos aprobados frente a una proteína diana con DiffDock-Pocket cuando se conoce el bolsillo, modelando flexibilidad de cadenas laterales para reducir falsos positivos.
- Priorización en pipelines de descubrimiento: integrar el score model y el confidence model como etapa de filtrado previa a simulaciones de dinámica molecular o cálculos de energía libre, usando la confianza como criterio de descarte.
- Validación de bolsillos alternativos: emplear DiffDock-L para explorar sitios de unión no canónicos (alosterismo, bolsillos crípticos) sin sesgo hacia el sitio conocido.
- Docencia e investigación en entornos sin CUDA: reproducir experimentos de docking en portátiles Apple Silicon con el código DiffDock-MLX y los pesos incluidos.
- Benchmarking de métodos de docking: comparar poses generadas por DiffDock-L y DiffDock-Pocket RL frente a referencias cristalográficas en un conjunto propio, usando el confidence model para analizar la correlación confianza-precisión.
- Prototipado de herramientas de quimioinformática: construir utilidades locales que carguen los `.safetensors` con MLX y expongan el docking como función de una aplicación de escritorio en macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas propias (por ejemplo, tasas de éxito de RMSD < 2 Å en PDBBind) ni comparativas numéricas; los resultados de referencia de DiffDock-L, DiffDock-Pocket y RLDiff deben consultarse en los papers citados (arXiv:2210.01776, arXiv:2402.18396 y *Chemical Science* 2026).

## Requisitos de hardware

- VRAM/memoria unificada estimada: el conjunto completo de pesos FP32 ocupa aproximadamente 0,5 GB en disco; en memoria, sumando los cuatro componentes (115,2 M parámetros en FP32) se sitúa en torno a 0,5 GB, más el overhead de MLX y del modelo ESM-2 (650 M parámetros) que se descarga aparte bajo demanda.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no se documenta soporte CUDA en este repositorio.
- Cabe en hardware consumer: sí, en cualquier Mac con chip Apple Silicon; el cuello de botella es la memoria unificada al cargar ESM-2 y los grafos moleculares, no los pesos de DiffDock.
- Opciones de despliegue: librería MLX con el código DiffDock-MLX (https://github.com/tlint101/DiffDock-MLX); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros (score model) | Enfoque | Licencia | Plataforma |
|---|---|---|---|---|
| DiffDock-MLX (este repo) | 30,2 M (ciego) / 75,6 M (pocket) | Difusión + GNN equivariante, conversión MLX | MIT | Apple Silicon (MLX) |
| DiffDock / DiffDock-L original | 30,2 M | Difusión + GNN equivariante | MIT | PyTorch (CUDA/CPU) |
| DiffDock-Pocket original | 75,6 M | Difusión pocket-level con cadenas laterales flexibles | MIT | PyTorch (CUDA/CPU) |
| RLDiff (oxpig/RLDiff) | no disponible | DiffDock-Pocket con ajuste fino RL | MIT | PyTorch (CUDA/CPU) |

La diferencia principal de DiffDock-MLX frente a los originales es el formato de pesos (MLX `.safetensors` FP32) y la plataforma objetivo (Apple Silicon), no la arquitectura ni los parámetros. No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto, generación ni tool calling; cualquier uso fuera de docking molecular carece de sentido.
- Los pesos son una conversión de terceros (Tlint101) de checkpoints oficiales; la fidelidad numérica respecto a los originales en PyTorch no está verificada en la información disponible.
- Depende de ESM-2 (`facebook/esm2_t33_650M_UR50D`) descargado aparte: sin ese modelo no se pueden generar embeddings de proteína.
- El docking con difusión puede producir poses físicamente inválidas (choques estéricos, geometrías imposibles); la variante RL mitiga parcialmente este problema, pero no lo elimina.
- El confidence model es una puntuación heurística aprendida, no una garantía de acierto; se recomienda validación experimental o con métodos de mayor coste computacional.
- Licencia MIT: permite uso comercial y modificación, pero exige preservar los avisos de copyright y atribución de los trabajos originales (DiffDock, DiffDock-L, DiffDock-Pocket, RLDiff, ESM-2).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni mantenimiento continuado.
- Solo soporta Apple Silicon vía MLX; no hay soporte documentado para Linux, Windows ni GPUs NVIDIA en este paquete.
- No se documentan sesgos, cobertura de tipos de ligando ni limitaciones de tamaño molecular en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tlint101/DiffDock-MLX
- Código DiffDock-MLX: https://github.com/tlint101/DiffDock-MLX
- DiffDock original: https://github.com/gcorso/DiffDock
- DiffDock-Pocket: https://github.com/plainerman/diffdock-pocket
- RLDiff: https://github.com/oxpig/RLDiff
- Paper DiffDock (ICLR 2023): https://arxiv.org/abs/2210.01776
- Paper DiffDock-L (ICLR 2024): https://arxiv.org/abs/2402.18396
- Paper RLDiff (*Chemical Science* 2026): DOI 10.1039/d6sc02655a
- ESM-2: https://huggingface.co/facebook/esm2_t33_650M_UR50D
