# severi-rissanen/activation_diffusion_revisited

## Resumen

`severi-rissanen/activation_diffusion_revisited` es un repositorio de artefactos de investigación que acompaña al artículo *Activation Diffusion, Revisited: Design Choices for Diffusion-Based Metamodels of LLM Activations* (ICLR 2027), de Severi Rissanen, Antonio J. Dominguez, Aditya Jitta y Paul Edmund Chang. No es un modelo de lenguaje al uso, sino un conjunto de *priors* generativos de tipo difusión sobre representaciones internas (activation streams) de modelos Llama concretos: Llama-3.2-1B (residuo de la capa 7 del bloque decodificador) y Llama-3.1-8B-Instruct (capa 15).

El objetivo es caracterizar cómo elegir el diseño de estos *priors* de difusión (Gaussian latent priors, GLPs) para usarlos como aproximaciones generativas del espacio de activaciones de un LLM, con aplicaciones en interpretabilidad y *activation steering*. El repositorio incluye 38 priors para el modelo de 1B, distintos priors para el de 8B, los corpus de activaciones y de prompts usados para entrenarlos, estadísticas de medias y covarianzas, y las salidas generadas y evaluaciones automáticas de los experimentos de *steering*.

Su relevancia actual está en que proporciona una implementación reproducible y verificable (con manifiesto SHA-256 y scripts de descarga) de una línea de trabajo pujante: modelar la activación de un LLM en lugar del texto, para poder dirigir su comportamiento en inferencia sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Denoiser MLP (modelo de difusión/flow matching) entrenado en el espacio de activaciones residuales de Llama-3.2-1B (bloque 7) y Llama-3.1-8B-Instruct (bloque 15); parametrización velocity-to-x por defecto |
| Parametros totales | No disponible (checkpoint de ~6,6 GB para el prior de 12 capas del modelo de 1B; ~26,6 GB para el prior del 8B) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No aplica: el artefacto opera sobre vectores de activación de una posición/capa, no sobre tokens; la ventana de contexto efectiva depende del LLM subyacente |
| Tipos de cuantizacion | No disponible; se distribuyen pesos en precisión completa (safetensors) sin versiones cuantizadas |
| Idiomas soportados | No disponible (los LLM base y los corpus son fundamentalmente en inglés) |
| Licencia | Apache-2.0 para los artefactos del repositorio; los modelos Llama base se rigen por las licencias de Meta |
| Formato de pesos | Safetensors (`checkpoints/epoch_N.safetensors`) y ficheros PyTorch (`.pt`) para estadísticas |

## Arquitectura y entrenamiento

Los artefactos son *priors* de difusión sobre el flujo residual de dos LLM: Llama-3.2-1B (activación de la salida del bloque 7) y Llama-3.1-8B-Instruct (bloque 15). Cada prior es un denoiser MLP parametrizado mediante velocity-to-x (salvo que el nombre de la carpeta indique otra cosa); el repositorio incluye además una comparativa explícita (`v2x_vs_fm`) entre velocity-to-x y flow matching estándar con tres semillas por configuración. Un checkpoint de 12 capas para el modelo de 1B ocupa ~6,6 GB y el del modelo de 8B ~26,6 GB.

El entrenamiento se hace sobre activaciones extraídas de corpus de texto: FineWeb a distintas longitudes y profundidades de entrenamiento, Alpaca, Tulu y conjunto de datos filtrados con rasgos de personalidad (trait-aligned). Los rasgos objetivo son `evil`, `sycophantic`, `hallucinating`, `pessimistic` y `deceptive`. Los corpus de rasgos combinan prompts generados con GPT-5-mini y respuestas producidas por Llama-3.2-3B-Instruct bajo un prompt de sistema elicitador del rasgo. Se incluyen además variantes de prior específicas (corpus sin filtrar, filtrado por Qwen, sin prompt de sistema, 20 épocas) y un bloque `headline_1b` con un entrenamiento anterior bajo la misma receta.

## Capacidades

- Generación de vectores de activación en el espacio residual del LLM objetivo (no genera texto por sí mismo).
- *Activation steering*: permite desplazar la activación en la dirección de un rasgo aprendido para modificar el comportamiento del LLM base durante la inferencia.
- Estimación estadística del espacio de activación: el paquete `statistics` ofrece medias, covarianzas y vectores de *steering* por corpus.
- Comparación sistemática de opciones de diseño: profundidad del prior, número de épocas, tasa de aprendizaje, longitud de entrenamiento, tipo de corpus, parametrización de la pérdida.
- Reproducibilidad con verificación de integridad: manifiesto con tamaño y SHA-256 de cada artefacto y script `scripts/download_artifacts.py` con grupos seleccionables.
- Evaluaciones generadas y puntuaciones de jueces para medir el efecto del *steering* sobre las respuestas del LLM.
- Soporte multi-modelo: priors entrenados para dos tamaños de Llama (1B y 8B-Instruct), no para un único checkpoint.
- Capacidades de tool calling, agentes, visión o audio: no disponibles (el artefacto no es un modelo conversacional).

## Casos de uso

