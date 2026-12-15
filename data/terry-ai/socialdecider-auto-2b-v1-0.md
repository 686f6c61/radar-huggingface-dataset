# terry-ai/SocialDecider-Auto-2B-v1.0

## Resumen

SocialDecider-Auto-2B v1.0 es un modelo de clasificación de texto y toma de decisiones condicionada por políticas, desarrollado por terry-ai como fine-tuning de Qwen/Qwen3.5-2B. No es un modelo conversacional: dado un texto (o un estado JSON), una serie de instrucciones y criterios de decisión, devuelve elecciones categóricas (`choice`), juicios booleanos (`noul`) y puntuaciones ordenadas (`score`) acompañadas de distribuciones de probabilidad. Su dominio objetivo es el texto automovilístico en chino, con evaluación adicional sobre traducciones emparejadas al inglés.

El modelo tiene 2.274.069.824 parámetros (clase 2B de backbone más una cabeza de decisión conjunta entrenada en FP32) y un repositorio de 4,7 GB en BF16. La ventana de contexto cualificada es de 8.192 tokens para evidencia de calidad (entrenamiento y evaluación) y de 16.384 tokens como capacidad de servicio únicamente. Es relevante porque propone un patrón de despliegue distinto al habitual de los LLM generativos: un motor de pooling nativo de vLLM con un endpoint dedicado (`/v1/systemone`) y calibración por tipo de decisión, en lugar de un chat completion con prompting libre.

