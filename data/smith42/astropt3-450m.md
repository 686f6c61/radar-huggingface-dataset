# Smith42/astropt3-450m

## Resumen

AstroPTv3 450M es un modelo multimodal de tipo "large observation model" orientado a astronomia, desarrollado dentro del proyecto abierto UniverseTBD por el autor Smith42. Su objetivo es modelar de forma conjunta observaciones astronomicas heterogeneas de un mismo objeto: imagenes en multiples bandas calibradas, espectros y valores escalares de catalogo, todo intercalado en una unica secuencia autorregresiva procesada por un transformer decoder-only.

La version publicada corresponde al escalon de 450M de la escalera de escalado de AstroPTv3 tras 100.000 pasos de entrenamiento, con 537,59M de parametros totales (453,28M en el backbone) y un contexto no especificado en la informacion disponible. Emplea flujos normalizadores JetFormer por modalidad y cabezas de mezcla de gaussianas para modelar tokens continuos, lo que permite tanto evaluar verosimilitudes como generar muestras condicionales o incondicionales de observaciones.

Es relevante ahora porque publica 110 checkpoints intermedios con calendario Pythia, permite estudiar dinamica de entrenamiento y leyes de escalado en un dominio cientifico concreto, y ofrece una via reproducible (codigo, configuracion y pesos en safetensors bfloat16) para investigación en modelos fundacionales aplicados a astronomia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con flujos normalizadores JetFormer por modalidad y cabezas de mezcla de gaussianas; NoPE cada 4 capas |
| Parametros totales | 537.593.216 (backbone: 453.280.768) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16 safetensors) |
| Idiomas soportados | No disponible |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (bfloat16, 1,03 GB por checkpoint) |

## Arquitectura y entrenamiento

El backbone es un transformer decoder-only de 453,28M de parametros con 16 capas, hidden size 1024, 8 cabezas de consulta y 4 de clave/valor (GQA 2:1, head_dim=128), tamano intermedio 8192 (FFN 8x) y ausencia de codificacion posicional (NoPE) en cada cuarta capa. Sobre el se anaden flujos JetFormer por modalidad (78,86M de parametros, hidden 256, profundidad 4, 8 pasos, 8 cabezas) y codificadores, decodificadores y embeddings de caja y posicion (5,46M). El modelo procesa 55 modalidades: 12 bandas de imagen calibradas (Legacy Survey North DR11, Legacy Survey South DR10 y HSC PDR3, parches 8x8 sobre 96x96), 1 RGB de visualizacion (galaxies-with-hats, parches 4x4x3), 2 espectros (DESI DR1 y SDSS DR17, parches de 64 bins) y 40 escalares de catalogo procedentes de 7 catalogos.

El entrenamiento cubre 100.000 pasos (34,6 horas en cuatro segmentos sobre 64 A100-40GB en NERSC Perlmutter) con batch global de 512x4096 = 2.097.152 tokens por paso. Se procesaron 209,72B de tokens brutos, 185,18B de tokens sin padding y 46,55B de tokens frescos sin padding (83,53M de objetos frescos), con empaquetado al 88,30% y eco 4x. El optimizador es AdamW (beta1=0,9, beta2=0,95, weight decay 0,1, grad clip 1,0), con LR pico 2e-4, 2k pasos de warmup lineal, fase constante hasta 80k y decaimiento lineal WSD en los ultimos 20k pasos; semilla 42 y ruido latente de 0,1 a 0,0. Se publican 110 checkpoints con calendario Pythia como ramas con nombre de paso.

## Capacidades

- Modelado autorregresivo multimodal de observaciones astronomicas: imagenes multibanda, RGB, espectros y escalares de catalogo de forma conjunta.
- Evaluacion de verosimilitud por modalidad y por familia (imagen, espectro, escalar).
- Generacion de muestras condicionales e incondicionales mediante los scripts del repositorio.
- Modelado de tokens continuos con flujos JetFormer y cabezas gaussianas, en lugar de discretizacion clasica.
- Soporte de procesamiento de 55 modalidades distintas con embeddings especificos por modalidad.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni lenguajes naturales.
- No se documentan capacidades de vision generalista, audio ni thinking mode.

