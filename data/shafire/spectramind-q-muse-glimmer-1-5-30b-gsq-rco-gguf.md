# shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF

## Resumen

SpectraMind Q Muse Glimmer 1.5 30B GSQ-RCO es una colección de cuatro fine-tunes independientes del modelo base ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO, publicados en formato GGUF para inferencia local con llama.cpp. El autor, shafire, los distribuye como repositorio de solo pesos cuantizados en precisión mixta (GSQ-RCO) con niveles IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S, cada uno acompañado de su tokenizador y plantilla de chat. Los pesos completos del modelo base ascienden a 27.854.794.240 parámetros, aunque la nomenclatura comercial los etiqueta como "30B".

El problema que resuelve es el despliegue de un modelo de ~28.000 millones de parámetros en hardware doméstico: los ficheros GGUF van de 10,99 GB (IQ2_XS) a 13,44 GB (IQ3_S), lo que permite ejecutar el modelo con menos de 16 GB de VRAM/almacenamiento en tarjetas de consumo. La reciente publicación (22 de diciembre de 2026) y la distribución vía BitTorrent con web seed de Hugging Face lo hacen relevante para entornos con conectividad limitada o despliegues offline.

El proyecto apunta a usos de asistente de investigación y generación de texto conversacional en inglés, con licencia Apache 2.0. Todos los ficheros están alineados con el pipeline `text-generation` y son compatibles con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer 1.5; no se detalla si es transformer, MoE o híbrido) |
| Parametros totales | 27.854.794.240 (~27,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S (precisión mixta GSQ-RCO con imatrix) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Metadatos adicionales del repositorio:

| Dato | Valor |
|---|---|
| Tamano del repo | 48,9 GB |
| Descargas | 3002 |
| Likes | 1 |
| Creado | 2026-12-22 |
| Actualizado | 2026-12-24 |
| Modelo base | ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF |
| Revision base | 50d3ef7c9a9df569ab7ada95cb9bd816bb9279e1 |
| Relacion con base | finetune |
| Libreria | gguf |

Ficheros GGUF y metricas de perdida:

| Variante | Tamano | Perdida del padre | Perdida afinada | Paso seleccionado |
|---|---:|---:|---:|---:|
| IQ2_XS | 10,99 GB | 2,2169 | 1,8830 | 150 |
| IQ2_S | 11,81 GB | 2,1866 | 1,8531 | 150 |
| IQ3_XXS | 12,63 GB | 2,2842 | 1,9010 | 150 |
| IQ3_S | 13,44 GB | 2,1170 | 1,7898 | 150 |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo base Muse-Glimmer 1.5 en la información proporcionada (no se especifica si es un transformer denso, un MoE o una arquitectura híbrida). Lo que sí se documenta es el proceso de ajuste: el autor parte de ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF, que ya viene cuantizado en precisión mixta GSQ-RCO con matriz de importancia (imatrix), y aplica supervisión fine-tuning (SFT) sobre esa base. Se subraya explícitamente que el ajuste es supervisado, no hay referencia a RLHF ni DPO.

Los cuatro GGUF publicados representan cuatro fine-tunes independientes, todos detenidos en el paso 150 de entrenamiento. Cada fichero incluye pesos, tokenizador y plantilla de chat, de modo que el despliegue con llama.cpp es autocontenido. Las cuantizaciones IQ2/IQ3 emplean la matriz de importancia (imatrix) generada por llama.cpp para reducir la pérdida en las capas más sensibles. No se informa del número de tokens de entrenamiento, composición del dataset ni detalles de la precisión mixta GSQ-RCO más allá del nombre.

## Capacidades

- Generación de texto conversacional en inglés.
- Asistencia de investigación ("research-assistant" es uno de los tags oficiales del repositorio).
- Inferencia completamente offline: el modelo está diseñado para ejecutarse sin conectividad, incluyendo la descarga vía BitTorrent.
- Compatibilidad con tokenizador y plantilla de chat embebida en cada GGUF, integrable en pipelines de llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Razonamiento y código: no disponible explícitamente; no hay evidencia documentada en la información proporcionada.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Vision / audio / modo thinking: no disponible.

## Casos de uso

- **Asistente de investigación en local**: el modelo puede ejecutarse en estaciones de trabajo sin internet usando los GGUF IQ2/IQ3, procesando consultas en inglés y generando borradores de análisis con la plantilla de chat embebida. Adecuado por el tamaño (27,9 B) y el reparto offline vía BitTorrent.
- **Despliegue en portátiles o PCs con GPU de consumo**: el fichero IQ2_XS de 10,99 GB cabe en tarjetas de 12-16 GB cuantificado a 2 bits, permitiendo generación de texto en entornos domésticos sin servidor.
- **Generación de texto conversacional en inglés**: uso como chatbot en inglés en aplicaciones de escritorio con llama.cpp, aprovechando el fine-tuning supervisado y la plantilla de chat incluida.
- **Entornos con conectividad restringida o air-gapped**: la distribución BitTorrent con web seed pinneada y magnet URI permite replicar los pesos sin depender del CDN de Hugging Face, útil en laboratorios cerrados.
- **Evaluación de cuantizaciones de precisión ultra-baja (IQ2/IQ3)**: el repo expone explícitamente las cuatro variantes con sus pérdidas en el split de desarrollo, sirviendo como material de referencia para estudios sobre cuantización a 2-3 bits.
- **Prototipado con pipelines CI/CD de llama.cpp**: al ser un GGUF autocontenido y compatible con endpoints, se puede automatizar su descarga y arranque en contenedores para pruebas de generación de texto en inglés.
- **Benchmark comparativo frente a cuantizaciones Q4/Q5**: el autor incluye resultados de una muestra de 50 preguntas frente a modelos SpectraMind Q anteriores, útil como referencia interna en proyectos de selección de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Los únicos datos de rendimiento proporcionados son:

| Metrica | Valor |
|---|---|
| Perdida en desarrollo (28 ejemplos), IQ2_XS | 1,8830 |
| Perdida en desarrollo (28 ejemplos), IQ2_S | 1,8531 |
| Perdida en desarrollo (28 ejemplos), IQ3_XXS | 1,9010 |
| Perdida en desarrollo (28 ejemplos), IQ3_S | 1,7898 |
| Muestra de 50 preguntas, IQ3_XXS | 35/50 aciertos |
| Muestra de 50 preguntas, SpectraMind Q4 AtomicChat | 35/50 aciertos |
| Muestra de 50 preguntas, SpectraMind Q5 AtomicChat | 38/50 aciertos |
| Mediana de tiempo de respuesta, IQ3_XXS | 10,81 s |
| Mediana de tiempo de respuesta, SpectraMind Q4 | 6,12 s |

Caveats declarados por el autor: la pérdida se calcula sobre los mismos 28 ejemplos usados para seleccionar checkpoints, por lo que no sirve para estimar rendimiento en tareas nuevas. En algunas pruebas de IQ hubo transferencias en segundo plano, por lo que las diferencias de tiempo deben interpretarse con cautela.

## Requisitos de hardware

- **VRAM estimada (inferencia)**:
  - IQ2_XS (10,99 GB de pesos): ~11-13 GB de VRAM, dependiendo de la longitud de contexto.
  - IQ2_S (11,81 GB): ~12-14 GB.
  - IQ3_XXS (12,63 GB): ~13-15 GB.
  - IQ3_S (13,44 GB): ~14-16 GB.
  - Estas estimaciones asumen offload completo en GPU; el offload parcial reduce la VRAM a costa de throughput.
- **GPU recomendadas**:
  - RTX 4090 (24 GB): encaje cómodo de todas las variantes con contexto amplio.
  - RTX 4080 / 4070 Ti (16 GB): IQ2_XS e IQ2_S caben; IQ3_S va justo.
  - RTX 4060 Ti 16 GB y RTX 4070 (12 GB): IQ2_XS viable; IQ2_S apurado.
  - A100 40/80 GB y H100 80 GB: sobradas, más relevantes para servir múltiples peticiones.
- **Consumer GPU**: sí, cabe en RTX 4090, RTX 4080, RTX 4060 Ti 16 GB y tarjetas con 12 GB o más para las variantes IQ2. También puede ejecutarse en Apple Silicon unificado con 16 GB o más usando llama.cpp.
- **Opciones de despliegue**:
  - llama.cpp (soporte nativo GGUF, cuantizaciones IQ2/IQ3 con imatrix).
  - Ollama: importación posible de GGUF (no confirmado explícitamente en la model card).
  - vLLM: solo si se convierte a safetensors y se reconstruye desde el base (no es un formato GGUF directo).
  - TGI: no soporta GGUF de forma general; requiere conversión.
- **Latencia y throughput**: el autor reporta 10,81 s de mediana por respuesta en IQ3_XXS (12,63 GB) frente a 6,12 s en un Q4 de 17,93 GB, en un equipo personal sin GPU especificada. No hay datos de tokens/s ni de hardware de referencia detallado.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpectraMind Q Muse Glimmer 1.5 30B (IQ3_S) | ~27,9 B | 13,44 GB | no disponible | Apache 2.0 | Hugging Face + BitTorrent |
| SpectraMind Q Muse Glimmer 1.5 30B (IQ2_XS) | ~27,9 B | 10,99 GB | no disponible | Apache 2.0 | Hugging Face + BitTorrent |
| SpectraMind Q4 AtomicChat (modelo anterior) | no disponible | 17,93 GB | no disponible | no disponible | Hugging Face |
| SpectraMind Q5 AtomicChat (modelo anterior) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF (base) | ~27,9 B | no disponible | no disponible | no disponible | Hugging Face |

Las comparativas externas (otros 30B en GGUF como Llama, Qwen o Mixtral) no se han documentado en la información proporcionada. La única referencia de rendimiento interno es la muestra de 50 preguntas donde IQ3_XXS empató con el Q4 AtomicChat anterior (35/50) y quedó por detrás del Q5 (38/50), aunque con tiempos de respuesta aproximadamente 1,77 veces más lentos (10,81 s frente a 6,12 s).

## Limitaciones y advertencias

- **Solo inglés**: el campo `language` del repo indica exclusivamente `en`; el comportamiento en castellano u otros idiomas no está validado.
- **Riesgo de alucinación**: es un fine-tune supervisado sobre una cuantización de 2-3 bits; la pérdida de precisión en pesos puede degradar la coherencia factual. No hay benchmarks de alucinación publicados.
- **Cuantización ultra-baja**: los niveles IQ2 e IQ3 están asociados a truncamiento agresivo; el propio autor reconoce que las pérdidas en desarrollo no son un predictor fiable de rendimiento en tareas nuevas.
- **Metodología de selección**: los 28 ejemplos de desarrollo se usaron tanto para elegir checkpoint como para medir pérdida, lo que sesga la comparación.
- **Tiempos de respuesta**: las pruebas de latencia se hicieron con transferencias en segundo plano; los tiempos reportados pueden estar infravalorados en condiciones limpias.
- **Contexto y arquitectura no documentados**: la ausencia de especificaciones de ventana de contexto y arquitectura complica la planificación de despliegues en producción.
- **Licencia**: Apache 2.0 permite uso comercial, pero el repositorio incluye `USAGE_POLICY.md` y `NOTICE.txt` adicionales que conviene revisar antes de producción.
- **Compatibilidad**: aunque el tag indica `endpoints_compatible`, la única vía de despliegue documentada es llama.cpp; vLLM y TGI requieren conversión previa.
- **Repositorio reciente y poco validado**: creado el 22 de diciembre de 2026 y con 1 solo like, la comunidad aún no ha validado la calidad de los fine-tunes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Referencias arXiv citadas en tags: arxiv:2604.18556 y arxiv:2605.00649
- Licencia: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/blob/main/LICENSE
- Atribucion: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/blob/main/NOTICE.txt
- Politica de uso: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/blob/main/USAGE_POLICY.md
- Torrent IQ2_XS: https://academictorrents.com/details/c38599ca78284e9aa054b10f1097d274b7b6e97d
- Torrent IQ2_S: https://academictorrents.com/details/cbb663e9a311d42fcf13637e436f3b965619e0cd
- Torrent IQ3_XXS: https://academictorrents.com/details/adc62293be86ae046a876a088cdfad8fdedcabf5
- Torrent IQ3_S: https://academictorrents.com/details/780fa50f75005ec08cc94222969ae3135943e066
- Proyecto llama.cpp (soporte GGUF e imatrix): https://github.com/ggml-org/llama.cpp