La licencia de los pesos es Apache-2.0, aunque los componentes del runtime tienen licencias distintas. El modelo exige vLLM 0.34.0 más un overlay de compatibilidad incluido en el repositorio; una instalación estándar de vLLM sin parchear no está cualificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-2B) con cabeza de decisión conjunta entrenada en FP32 |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (evidencia de calidad); 16.384 tokens (capacidad de servicio) |
| Tipos de cuantizacion | no disponible (artefacto publicado en BF16; backbone merged BF16) |
| Idiomas soportados | zh, en (calidad nativa establecida solo para chino automovilístico; inglés evaluado sobre traducciones emparejadas) |
| Licencia | Apache-2.0 (pesos); licencias de componentes de runtime distintas |
| Formato de pesos | safetensors (backbone BF16 merged, cabeza FP32, tokenizer exacto, calibración por tipo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B como backbone y le añade una cabeza de decisión conjunta entrenada en FP32, exportada como artefacto standalone junto con el tokenizer exacto y una calibración por tipo de decisión. El checkpoint seleccionado es el 50 tras un proceso de reparación revisado, documentado en `export_provenance.json`. El modelo se sirve mediante el motor de pooling nativo de vLLM (runner `pooling`, dtype `bfloat16`), no mediante generación autoregresiva, y no requiere un servidor de inferencia separado ni un proceso externo para la cabeza de decisión.

El entrenamiento se orienta a decisiones condicionadas por políticas sobre texto automovilístico en chino: relevancia, sentimiento hacia el objetivo, categorización de contenido y selección de vehículo. El conjunto de evaluación es un holdout de 1.817 decisiones en chino y su conjunto emparejado de 1.817 decisiones en inglés (dataset `terry-ai/SocialDecider-Auto-Holdout-EN-v1.0`). El informe técnico describe la receta de entrenamiento y reparación de flujos de trabajo, los resultados separados por idioma y las limitaciones. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto con criterios definidos por el usuario: devuelve elecciones categóricas, juicios booleanos y puntuaciones ordenadas.
- Distribuciones de probabilidad asociadas a cada decisión, calibradas por tipo de decisión.
- Entrada en texto plano o en estado JSON, con preguntas y criterios aportados por el usuario.
- Decisión condicionada por políticas: el mismo texto puede producir salidas distintas según los criterios suministrados.
- Dominio automovilístico en chino: relevancia, sentimiento hacia el objetivo, categorización de contenido y selección de vehículo.
- Evaluación en inglés sobre traducciones emparejadas de publicaciones sociales automovilísticas en chino.
- Servicio mediante endpoint `/v1/systemone` en vLLM con runner de pooling.
- No es un modelo de chat completion; no hay generación libre de texto.
- Solo texto: la inferencia de imagen, audio y vídeo no está cualificada (el despliegue de ejemplo limita image y video a 0).

## Casos de uso

- Moderación y priorización de publicaciones sociales automovilísticas: el modelo recibe el texto de un post y criterios de relevancia, y devuelve una decisión categórica con su distribución de probabilidad, lo que permite filtrar volumen alto de contenido antes de revisión humana.
- Análisis de sentimiento hacia un objetivo concreto (marca, modelo o concesionario): el usuario define el objetivo y los criterios, y el modelo emite juicios booleanos y puntuaciones ordenadas con probabilidad asociada, útil para paneles de reputación de marca.
- Categorización de contenido de foros y reseñas: clasificación en taxonomías automovilísticas definidas por el usuario, aprovechando la entrada en JSON para mantener consistencia entre lotes.
- Selección de vehículo a partir de consultas de usuario: el modelo compara el texto de la consulta con criterios de selección y devuelve la elección con puntuación, adecuado para asistentes de concesionario o comparadores.
- Enrutado de tickets de atención al cliente: decisiones booleanas sobre si un mensaje requiere escalado, pertenece a una categoría concreta o cumple una política, con la ventaja de que los criterios se cambian sin reentrenar.
- Automatización de flujos de revisión con criterios auditables: al devolver distribuciones calibradas por tipo, permite fijar umbrales de confianza y derivar a revisión humana las decisiones por debajo del umbral.
- Evaluación de contenido en inglés sobre traducciones de publicaciones chinas: el conjunto holdout emparejado permite medir la transferencia, aunque la calidad nativa en inglés no está establecida.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Precisión en chino (1.817 decisiones) | 90,59 % |
| Precisión en inglés (1.817 decisiones emparejadas) | 83,98 % |
| Precisión combinada (3.634 decisiones específicas por idioma) | 87,29 % |

Las puntuaciones miden acuerdo con referencias adjudicadas por IA; el conjunto en inglés incluye traducciones marcadas para revisión. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 4,7 GB en BF16 y el despliegue de ejemplo reserva 2 GiB de caché KV (`--kv-cache-memory-bytes 2147483648`).
- GPU recomendadas: la integración se validó en NVIDIA A800; se requiere GPU NVIDIA compatible con el driver y el compilador C/C++ indicados.
- GPU de consumo: no disponible; no se documenta compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: vLLM 0.34.0 con el overlay de compatibilidad incluido (`install_compat.py`), runner `pooling`, endpoint `/v1/systemone`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Configuración de servicio del ejemplo: `--max-model-len 16384`, `--max-num-seqs 1`, `--max-num-batched-tokens 32768`, `--enforce-eager`, sin prefix caching ni chunked prefill, semilla 3407.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SocialDecider-Auto-2B v1.0 | 2.274.069.824 | 8K calidad / 16K servicio | Clasificación y decisión condicionada por políticas, dominio automovilístico zh/en | Apache-2.0 (pesos) | Hugging Face, requiere vLLM 0.34.0 + overlay |
| Qwen3.5-2B (modelo base) | clase 2B | no disponible en la información | LLM generativo de propósito general | no disponible en la información | Hugging Face |
| SocialDecider-Auto-4B v1.0 (misma familia) | clase 4B | no disponible en la información | Clasificación y decisión condicionada por políticas | Apache-2.0 (pesos) | Hugging Face, colección de la familia |

No se dispone de datos de benchmarks comparativos frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La calidad nativa en inglés y en dominios distintos del automovilístico no está establecida; la evaluación en inglés se hizo sobre traducciones emparejadas del chino.
- Las puntuaciones de benchmark miden acuerdo con referencias adjudicadas por IA, no con anotación humana independiente, y el conjunto en inglés incluye traducciones marcadas para revisión.
- Requiere vLLM 0.34.0 más el overlay de compatibilidad incluido; una instalación estándar de vLLM no está cualificada y no se garantiza compatibilidad con otras versiones.
- No es un modelo de chat completion: no debe usarse para generación libre de texto ni con interfaces conversacionales estándar.
- Solo texto; la inferencia de imagen, audio y vídeo no está cualificada.
- La ventana de 16.384 tokens es capacidad de servicio probada, no evidencia de calidad; la evidencia de calidad llega a 8.192 tokens.
- Los componentes del runtime tienen licencias distintas de la Apache-2.0 de los pesos; hay que revisarlas antes de uso comercial.
- El servidor de ejemplo se enlaza en local (127.0.0.1); para despliegue en red hay que configurar autenticación y control de acceso.
- No se documentan sesgos conocidos, tasas de alucinación ni latencias en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/terry-ai/SocialDecider-Auto-2B-v1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Colección de la familia: https://huggingface.co/collections/terry-ai/socialdecider-auto-v10-6b0ec9ca770e58a601f7eba9
- Dataset de evaluación en inglés: https://huggingface.co/datasets/terry-ai/SocialDecider-Auto-Holdout-EN-v1.0
- Repositorio de uso, servicio y scripts de benchmark: https://github.com/terry-code-lab/SocialDecider-Auto
- Detalles de benchmark: https://github.com/terry-code-lab/SocialDecider-Auto/blob/main/docs/benchmark.md
- Informe técnico (PDF): https://huggingface.co/terry-ai/SocialDecider-Auto-4B-v1.0/resolve/main/docs/SocialDecider-Auto-Technical-Report-v1.0.pdf
- Demo en Spaces: https://huggingface.co/spaces/terry-ai/SocialDecider-Auto-Playground
