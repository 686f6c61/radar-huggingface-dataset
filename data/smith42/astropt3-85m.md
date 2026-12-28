# Smith42/astropt3-85m

## Resumen

AstroPTv3 85M es un modelo fundacional multimodal para astronomía desarrollado por el proyecto abierto UniverseTBD y publicado en el Hub bajo la cuenta Smith42. Se trata de un transformer decoder-only entrenado de forma autorregresiva sobre secuencias intercaladas de imágenes, espectros y valores escalares de catálogo pertenecientes al mismo objeto astronómico, lo que lo convierte en un "large observation model" capaz de modelar conjuntamente observaciones heterogéneas.

El modelo es el escalón de 85M de la escalera de scaling de AstroPTv3 y se ha entrenado durante 100.000 pasos sobre la receta Multimodal Universe de 55 modalidades y doble ancla, acumulando 209,72B de tokens brutos (180,86B no padding, 45,28B frescos no padding) en 27,1 horas sobre 32 GPU A100-40GB en NERSC Perlmutter. La arquitectura combina un backbone de 85,08M de parámetros con flujos normalizadores JetFormer por modalidad y cabezas de mezcla de gaussianas para modelar tokens continuos, alcanzando un total de 107,51M de parámetros.

Su relevancia radica en que ofrece un punto de partida pequeño, reproducible y de licencia abierta (CC BY-SA 4.0) para modelar observaciones astronómicas multimodales, con hasta 110 checkpoints intermedios publicados siguiendo el calendario de Pythia, lo que facilita estudios de dinámica de entrenamiento y experimentos de generación condicional o incondicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT) con flujos normalizadores JetFormer por modalidad y cabezas de mezcla de gaussianas |
| Parametros totales | 107.509.120 (107,51M), incluidos 20,23M de flujos JetFormer y 2,20M de encoders, decoders y embeddings |
| Parametros activos | No aplica (no es MoE); el backbone tiene 85.078.528 parámetros |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints publicados en bfloat16; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | No aplica como modelo de lenguaje; interfaz textual y tokens de modalidades astronómicas |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (bfloat16, ~205 MB por checkpoint) |
| Backbone | 12 capas, hidden size 512, 4 cabezas query / 2 KV (GQA 2:1, head_dim=128), FFN intermedio 4096 (8x), NoPE cada 4 capas |
| Modalidades | 55: 12 bandas de imagen calibradas (Legacy Survey North DR11 g,r,z; Legacy Survey South DR10 g,r,i,z; HSC PDR3 g,r,i,z,y), 1 RGB de visualización, 2 espectros (DESI DR1 y SDSS DR17, parches de 64 bins) y 40 escalares de catálogo (7 catálogos, min_catalogs=3) |
| Entrenamiento | 100.000 pasos, 209,72B tokens brutos, batch global de 2.097.152 tokens, AdamW, LR pico 6e-4, warmup 2k, constant hasta 80k y decay lineal hasta 100k |

## Arquitectura y entrenamiento

El backbone es un transformer decoder-only de 12 capas con 512 dimensiones ocultas, atención con GQA (4 cabezas query y 2 KV, head_dim 128) y FFN con expansión 8x (intermedio 4096). Cada cuarta capa usa NoPE (sin embeddings posicionales), un patrón de atención que se emplea para mejorar la generalización posicional. Sobre este backbone se incorporan flujos normalizadores JetFormer por modalidad, de 128 de dimensión oculta, profundidad 4, 8 pasos y 8 cabezas, que modelan la parte continua de las observaciones, y cabezas de mezcla de gaussianas. Los encoders, decoders y embeddings de caja y posición suman 2,20M de parámetros adicionales.

