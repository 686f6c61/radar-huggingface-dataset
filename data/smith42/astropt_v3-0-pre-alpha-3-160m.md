# Smith42/astroPT_v3.0-pre-alpha-3-160m

## Resumen

AstroPTv3 160M (pre-alpha-3) es un modelo de investigación multimodal de tipo "large observation model" orientado a astronomía, desarrollado por el autor Smith42 en el marco del proyecto abierto UniverseTBD. Se trata de un transformer decoder-only de 157,5M de parámetros en el backbone (386,6M en total al incluir los flujos normalizadores por modalidad, codificadores, decodificadores y embeddings posicionales) que se entrena de forma autorregresiva sobre secuencias intercaladas de imágenes, espectros y valores escalares de catálogo pertenecientes al mismo objeto astronómico. Los tokens continuos se modelan mediante normalising flows por modalidad y cabezas de mezcla gaussiana.

El modelo resuelve un problema concreto: unificar en un único backbone generativo datos heterogéneos del cielo (imágenes de Legacy Survey North/South, HSC, espectros de DESI EDR y SDSS DR17, recortes RGB de galaxias y escalares de siete catálogos) para poder muestrear y, potencialmente, razonar sobre observaciones astronómicas de forma conjunta. Frente a la versión pre-alpha-2, esta iteración actualiza el codificador de espectros (parches de 64 bins, relleno de ruido de continuo local para bins enmascarados, recorte a ±10.000 nMgy) y el codificador RGB de galaxias (parches de 8×8 sobre recortes de 128×128 con reescalado RGB de 5×).

Es relevante ahora porque se publica como snapshot de investigación reproducible: 19.000 pasos de entrenamiento (12,9 h en 4×H200), checkpoints intermedios cada 1.000 pasos en ramas separadas y registros de W&B con muestras generadas. No obstante, el propio autor advierte que es un lanzamiento pre-alpha sin evaluación downstream, con pesos y formato de configuración sujetos a cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autorregresivo multimodal, con normalising flows por modalidad y cabezas de mezcla gaussiana para tokens continuos |
| Parametros totales | 386.589.952 (backbone: 157,5M; flujos por modalidad: 219,1M; codificadores, decodificadores y embeddings posicionales: 9,9M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con secuencias de 4.096 tokens, según la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan cuantizaciones GGUF, GPTQ ni AWQ) |
| Idiomas soportados | No disponible (modelo orientado a datos astronómicos, no a texto natural) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El backbone es un transformer decoder-only de 25 capas, tamaño oculto 768, 12 cabezas de consulta y 4 cabezas KV (atención con group query attention), con tamaño intermedio de 2.048. Sobre él se montan codificadores y decodificadores específicos por modalidad, además de normalising flows que transforman los valores continuos de cada modalidad en una representación tratable por el transformer, y cabezas de mezcla gaussiana para modelar la distribución de salida. El modelo cubre 57 modalidades: imágenes de Legacy Survey North/South, HSC, espectros de DESI EDR y SDSS DR17 en parches de 64 bins, recortes RGB de galaxias con sombrero (parches de 8×8 sobre 128×128 con reescalado 5×) y escalares de siete catálogos (con `min_catalogs=3`).

El entrenamiento se realizó durante 19.000 pasos (12,9 h en 4×H200) con batch global de 128 × 4.096 tokens, acumulando 2.060 millones de tokens frescos sin padding (8.250 millones con eco 4×; 9.960 millones en bruto con padding). Se usó AdamW (β₁=0,9, β₂=0,95, weight decay 0,1), LR 3e-4 con calentamiento de 2.000 pasos y decaimiento coseno hasta 3e-5, semilla 42, `pre_flow_noise_max=0` y ruido latente de 0,1 a 0,0. No se documenta RLHF ni DPO: el objetivo es puramente autorregresivo sobre observaciones. Los checkpoints intermedios cada 1.000 pasos se publican como ramas (`step1000`…`step19000`), y `main` contiene los pesos de `step19000`.

## Capacidades

- Generación autorregresiva de observaciones astronómicas multimodales: imágenes de Legacy Survey North/South y HSC de banda única, espectros DESI y SDSS, recortes RGB de galaxias y escalares de catálogo.
- Muestreo conjunto de modalidades del mismo objeto gracias al entrenamiento sobre secuencias intercaladas.
- Modelado de espectros con continuos realistas, saltos de 4.000 Å y envolventes de ruido; mejora sustancial frente a pre-alpha-2 en `val/spectrum_family_loss` (−0,878 → −1,100 nats/dim).
- Generación de recortes RGB con textura de cielo de fondo más fina que pre-alpha-2, aunque persisten costuras de parche 8×8 en el núcleo y halo de la galaxia.
- Modelado de escalares de catálogo (`val/scalar_family_loss` −2,68 frente a −2,61 de pre-alpha-2).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto natural.
- No se documenta modo thinking, visión general, audio ni otras capacidades fuera del dominio astronómico.

## Casos de uso

