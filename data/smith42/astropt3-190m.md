# Smith42/astropt3-190m

## Resumen
AstroPTv3 190M es un modelo de observacion a gran escala ("large observation model") para astronomia desarrollado por UniverseTBD y publicado por el usuario Smith42 en Hugging Face. Se trata de un transformer decoder-only de 188,96 M de parametros de backbone (237,40 M en total, incluyendo flujos normalizadores por modalidad) entrenado de forma autorregresiva sobre secuencias intercaladas de imagenes, espectros y valores escalares de catalogo del mismo objeto astronomico.

El modelo cubre 55 modalidades distintas: 12 bandas de imagen calibradas (Legacy Survey North DR11, Legacy Survey South DR10 y HSC PDR3), 1 imagen RGB de visualizacion, 2 tipos de espectros (DESI DR1 y SDSS DR17) y 40 escalares de catalogo procedentes de 7 catalogos. Los tokens continuos se modelan mediante flujos normalizadores JetFormer por modalidad y cabezas de mezcla de gaussianas.

Su relevancia radica en que ofrece un backbone multimodal especificamente disenado para datos astronomicos heterogeneos, con pesos en safetensors (bfloat16) y 110 checkpoints intermedios publicados siguiendo el esquema de Pythia. Es un modelo de investigacion, sin datos publicados de benchmarks estandar de NLP ni de tareas astronomicas aguas abajo, y con muy poca traccion en el Hub (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (estilo AstroPTv3) con flujos normalizadores JetFormer por modalidad y cabezas de mezcla de gaussianas |
| Parametros totales | 237.399.424 (backbone: 188.959.488; flujos JetFormer: 44.740.480; encoders, decoders y embeddings: 3.699.456) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se indica explicitamente; el entrenamiento usa paso global de 512 x 4096 = 2.097.152 tokens por iteracion, pero no se especifica la longitud de secuencia por muestra) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16 safetensors; 453 MB por checkpoint) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje natural; opera sobre datos astronomicos) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (bfloat16), libreria transformers con clases Auto registradas por `astropt3` |

## Arquitectura y entrenamiento
El backbone es un transformer decoder-only de 12 capas con hidden size 768, atencion con grouped-query attention 3:1 (6 cabezas de query y 2 de KV, `head_dim=128`), capa intermedia de 6144 (FFN de 8x) y NoPE cada cuatro capas. Sobre este backbone se anaden flujos normalizadores JetFormer por modalidad (hidden 192, profundidad 4, 8 pasos, 8 cabezas) para modelar tokens continuos de imagen, espectro y escalares, junto con encoders, decoders y embeddings de caja y posicion.

El entrenamiento se realizo durante 100.000 pasos en 64 GPU A100-40GB de NERSC Perlmutter (19,3 horas en un segmento), con paso global de 512 x 4096 = 2.097.152 tokens, acumulando 209,72B tokens brutos, 180,88B tokens no-padding y 45,28B tokens frescos no-padding (81,17M de objetos nuevos). El optimizador es AdamW (beta1=0.9, beta2=0.95, wd=0.1, grad clip 1.0), con LR pico 6e-4, calentamiento lineal de 2.000 pasos, fase constante hasta 80.000 pasos y decaimiento lineal WSD hasta 0 en los ultimos 20.000. La receta de datos es la "Multimodal Universe" de 55 modalidades con doble ancla; se aplica ruido latente con decaimiento de 0.1 a 0.0. La semilla es 42.

No se reporta RLHF ni DPO; el entrenamiento es exclusivamente autorregresivo sobre datos astronomicos intercalados.

## Capacidades
- Modelado generativo autorregresivo de observaciones astronomicas multimodales: imagenes (bandas calibradas y RGB de visualizacion), espectros y escalares de catalogo, intercalados en una misma secuencia.
- Generacion condicional y no condicional de muestras astronomicas mediante el script `generate.py` del repositorio de codigo.
- Modelado probabilistico de tokens continuos mediante flujos normalizadores (JetFormer) y cabezas de mezcla de gaussianas, lo que permite puntuar y muestrear valores reales de imagen, espectro y escalares.
- Integracion con `transformers` a traves de clases Auto registradas por el paquete `astropt3`.
- Acceso a 110 checkpoints intermedios (ramas `step000001` a `step100000`) para estudios de escalado y analisis de dinamica de entrenamiento.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilinguismo en lenguaje natural.

