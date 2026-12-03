# Smith42/astroPT3-alpha-1-160m

## Resumen

AstroPTv3 alpha-1 (160M) es un modelo multimodal de tipo "large observation model" para astronomía, desarrollado por Smith42 en el marco del proyecto abierto UniverseTBD. Se trata de un transformer decoder-only entrenado de forma autorregresiva sobre secuencias intercaladas de imágenes, espectros y valores escalares de catálogo pertenecientes al mismo objeto astronómico. Su propósito es servir como backbone fundacional para tareas de observación astronómica, unificando modalidades heterogéneas en un único espacio de tokens continuos modelados mediante normalising flows por modalidad y cabezas de mezcla gaussiana.

Esta es la primera release alpha (checkpoint step 19k) y sucede a la versión pre-alpha-3, manteniendo el mismo backbone de 160M y el mismo schedule de 19.000 pasos, pero actualizando el flujo de espectros y redshifts de DESI EDR a DESI DR1, ajustando el peso de muestreo Legacy Survey North:South de 1:2 a 1:4 y modificando el preprocesado RGB de `galaxies-with-hats` a parches 4×4×3 sobre recortes de 96×96. El modelo totaliza 386,0M de parámetros (157,5M en el backbone y 219,3M en los flows), se distribuye en safetensors bfloat16 y se publica bajo licencia CC BY-SA 4.0.

La relevancia actual del modelo radica en su enfoque: en lugar de entrenar modelos separados para imágenes, espectros y fotometría, AstroPTv3 propone un único transformer autorregresivo que aprende representaciones conjuntas de 57 modalidades astronómicas. No obstante, el autor advierte explícitamente de que se trata de una release temprana de investigación, sin evaluación en tareas científicas downstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autorregresivo multimodal, con normalising flows por modalidad y cabezas de mezcla gaussiana |
| Parámetros totales | 385.998.976 (386,0M) |
| Parámetros activos | No aplica (no es MoE); backbone de 157.522.176 parámetros |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16 safetensors) |
| Idiomas soportados | No disponible (modelo orientado a datos astronómicos, no a texto natural) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El backbone es un transformer decoder-only de 25 capas, hidden size 768, 12 cabezas de query y 4 de key/value (GQA), con intermediate size 2048, lo que suma 157,5M de parámetros. Sobre él se añaden flows de normalización por modalidad (219,3M de parámetros, hidden 192, profundidad 4, 8 pasos, 8 cabezas), además de encoders, decoders y embeddings posicionales (9,2M). El modelo cubre 57 modalidades: imágenes Legacy Survey North/South (parches 8×8 sobre 96×96, peso de muestreo 1:4), imágenes HSC (8×8 sobre 96×96), espectros DESI DR1 y SDSS DR17 (parches de 64 bins), RGB de `galaxies-with-hats` (parches 4×4×3 sobre 96×96, `pre_flow_noise_max=0.20`) y escalares de catálogo (7 catálogos, `min_catalogs=3`). Los tokens continuos se modelan con flows normalizantes y cabezas de mezcla gaussiana en lugar de softmax discreta.

El entrenamiento se realizó durante 19.000 pasos (12,6 h en 4×H200), con batch global de 128 × 4096 tokens, acumulando 2,00B tokens frescos no-padding (aproximadamente 3,48M extracciones frescas de objetos; 7,93B no-padding con eco 4×; 9,96B en bruto con padding). Se usó AdamW (β₁=0,9, β₂=0,95, weight decay 0,1), LR 3e-4 con warmup de 2.000 pasos y decaimiento coseno hasta 3e-5, semilla 42, `pre_flow_noise_max=0.20` en `galaxies` RGB (0 en el resto) y ruido latente de 0,1 a 0,0. Se publican los 29 checkpoints del schedule Pythia como ramas (`step1` a `step19000`), siendo `main` idéntico a `step19000`.

## Capacidades

- Modelado generativo autorregresivo de secuencias intercaladas de imágenes, espectros y escalares astronómicos.
- Representación conjunta multimodal de 57 modalidades de observación (Legacy Survey, HSC, DESI DR1, SDSS DR17, `galaxies-with-hats`, catálogos).
- Modelado de distribuciones continuas mediante normalising flows y cabezas de mezcla gaussiana, en lugar de tokens discretos.
- Muestreo generativo condicionado por contexto multiobjeto (script `generate.py` del repositorio de código).
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- No es un modelo de lenguaje natural: no se documenta soporte multilingüe ni generación de texto libre.
- No se documentan capacidades de visión general, audio ni modo "thinking".

## Casos de uso