- Investigación en interpretabilidad: entrenar un prior sobre activaciones de un LLM y estudiar si las direcciones latentes capturadas corresponden a conceptos interpretables, usando el pipeline `glp.denoiser.load_glp` del repositorio.
- *Steering* controlado en producción experimental: aplicar el vector de rasgo (por ejemplo, `evil` o `sycophantic`) a la activación de la capa objetivo para medir el cambio de comportamiento sin reentrenar el LLM.
- Evaluación de robustez de estilos de respuesta: usar los priors de rasgos y sus evaluaciones con juez automático para cuantificar cuánto se desvía un modelo cuando se le induce un rasgo adverso, útil en *red teaming*.
- Comparativa de decisiones de diseño en investigación: reproducir el barrido de profundidad (`depth_sweep`), la tasa de aprendizaje y las variantes de corpus para decidir qué configuración de prior usar antes de invertir cómputo en entrenamientos propios.
- Análisis de distribución de activaciones: reutilizar las medias y covarianzas (`rep_statistics.pt`) como referencia para detectar anomalías o *drift* en la activación de un LLM al cambiar de dominio de entrada.
- Generación sintética de activaciones: muestrear activaciones plausibles del LLM base bajo un prior, útil para estudiar el espacio latente sin ejecutar el LLM completo en cada paso.
- Reproducción de resultados del artículo: ejecutar los comandos del repositorio de código con los grupos del manifiesto para recrear las figuras 1, 5-9, 14-22 y los experimentos del apéndice J.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza al repositorio de código y a las figuras del artículo (Fig. 1, 5-9, 14-22, Apéndice J), pero no incluye cifras de benchmarks estándar (MMLU, HumanEval, GSM8K) en el texto proporcionado. Cualquier número de rendimiento debe consultarse en el artículo o en el repositorio.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita; a partir del tamaño de los checkpoints, cargar el prior de 1B (~6,6 GB) requiere alrededor de 8-10 GB en FP16/BF16, y el de 8B (~26,6 GB) requiere al menos 32 GB.
- Debe considerarse además la memoria del LLM base (Llama-3.2-1B o Llama-3.1-8B-Instruct) cuando se realiza el *steering*, que suma 2-3 GB y 16-18 GB respectivamente en BF16.
- GPU recomendadas: A100 40/80 GB o H100 80 GB para el prior de 8B junto al LLM; RTX 4090 (24 GB) suficiente para el prior de 1B junto a Llama-3.2-1B.
- ¿Cabe en GPU de consumo? Sí para la configuración 1B (prior + Llama-3.2-1B) en una RTX 3090/4090 con 24 GB. Para la configuración 8B no cabe en GPU de consumo individual sin cuantización del LLM base o sin descargar el prior por capas.
- Opciones de despliegue: no es un modelo servible con vLLM/llama.cpp/Ollama/TGI; se usa a través del código del repositorio (`glp.denoiser.load_glp`) y de los scripts `scripts/download_artifacts.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo / artefacto | Naturaleza | Aplica a | Tamaño | Licencia | Notas |
|---|---|---|---|---|---|
| `activation_diffusion_revisited` (este) | Priors de difusión sobre activaciones + datos + evaluaciones | Llama-3.2-1B, Llama-3.1-8B-Instruct | ~6,6 GB (1B) / ~26,6 GB (8B) por checkpoint | Apache-2.0 | Repo completo de investigación; múltiples priors y variantes |
| Representaciones de activaciones (ensamblaje de corpus de activaciones de LLM) | Colección de activaciones para interpretabilidad | Modelos Llama | Variable, decenas de GB | Según autor (habitualmente Apache/CC-BY) | No incluye prior de difusión ni código de entrenamiento específico |
| *Steering vectors* calculados por diferencia de medias | Vectores de dirección por capa | Múltiples LLM | Kilobytes | Variable | Disponibles en el propio repositorio hermano (`runs/corpus_vectors/`); más simples, sin densidad probabilística |
| Priors generativos sobre representaciones (línea de research análoga) | Modelos de difusión/flow sobre embeddings o latentes | Modelos open | Sistemáticamente mayor que vectores | Variable | No se dispone de referencias concretas en la información proporcionada |

No se dispone de datos cuantitativos de comparación entre este repositorio y artefactos alternativos; la comparación debe hacerse por inspección del artículo.

## Limitaciones y advertencias

- El artefacto no es un modelo generador de texto ni un *chat model*; no debe esperarse capacidad de lenguaje, razonamiento ni tool calling.
- El repositorio contiene contenidos sensibles: los corpus de rasgos y las salidas de evaluación incluyen texto fabricado, hostil o manipulador generado deliberadamente con los rasgos `evil`, `sycophantic`, `hallucinating`, `pessimistic` y `deceptive`. Su uso debe restringirse a investigación en *activation steering*.
- Licencia Apache-2.0 aplica solo a los archivos del repositorio; los modelos Llama subyacentes están sujetos a la licencia de Meta, que impone restricciones adicionales al uso comercial y a la redistribución.
- El idioma de los corpus es principalmente inglés; no hay información sobre evaluación multilingüe.
- Los priors están acoplados a versiones y capas concretas de Llama-3.2-1B (bloque 7) y Llama-3.1-8B-Instruct (bloque 15); no son transferibles a otros modelos sin reentrenamiento.
- Se trata de una publicación de investigación: los checkpoints no están cuantizados ni integrados en stacks de inferencia estándar, y los scripts de evaluación dependen de un juez automático cuyos criterios pueden introducir sesgo.
- Los resultados de los experimentos de *steering* pueden ser sensibles a la semilla y a la configuración (por eso el repositorio incluye tres semillas en `v2x_vs_fm`).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/severi-rissanen/activation_diffusion_revisited
- Código y comandos de reproducción: https://github.com/severi-rissanen/activation_diffusion_revisited
- Artículo: *Activation Diffusion, Revisited: Design Choices for Diffusion-Based Metamodels of LLM Activations*, ICLR 2027 (cita BibTeX en la model card; no se proporciona URL directa).
- Script de descarga de artefactos: `scripts/download_artifacts.py` del repositorio de código.
- Manifiesto de artefactos: `artifacts/manifest.json` del repositorio de código.
