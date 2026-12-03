# Smith42/astroPT3-alpha-1-10m

## Resumen

AstroPTv3 10M — alpha-1 es un modelo multimodal de tipo "large observation model" para astronomía, desarrollado por Smith42 dentro del proyecto abierto UniverseTBD. Se trata de un transformer decoder-only que se entrena de forma autorregresiva sobre secuencias intercaladas de imágenes, espectros y valores escalares de catálogo pertenecientes al mismo objeto astronómico. Los tokens continuos se modelan mediante normalising flows por modalidad y cabezas de mezcla gaussiana, lo que permite representar distribuciones continuas en lugar de vocabularios discretos.

Esta versión concreta es el hermano pequeño de escala del modelo de 160M (`Smith42/astroPT3-alpha-1-160m`): comparte receta de datos de 57 modalidades (espectros DESI DR1, imágenes Legacy Survey North/South y HSC, RGB `galaxies-with-hats` y escalares de siete catálogos), el mismo commit de código, semilla y panel de validación de 256 objetos, pero con un backbone de 9,1M de parámetros y flows de 64 dimensiones ocultas. El total asciende a 38,1M de parámetros.

Es relevante ahora porque se publica como alpha de investigación con todos los checkpoints intermedios del schedule Pythia (29 revisiones), lo que facilita estudiar la dinámica de entrenamiento y el escalado en un dominio científico especializado. El autor advierte explícitamente de que no es un modelo de producción y de que las tareas científicas downstream aún no se han evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal con normalising flows por modalidad y cabezas de mezcla gaussiana |
| Parametros totales | 38.093.952 (backbone 9.115.904 + flows 25,9M + encoders/decoders/pos. embeddings 3,1M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (global batch de 128 × 4096 tokens durante entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16 safetensors) |
| Idiomas soportados | No disponible (modelo cientifico sin capacidades linguisticas declaradas) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El backbone es un transformer decoder-only de 12 capas, hidden size 256, 4 cabezas de query y 1 de KV (atención con GQA), con tamaño intermedio 768, lo que suma 9,1M de parámetros. Sobre él se montan flows de normalización específicos por modalidad (hidden 64, profundidad 4, 8 pasos, 8 cabezas) que transforman valores continuos en un espacio modelable, junto con encoders y decoders por modalidad y embeddings posicionales. El modelo procesa secuencias intercaladas de tokens de imagen (parches 8×8 sobre 96×96 para Legacy y HSC, parches 4×4×3 para RGB), espectros en parches de 64 bins (DESI DR1 y SDSS DR17) y escalares de catálogo de siete catálogos con `min_catalogs=3`.

El entrenamiento cubre 19.000 pasos (9,4 horas en 4×H200) con batch global de 128 × 4096 tokens, acumulando 2,00B tokens frescos sin padding (unos 3,48M de objetos distintos; 7,93B con eco ×4 y 9,96B en bruto con padding). Se usa AdamW (β₁=0,9, β₂=0,95, weight decay 0,1), LR 3e-4 con warmup de 2k pasos y decaimiento coseno hasta 3e-5, semilla 42. Se aplica `pre_flow_noise_max=0.20` sobre el RGB de `galaxies` (0 en el resto) y ruido latente de 0,1 a 0,0. Los 29 checkpoints del schedule Pythia se publican como ramas (`step1`…`step19000`), y `main` equivale a `step19000`.

## Capacidades

- Modelado generativo multimodal de observaciones astronómicas: imágenes (Legacy Survey North/South, HSC, RGB `galaxies-with-hats`), espectros (DESI DR1, SDSS DR17) y escalares de catálogo.
- Generación autorregresiva de tokens continuos mediante flows y mezclas gaussianas, lo que permite muestrear distribuciones sobre valores físicos.
- Modelado conjunto de múltiples modalidades del mismo objeto en una única secuencia intercalada.
- Acondicionamiento cruzado entre modalidades (por ejemplo, generar espectro dado imagen y escalares) gracias a la atención sobre la secuencia completa.
- Muestreo mediante el script `astro/scripts/generate.py` del repositorio de código.
- Sin soporte declarado de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades multilingües ni de visión general: el dominio es exclusivamente astronómico.
- Sin modo thinking, audio ni otras capacidades especiales declaradas.

## Casos de uso

- Estudio de escalado en dominios científicos: comparar este checkpoint de 10M con el hermano de 160M sobre el mismo panel de validación de 256 objetos permite analizar cómo escala la pérdida por familia de modalidad con el tamaño del backbone.
- Investigación sobre modelado de distribuciones continuas: los flows por modalidad y las cabezas de mezcla gaussiana son un banco de pruebas para técnicas de modelado de tokens continuos en lugar de vocabularios discretos.
- Prototipado de imputación multimodal: dado un objeto con imagen y escalares pero sin espectro, el modelo puede muestrear espectros condicionados, útil para explorar la coherencia física entre modalidades antes de invertir en modelos mayores.
- Análisis de la dinámica de entrenamiento: las 29 ramas de checkpoint permiten estudiar la evolución de las pérdidas por modalidad a lo largo del schedule Pythia sin reentrenar.
- Educación y divulgación técnica: el tamaño reducido (38,1M totales) y la licencia CC-BY-SA-4.0 lo hacen adecuado para experimentos docentes sobre transformers multimodales en astronomía.
- Base para fine-tuning en tareas concretas de astronomía (clasificación, regresión de redshift fotométrico) una vez validada la calidad de las representaciones, aunque el autor advierte de que no hay evaluación downstream.
- Integración en pipelines de investigación como extractor de representaciones: cargarlo con `AutoModel.from_pretrained` y usar las activaciones del backbone como features para modelos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta pérdidas de validación sobre un panel compartido de 256 objetos DESI DR1 (sin objetos HSC):

| Metrica (step 19k) | Valor |
|---|---|
| `val/image_family_loss` | -0,144 nats/dim (`val/galaxies_loss` -66,50 por token de 48 dim, -1,385 nats/dim) |
| `val/spectrum_family_loss` | -0,617 nats/dim (`val/spectra_loss` -36,13 DESI DR1, `val/sdss_spectra_loss` -53,11) |
| `val/scalar_family_loss` | +2,740 (afectado por outlier `val/legacy_south_ebv_loss` = +38,22) |
| `val/photometry_loss` | -3,63 |
| `val/gwh_redshift_loss` | -2,78 |

Comparación con el hermano de 160M sobre el mismo panel: este modelo queda por detrás en las tres familias (`image_family_loss` -0,144 vs -0,198; `spectrum_family_loss` -0,617 vs -0,658; `scalar_family_loss` +2,740 vs -0,844), como cabe esperar de un punto de escalado 10× menor.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 2,2 GB y los pesos son bfloat16; con 38,1M de parámetros, la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más, incluso con margen para buffers de los flows y secuencias largas.
- GPU recomendadas: para entrenamiento o muestreo intensivo, el autor usó 4×H200; para inferencia basta una RTX 3060, RTX 4060, RTX 4090 o cualquier GPU con soporte bfloat16.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas con al menos 4 GB de VRAM.
- Opciones de despliegue: la vía documentada es `transformers` con las clases `AutoModel` registradas por el paquete `astropt3` instalado desde el repositorio de GitHub, más el script `astro/scripts/generate.py` para muestreo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AstroPT3 alpha-1 10M (este) | 38,1M totales (9,1M backbone) | No disponible | CC-BY-SA-4.0 | Hugging Face, 59 descargas | Alpha de investigación, sin evaluación downstream |
| AstroPT3 alpha-1 160M | No disponible en detalle (hermano de escala) | No disponible | CC-BY-SA-4.0 | Hugging Face | Mejores pérdidas de validación en las tres familias |
| Otros modelos astronómicos multimodales | No disponible | No disponible | No disponible | No disponible | No se dispone de comparativas publicadas en la información |

## Limitaciones y advertencias

- Alpha de investigación: los pesos, el formato de configuración y el código de carga pueden cambiar; no es un modelo de producción.
- Capacidad pequeña y entrenamiento temprano: backbone de 9,1M y solo 2,00B tokens frescos en 19k pasos.
- Sin evaluación downstream: las tareas científicas de astronomía no se han benchmarked, por lo que no hay garantía de utilidad en aplicaciones reales.
- Pérdida de escalares degradada: `val/scalar_family_loss` = +2,740, arrastrada por un outlier en `val/legacy_south_ebv_loss` (+38,22); el rendimiento en escalares es claramente peor que en el modelo de 160M.
- Panel de validación limitado: 256 objetos DESI DR1 y ningún objeto HSC, por lo que la generalización a otras muestras no está medida.
- Sesgos: no documentados por el autor; al entrenarse sobre catálogos y surveys concretos (DESI, SDSS, Legacy, HSC) puede heredar sesgos de selección de esas muestras.
- Riesgo de alucinación: no evaluado; en un modelo generativo de observaciones, el muestreo puede producir valores físicamente inconsistentes sin validación externa.
- Idiomas: no aplica ni se declara soporte lingüístico; no debe usarse como modelo de texto general.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obligación de compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para productos propietarios.
- Checkpoints intermedios: las ramas anteriores a `step19000` son instantáneas a mitad de schedule, no ejecuciones convergidas más cortas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Smith42/astroPT3-alpha-1-10m
- Modelo hermano de 160M: https://huggingface.co/Smith42/astroPT3-alpha-1-160m
- Código (commit fijado): https://github.com/UniverseTBD/astroPTv3/tree/a9b44e3716fda47ec99074f574385e802fa4e9fe
- Logs de entrenamiento (W&B): https://wandb.ai/smith42/astropt3/runs/94w5beaz
- Proyecto UniverseTBD: https://universetbd.org
- Discord de la comunidad: https://discord.gg/MNEVegvfJq
