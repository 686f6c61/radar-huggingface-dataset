# Pan-Junyu/LaBraM-at-Scale

## Resumen

LaBraM at Scale es una familia de codificadores (encoders) para electroencefalografía (EEG) desarrollada por Jun-Yu Pan, Ruicheng Yin, Bao-Liang Lu, Dongsheng Li, Wei-Long Zheng y Yansen Wang, y publicada en el repositorio Pan-Junyu/LaBraM-at-Scale. El trabajo escala el marco LaBraM original aumentando tanto el volumen de datos de preentrenamiento como el tamano del codificador, y libera diez modelos con un rango de 5,8 millones a 1.970 millones de parametros, entrenados sobre entre 25.067 y 79.910 horas de senal EEG.

El modelo resuelve el problema de la escasez de datos etiquetados en EEG: en lugar de entrenar desde cero para cada tarea, ofrece representaciones preentrenadas que se adaptan mediante ajuste fino completo (Full-FT), linear probing (LP) o clasificacion compartida con un modelo de lenguaje (EEG-Qwen3). La evaluacion cubre 23 tareas EEG distintas, con resultados de balanced accuracy que permiten comparar el efecto del escalado de datos y de parametros.

La relevancia actual del lanzamiento reside en que sus experimentos muestran que los codificadores grandes mejoran de forma mas consistente con Full-FT que con LP, y que la fraccion de datos util depende de la capacidad del codificador: el rendimiento downstream puede degradarse mientras la perdida de preentrenamiento sigue bajando. Los pesos se distribuyen en formato safetensors bajo licencia MIT, con el codigo y la guia de uso en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para EEG (familia LaBraM escalada) |
| Parametros totales | 5,8M / 46,3M / 369M / 1,97B segun variante (parametros del codificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (senal EEG a 200 Hz, parches de 200 muestras) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma de la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (incluye codificador y cabezas de preentrenamiento) |

## Arquitectura y entrenamiento

LaBraM at Scale parte del marco LaBraM y lo escala en dos ejes: datos y tamano del codificador. Se publican diez codificadores organizados en tres familias de datos de preentrenamiento: Quark (25.067 horas, 5,8M a 1,97B parametros), Atom (49.628 horas, 5,8M a 369M) y Molecule (79.910 horas, 5,8M a 369M). Las variantes de tamano son B (5,8M), L (46,3M), H (369M) y G (1,97B, solo en Quark). La entrada son senales EEG de forma [canales, tiempo] en float32 a 200 Hz, procesadas con tokenizadores especificos por familia.

El preentrenamiento emplea las cabezas incluidas en los pesos y una normalizacion de entrada distinta por familia: Quark y Atom escalan la senal por 1/100, mientras que Molecule aplica z-score por canal con recorte a ±15. La evaluacion se realiza en tres regimenes: ajuste fino completo, linear probing con y sin pooling, y una clasificacion compartida EEG-Qwen3. Los experimentos de fraccion de datos indican que la escala de datos util depende de la capacidad del codificador y que el rendimiento downstream puede caer aunque la perdida de preentrenamiento continue disminuyendo. No se detalla en la informacion disponible el numero total de tokens de preentrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Extraccion de representaciones EEG preentrenadas para 23 tareas downstream distintas.
- Ajuste fino completo (Full-FT) sobre tareas etiquetadas con senales a 200 Hz.
- Linear probing con pooling y sin pooling sobre las representaciones congeladas.
- Clasificacion compartida EEG-Qwen3, combinando el codificador con Qwen3-8B.
- Tokenizadores especificos por familia de datos (Quark, Atom, Molecule).
- Entrada multicanal con nombres de canal (`ch_names`) y etiquetas enteras.
- Pesos en safetensors cargables con la libreria safetensors y huggingface_hub.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Investigacion en decodificacion de EEG: usar los codificadores como punto de partida para tareas de clasificacion con pocas etiquetas, aprovechando el preentrenamiento sobre decenas de miles de horas.
- Clasificacion de estados mentales o cognitivos: ajuste fino sobre senales multicanal a 200 Hz para tareas de balanced accuracy, con seleccion de variante segun recursos.
- Deteccion de eventos en senal EEG: emplear linear probing para prototipado rapido antes de comprometer recursos en Full-FT.
- Integracion con modelos de lenguaje: usar la configuracion EEG-Qwen3 para tareas que requieran combinar representaciones EEG con razonamiento textual.
- Reproduccion de benchmarks: los manifiestos y CSV de resultados permiten replicar las 32 configuraciones de Full-FT y 29 de LP.
- Estudio del escalado datos-parametros: comparar familias Quark, Atom y Molecule para analizar cuando el aumento de datos deja de aportar rendimiento.
- Desarrollo de pipelines de investigacion clinica: cargar pesos con safetensors y ejecutar los entrypoints de FT y LP del repositorio de codigo.

## Benchmarks y rendimiento

Resultados de balanced accuracy media en 23 tareas EEG (segun la model card):

| Modelo | Parametros del codificador | Horas de preentrenamiento | Full-FT (%) | LP (%) |
|---|---:|---:|---:|---:|
| Quark-B | 5,8M | 25.067 | 52,91 | 52,83 |
| Quark-L | 46,3M | 25.067 | 53,50 | 53,98 |
| Quark-H | 369M | 25.067 | 54,51 | 52,37 |
| Quark-G | 1,97B | 25.067 | 57,22 | 54,33 |
| Atom-B | 5,8M | 49.628 | 54,74 | 52,71 |
| Atom-L | 46,3M | 49.628 | 57,07 | 53,53 |
| Atom-H | 369M | 49.628 | 57,37 | 53,54 |
| Molecule-B | 5,8M | 79.910 | 55,34 | 51,71 |
| Molecule-L | 46,3M | 79.910 | 56,70 | 53,30 |
| Molecule-H | 369M | 79.910 | 58,02 | 53,88 |
| Atom-B* | 5,8M | 49.628 | 55,11 | 53,35 |
| Atom-L* | 46,3M | 49.628 | 59,05 | 54,09 |
| Atom-H* | 369M | 49.628 | 58,86 | 54,25 |

Segun la model card, Atom-L* alcanza 59,05% en Full-FT, superando a REVE Large en 3,61 puntos porcentuales con un codificador de 46,3M de parametros; Quark-G alcanza 54,33% en LP, superando a CodeBrain en 1,24 puntos; y Molecule-H con Qwen3-8B alcanza 50,50 ± 2,17% en las 23 tareas. Los resultados completos por tarea y por semilla estan en los CSV enlazados en el repositorio.

## Requisitos de hardware

- El conjunto de pesos por defecto ocupa aproximadamente 13,3 GB; el repositorio completo, 15,5 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; depende de la variante (5,8M a 1,97B parametros) y del regimen (Full-FT requiere mas memoria que LP).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: las variantes B y L (5,8M y 46,3M de parametros) son manejables en GPU de consumo por tamano, pero no se confirma en la documentacion disponible.
- Opciones de despliegue: entrypoints propios del repositorio (`scripts/run_eval.sh`, `scripts/download_checkpoint.py`), carga con safetensors y huggingface_hub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/datos | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaBraM at Scale (Atom-L*) | 46,3M | 49.628 h EEG | 59,05% Full-FT | MIT | Hugging Face |
| REVE Large | no disponible | no disponible | referencia superada en 3,61 pp | no disponible | no disponible |
| CodeBrain | no disponible | no disponible | referencia superada en 1,24 pp en LP | no disponible | no disponible |

Los datos de REVE Large y CodeBrain solo aparecen como referencias de comparacion en la model card; no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no aplica a generacion de texto; el modelo es un codificador EEG, aunque la configuracion EEG-Qwen3 hereda los riesgos del modelo de lenguaje.
- Limitaciones de contexto e idioma: la etiqueta de idioma es `en`; la entrada esta restringida a senales EEG a 200 Hz con formato y normalizacion especificos por familia.
- La normalizacion es distinta por familia (1/100 en Quark y Atom, z-score con recorte ±15 en Molecule); usar la incorrecta degrada los resultados.
- El rendimiento downstream puede disminuir mientras la perdida de preentrenamiento baja, segun los experimentos de fraccion de datos.
- Licencia MIT: permite uso comercial, pero no se detallan garantias ni limitaciones adicionales.
- No se documentan cuantizaciones ni opciones de despliegue estandar, lo que complica la integracion en produccion.
- El numero de descargas (140) y de likes (0) es bajo, lo que sugiere poca validacion externa hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/Pan-Junyu/LaBraM-at-Scale
- Paper en arXiv: https://arxiv.org/abs/2611.03165
- PDF: https://arxiv.org/pdf/2611.03165
- Codigo: https://github.com/AlbertMentat/LaBraM-at-Scale
- Pagina del proyecto: https://albertmentat.github.io/LaBraM-at-Scale/
- Guia de uso: https://github.com/AlbertMentat/LaBraM-at-Scale/blob/main/docs/USAGE.md
- Resultados Full-FT: https://github.com/AlbertMentat/LaBraM-at-Scale/blob/main/site/assets/results_ft.csv
- Resultados LP: https://github.com/AlbertMentat/LaBraM-at-Scale/blob/main/site/assets/results_lp.csv
- Resultados por tarea: https://github.com/AlbertMentat/LaBraM-at-Scale/blob/main/site/assets/results_per_task.csv
- Guia del conjunto best-full-ft: https://huggingface.co/Pan-Junyu/LaBraM-at-Scale/blob/main/best-full-ft/README.md