- Aumento de datos astronómicos: generar espectros sintéticos realistas de DESI y SDSS para aumentar conjuntos de entrenamiento de clasificadores de galaxias y cuásares, aprovechando la mejora en continuos y envolventes de ruido respecto a pre-alpha-2.
- Relleno de observaciones faltantes: completar bandas de Legacy Survey North/South o HSC a partir de las modalidades disponibles del mismo objeto, dado que el modelo aprende la distribución conjunta entre modalidades intercaladas.
- Simulación de recortes RGB de galaxias para pruebas de pipelines de reducción de datos, teniendo en cuenta las costuras de parche 8×8 visibles en el núcleo y halo.
- Estudio de distribuciones de escalares de catálogo: muestrear valores coherentes con las imágenes y espectros asociados para analizar la consistencia entre catálogos (siete catálogos, `min_catalogs=3`).
- Investigación en modelos generativos multimodales científicos: servir de base reproducible (checkpoints cada 1.000 pasos, semilla 42, logs de W&B) para estudiar dinámicas de entrenamiento con normalising flows por modalidad.
- Prototipado de "large observation models": evaluar si un backbone de 157,5M con flujos de 219,1M es suficiente para modelar observaciones intercaladas antes de escalar a modelos mayores.
- Docencia y divulgación: generar muestras de espectros e imágenes con fines ilustrativos, siempre etiquetadas como sintéticas y no aptas para análisis científico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdidas de validación internas sobre un panel de 256 objetos:

| Metrica | pre-alpha-3 (step 19k) | pre-alpha-2 |
|---|---|---|
| `val/spectrum_family_loss` | −1,100 nats/dim | −0,878 nats/dim |
| `val/scalar_family_loss` | −2,68 nats/dim | −2,61 nats/dim |
| `val/legacy_south_*` / `val/hsc_*` | dentro de 0,002–0,006 nats/dim de pre-alpha-2 | referencia |
| `val/legacy_north_{g,r}` | +0,13–0,15 nats/dim respecto a pre-alpha-2 | referencia |

No hay evaluación downstream de tareas científicas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 suman aproximadamente 773 MB (386,6M parámetros × 2 bytes), aunque el repositorio ocupa 14,7 GB por los checkpoints intermedios y artefactos. El pico real de VRAM depende de la longitud de secuencia y de los flujos por modalidad; no se documenta una cifra oficial.
- GPU recomendadas: el entrenamiento se hizo en 4×H200. Para inferencia, una GPU con 16–24 GB (RTX 4090, A10G, L4) debería ser suficiente para secuencias cortas, aunque no hay mediciones publicadas.
- Cabe en GPU de consumo: probablemente sí en RTX 4090, RTX 3090 o RTX 4080 por el tamaño de pesos, pero no está verificado.
- Opciones de despliegue: `transformers` con el paquete `astropt3` instalado desde el repositorio `UniverseTBD/astroPTv3` (commit `a85de8a`); el muestreo se realiza con `astro/scripts/generate.py --checkpoint <dir>` sobre una copia local descargada con `huggingface_hub.snapshot_download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AstroPTv3 160M pre-alpha-3 | 386,6M totales (157,5M backbone) | No disponible (secuencias de 4.096 tokens en entrenamiento) | 57 (imágenes, espectros, escalares) | cc-by-sa-4.0 | Hugging Face, checkpoints cada 1k pasos |
| AstroPTv3 160M pre-alpha-2 | 386,6M (misma arquitectura) | No disponible | 57 | cc-by-sa-4.0 | Hugging Face |
| Otros modelos astronómicos multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Lanzamiento pre-alpha: los pesos, el formato de configuración y el código de carga pueden cambiar sin aviso; no es un modelo terminado.
- Entrenamiento muy temprano: aproximadamente 0,12 épocas del cielo elegible, 2.060 millones de tokens frescos sin padding (unos 3,55 millones de objetos frescos) en 19.000 pasos.
- Sin evaluación downstream: no se han medido tareas científicas; no debe usarse para inferencia científica sin validación propia.
- Artefactos de generación: costuras de parche 8×8 visibles en el núcleo y halo de las galaxias RGB; `legacy_north_{g,r}` ligeramente peor que pre-alpha-2 (+0,13–0,15 nats/dim).
- Sesgos conocidos: no documentados, pero el modelo hereda los sesgos de selección de los catálogos y sondeos usados (Legacy Survey, HSC, DESI, SDSS), que no cubren el cielo de forma uniforme.
- Riesgo de alucinación: no aplica en el sentido de texto, pero las muestras generadas pueden ser físicamente plausibles sin ser reales; no deben presentarse como observaciones.
- Limitaciones de contexto e idioma: no se documenta ventana de contexto oficial ni soporte de texto natural multilingüe.
- Restricciones de licencia: cc-by-sa-4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; revisar compatibilidad para uso comercial.
- El repositorio ocupa 14,7 GB por los checkpoints intermedios; conviene descargar solo la revisión necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Smith42/astroPT_v3.0-pre-alpha-3-160m
- Versión anterior (pre-alpha-2): https://huggingface.co/Smith42/astropt3-pre-alpha-2-160m
- Código (commit `a85de8a`): https://github.com/UniverseTBD/astroPTv3/tree/a85de8ae2c093d577fe22416e267d1f50326121a
- Logs y muestras en W&B: https://wandb.ai/smith42/astropt3/runs/9yvhiqte
- Proyecto UniverseTBD: https://universetbd.org
- Discord de UniverseTBD: https://discord.gg/MNEVegvfJq
