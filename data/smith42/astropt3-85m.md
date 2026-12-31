# Smith42/astropt3-85m

## Resumen

AstroPTv3 85M es un modelo multimodal de tipo "large observation model" especializado en astronomía, desarrollado por el proyecto abierto UniverseTBD (la ficha de Hugging Face está publicada bajo la cuenta Smith42). Es un transformer decoder-only que se entrena de forma autorregresiva sobre secuencias intercaladas de imágenes, espectros y valores escalares de catálogo procedentes del mismo objeto astronómico, y que modela los tokens continuos mediante flujos normalizadores JetFormer por modalidad con cabezas de mezcla gaussiana.

El checkpoint publicado corresponde al peldaño de 85M de la escalera de escalado de AstroPTv3, entrenado durante 100.000 pasos sobre la receta de 55 modalidades de Multimodal Universe (12 bandas de imagen calibradas, RGB de visualización, 2 columnas espectrales y 40 escalares de catálogo). El entrenamiento consumió 209,72B tokens brutos (180,86B no de relleno, 45,28B frescos no de relleno) en 27,1 horas sobre 32 A100-40GB.

Su relevancia radica en que permite generación condicional cruzada entre modalidades (predecir espectros a partir de imágenes o imágenes a partir de espectros) sin ajuste adicional, algo poco habitual en modelos astronómicos abiertos, y además publica los 110 checkpoints intermedios con calendario Pythia, lo que facilita estudios de dinámica de entrenamiento y experimentos de escalado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con flujos normalizadores JetFormer por modalidad y cabezas de mezcla gaussiana; GQA 2:1 y NoPE cada 4ª capa |
| Parámetros totales | 107.509.120 (backbone: 85.078.528; flujos JetFormer: 20.226.432; codificadores, decodificadores y embeddings: 2.204.160) |
| Parámetros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoints publicados en bfloat16) |
| Idiomas soportados | No disponible (modelo multimodal de datos astronómicos, no de texto) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (205 MB por checkpoint, bfloat16) |

## Arquitectura y entrenamiento

El backbone tiene 85,08M parámetros: 12 capas, dimensión oculta 512, 4 cabezas de consulta y 2 de clave/valor (GQA 2:1, `head_dim=128`), tamaño intermedio 4096 (FFN de 8×) y ausencia de codificación posicional (NoPE) en cada cuarta capa. Los tokens continuos de cada modalidad se modelan con flujos normalizadores JetFormer (20,23M parámetros: oculta 128, profundidad 4, 8 pasos, 8 cabezas) y cabezas de mezcla gaussiana. La entrada cubre 55 modalidades: 12 bandas de imagen calibradas de Legacy Survey North DR11 (g, r, z), Legacy Survey South DR10 (g, r, i, z) e HSC PDR3 (g, r, i, z, y) en parches de 8×8 sobre 96×96 con peso de sorteo de anclas Norte:Sur de 2:3; 1 RGB de visualización (`galaxies-with-hats`, parches 4×4×3 sobre 96×96 con `pre_flow_noise_max=0.20`); 2 espectros de DESI DR1 y SDSS DR17 en parches de 64 bins; y 40 escalares de catálogo de 7 catálogos distintos (`min_catalogs=3`).

El entrenamiento duró 100.000 pasos en 32 A100-40GB de NERSC Perlmutter, con lote global de 512 × 4096 = 2.097.152 tokens por paso. El optimizador fue AdamW (β₁=0,9, β₂=0,95, weight decay 0,1, recorte de gradiente 1,0), con LR pico de 6e-4, calentamiento lineal de 2k pasos, fase constante hasta 80k y decaimiento lineal WSD de 20k pasos hasta 0, semilla 42 y ruido latente programado de 0,1 a 0,0. No se documenta entrenamiento con RLHF ni DPO: el objetivo es de modelado autorregresivo con pérdida de flujo. Todos los 110 checkpoints del calendario Pythia se publican como ramas con seis dígitos (`step000001` … `step100000`), y `main` coincide con `step100000`.