El entrenamiento se hizo de forma autorregresiva sobre secuencias intercaladas de imágenes (parches 8x8 sobre ventanas de 96x96 para las 12 bandas calibradas, con pesos de extracción 2:3 North:South; parches 4x4x3 para el RGB de visualización con orientación alineada a FITS y `pre_flow_noise_max=0.20`), espectros en parches de 64 bins (DESI DR1 y SDSS DR17) y 40 escalares de catálogo procedentes de 7 catálogos con al menos 3 catálogos por objeto. Se usó AdamW con β1=0,9, β2=0,95, weight decay 0,1 y recorte de gradiente 1,0; LR pico 6e-4 con calentamiento lineal de 2k pasos, fase constante hasta 80k y decaimiento WSD lineal hasta 0 en 100k; semilla 42 y ruido latente que decae de 0,1 a 0,0. El global batch fue de 512 x 4096 = 2.097.152 tokens por paso, con 86,24% de empaquetado y eco 4x. La precisión de entrenamiento es bfloat16 y el coste total fue de 27,1 horas en 32 A100-40GB en NERSC Perlmutter y 45,28B tokens frescos no padding (81,17M de extracciones de objetos).

## Capacidades

- Modelado generativo autorregresivo multimodal de observaciones astronómicas: imágenes multibanda, espectros y escalares de catálogo de forma conjunta.
- Generación condicional e incondicional mediante `astro/scripts/generate.py` con el checkpoint y la configuración YAML del repositorio.
- Modelado de densidades continuas mediante flujos JetFormer y cabezas de mezcla de gaussianas, no solo probabilidades discretas.
- Capacidad de aprender correlaciones entre bandas fotométricas, espectros y propiedades derivadas de catálogo (por ejemplo, redshift) al modelar objetos completos.
- Punto de partida para fine-tuning y extracción de representaciones sobre observaciones del Multimodal Universe.
- Hasta 110 checkpoints intermedios publicados como ramas (`step000001` a `step100000`) para análisis de la dinámica de entrenamiento.
- No dispone de tool calling, capacidades de agente, modo de razonamiento ni soporte multilingüe documentados.
- No hay capacidades de visión general fuera del dominio astronómico: las bandas e imágenes son específicas de los surveys indicados.

## Casos de uso

- Generación condicional de observaciones sintéticas: dado un objeto astronómico con sus valores de catálogo, el modelo puede muestrear espectros o bandas fotométricas coherentes, útil para aumentar conjuntos de datos de entrenamiento o evaluar la consistencia física de los catálogos.
- Imputación de modalidades faltantes: al entrenarse con secuencias intercaladas de 55 modalidades y enmascarar partes de la secuencia, permite estimar bandas calibradas o espectros ausentes en objetos con cobertura parcial (por ejemplo, HSC o Legacy South).
- Modelado de la correlación fotometría-espectro-redshift: puede usarse para estudiar relaciones condicionales entre las 12 bandas calibradas, los espectros DESI/SDSS y los 40 escalares de catálogo, incluyendo el redshift de rejilla gwh.
- Detección de anomalías astronómicas: las pérdidas por objeto derivadas de la verosimilitud del modelo sobre cada secuencia permiten señalar objetos con propiedades inusuales frente a la distribución aprendida.
- Investigación de scaling y dinámica de entrenamiento: al ser el escalón de 85M de una escalera con checkpoints intermedios con calendario de Pythia, sirve para estudiar leyes de escalado y la evolución de capacidades por modalidad en dominios científicos.
- Base para fine-tuning en tareas específicas de astronomía: el backbone de 85M es lo bastante pequeño para ajustarlo en un solo nodo de GPU y adaptarlo a tareas de clasificación o regresión sobre observaciones multimodales.
- Validación de pipelines de datos astronómicos: la comparación entre verosimilitud de objetos reales y sintéticos puede usarse para auditar la calidad de la reducción de datos y el empaquetado de catálogos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí incluye una instantánea de validación sobre un panel fijo de 1.024 objetos retenidos (con 128 posiciones reservadas de HSC), en la que se miden pérdidas de familia:

| Metrica (val, step 100.000) | Valor |
|---|---|
| `val/image_family_loss` | -0,0566 nats/dim |
| `val/galaxies_loss` | -91,4 por token de 48 dimensiones / -1,90 nats/dim |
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

No se dispone de comparación directa con otros modelos en la información proporcionada.

## Requisitos de hardware