- Investigación en modelos fundacionales astronómicos: servir como backbone preentrenado para fine-tuning en tareas de clasificación morfológica, estimación de redshift o detección de anomalías, aprovechando las representaciones conjuntas de imágenes y espectros.
- Estudio de escalado multimodal: el modelo se publica junto a un hermano de 10M (`astroPT3-alpha-1-10m`) entrenado con el mismo panel de validación, lo que permite analizar curvas de escalado en modelos de observación astronómica.
- Imputación y reconstrucción de modalidades: dado que el modelo modela densidades condicionales por modalidad, puede emplearse para explorar la predicción de una modalidad (por ejemplo, espectro) a partir de otras (imagen, fotometría) del mismo objeto.
- Generación sintética de observaciones: el muestreo autorregresivo permite generar secuencias plausibles de parches de imagen o espectros condicionados, útil para aumentación de datos o estudios de sensibilidad instrumental.
- Análisis de representaciones latentes: extracción de embeddings del backbone para agrupar objetos por similitud en el espacio latente conjunto, con aplicaciones en selección de candidatos y estudios de poblaciones.
- Reproducibilidad de pipelines de datos astronómicos: el modelo y sus 29 checkpoints intermedios permiten reproducir y auditar el efecto de cambios en los flujos de datos (DESI EDR→DR1, pesos de muestreo, preprocesado RGB) sobre el aprendizaje.
- Docencia y experimentación en ML científico: al ser un modelo pequeño (386M totales) con licencia abierta, es viable en entornos académicos con recursos limitados para estudiar arquitecturas multimodales con flows.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no está orientado a esas tareas. El autor reporta únicamente pérdidas de validación sobre un panel compartido de 256 objetos DESI DR1 (sin objetos HSC):

| Métrica de validación (step 19k) | Valor |
|---|---|
| `val/image_family_loss` | -0,198 nats/dim |
| `val/galaxies_loss` | -74,12 por token de 48 dim (-1,544 nats/dim) |
| `val/spectrum_family_loss` | -0,658 nats/dim |
| `val/spectra_loss` (DESI DR1) | -36,77 |
| `val/sdss_spectra_loss` | -63,91 |
| `val/scalar_family_loss` | -0,844 (afectado por outlier `val/legacy_south_ebv_loss = +10,12`) |
| `val/photometry_loss` | -3,20 |
| `val/Z_loss` | -2,25 |

Comparación con el hermano de 10M en el mismo panel de validación:

| Métrica | 160M (este modelo) | 10M (`astroPT3-alpha-1-10m`) |
|---|---|---|
| `val/image_family_loss` | -0,198 | -0,144 |
| `val/spectrum_family_loss` | -0,658 | -0,617 |
| `val/scalar_family_loss` | -0,844 | +2,740 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 386,0M de parámetros en bfloat16, los pesos ocupan aproximadamente 0,77 GB; el repositorio completo (22,4 GB) incluye los 29 checkpoints, no un único modelo.
- GPU recomendadas: el entrenamiento se realizó en 4×H200; para inferencia, cualquier GPU con al menos ~2-4 GB libres debería ser suficiente para los pesos en bfloat16, aunque no se documentan requisitos oficiales.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, dado el tamaño reducido del backbone; no confirmado por el autor.
- Opciones de despliegue: carga mediante `transformers` con `AutoModel.from_pretrained` tras instalar el paquete `astropt3` desde el repositorio `UniverseTBD/astroPTv3` en el commit `a9b44e3`. Para muestreo, se requiere descarga local con `snapshot_download` y el script `astro/scripts/generate.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos fundacionales astronómicos multimodales) en la información proporcionada. La única comparación documentada es con el hermano de escalado del mismo proyecto:

| Modelo | Parámetros totales | Contexto | Licencia | Estado |
|---|---|---|---|---|
| AstroPT3 alpha-1 160M (este) | 386,0M | No disponible | CC BY-SA 4.0 | Alpha, step 19k |
| AstroPT3 alpha-1 10M | No disponible | No disponible | No disponible | Alpha, mismo schedule |
| AstroPT v3.0 pre-alpha-3 160M | No disponible | No disponible | No disponible | Pre-alpha |

## Limitaciones y advertencias

- Release alpha temprana: los pesos, el formato de configuración y el código de carga pueden cambiar; no es un modelo de producción.
- Sin evaluación downstream: las tareas científicas no han sido benchmarkeadas, por lo que no se conoce su rendimiento real en aplicaciones como clasificación o estimación de redshift.
- Entrenamiento corto: solo 2,00B tokens frescos no-padding y 19.000 pasos; los checkpoints intermedios son instantáneas a mitad de schedule, no ejecuciones convergidas más cortas.
- Outliers en validación: `val/legacy_south_ebv_loss = +10,12` distorsiona la métrica de familia escalar.
- Panel de validación limitado: 256 objetos DESI DR1 y sin objetos HSC, lo que reduce la cobertura de la evaluación.
- Licencia CC BY-SA 4.0: permite uso comercial pero impone compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para productos propietarios.
- No es un modelo de lenguaje: no debe esperarse generación de texto, tool calling ni capacidades de agente.
- Riesgo de alucinación en el sentido de generar observaciones plausibles pero no reales; el muestreo debe interpretarse como generativo, no como reconstrucción fiel.
- Sin información sobre sesgos, idiomas ni cuantizaciones disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Smith42/astroPT3-alpha-1-160m
- Hermano de escalado 10M: https://huggingface.co/Smith42/astroPT3-alpha-1-10m
- Versión pre-alpha-3: https://huggingface.co/Smith42/astroPT_v3.0-pre-alpha-3-160m
- Código (commit `a9b44e3`): https://github.com/UniverseTBD/astroPTv3/tree/a9b44e3716fda47ec99074f574385e802fa4e9fe
- Logs de entrenamiento (W&B): https://wandb.ai/smith42/astropt3/runs/r7vr8lfa
- Proyecto UniverseTBD: https://universetbd.org
- Discord de UniverseTBD: https://discord.gg/MNEVegvfJq
