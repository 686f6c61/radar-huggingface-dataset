# Smith42/astropt3-1b

## Resumen

AstroPTv3 1B es un modelo multimodal de tipo "large observation model" para astronomía, desarrollado en el marco del proyecto abierto UniverseTBD (publicado en el Hub bajo la cuenta Smith42). Se trata de un transformer decoder-only entrenado de forma autorregresiva sobre secuencias intercaladas de imágenes, espectros y valores escalares de catálogo pertenecientes al mismo objeto astronómico. Los tokens continuos se modelan mediante flujos normalizadores JetFormer por modalidad y cabezas de mezcla de gaussianas.

Esta versión es el escalón de 1B de la escalera de escalado AstroPTv3 a 100.000 pasos, con 1,19B parámetros totales (1,01B en el backbone) y entrenamiento sobre 46,42B tokens frescos no de relleno en 55 modalidades del recetario Multimodal Universe con doble anclaje. Su relevancia radica en que propone un enfoque fundacional y multimodal para datos astronómicos heterogéneos, en lugar de modelos especializados por tarea.

El repositorio incorpora 110 checkpoints intermedios con calendario Pythia, lo que permite estudiar la dinámica de entrenamiento y reutilizar snapshots concretos. No obstante, el modelo está orientado a investigación astronómica y no a despliegues de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con flujos normalizadores JetFormer por modalidad y cabezas de mezcla de gaussianas |
| Parámetros totales | 1.192.723.840 (1,19B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (batch global de 512 × 4096 = 2.097.152 tokens por paso; contexto por secuencia no especificado) |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | No disponible (modelo orientado a datos astronómicos, no a texto natural) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (bfloat16, 2,39 GB por checkpoint) |

## Arquitectura y entrenamiento

El backbone tiene 1.007.076.864 parámetros: 16 capas, dimensión oculta 1536, 12 cabezas de consulta y 4 de clave/valor (GQA 3:1, `head_dim=128`), tamaño intermedio 12288 (FFN 8×) y NoPE cada cuarta capa. A esto se suman 175.298.944 parámetros en los flujos JetFormer por modalidad (dimensión oculta 384, profundidad 4, 8 pasos, 8 cabezas) y 10.348.032 en codificadores, decodificadores y embeddings de caja y posición. El modelo cubre 55 modalidades: 12 bandas de imagen calibradas (Legacy Survey North DR11 con g, r, z; Legacy Survey South DR10 con g, r, i, z; HSC PDR3 con g, r, i, z, y), 1 RGB de visualización (`galaxies-with-hats`), 2 espectros (DESI DR1 y SDSS DR17, parches de 64 bins) y 40 escalares de catálogo de 7 catálogos.

El entrenamiento se realizó durante 100.000 pasos (41,9 horas en dos segmentos sobre 128× A100-40GB, con `dp=64, tp=2, pp=1` en NERSC Perlmutter), con batch global de 2.097.152 tokens por paso. Se procesaron 46,42B tokens frescos no de relleno (83,20M objetos nuevos) y 185,16B tokens no de relleno con empaquetado del 88,29% y eco 4×; en bruto con relleno, 209,72B tokens. El optimizador fue AdamW (β₁=0,9, β₂=0,95, wd=0,1, recorte de gradiente 1,0), con LR pico de 2e-4, calentamiento lineal de 2k pasos, fase constante hasta 80k y decaimiento lineal WSD en los últimos 20k pasos hasta 0,0, semilla 42 y ruido latente de 0,1 a 0,0.

## Capacidades

- Modelado generativo autorregresivo de observaciones astronómicas multimodales: imágenes en 12 bandas calibradas, RGB de visualización, espectros y escalares de catálogo.
- Generación condicional y no condicional de muestras (según la model card, mediante `astro/scripts/generate.py`).
- Modelado conjunto de modalidades de un mismo objeto astronómico mediante secuencias intercaladas.
- Representación de tokens continuos con flujos normalizadores JetFormer y cabezas de mezcla de gaussianas.
- Capacidad de continuar el entrenamiento o evaluar snapshots intermedios gracias a los 110 checkpoints publicados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión generalista, audio ni diálogo en lenguaje natural.

## Casos de uso

- Generación de observaciones sintéticas: muestrear imágenes, espectros y escalares condicionados por modalidad para aumentar catálogos de entrenamiento o probar pipelines de reducción de datos.
- Imputación de modalidades faltantes: dado un objeto con espectro DESI DR1 y fotometría Legacy Survey, generar la banda HSC ausente como distribución predictiva.
- Detección de anomalías astronómicas: comparar la verosimilitud de una observación real bajo el modelo con la de muestras generadas para señalar objetos atípicos.
- Estudio de dinámica de entrenamiento: usar los checkpoints Pythia (`step000001` a `step100000`) para analizar cómo emergen representaciones de espectros y fotometría a lo largo del entrenamiento.
- Evaluación de recetas de datos multimodales: comparar pérdidas por familia (`val/image_family_loss`, `val/spectrum_family_loss`, `val/scalar_family_loss`) en el panel fijo de 1.024 objetos retenidos.
- Investigación de modelos fundacionales en astronomía: servir como línea base de 1B en la escalera AstroPTv3 para comparar con escalones mayores o con recetas alternativas.
- Extracción de representaciones para tareas posteriores: usar el backbone como codificador de objetos astronómicos en clasificación de galaxias o estimación de redshifts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye pérdidas de validación en el panel fijo de 1.024 objetos retenidos (paso 100.000):

| Métrica de validación | Valor |
|---|---|
| `val/image_family_loss` | -0,0800 nats/dim |
| `val/galaxies_loss` | -94,9 por token de 48 dim / -1,98 nats/dim |
| `val/legacy_north_r_loss` | -96,4 |
| `val/hsc_r_loss` | -22,2 |
| `val/spectrum_family_loss` | -0,709 nats/dim |
| `val/spectra_loss` (DESI DR1) | -42,6 |
| `val/sdss_spectra_loss` (SDSS DR17) | -73,2 |
| `val/scalar_family_loss` | -4,04 |
| `val/Z_loss` (DESI) | -2,79 |
| `val/sdss_Z_loss` | -3,11 |
| `val/gwh_redshift_loss` | -3,07 |
| `val/photometry_loss` | -3,55 |
| `val/legacy_south_photometry_loss` | -4,28 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan 2,39 GB; con activaciones y caché de claves/valores, se estima un rango de 4-6 GB en GPU para secuencias moderadas (estimación propia, no publicada).
- GPU recomendadas: el entrenamiento se realizó en 128× A100-40GB; para inferencia, A100, H100 o L40S son adecuadas si se generan lotes grandes de muestras.
- Compatibilidad con GPU de consumo: el checkpoint en bfloat16 cabe en RTX 4090 (24 GB), RTX 3090 (24 GB) y, con cuantización, incluso en GPUs de 8-12 GB; no se documentan formatos cuantizados oficiales.
- Opciones de despliegue: el modelo se carga con `transformers` (`AutoModel`) tras instalar el paquete `astropt3` desde el repositorio `UniverseTBD/astroPT3` en el commit `6b115d7`; la generación se realiza con `astro/scripts/generate.py --checkpoint <dir> --config-file astro/configs/nanotron/astropt3-1b.yaml`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|
| AstroPTv3 1B | 1,19B | 55 (imagen multibanda, RGB, espectros, escalares) | CC-BY-SA-4.0 | Hugging Face (Smith42/astropt3-1b), 110 checkpoints |
| AstroPTv3 (otros escalones) | No disponible en la información proporcionada | 55 (misma receta) | CC-BY-SA-4.0 | No disponible en la información proporcionada |
| Alternativas astronómicas multimodales | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables con métricas publicadas para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo orientado a datos astronómicos: no está entrenado para diálogo, texto natural ni tareas generales de NLP; no debe usarse como modelo de lenguaje.
- Sesgos de los catálogos de entrenamiento: la receta da más peso a Legacy Survey North que a South (2:3 en las 12 bandas calibradas) y depende de la cobertura de DESI DR1 y SDSS DR17, lo que sesga hacia los objetos y cielos presentes en esos sondeos.
- Riesgo de alucinación en observaciones generadas: las muestras condicionales pueden producir objetos o espectros que no corresponden a distribuciones astrofísicas reales; se requiere validación física.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución, pero obliga a compartir obras derivadas bajo la misma licencia, lo que puede condicionar productos cerrados.
- Idioma: los idiomas soportados no están disponibles; el modelo no procesa lenguaje natural de forma documentada.
- Contexto: la longitud de contexto por secuencia no se especifica; el batch global de entrenamiento no debe interpretarse como ventana de contexto.
- Advertencia de reproducibilidad: los checkpoints intermedios son instantáneas a mitad del calendario (el LR y el ruido latente se aplican sobre los 100k pasos completos), no ejecuciones convergidas más cortas.
- Dependencia de código no estándar: la carga requiere instalar el paquete `astropt3` desde el commit fijado `6b115d7` y `nanotron` en `e124883`.

## Enlaces

- Hugging Face: https://huggingface.co/Smith42/astropt3-1b
- Repositorio de código (commit fijado): https://github.com/UniverseTBD/astroPT3/tree/6b115d74201bd5f8c5ba998989c789f00caea032
- Sitio del proyecto UniverseTBD: https://universetbd.org
- Discord de UniverseTBD: https://discord.gg/MNEVegvfJq