- El checkpoint son unos 205 MB en bfloat16, por lo que sus pesos caben holgadamente en cualquier GPU de consumo reciente (por ejemplo, una RTX 4090 de 24 GB o una RTX 3060 de 12 GB), incluso con margen para el estado de los flujos y los búferes de secuencia.
- VRAM estimada para inferencia: 1-2 GB con el checkpoint en bfloat16, más el coste de atención sobre las secuencias de tokens multimodales; no se documentan cifras exactas de pico de memoria.
- GPU recomendadas: cualquier GPU con soporte bfloat16 o fp16 (A100, H100, RTX 4090, RTX 3090, etc.). El entrenamiento original se hizo en A100-40GB, pero la inferencia y el fine-tuning del backbone de 85M son viables en GPU de consumo.
- Opciones de despliegue: carga directa con `transformers` (`AutoModel.from_pretrained` tras instalar el paquete `astropt3` del repositorio) y generación con el script `astro/scripts/generate.py` del repositorio de código. No se documentan integraciones con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.
- El repositorio ocupa 23,7 GB en el Hub debido a que incluye 110 checkpoints; si se quiere una sola revisión conviene descargar únicamente la rama deseada (por ejemplo, `step100000`).

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de la misma categoría (modelos fundacionales multimodales de astronomía) con los que realizar una comparativa cuantitativa. Los únicos datos relativos al propio proyecto son los distintos escalones de la escalera de scaling de AstroPTv3, de los que solo se documenta el escalón de 85M.

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AstroPTv3 85M (este) | 107,51M (backbone 85,08M) | No disponible | CC BY-SA 4.0 | Hub de Hugging Face y GitHub UniverseTBD |
| Otros escalones de AstroPTv3 | No disponible | No disponible | No disponible | No disponible |
| Otros modelos astronómicos comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia (copyleft), lo que puede condicionar productos propietarios.
- Sesgos de dominio: el entrenamiento se restringe a surveys concretos (Legacy Survey North/South, HSC PDR3, DESI DR1, SDSS DR17) y a 40 escalares de 7 catálogos; el rendimiento fuera de esos instrumentos o rangos de observación no está garantizado y probablemente degrade.
- Cobertura geográfica y de cielo desigual: los pesos de extracción de anchas bandas son 2:3 North:South, por lo que la distribución de objetos no es uniforme en el cielo.
- Riesgo de alucinación estadística: al ser un modelo generativo de observaciones continuas, los muestreos pueden producir valores físicamente plausibles pero no reales; no debe usarse como sustituto de mediciones sin validación.
- Contexto despreciable o no documentado: la longitud de contexto y el coste cuadrático de atención sobre secuencias intercaladas de imágenes pueden limitar la longitud de las secuencias de objetos; no se especifica la ventana máxima soportada.
- Checkpoints intermedios: los publicados con calendario de Pythia son instantáneas a mitad del calendario de LR, no ejecuciones convergidas de menor duración; usar revisiones tempranas para evaluación final es incorrecto.
- Uso del paquete: requiere instalar el paquete `astropt3` desde el repositorio GitHub fijado a un commit concreto (`80a4a63`), con dependencias de `nanotron` en la versión `5499d0a`; la API no está integrada en `transformers` estándar sin esa instalación.
- Idiomas y tareas de lenguaje: no hay evidencias de capacidades lingüísticas generales; no debe esperarse razonamiento textual ni seguimiento de instrucciones en lenguaje natural.
- Evaluación limitada: los únicos resultados publicados son pérdidas de validación sobre 1.024 objetos, sin métricas de tareas downstream ni comparativas externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Smith42/astropt3-85m
- Código AstroPT3 (commit fijado): https://github.com/UniverseTBD/astroPT3/tree/80a4a63f2a5b63fb39210f9e5e9216ef79061da1
- Repositorio de nanotron: https://github.com/huggingface/nanotron
- Proyecto UniverseTBD: https://universetbd.org
- Discord de UniverseTBD: https://discord.gg/MNEVegvfJq
- Instalación del paquete: `pip install "git+https://github.com/UniverseTBD/astroPT3.git@80a4a63f2a5b63fb39210f9e5e9216ef79061da1#subdirectory=astro"`