## Casos de uso

- Modelado de poblaciones galacticas: usar el modelo para estimar densidades y verosimilitudes conjuntas de imagenes y fotometria, y comparar objetos reales frente a distribuciones aprendidas en estudios morfologicos.
- Generacion sintetica de galaxias condicionada por redshift o fotometria: muestrear objetos plausibles con los scripts de generacion para aumentar catalogos de entrenamiento de clasificadores.
- Inferencia de propiedades faltantes: dada la imagen y parte de los escalares de catalogo, computar la verosimilitud de valores candidatos de redshift, color o magnitud para proponer estimaciones.
- Deteccion de anomalias observacionales: puntuar objetos con baja verosimilitud conjunta para priorizar revision humana de candidatos raros o datos corruptos.
- Estudio de leyes de escalado en ciencia: aprovechar los 110 checkpoints intermedios para medir curvas de perdida por modalidad a lo largo del entrenamiento.
- Investigacion sobre modelos fundacionales multimodales: usar el modelo como referencia reproducible de arquitectura JetFormer aplicada a datos cientificos continuos.
- Simulacion y calibracion de pipelines: generar observaciones sinteticas con ruido controlado (pre_flow_noise_max=0,20 en RGB) para probar pipelines de reduccion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card ofrece unicamente una instantanea de validacion en un panel fijo de 1.024 objetos reservados (incluidos 128 huecos de HSC):

| Metrica | Valor |
|---|---|
| val/image_family_loss | -0,0704 nats/dim |
| val/galaxies_loss | -93,5 por token de 48 dim (-1,95 nats/dim) |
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

## Requisitos de hardware

- VRAM estimada para inferencia: con 537,59M de parametros en bfloat16 los pesos ocupan aproximadamente 1,03 GB; sumando codificadores, decodificadores y buffers de activaciones, el modelo cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM (RTX 3060, RTX 4090, A100, H100) es suficiente; el entrenamiento original se realizo en A100-40GB.
- Compatible con GPU consumer: si, en tarjetas de gama media y alta con 8 GB o mas.
- Opciones de despliegue: carga mediante transformers con el paquete astropt3 (AutoModel.from_pretrained); para generacion, los scripts de astro/scripts/generate.py. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AstroPTv3 450M | 537,59M | No disponible | 55 (imagen, espectro, escalares) | cc-by-sa-4.0 | Hugging Face y GitHub UniverseTBD |
| Otros AstroPTv3 (escalones de la escalera) | No disponible | No disponible | 55 | cc-by-sa-4.0 | No disponible |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen en la informacion proporcionada modelos comparables de la misma categoria (modelos fundacionales multimodales para astronomia con esta combinacion de modalidades).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento con 4x de eco y empaquetado al 88,30% puede infravalorar objetos raros.
- Riesgo de alucinacion: al ser un modelo generativo, las muestras condicionales o incondicionales pueden producir objetos plausibles pero no reales; no debe usarse como catalogo de objetos reales.
- Limitaciones de contexto e idioma: la longitud de contexto no esta especificada; no hay soporte de lenguaje natural ni idiomas documentados.
- Licencia cc-by-sa-4.0: uso comercial permitido con atribucion y obligacion de compartir derivados bajo la misma licencia; revisar condiciones de "share-alike" en productos derivados.
- Uso en produccion: el modelo no tiene contribuciones ni descargas publicas en el Hub al momento de la ficha; los checkpoints intermedios son instantaneas a mitad de calendario, no versiones convergidas mas cortas.
- El modelo depende de codigo externo (astropt3 en GitHub, rama concreta 6b115d7) para carga y generacion; no se garantiza compatibilidad con pipelines genericos de transformers sin ese paquete.
- Rendimiento solo validado en el panel de 1.024 objetos; no hay benchmarks estandar comparables.

## Enlaces

- Hugging Face: https://huggingface.co/Smith42/astropt3-450m
- Codigo: https://github.com/UniverseTBD/astroPT3/tree/6b115d74201bd5f8c5ba998989c789f00caea032
- Proyecto UniverseTBD: https://universetbd.org
- Discord: https://discord.gg/MNEVegvfJq
- Paper: no disponible
- Demo: no disponible
