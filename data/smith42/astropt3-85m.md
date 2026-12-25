# Smith42/astropt3-85m

## Resumen

AstroPTv3 85M (step 100k) es un modelo de "observacion a gran escala" para astronomia, desarrollado por Smith42 en el marco del proyecto abierto UniverseTBD. Es un transformer decoder-only entrenado de forma autorregresiva sobre secuencias intercaladas de imagenes, espectros y valores escalares de catalogo pertenecientes al mismo objeto astronomico, lo que le permite modelar conjuntamente 55 modalidades distintas.

El backbone tiene 85,08 M de parametros (12 capas, hidden size 512, GQA 2:1) y el modelo completo alcanza 107,51 M al incluir los flujos normalizadores JetFormer por modalidad y los encoders, decoders y embeddings de posicion y caja. Se trata del escalon de 85 M de la escalera de scaling de AstroPTv3, entrenado durante 100.000 pasos sobre 209,72B tokens brutos (180,86B no-padding, 45,28B frescos) en 32 A100-40GB de NERSC Perlmutter.

Su relevancia radica en que propone un enfoque generativo y multimodal para datos astronomicos heterogeneos (bandas fotometricas calibradas, espectros y catalogos), con pesos publicados en safetensors bf16 y 110 checkpoints intermedios bajo el calendario Pythia. El modelo no esta pensado para texto general, sino como base para tareas de inferencia y generacion sobre observaciones astronomicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autorregresivo multimodal con flujos normalizadores JetFormer por modalidad y cabezas de mezcla de gaussianas |
| Parametros totales | 107,51 M (107.509.120), de los cuales 85,08 M corresponden al backbone |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | safetensors (bfloat16, ~205 MB por checkpoint) |

## Arquitectura y entrenamiento

El backbone es un transformer decoder-only de 12 capas con hidden size 512, 4 cabezas de query y 2 de key/value (GQA 2:1, head_dim=128) y FFN de tamano intermedio 4096 (8x). Cada cuarta capa usa NoPE (sin positional encoding). Las modalidades continuas se modelan mediante flujos normalizadores JetFormer (20,23 M de parametros: hidden 128, profundidad 4, 8 pasos, 8 cabezas) y cabezas de mezcla de gaussianas, junto con encoders, decoders y embeddings de caja y posicion (2,20 M).

El modelo cubre 55 modalidades: 12 bandas de imagen calibradas (Legacy Survey North DR11 con g,r,z; Legacy Survey South DR10 con g,r,i,z; HSC PDR3 con g,r,i,z,y; parches 8x8 sobre 96x96 con peso de anclaje 2:3 Norte:Sur), 1 RGB de visualizacion (`galaxies-with-hats`, parches 4x4x3 sobre 96x96 con orientacion alineada al FITS y `pre_flow_noise_max=0.20`), 2 espectros (DESI DR1 y SDSS DR17, parches de 64 bins) y 40 escalares de catalogo procedentes de 7 catalogos (`min_catalogs=3`).

El entrenamiento duro 100.000 pasos en 27,1 h sobre 32 A100-40GB con batch global 512 x 4096 = 2.097.152 tokens/paso y 45,28B tokens frescos no-padding (81,17 M objetos frescos). Se uso AdamW (beta1=0,9, beta2=0,95, weight decay 0,1, grad clip 1,0) con LR pico 6e-4, warmup lineal de 2k pasos, fase constante hasta 80k y decaimiento lineal WSD en los 20k finales hasta 0,0, semilla 42 y ruido latente descendente de 0,1 a 0,0.

## Capacidades

