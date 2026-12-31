# Smith42/astropt3-450m

## Resumen

AstroPTv3 450M es un modelo multimodal de tipo "large observation model" para astronomía, desarrollado por el proyecto UniverseTBD (publicado en el Hub por Smith42). Es un transformer decoder-only entrenado de forma autorregresiva sobre secuencias intercaladas de imágenes, espectros y valores escalares de catálogo correspondientes al mismo objeto astronómico, cubriendo 55 modalidades distintas.

El modelo pertenece al peldaño de 450M de la escalera de escalado AstroPTv3 y se ha entrenado durante 100.000 pasos (46,55B de tokens frescos no de padding sobre 209,72B de tokens brutos). Su relevancia radica en que unifica observaciones heterogéneas (bandas fotométricas calibradas, RGB de visualización, espectros DESI y SDSS, y 40 escalares de catálogo) en un único espacio autorregresivo, lo que permite tareas de generación condicional cruzada como predecir espectros a partir de imágenes o imágenes a partir de espectros en modo zero-shot.

El backbone tiene 453,28M de parámetros y el total asciende a 537,59M al incluir los flujos normalizadores JetFormer por modalidad y los codificadores/decodificadores de modalidad. Se distribuye en safetensors bfloat16 (1,03 GB por checkpoint) bajo licencia CC-BY-SA-4.0, con 110 checkpoints intermedios publicados en ramas con el calendario Pythia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con flujos normalizadores JetFormer por modalidad y cabezas de mezcla gaussiana |
| Parámetros totales | 537.593.216 (453.280.768 en el backbone + 78.855.552 en flujos JetFormer + 5.456.896 en codificadores/decodificadores y embeddings) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoints publicados en bfloat16) |
| Idiomas soportados | No disponible (modelo multimodal astronómico, no orientado a texto natural) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (bfloat16, 1,03 GB por checkpoint) |

Detalles adicionales del backbone: 16 capas, hidden size 1024, 8 cabezas de query y 4 de KV (GQA 2:1, head_dim=128), intermediate size 8192 (FFN 8x) y NoPE cada 4 capas. Los flujos JetFormer tienen hidden 256, profundidad 4, 8 pasos y 8 cabezas.

## Arquitectura y entrenamiento

AstroPTv3 es un transformer decoder-only que modela autorregresivamente secuencias intercaladas de tokens de imagen, espectro y escalares de catálogo del mismo objeto. Los tokens continuos se modelan mediante flujos normalizadores JetFormer específicos por modalidad y cabezas de mezcla gaussiana, lo que permite representar distribuciones continuas sin discretización. El backbone emplea GQA 2:1 y prescinde de codificación posicional (NoPE) en una de cada cuatro capas.

Las 55 modalidades incluyen 12 bandas de imagen calibradas (Legacy Survey North DR11 con g,r,z; Legacy Survey South DR10 con g,r,i,z; HSC PDR3 con g,r,i,z,y; parches de 8x8 sobre 96x96), 1 RGB de visualización (galaxies-with-hats, parches 4x4x3 sobre 96x96 con orientación alineada a FITS y pre_flow_noise_max=0.20), 2 espectros (DESI DR1 y SDSS DR17, parches de 64 bins) y 40 escalares de catálogo procedentes de 7 catálogos (min_catalogs=3).

El entrenamiento se realizó en 64 A100-40GB de NERSC Perlmutter durante 34,6 horas en cuatro segmentos, con batch global de 512 x 4096 = 2.097.152 tokens por paso, 88,30% de packing y 4x echo. Se usó AdamW (beta1=0,9, beta2=0,95, wd=0,1, grad clip 1,0), LR pico 2e-4 con 2k de warmup lineal, fase constante hasta 80k y decaimiento lineal WSD de 20k hasta 0, semilla 42 y ruido latente de 0,1 a 0,0. No se reporta RLHF ni DPO; el paradigma es de preentrenamiento autorregresivo puro.

## Capacidades

- Generación condicional cruzada entre modalidades: predicción de imágenes RGB y banda r a partir de espectros, y predicción de espectros a partir de imágenes en modo zero-shot.
- Generación incondicional de muestras astronómicas (imágenes, espectros y escalares) mediante el script de generación del repositorio.
- Modelado de 55 modalidades simultáneas: fotometría multibanda, RGB, espectros y 40 escalares de catálogo.
- Modelado generativo continuo con flujos normalizadores JetFormer y cabezas de mezcla gaussiana.
- Muestreo con temperatura configurable (los ejemplos de la model card usan temperatura 1,0 con cuatro draws).
- No se documentan capacidades de tool calling, function calling, agentes, texto natural multilingüe, visión general ni modo thinking.
- Disponibilidad de 110 checkpoints intermedios con calendario Pythia para análisis de dinámica de entrenamiento.

## Casos de uso