## Capacidades

- Generación autorregresiva multimodal de secuencias intercaladas de imágenes, espectros y escalares de catálogo del mismo objeto astronómico.
- Generación condicional cruzada: predicción de imágenes RGB y de banda r a partir de espectros, y predicción de espectros a partir de imágenes, en modo zero-shot sobre galaxias de validación retenidas.
- Generación incondicional de muestras mediante scripts locales.
- Modelado de incertidumbre mediante cabezas de mezcla gaussiana y flujos normalizadores JetFormer, con muestreo controlado por temperatura (el ejemplo de la model card usa temperatura 1,0 con cuatro sorteos por panel).
- Soporte de múltiples catálogos fotométricos y espectroscópicos en una sola pasada: Legacy Survey North/South, HSC PDR3, DESI DR1, SDSS DR17 y `galaxies-with-hats`.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes, capacidades lingüísticas ni modo de pensamiento con etiquetas think.

## Casos de uso

- Predicción de espectros a partir de imágenes: dado un objeto con fotometría multibanda, el modelo genera espectros sintéticos en formato de 64 bins condicionados al RGB y las bandas calibradas, lo que resulta útil para priorizar candidatos de seguimiento espectroscópico cuando no hay tiempo de telescopio asignado.
- Predicción de imágenes a partir de espectros: a partir de espectros DESI o SDSS existentes, el modelo predice imágenes RGB y en banda r, lo que permite generar análogos visuales de objetos con clasificación espectral previa y estudiar coherencia entre morfología y espectro.
- Estimación de redshifts y magnitudes: los escalares de catálogo incluyen `Z`, `sdss_Z`, `gwh_redshift`, fotometría y `legacy_south_photometry`, modulados conjuntamente con imagen y espectro; sirve como modelo de imputación de valores faltantes en catálogos incompletos.
- Imputación de bandas faltantes: al entrenarse con 12 bandas calibradas de tres levantamientos, el modelo puede predecir una banda ausente a partir del resto de modalidades del mismo objeto, útil en regiones de cielo con cobertura parcial.
- Simulación astronómica sintética: el muestreo incondicional y condicional permite generar galaxias sintéticas con coherencia imagen-espectro para entrenar o calibrar pipelines de reducción de datos y detectores de sesgos.
- Investigación sobre dinámica de entrenamiento: los 110 checkpoints de calendario Pythia permiten analizar la evolución de pérdidas por familia de modalidad (`val/image_family_loss`, `val/spectrum_family_loss`, `val/scalar_family_loss`) y estudiar leyes de escalado en modelos de observación.
- Análisis de relevancia estelar y de galaxias: el ejemplo de la model card muestra generación sobre una galaxia de formación estelar y una elíptica pasiva, lo que permite comparar poblaciones con y sin formación estelar a partir de un mismo modelo.
- Educación y demostración de modelos multimodales científicos: el tamaño compacto (85M de backbone) y la disponibilidad de checkpoints intermedios lo hacen adecuado para reproducir en cursos la mecánica de flujos normalizadores y modelado autorregresivo multimodal.

## Benchmarks y rendimiento

El autor publica pérdidas de validación sobre un panel fijo de 1.024 objetos retenidos (incluidos 128 huecos reservados de HSC), no benchmarks estándar de la industria.

| Métrica de validación (paso 100.000) | Valor |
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

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones numéricas frente a modelos alternativos.

## Requisitos de hardware

