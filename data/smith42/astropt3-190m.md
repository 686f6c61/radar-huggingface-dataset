# Smith42/astropt3-190m

## Resumen

AstroPTv3 190M es un modelo multimodal de observación astronómica desarrollado por Smith42 dentro del proyecto abierto UniverseTBD. Se trata de un transformer decoder-only entrenado de forma autorregresiva sobre secuencias intercaladas de imágenes, espectros y valores escalares de catálogo pertenecientes al mismo objeto astronómico, lo que permite condicionar unas modalidades sobre otras (por ejemplo, generar un espectro a partir de una imagen o predecir bandas fotométricas faltantes).

El checkpoint publicado corresponde al peldaño de 190M de la escalera de escalado AstroPTv3 tras 100.000 pasos de entrenamiento, con 237,40M de parámetros totales: un backbone de 188,96M y 44,74M adicionales en los flujos normalizadores JetFormer por modalidad, más 3,70M en encoders, decoders y embeddings. Cubre 55 modalidades (12 bandas de imagen calibradas de Legacy Survey y HSC, RGB de visualización, espectros de DESI DR1 y SDSS DR17 y 40 escalares de catálogo).

Es relevante ahora porque demuestra un enfoque de "modelo de observación a gran escala" que unifica datos heterogéneos de archivos astronómicos en una única secuencia autoregresiva, con 110 checkpoints intermedios publicados siguiendo el calendario Pythia, lo que facilita estudios de dinámica de entrenamiento y evaluación intermedia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con flujos normalizadores JetFormer por modalidad y cabezas de mezcla gaussiana |
| Parámetros totales | 237.399.424 (backbone 188.959.488 + flujos JetFormer 44.740.480 + encoders/decoders/embeddings 3.699.456) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | No disponible (modelo multimodal astronómico, no orientado a texto) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (bfloat16, ~453 MB por checkpoint) |

Detalles adicionales del backbone: 12 capas, hidden size 768, 6 cabezas de query y 2 de KV (GQA 3:1, `head_dim=128`), intermediate size 6144 (FFN 8×) y NoPE en cada cuarta capa.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only que procesa secuencias intercaladas de tokens continuos correspondientes a distintas modalidades del mismo objeto astronómico. Los tokens continuos se modelan mediante flujos normalizadores JetFormer específicos por modalidad (hidden 192, profundidad 4, 8 pasos, 8 cabezas) junto con cabezas de mezcla gaussiana. Las 55 modalidades incluyen 12 bandas de imagen calibradas (Legacy Survey North DR11 `g,r,z`, Legacy Survey South DR10 `g,r,i,z` y HSC PDR3 `g,r,i,z,y`, en parches de 8×8 sobre 96×96), una imagen RGB de visualización (`galaxies-with-hats`, parches 4×4×3), dos modalidades de espectro (DESI DR1 y SDSS DR17, parches de 64 bins) y 40 escalares de catálogo procedentes de 7 catálogos con `min_catalogs=3`.

El entrenamiento cubre 100.000 pasos ejecutados en 19,3 horas sobre 64× A100-40GB en NERSC Perlmutter, con batch global de 512×4096 = 2.097.152 tokens por paso. En total se procesaron 209,72B tokens brutos, 180,88B tokens no-padding (86,25% de packing con 4× echo) y 45,28B tokens no-padding frescos (81,17M extracciones de objetos). El optimizador es AdamW (β₁=0,9, β₂=0,95, weight decay 0,1, grad clip 1,0), con LR pico 6e-4, warmup lineal de 2k pasos, tramo constante hasta 80k y decaimiento lineal WSD hasta 0 en 20k pasos, semilla 42 y ruido latente de 0,1 a 0,0. Se publican 110 checkpoints intermedios con calendario Pythia en ramas `step000001` a `step100000`.

## Capacidades

- Generación condicional entre modalidades: predice imágenes (RGB y bandas individuales) a partir de espectros y espectros a partir de imágenes, con generación zero-shot demostrada en galaxias de validación.
- Generación incondicional de objetos astronómicos completos (imágenes, espectros y escalares coherentes entre sí).
- Modelado de valores escalares de catálogo (redshift, fotometría, parámetros de `gwh`).
- Representación conjunta de 55 modalidades con pesos de muestreo por ancla (2:3 North:South en bandas de imagen).
- Inferencia con múltiples draws a temperatura configurable (ejemplos publicados a temperatura 1,0).
- No dispone de capacidades de texto, tool calling, agentes ni razonamiento simbólico: es un modelo de dominio astronómico.

## Casos de uso