- Predicción de espectros a partir de imagen: dado un objeto con imagen multibanda, el modelo genera un espectro plausible (DESI/SDSS) en modo zero-shot, útil para priorizar candidatos antes de asignar tiempo de telescopio.
- Predicción de imagen a partir de espectro: con un espectro observado, generar RGB y banda r condicionales para estimar apariencia morfológica y facilitar identificación visual.
- Generación de galaxias sintéticas para aumento de datos: muestrear imágenes, espectros y parámetros de catálogo coherentes entre sí para entrenar pipelines de detección y clasificación.
- Rellenado de modalidades faltantes (imputación): completar bandas fotométricas o escalares ausentes en catálogos reales aprovechando las correlaciones aprendidas entre las 55 modalidades.
- Detección de anomalías y objetos raros: comparar la verosimilitud de objetos reales bajo el modelo para señalar combinaciones fotometría-espectro atípicas.
- Validación y control de calidad de catálogos: usar las pérdidas por modalidad (imagen, espectro, escalares) como métrica de coherencia interna de objetos en sondeos astronómicos.
- Estudios de dinámica de entrenamiento: los 110 checkpoints intermedios permiten investigar cómo emergen las capacidades generativas a lo largo del calendario de LR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. La model card reporta únicamente métricas de validación sobre un panel fijo de 1.024 objetos held-out en el paso 100.000:

| Métrica | Valor |
|---|---|
| val/image_family_loss | -0,0704 nats/dim |
| val/galaxies_loss | -93,5 por token de 48 dims / -1,95 nats/dim |
| val/legacy_north_r_loss | -93,0 |
| val/hsc_r_loss | -22,2 |
| val/spectrum_family_loss | -0,712 nats/dim |
| val/spectra_loss (DESI DR1) | -42,7 |
| val/sdss_spectra_loss (SDSS DR17) | -74,5 |
| val/scalar_family_loss | -4,07 |
| val/Z_loss (DESI) | -3,77 |
| val/sdss_Z_loss | -3,23 |
| val/gwh_redshift_loss | -3,20 |
| val/photometry_loss | -3,45 |
| val/legacy_south_photometry_loss | -4,24 |

No hay comparativa numérica con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 537,59M de parámetros totales, en bfloat16 (2 bytes/parámetro) los pesos ocupan ~1,03 GB, y en float32 ~2,15 GB, más memoria para latentes y activaciones (las imágenes son de 96x96 y los espectros de 64 bins, por lo que el coste de activaciones es moderado).
- GPU recomendadas: no se especifican; el entrenamiento usó 64 A100-40GB. Para inferencia, por el tamaño reducido, no debería requerir GPU de centro de datos.
- Cabe en GPU consumer: previsiblemente sí (el checkpoint bfloat16 es de 1,03 GB), aunque la model card no lo confirma.
- Opciones de despliegue: el modelo se carga con transformers (`AutoModel.from_pretrained` tras instalar el paquete astropt3) y la generación se realiza con `astro/scripts/generate.py --checkpoint <dir> --config-file astro/configs/nanotron/astropt3-450m.yaml` del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables en la información proporcionada, salvo el propio 15M de la misma familia mencionado en la model card.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AstroPTv3 450M | 537,59M totales (453,28M backbone) | No disponible | Pérdidas de validación del paso 100k (ver tabla anterior) | CC-BY-SA-4.0 | Hugging Face (Smith42/astropt3-450m) |
| AstroPTv3 15M | No disponible | No disponible | No disponible | No disponible | Hugging Face (astropt/astropt3-15m) |
| Otros modelos astronómicos multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo de alucinación: al ser un modelo generativo autorregresivo, las imágenes y espectros sintetizados pueden ser plausibles pero físicamente inconsistentes; no debe usarse como sustituto de observaciones reales.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribución y compartir las obras derivadas bajo la misma licencia; conviene revisar implicaciones en productos derivados.
- El modelo no está orientado a texto natural; la fila de idiomas figura como "no disponible" y no debe asumirse soporte multilingüe.
- La longitud de contexto no está documentada, lo que dificulta dimensionar secuencias largas de observaciones.
- El checkpoint principal es el paso 100.000; los checkpoints intermedios son instantáneas a mitad de calendario, no ejecuciones convergidas más cortas, y no deben usarse como equivalentes de menor coste.
- El repo ocupa 118,3 GB debido a los 110 checkpoints; descargar la rama `main` implica el tamaño del checkpoint individual (1,03 GB), pero un snapshot completo es inviable en disco doméstico.
- No se documentan sesgos concretos, pero el entrenamiento se limita a catálogos y sondeos específicos (Legacy Survey, HSC, DESI, SDSS), por lo que el dominio fuera de esas distribuciones es incierto.
- Las métricas reportadas son pérdidas nats/dim sobre un panel de 1.024 objetos; no hay benchmarks estandarizados que permitan comparación directa con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Smith42/astropt3-450m
- Modelo de 15M de la misma familia: https://huggingface.co/astropt/astropt3-15m
- Código (UniverseTBD/astroPT3, commit 6b115d7): https://github.com/UniverseTBD/astroPT3/tree/6b115d74201bd5f8c5ba998989c789f00caea032
- Proyecto UniverseTBD: https://universetbd.org
- Discord de UniverseTBD: https://discord.gg/MNEVegvfJq
- Referencia sobre el logo ("deep lore"): https://doi.org/10.4000/12m9y