- VRAM de inferencia: los checkpoints pesan 205 MB en bfloat16, lo que sitúa la inferencia en torno a unos pocos GB de VRAM; el dato exacto no está publicado.
- Entrenamiento: 32× A100-40GB durante 27,1 horas para 100.000 pasos con 2.097.152 tokens por paso.
- GPU recomendadas: el entrenamiento se realizó íntegramente en A100-40GB; no se documentan pruebas en H100, RTX 4090 ni otras GPU.
- GPU de consumo: por el tamaño de los pesos (205 MB), es esperable que quepa en GPU de consumo como RTX 4090 o RTX 3090, aunque el autor no publica medidas.
- Opciones de despliegue: la model card recomienda `AutoModel.from_pretrained` con el paquete `astropt3` instalado desde el repositorio UniverseTBD/astroPT3; para muestreo se usa `astro/scripts/generate.py --checkpoint <dir> --config-file astro/configs/nanotron/astropt3-85m.yaml`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 23,7 GB, fundamentalmente por los 110 checkpoints; para inferencia basta con descargar una única revisión.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AstroPTv3 85M (step 100k) | 107,51M (backbone 85,08M) | no disponible | pérdidas de validación por familia (ver tabla) | CC BY-SA 4.0 | Hugging Face, ramas `step000001`–`step100000` |
| AstroPTv3 15M | no disponible | no disponible | no disponible | no disponible | `astropt/astropt3-15m` en Hugging Face |
| Otros modelos del espacio AstroPT (v2 y anteriores) | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación explícita que ofrece la model card es frente al modelo hermano AstroPTv3 15M, con el que comparte índices de sorteo para los paneles de generación zero-shot; no se publican cifras cuantitativas comparadas. No se dispone de información sobre modelos de terceros comparables en tamaño o tarea en la información proporcionada.

## Limitaciones y advertencias

- Sesgos y cobertura de datos: el entrenamiento se base en 7 catálogos y tres levantamientos (Legacy Survey North/South e HSC PDR3) con una ponderación de sorteo de anclas Norte:Sur de 2:3, por lo que la representación del cielo sur está subponderada de forma deliberada; las predicciones fuera de esas coberturas pueden degradarse.
- La validación se mide sobre un panel fijo de 1.024 objetos, incluidos 128 huecos reservados de HSC; no hay evaluación independiente a gran escala ni benchmarks externos.
- Riesgo de alucinación: al generarse espectros e imágenes de forma probabilística (muestras a temperatura 1,0), las salidas son plausibles, no mediciones; no deben interpretarse como observaciones reales ni usarse directamente en análisis científicos sin validación instrumental.
- Restricciones de licencia: CC BY-SA 4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; el uso comercial es posible, pero se hereda la obligación de copyleft de la licencia.
- No se documentan capacidades de texto natural ni idiomas soportados; no debe plantearse como modelo de lenguaje para tareas generales.
- La longitud de contexto máxima no está publicada y debe consultarse en la configuración del repositorio de código.
- Los checkpoints intermedios son instantáneas a mitad del calendario de aprendizaje (calentamiento, fase constante, decaimiento WSD), no ejecuciones más cortas ya convergidas; usar versiones tempranas para inferencia final daría resultados degradados.
- La inferencia y el muestreo requieren instalar el paquete `astropt3` desde un commit concreto (`80a4a63`) del repositorio de código, con dependencias fijadas (`nanotron` @ `5499d0a`), lo que añade fricción de reproducibilidad.
- El número de descargas (62) y de likes (0) en el Hub es muy bajo, por lo que la validación por parte de la comunidad es prácticamente inexistente.
- El autor de la ficha en el Hub (`Smith42`) no coincide con la organización `astropt` referenciada en los ejemplos de carga, lo que conviene tener en cuenta para fijar revisiones y verificar procedencia.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Smith42/astropt3-85m
- Modelo hermano AstroPTv3 15M: https://huggingface.co/astropt/astropt3-15m
- Código (commit fijado): https://github.com/UniverseTBD/astroPT3/tree/80a4a63f2a5b63fb39210f9e5e9216ef79061da1
- Proyecto UniverseTBD: https://universetbd.org
- Comunidad en Discord: https://discord.gg/MNEVegvfJq
- Referencia sobre el logo ("deep lore"): https://doi.org/10.4000/12m9y
- Repositorio nanotron (dependencia, commit citado): `nanotron` @ `5499d0a` (se referencia en la model card sin URL explícita)