## Casos de uso
- Generacion y aumento sintetico de observaciones astronomicas: el modelo puede muestrear imagenes de bandas, espectros y escalares coherentes entre si para el mismo objeto, util para aumentar catalogos de entrenamiento o producir datos de prueba realistas en pipelines de reduccion de datos.
- Imputacion de modalidades ausentes: dada una imagen y algunos escalares de un objeto, el modelo puede generar la banda o el espectro que falte, util en estudios con cobertura irregular entre Legacy Survey, HSC, DESI y SDSS.
- Estimacion probabilistica de parametros de catalogo: mediante las cabezas de mezcla de gaussianas sobre los 40 escalares, se puede obtener una distribucion (no solo un punto) de magnitudes o redshift fotometrico condicionada al resto de observaciones.
- Modelado conjunto de imagen y espectro en clasificacion astronomica: el backbone puede servir como extractor de representaciones multimodales congelado o ajustado finamente para tareas de clasificacion de galaxias o estrellas, alineando bandas y espectros del mismo objeto.
- Investigacion en escalado de modelos cientificos ("large observation models"): los 110 checkpoints Pythia permiten estudiar curvas de escalado en perdida por modalidad (imagen, espectro, escalar) y comparar con otras rutas del ladder AstroPTv3.
- Simulacion de observaciones para desarrollo de algoritmos: generar pares imagen-espectro-escalares etiquetados de forma coherente para validar pipelines de fotometria, ajuste de redshift o deteccion de fuentes antes de aplicar sobre datos reales.
- Analisis de coherencia entre catalogos: usar las perdidas por modalidad (`val/Z_loss`, `val/photometry_loss`, `val/legacy_south_photometry_loss`) como medida de anomalia para detectar objetos con discrepancias entre Legacy Survey South, DESI y SDSS.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible con metricas estandar (MMLU, HumanEval, GSM8K, etc.), ya que el modelo no es de proposito general. Si se documentan perdidas de validacion sobre un panel fijo de 1.024 objetos reservados:

| Metrica de validacion (step 100.000) | Valor |
|---|---|
| `val/image_family_loss` | -0,0710 nats/dim |
| `val/galaxies_loss` | -94,7 por token de 48 dim (-1,97 nats/dim) |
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

No hay comparativa numerica con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: pesos bfloat16 de 237,40 M de parametros (~453 MB por checkpoint), por lo que la inferencia en precision completa cabe en cualquier GPU consumer moderna con holgura.
- GPU recomendadas: A100-40GB (usadas en entrenamiento, 64 unidades, 19,3 h en un segmento); para inferencia, cualquier GPU con >=2 GB de VRAM; RTX 4090, RTX 3090, A10, A100 o H100 son mas que suficientes.
- Cabe en GPU consumer: si, incluidas GTX 1060 6GB, RTX 3060, RTX 4060 y superiores (dependiendo de la longitud de secuencia y el tamano de batch).
- Opciones de despliegue: libreria `transformers` con el paquete `astropt3` (instalacion desde el repositorio GitHub fijado en el commit `80a4a63`); para muestreo, `astro/scripts/generate.py --checkpoint <dir> --config-file astro/configs/nanotron/astropt3-190m.yaml`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el tamano del repositorio en el Hub es de 52,2 GB, muy superior al peso de un unico checkpoint, debido a los 110 checkpoints intermedios publicados en ramas; conviene descargar solo la revision necesaria con `huggingface_hub.snapshot_download`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AstroPTv3 190M (Smith42/astropt3-190m) | 237,40 M totales (188,96 M backbone) | No disponible | 55 (imagen, espectro, escalares astronomicos) | CC BY-SA 4.0 | Hugging Face, ramas por paso |
| Otros escalones del ladder AstroPTv3 | No disponible en la informacion de esta ficha | No disponible | Receta de 55 modalidades (Multimodal Universe) | No disponible | No disponible en esta ficha |
| Modelos fundacionales astronomicos genericos (p. ej. AstroPT v1/v2) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos suficientes para comparar numericamente con alternativas concretas de la misma categoria.

## Limitaciones y advertencias
- Sesgos: los datos provienen de surveys concretos (Legacy Survey North DR11 y South DR10, HSC PDR3, DESI DR1, SDSS DR17) con sus sesgos de seleccion, cobertura de cielo y profundidad; el modelo heredara estas asimetrias (por ejemplo, sobre-representacion de ciertas regiones o tipos de objeto).
- Riesgo de alucinacion: al ser un modelo generativo sobre tokens continuos, puede producir imagenes, espectros o valores de catalogo plausibles pero fisicamente inconsistentes; no debe usarse como fuente de verdad sin validacion.
- Limitacion de contexto e idioma: no es un modelo de lenguaje natural; no se documentan idiomas ni soporte de texto libre mas alla de los escalares de catalogo.
- Restriccion de licencia: CC BY-SA 4.0 obliga a atribucion y a compartir derivados bajo la misma licencia; para uso comercial conviene revisar la compatibilidad con el producto final.
- Caveats para produccion: no hay benchmarks aguas abajo publicados, el modelo tiene 0 descargas y 0 likes en el Hub en la fecha de consulta, y la instalacion depende de un commit concreto del repositorio `UniverseTBD/astroPT3` (`80a4a63`) y de `nanotron` (`5499d0a`); las dependencias deben fijarse para evitar roturas.
- Los checkpoints anteriores a `step100000` son instantaneas intermedias del mismo horario de aprendizaje, no ejecuciones cortas convergidas; reutilizarlos como modelos independientes dara resultados suboptimos.
- El ID de Hugging Face de la model card (`astropt/astropt3-190m`) difiere del ID del repositorio consultado (`Smith42/astropt3-190m`); verificar cual es el repositorio canonico antes de usarlo en produccion.
- El repo ocupa 52,2 GB por los 110 checkpoints; descargar la rama completa puede ser inviable en entornos con cuota.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Smith42/astropt3-190m
- Codigo (commit fijado): https://github.com/UniverseTBD/astroPT3/tree/80a4a63f2a5b63fb39210f9e5e9216ef79061da1
- Proyecto UniverseTBD: https://universetbd.org
- Discord de UniverseTBD: https://discord.gg/MNEVegvfJq