- Predicción de espectros a partir de imágenes: dado un objeto con bandas fotométricas (o una imagen RGB), generar un espectro sintético que sirva para priorizar candidatos en campañas de seguimiento espectroscópico con telescopios como DESI o SDSS.
- Imputación de bandas fotométricas faltantes: reconstruir bandas de Legacy Survey o HSC ausentes en un objeto combinando el resto de modalidades disponibles, útil para homogeneizar catálogos multi-survey.
- Estimación de redshifts fotométricos como parte del modelo conjunto: aprovechar los escalares `val/Z_loss` y `gwh_redshift_loss` para generar distribuciones de redshift condicionadas a imagen y espectro.
- Simulación de objetos sintéticos para pruebas de pipelines: generar galaxias sintéticas con imagen, espectro y catálogo coherentes para validar código de reducción de datos o algoritmos de detección sin depender de datos reales.
- Estudio de dinámica de entrenamiento: los 110 checkpoints intermedios permiten analizar cómo evoluciona la pérdida por modalidad y la calidad de generación a lo largo del entrenamiento (por ejemplo, comparando `step050000` con `step080000` antes del cooldown).
- Evaluación comparativa de modelos astronómicos: usar las métricas de validación publicadas (pérdidas por familia de modalidad) como referencia para comparar otras arquitecturas o recetas de entrenamiento.
- Análisis de coherencia multimodal en catálogos: cuantificar la consistencia entre imagen, espectro y escalares de un objeto real midiendo la log-verosimilitud bajo el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor reporta únicamente pérdidas de validación en un panel fijo de 1.024 objetos retenidos (incluyendo 128 slots reservados de HSC) en el paso 100.000:

| Métrica | Valor |
|---|---|
| `val/image_family_loss` | -0,0710 nats/dim |
| `val/galaxies_loss` | -94,7 por token de 48 dims / -1,97 nats/dim |
| `val/legacy_north_r_loss` | -92,7 |
| `val/hsc_r_loss` | -22,1 |
| `val/spectrum_family_loss` | -0,708 nats/dim |
| `val/spectra_loss` (DESI DR1) | -42,6 |
| `val/sdss_spectra_loss` (SDSS DR17) | -72,8 |
| `val/scalar_family_loss` | -4,06 |
| `val/Z_loss` (DESI) | -3,80 |
| `val/sdss_Z_loss` | -3,27 |
| `val/gwh_redshift_loss` | -3,12 |
| `val/photometry_loss` | -3,55 |
| `val/legacy_south_photometry_loss` | -4,20 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bfloat16 pesa ~453 MB, por lo que en fp16/bf16 ocupa menos de 1 GB de VRAM para los pesos; la memoria adicional depende del tamaño de secuencia y de las cachés de los flujos JetFormer, no especificada en la información disponible.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060 12 GB, RTX 4090 24 GB) e incluso en GPUs de 4-8 GB.
- GPU de referencia usada en entrenamiento: A100-40GB (64 unidades en NERSC Perlmutter).
- Opciones de despliegue: la model card solo documenta inferencia mediante el repositorio `UniverseTBD/astroPT3` (script `astro/scripts/generate.py` con `--checkpoint` y `--config-file astropt3-190m.yaml`) y carga con `transformers.AutoModel`, previa instalación del paquete `astropt3`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AstroPTv3 190M (este) | 237,40M totales (188,96M backbone) | No disponible | Pérdidas de validación reportadas, sin benchmarks | CC-BY-SA-4.0 | Hugging Face (`Smith42/astropt3-190m`) |
| AstroPTv3 15M | No disponible | No disponible | Pérdidas publicadas en su model card | No disponible | Hugging Face (`astropt/astropt3-15m`) |
| Otros modelos astronómicos multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa posible en la información disponible es con el peldaño de 15M de la misma escalera AstroPTv3, que el autor referencia como modelo base para comparar los draws de generación. No se dispone de modelos comparables alternativos documentados.

## Limitaciones y advertencias

- Es un modelo de dominio astronómico específico: no está orientado a tareas de texto general, razón por la que no se declaran idiomas soportados ni capacidades conversacionales.
- No se han publicado benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.); las métricas disponibles son pérdidas de validación por modalidad y dependen del panel fijo de 1.024 objetos, por lo que la comparación con otros modelos requiere replicar exactamente ese panel.
- La generación de modalidades continuas es estocástica (los ejemplos usan draws a temperatura 1,0); los resultados pueden variar entre muestras y no equivalen a la media del posterior.
- La licencia CC-BY-SA-4.0 impone atribución y "share-alike": los trabajos derivados deben publicarse bajo la misma licencia, lo que puede ser restrictivo para uso comercial propietario. No se indica si existe cláusula adicional para uso comercial.
- Restricciones de contexto: la longitud máxima de secuencia no está publicada, lo que limita saber cuántos objetos o modalidades pueden procesarse simultáneamente en una única secuencia durante la inferencia.
- Los checkpoints intermedios (`step000001` a `step080000`) son instantáneas a mitad de calendario de aprendizaje y de ruido latente, no ejecuciones convergidas más cortas; su calidad esperada es inferior a la del paso 100.000.
- No se documentan sesgos ni riesgos de alucinación en los datos astronómicos; en este dominio el riesgo equivalente sería generar objetos físicamente no plausibles, algo no evaluado en la model card.
- El repositorio es de autor individual (`Smith42`) y el build de código documentado referencia un commit concreto (`80a4a63`); la reproducibilidad depende de fijar esa revisión y la de `nanotron` (`5499d0a`).

## Enlaces

- Hugging Face: https://huggingface.co/Smith42/astropt3-190m
- Modelo hermano 15M: https://huggingface.co/astropt/astropt3-15m
- Código: https://github.com/UniverseTBD/astroPT3/tree/80a4a63f2a5b63fb39210f9e5e9216ef79061da1
- Repositorio del proyecto: https://github.com/UniverseTBD/astroPT3
- Web del proyecto UniverseTBD: https://universetbd.org
- Discord de UniverseTBD: https://discord.gg/MNEVegvfJq
- Referencia al logo: https://doi.org/10.4000/12m9y