- Modelado autorregresivo multimodal de observaciones astronomicas: imagenes multibanda, RGB de visualizacion, espectros y escalares de catalogo.
- Generacion condicional y no condicional de muestras de las 55 modalidades mediante `astro/scripts/generate.py`.
- Modelado de densidades continuas con flujos normalizadores JetFormer y cabezas de mezcla de gaussianas.
- Prediccion y generacion de valores de catalogo (fotometria, redshift `Z`, `gwh_redshift`, entre otros) condicionados al resto de modalidades del objeto.
- Alineacion multimodal de imagen, espectro y catalogo del mismo objeto astronomico gracias al entrenamiento sobre secuencias intercaladas.
- No se documentan capacidades de generacion de texto, razonamiento linguistico, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Generacion sintetica de galaxias multibanda: muestrear imagenes en bandas `g,r,z` o `g,r,i,z,y` condicionadas a un redshift o a un espectro, util para augmentar datasets de entrenamiento de clasificadores astronomicos.
- Imputacion de modalidades faltantes: dado un objeto con espectro DESI y fotometria parcial, predecir las bandas HSC o Legacy Survey no observadas y completar el cubo de datos antes de analisis posteriores.
- Estimacion de redshift fotometrico generativa: usar la probabilidad conjunta sobre escalares `Z`, `gwh_redshift` y fotometria para producir distribuciones de redshift en lugar de una unica estimacion puntual.
- Deteccion de anomalias en catalogos: evaluar la log-verosimilitud de un objeto bajo el modelo; objetos con perdida anomala en `val/photometry_loss` o `val/spectra_loss` pueden priorizarse para inspeccion humana.
- Simulacion de espectros SDSS/DESI: generar espectros de 64 bins condicionados a color y redshift para probar pipelines de reduccion o para estudiar sesgos de seleccion.
- Estudio de scaling en astronomia: aprovechar los 110 checkpoints intermedios del calendario Pythia para analizar la evolucion de las perdidas por familia de modalidad durante el entrenamiento.
- Prototipado de modelos de observacion: servir de backbone preentrenado de 85 M para fine-tuning en tareas especificas de astronomia con recursos limitados (un solo A100 o varias GPU de consumo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor reporta unicamente perdidas de validacion sobre un panel fijo de 1.024 objetos held-out (incluyendo 128 slots HSC reservados):

| Metrica | Valor |
|---|---|
| `val/image_family_loss` | -0,0566 nats/dim |
| `val/galaxies_loss` | -91,4 por token de 48 dim / -1,90 nats/dim |
| `val/legacy_north_r_loss` | -89,0 |
| `val/hsc_r_loss` | -22,0 |
| `val/spectrum_family_loss` | -0,706 nats/dim |
| `val/spectra_loss` (DESI DR1) | -42,5 |
| `val/sdss_spectra_loss` (SDSS DR17) | -72,2 |
| `val/scalar_family_loss` | -3,91 |
| `val/Z_loss` (DESI) | -2,73 |
| `val/sdss_Z_loss` | -2,93 |
| `val/gwh_redshift_loss` | -3,17 |
| `val/photometry_loss` | -3,36 |
| `val/legacy_south_photometry_loss` | -4,07 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bfloat16 ocupa ~205 MB, por lo que la inferencia cabe con holgura en cualquier GPU con 2-4 GB de VRAM libre.
- GPU recomendadas: el entrenamiento se realizo en 32 A100-40GB; para inferencia basta una A100, H100, L40S, A10 o incluso una RTX 4090, RTX 3090 o RTX 4080.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con al menos 2 GB de VRAM utilizable, dado el tamano de 107,51 M de parametros.
- Opciones de despliegue: el modelo requiere la libreria `astropt3` instalada desde `git+https://github.com/UniverseTBD/astroPT3.git@80a4a63f2a5b63fb39210f9e5e9216ef79061da1#subdirectory=astro` que registra las clases Auto de transformers. La generacion se ejecuta con `astro/scripts/generate.py --checkpoint <dir> --config-file astro/configs/nanotron/astropt3-85m.yaml`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: el repositorio completo ocupa 11,6 GB debido a los 110 checkpoints intermedios publicados como ramas; un unico checkpoint pesa ~205 MB.

## Comparativa con modelos similares

No disponible. No existe en la informacion proporcionada una comparacion con otros modelos de observacion astronomica multimodal de tamano comparable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AstroPTv3 85M (step 100k) | 107,51 M totales / 85,08 M backbone | no disponible | Perdidas de validacion por familia de modalidad (ver tabla anterior) | CC-BY-SA 4.0 | Hugging Face, 110 checkpoints |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento usa pesos de anclaje 2:3 Norte:Sur y una mezcla especifica de 7 catalogos, lo que puede infrarrepresentar regiones del cielo o tipos de objeto poco presentes en Legacy Survey, HSC, DESI y SDSS.
- Riesgo de alucinacion: como modelo generativo autorregresivo sobre datos continuos, puede producir imagenes o espectros plausibles pero no observados, por lo que no debe usarse como sustituto de mediciones reales.
- Limitaciones de idioma: no disponible; el modelo no esta orientado a texto natural.
- Longitud de contexto: no documentada en la informacion disponible, lo que limita saber cuantos objetos o modalidades pueden intercalarse en una misma secuencia.
- Restricciones de licencia: la CC-BY-SA 4.0 exige atribucion y que las obras derivadas se distribuyan con la misma licencia, lo que puede afectar a productos comerciales que no deseen licenciar bajo ShareAlike.
- Caveats para produccion: los checkpoints intermedios de las ramas Pythia son instantaneas a mitad del calendario (warmup de 2k, constante hasta 80k, decaimiento 80k-100k) y no ejecuciones convergidas mas cortas; `main` equivale a `step100000`. La mayoria de checkpoints no han sido evaluados individualmente.
- El uso requiere instalar codigo de terceros desde un commit concreto del repositorio `UniverseTBD/astroPT3`, y la libreria `astropt3` registra clases Auto personalizadas; esto anade superficie de mantenimiento y reproducibilidad frente a un modelo estandar de transformers.
- Las metricas publicadas son perdidas de validacion en nats/dim, no metricas de tarea; no hay evidencia de rendimiento en tareas astronomicas downstream en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Smith42/astropt3-85m
- Repositorio de codigo: https://github.com/UniverseTBD/astroPT3/tree/80a4a63f2a5b63fb39210f9e5e9216ef79061da1
- Repositorio `nanotron` (dependencia, commit `5499d0a`): https://github.com/huggingface/nanotron
- Logs W&B segmento 1 (0 a 10k): https://forge.coreweave.com/wandb/smith42/astropt3/runs/ykq2v809
- Logs W&B segmento 2 (10k a 100k): https://forge.coreweave.com/wandb/smith42/astropt3/runs/firi47ki
- Muestras del paso 100k en W&B: https://forge.coreweave.com/wandb/smith42/astropt3/runs/4cb170ix
- Proyecto UniverseTBD: https://universetbd.org
- Discord UniverseTBD: https://discord.gg/MNEVegvfJq
