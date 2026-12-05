# YichengXia/qwen3.8-flash-next-jlens

## Resumen

Jacobian Lens para Qwen3.8-Flash-Next-FP8 es un artefacto de interpretabilidad, no un modelo generativo: se trata de un conjunto de matrices jacobianas medias que permiten leer el estado residual de cada capa del modelo Qwen3.8-Flash-Next-FP8 y proyectarlo directamente al espacio de vocabulario. Lo desarrolla Yicheng Xia siguiendo el método de Gurnee et al. (2026) sobre "espacios de trabajo verbales" en modelos de lenguaje, con código de referencia del repositorio anthropics/jacobian-lens.

El artefacto cubre las 48 capas del decodificador más el embedding de tokens, y se ajustó sobre 1.000 prompts de WikiText-103. Su utilidad práctica es que revela qué representaciones intermedias está "preparando" el modelo para emitir varias capas antes de que el logit lens convencional muestre tokens legibles, lo que lo hace relevante para investigación en mecánica interpretativa, auditoría de modelos y depuración de comportamientos.

El modelo subyacente, Qwen3.8-Flash-Next-FP8, es un transformer MoE con cuantización FP8 y un residual conmutado de 4 flujos (hc_count=4), de ahí que el lens almacene mapas separados por flujo además de la versión colapsada. El repositorio ocupa 3,9 GB y no incluye pesos del modelo, solo las matrices del lens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefacto de interpretabilidad (Jacobian Lens) sobre un transformer MoE con residual de 4 flujos |
| Parametros totales | No disponible (el repositorio contiene solo matrices del lens, no pesos del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El lens se almacena en fp16; el modelo subyacente opera en FP8 (expertos MoE) |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | `.pt` (formato Neuronpedia), `.safetensors`, `.csv`, `.yaml` |

## Arquitectura y entrenamiento

El lens se construye calculando, para cada capa `l`, el jacobiano medio `J_l = E[∂h_final / ∂H_l]` de la corriente residual final respecto a la residual de esa capa. La dimensión del modelo es 2560, y como Qwen3.8-Flash-Next emplea un residual conmutado de 4 flujos, cada estado residual es `H_l ∈ R^{4×2560}`. El fichero `.safetensors` conserva el mapa completo por flujo (`J.layer_XX` / `J.embed`, fp16 `[2560, 10240]`), mientras que el `.pt` almacena la versión colapsada `J[l] = Σ_b J_l[:, b, :]` en fp16 `[2560, 2560]` para `l = -1..47`, que es la convención adecuada cuando se opera sobre la media de los cuatro flujos.

El ajuste se realizó sobre 1.000 prompts de `Salesforce/wikitext` (wikitext-103-raw-v1, split train, párrafos de al menos 600 caracteres), con longitud de secuencia 128 y `skip_first=16` para excluir posiciones de attention sink, sin prefijo BOS. El objetivo es `h_final = hyper_connection_mixer(H_47)`, es decir, los 4 flujos tras el bloque 47 mezclados en un vector de 2560 dimensiones antes de la normalización final. El cómputo se hizo en bf16 con acumulación en fp32, sobre una NVIDIA A100-SXM4-80GB, con los expertos MoE en FP8 repartidos entre HBM y RAM del host fijada, invirtiendo unos 40 segundos por prompt y aproximadamente 11,7 horas de GPU en total. El ajuste no alcanzó la regla de parada temprana (10 prompts consecutivos con cambio relativo < 0,002): el cambio relativo mediano en los últimos 100 prompts fue de 3,7e-3, medido como máximo sobre las 49 capas.

## Capacidades

- Lectura interpretativa de representaciones intermedias: proyecta el estado residual de cada capa al espacio de vocabulario, revelando tokens "previstos" varias capas antes que el logit lens.
- Cobertura completa del modelo: 49 mapas (embedding más bloques 0 a 47).
- Soporte de residual multi-flujo: mantiene mapas separados por flujo y una versión colapsada para la media.
- Compatibilidad con el formato de inferencia de Neuronpedia.
- Análisis de convergencia por prompt mediante el CSV incluido (`mean_rel_change`, `max_norm`, tiempos).
- No genera texto ni realiza inferencia: es una herramienta de análisis, no un modelo.

## Casos de uso

- Investigación en mecánica interpretativa: permite identificar en qué capa emerge un concepto intermedio antes de la respuesta final, como en el ejemplo del prompt sobre la moneda del país con forma de bota, donde "Italy" aparece en L24 y "euro" en L40, mientras el logit lens no muestra tokens legibles hasta L46.
- Auditoría de sesgos y planificación interna: al leer qué tokens está "preparando" el modelo capa a capa, se pueden detectar intenciones latentes que no afloran en la salida final.
- Depuración de fallos de razonamiento multi-paso: el lens permite localizar en qué etapa del cómputo se desvía la representación respecto al razonamiento esperado.
- Comparación entre convenciones de lectura (logit lens frente a Jacobian lens): útil para validar metodologías de interpretabilidad en publicaciones y replicaciones.
- Análisis de modelos con residual multi-flujo: el mapa por flujo permite estudiar cómo se distribuye la información entre los cuatro flujos del residual conmutado, algo que la versión colapsada no captura.
- Integración en servidores de inferencia interpretativa: el `.pt` carga con el formato del servidor de Neuronpedia, lo que facilita desplegarlo en paneles de visualización de activaciones.
- Estudio de la dinámica de convergencia del jacobiano: el CSV de convergencia permite analizar la estabilidad del ajuste y detectar prompts con jacobianos anómalos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que aún no ha evaluado cuantitativamente el lens con la evaluación de lectura latente del paper (por ejemplo pass@10 o Recall@10).

## Requisitos de hardware

- El artefacto en sí no requiere GPU para almacenarse (3,9 GB en disco), pero su uso implica cargar el modelo Qwen3.8-Flash-Next-FP8 completo para extraer las activaciones residuales.
- El ajuste se realizó en una única NVIDIA A100-SXM4-80GB con los expertos MoE en FP8 repartidos entre HBM y RAM del host fijada; se desconoce si cabe en GPUs de consumo.
- Para aplicar el lens sobre activaciones ya extraídas basta con memoria suficiente para las matrices fp16 de 2560×2560 (unos 13 MB por capa en la versión colapsada) y el modelo de extracción.
- Opciones de despliegue: el `.pt` es compatible con el servidor de inferencia de Neuronpedia; el `.safetensors` requiere código propio o el repositorio de ajuste `xiayicheng3-code/Qwen3.8FlashNextJ-lens`.
- Latencia y throughput de inferencia del modelo subyacente: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo objetivo | Capas cubiertas | Formato | Licencia |
|---|---|---|---|---|
| Este Jacobian Lens | Qwen3.8-Flash-Next-FP8 | 49 (embedding + 0..47) | `.pt`, `.safetensors` | qwen-community-1.0 |
| Lens de DeepSeek-V4-Flash en Neuronpedia | DeepSeek-V4-Flash | No disponible | Formato Neuronpedia | No disponible |
| Logit lens convencional | Cualquier transformer | Todas | Código propio | No aplica |

No se dispone de datos de rendimiento comparables entre estos artefactos en la información proporcionada.

## Limitaciones y advertencias

- No hay evaluación cuantitativa publicada: el autor no ha puntuado el lens con las métricas del paper (pass@10, Recall@10), por lo que su calidad interpretativa no está validada formalmente.
- El ajuste no convergió según la regla de parada temprana; el cambio relativo mediano en los últimos 100 prompts fue de 3,7e-3, superior al umbral de 0,002.
- Presencia de prompts con jacobianos anómalos: el prompt 990 alcanza `max‖J‖/√d = 895` frente a un valor típico de ~50, aunque con 1.000 prompts su efecto sobre la media es pequeño.
- Dependencia estricta del checkpoint exacto: el lens está ajustado para Qwen3.8-Flash-Next-FP8 y no es transferible a otras variantes o cuantizaciones del modelo.
- Restricciones de licencia: hereda la licencia qwen-community-1.0 del modelo base, que puede imponer condiciones al uso comercial; conviene revisar el enlace de licencia antes de utilizarlo en producción.
- No es un modelo generativo: no puede usarse para inferencia, generación de texto ni tareas de NLP; su uso es exclusivamente analítico.
- Idiomas soportados no declarados; el ajuste se hizo solo con WikiText-103 en inglés.
- El repositorio no incluye los pesos del modelo base, por lo que el usuario debe obtenerlos por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YichengXia/qwen3.8-flash-next-jlens
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/main/LICENSE
- Paper de referencia (Gurnee et al., 2026): https://transformer-circuits.pub/2026/workspace/index.html
- Código de referencia del método: https://github.com/anthropics/jacobian-lens
- Código de ajuste: https://github.com/xiayicheng3-code/Qwen3.8FlashNextJ-lens
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
- Perfil del autor: https://huggingface.co/yicheng768617
