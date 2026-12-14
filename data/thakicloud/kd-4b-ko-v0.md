# ThakiCloud/kd-4b-ko-v0

## Resumen

kd-4b-ko-v0 es una colección de adaptadores LoRA publicada por ThakiCloud sobre el modelo base Qwen/Qwen3.5-4B-Base (Apache-2.0). No se trata de un modelo generativo al uso, sino de adaptadores que implementan el llamado formato "typed-decision": el modelo no redacta texto libre, sino que responde a preguntas tipadas (`choice`, `noul` y `score`) sobre un estado textual de entrada mediante una lectura de probabilidad no autorregresiva con una cabeza de puntero (pointer-head). El repositorio contiene únicamente pesos, sin datos de entrenamiento ni de evaluación.

El objetivo es el razonamiento documental estructurado en coreano: dado un fragmento de documento administrativo, financiero o legal, el adaptador debe seleccionar una opción, responder sí/no o emitir una puntuación sobre una escala. Los datos de entrenamiento combinan benchmarks públicos coreanos (KoBEST, KLUE), un pequeño conjunto sintético propio de ThakiCloud y varios datasets del sector público coreano distribuidos por AI Hub (comprensión lectora de documentos administrativos, financieros y jurídicos).

La relevancia actual es doble: por un lado, explora una alternativa a la generación autorregresiva para tareas de decisión verificable; por otro, publica una evaluación interna con intervalos de confianza y un conjunto sellado (`realdoc_v2`) con verificación criptográfica del benchmark y del scorer. El adaptador recomendado es `kotdaihubv2num2-s1`, aunque el autor aclara explícitamente que no está formalmente promovido como predeterminado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA r16 + pointer-head sobre transformer Qwen/Qwen3.5-4B-Base |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base es de 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería PEFT) |
| Tamano del repositorio | 1,1 GB |
| Tipo de salida | Lectura de probabilidad no autorregresiva (no generación de texto) |
| Adaptadores incluidos | init, kotd-s1, kotdsyn-s1, aihubv2-s1, kotdaihubv2-s1, kotdaihubv2num-s1, kotdaihubv2num2-s1 |
| Fecha de creacion | 2026-09-22 |
| Ultima actualizacion | 2026-09-26 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base y añade adaptadores LoRA de rango 16 junto con una cabeza de puntero que produce una distribución de probabilidad sobre las opciones de la pregunta, en lugar de generar tokens de forma autorregresiva. El formato de decisión tipada distingue tres tipos de pregunta: `choice` (selección entre alternativas), `noul` (respuesta binaria sí/no) y `score` (puntuación sobre una escala de escalones). Esta formulación convierte la tarea en una clasificación estructurada y permite medir calibración (ECE) además de exactitud.

El entrenamiento parte de una reproducción de la receta Kev-4B sobre Qwen3.5-4B-Base, que constituye el brazo `init` (evaluado solo en suites en inglés). Los demás brazos son ajustes delta sobre `init` con learning rate 2e-5, batch 4 con acumulación 2, 2 épocas y semilla 1. Los datos incluyen KoBEST y KLUE (CC-BY-SA-4.0, solo para entrenamiento, no redistribuidos), un conjunto sintético de políticas de ThakiCloud y, para los adaptadores `aihub-*` y `kotdaihub-*`, cuatro datasets públicos de AI Hub: comprensión lectora de documentos administrativos (569), comprensión lectora de documentos financieros y legales (71610), análisis de textos legales y normativos avanzado (71723) y análisis de textos de sentencias y condiciones (580). No se publica ningún dato de entrenamiento ni de evaluación en el repositorio.

## Capacidades

- Decisión tipada sobre texto: responde preguntas `choice`, `noul` y `score` a partir de un estado textual, con salida de probabilidad calibrada.
- Comprensión lectora de documentos en coreano: statutes, documentos administrativos, financieros y jurídicos.
- Calibración explícita: la model card reporta ECE por brazo, lo que permite umbralizar decisiones con confianza conocida.
- Transferencia entre dominios documentales: se evalúa en `transfer_v4` y en el conjunto sellado `realdoc_v2`.
- Multilingüe limitado: coreano e inglés; el entrenamiento específico es coreano.
- No soporta generación de texto libre, tool calling, function calling ni razonamiento multi-paso agéntico: la salida es una lectura de probabilidad, no una secuencia generada.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación de expedientes administrativos: dado el texto de un documento, el adaptador `choice` selecciona la categoría o el órgano competente; la calibración reportada (ECE de 0,029–0,034 en `aihub_dev`) permite fijar umbrales de derivación a revisión humana.
- Verificación de cumplimiento normativo: preguntas `noul` sobre si un contrato o una cláusula cumple una condición legal, con la ventaja de que la salida es una probabilidad y no una explicación generada que pueda alucinar.
- Puntuación de riesgo en documentos financieros: preguntas `score` sobre escalas de exposición o gravedad; el brazo numérico `kotdaihubv2num-s1` alcanza 0,806 en `score` frente a 0,574 del base en el conjunto sellado.
- Triaje de contratos y condiciones de servicio: extracción de decisiones binarias sobre cláusulas (presencia de penalización, cesión de datos, jurisdicción) para enrutar documentos a revisión legal.
- Enrutamiento en pipelines de atención al cliente: clasificación de la consulta entrante en categorías tipadas antes de invocar un modelo generativo, reduciendo coste y latencia en la primera etapa.
- Evaluación comparativa de proveedores: el formato tipado y el conjunto sellado `realdoc_v2` permiten comparar modelos de terceros con preguntas idénticas y un contrato de API claro, como se hizo con Jev y con un Qwen3.8-27B interno.
- Investigación sobre alternativas a la generación autorregresiva: el repositorio sirve como reproducción de la receta Kev-4B y como base para estudiar calibración en tareas de decisión documental.

## Benchmarks y rendimiento

Resultados internos publicados en la model card. `realdoc_v2` es un conjunto sellado de 115 extractos literales de 76 estatutos coreanos en 25 dominios, con 345 preguntas y 322 puntuadas por consenso ciego de tres familias de modelos con veto adversarial. Una pregunta equivale aproximadamente a 1,75 pp en `realdoc_v1` y a 0,31 pp en `realdoc_v2`.

| Brazo | aihub_dev_acc | aihub_dev_ece | ko_reviewed_acc | kotd_dev_acc | numeric_dev_acc | realdoc_v1_acc | realdoc_v2_acc | realdoc_v2_delta_pp | transfer_v4_acc |
|---|---|---|---|---|---|---|---|---|---|
| init (base) | 0,807 | 0,134 | 0,847 | 0,733 | no disponible | 0,911 | 0,801 | — | no disponible |
| kotd-s1 | no disponible | no disponible | 0,839 | 0,880 | no disponible | 0,946 | 0,835 | +3,42 | 0,814 |
| kotdsyn-s1 | no disponible | no disponible | 0,935 | 0,878 | no disponible | 0,946 | no disponible | no disponible | 0,805 |
| aihubv2-s1 | 0,955 | 0,033 | 0,815 | 0,741 | no disponible | 0,911 | no disponible | no disponible | 0,812 |
| kotdaihubv2-s1 | 0,960 | 0,029 | 0,831 | 0,873 | no disponible | 0,946 | no disponible | no disponible | 0,812 |
| kotdaihubv2num-s1 | 0,959 | 0,028 | 0,839 | 0,879 | 0,470 | 0,982 | 0,913 | +11,18 | 0,808 |
| kotdaihubv2num2-s1 | 0,958 | 0,034 | 0,806 | 0,877 | 0,801 | 0,966 | 0,929 | +12,73 | 0,806 |

Comparativas externas en el mismo conjunto de preguntas:

| Sistema | ko_reviewed_acc | kotd_dev_acc | realdoc_v1_consensus_acc | p50_ms |
|---|---|---|---|---|
| kd-4b (kotd-s1) | 0,839 | 0,880 | 0,946 | no disponible |
| Jev (typesafe-ai/jev, API) | 0,933 | 0,818 | 0,974 | 771,9 (con rate limiting de tier gratuito) |
| laya-multilingual (mmBERT-base 322M, CPU) | 0,476 | 0,460 | 0,375 | 691,0 |
| Qwen3.8-27B interno (NVFP4, zero-shot) | 0,871 | 0,895 | 0,804 | 522,7 |

Notas del autor relevantes: las ganancias en `kotd_dev` y `aihub_dev` son en distribución; en el test de estatutos de 57 preguntas ningún adaptador cambia la exactitud de forma medible (delta de ±1–2 preguntas, IC por documento que incluye 0). En `realdoc_v2`, tres semillas de `kotdaihubv2num` puntúan 0,913 / 0,919 / 0,935 (media 0,922) frente a 0,801 del base: +12,1 pp con IC 95% [8,8; 15,7]; frente a un control del mismo tamaño entrenado con 6.000 registros MRC extra en lugar de pares de contraste: +4,2 pp, IC [2,3; 6,3], p=0,0001. La mejora se concentra en `score` (base 0,574 → control 0,691 → numérico 0,806), mientras que `choice` y `noul` están por encima de 0,98 en todos los brazos entrenados. La promoción a predeterminado está en pausa porque la compuerta preregistrada exige además un criterio fuera de distribución que no se detalla en la información disponible.

## Requisitos de hardware

- El repositorio pesa 1,1 GB y contiene solo adaptadores; la inferencia requiere cargar el modelo base Qwen3.5-4B-Base además de los adaptadores.
- VRAM estimada: no disponible en la información proporcionada. Como referencia de orden de magnitud, un transformer de 4B en FP16 requiere del orden de 8 GB solo para pesos, más overhead de activaciones y de la cabeza de puntero.
- GPU recomendadas: no disponible. El autor no publica requisitos ni perfiles de despliegue.
- Viabilidad en GPU de consumo: no confirmada por el autor; por tamaño del base (4B) es plausible en GPUs de consumo con cuantización, pero no hay dato publicado.
- Opciones de despliegue: la librería declarada es PEFT, por lo que el despliegue pasa por cargar el base con Transformers y aplicar el adaptador. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y el formato de salida no autorregresivo probablemente requiere código específico del autor.
- Latencia y throughput: no disponibles para los adaptadores. Los únicos tiempos publicados corresponden a sistemas comparativos (Jev 771,9 ms p50 bajo rate limiting, laya 691,0 ms en CPU, Qwen3.8-27B 522,7 ms).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | realdoc_v1_acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kd-4b-ko-v0 (kotd-s1) | 4B base + LoRA r16 | no disponible | Decisión tipada no autorregresiva | 0,946 | Apache-2.0 | Pesos en Hugging Face |
| TypeSafe AI Jev | no disponible | no disponible | Decisión tipada vía API | 0,974 | no disponible | API (Vercel AI Gateway) |
| Qwen3.8-27B interno | 27B | no disponible | Generación zero-shot con prompt JSON | 0,804 | no disponible | Interno |
| laya-multilingual | 322M (mmBERT-base) | no disponible | Encoder multilingüe sin entrenamiento en coreano | 0,375 | no disponible | Hugging Face (convaiinnovations) |

La comparación con Jev no es concluyente: la pasarela rechaza preguntas `score` con más de 10 escalones, por lo que Jev no aceptó 18 de las 57 preguntas, y en las 39 preguntas de estatutos que ambas APIs aceptaron kd-4b respondió 39/39 frente a 38/39 de Jev, una muestra insuficiente para establecer superioridad o equivalencia.

## Limitaciones y advertencias

- No es un modelo de propósito general: no genera texto, no soporta tool calling ni razonamiento agéntico, y su uso requiere el formato de decisión tipada del autor.
- El adaptador recomendado (`kotdaihubv2num2-s1`) no está formalmente promovido como predeterminado; la compuerta de promoción está en pausa a la espera de un criterio fuera de distribución no detallado.
- Las ganancias en `kotd_dev` y `aihub_dev` son en distribución y no deben extrapolarse a documentos nuevos sin validación propia.
- En el test de estatutos de 57 preguntas ningún adaptador mejora la exactitud de forma medible; el test no detecta efectos por debajo de ~5 pp.
- Calibración irregular: `ko_reviewed_ece` empeora en varios brazos respecto al base (0,082 en `init` frente a 0,151 en `kotdaihubv2num2-s1`), lo que afecta al uso de umbrales de confianza.
- Cobertura lingüística limitada a coreano e inglés; no hay evidencia de rendimiento en castellano.
- Riesgo de alucinación estructuralmente distinto al de un modelo generativo: la salida es una distribución sobre opciones, pero si las opciones no cubren la respuesta correcta el modelo no puede señalarlo.
- Restricciones de datos: los conjuntos de AI Hub se usaron solo para entrenamiento bajo su política de uso y no se redistribuyen; KoBEST y KLUE son CC-BY-SA-4.0 y tampoco se redistribuyen. El repositorio contiene únicamente pesos.
- Licencia Apache-2.0 en los adaptadores, pero el uso comercial debe verificar además las condiciones del modelo base Qwen3.5-4B-Base y de los datasets de entrenamiento.
- Sin descargas ni likes en el momento de la consulta y con etiqueta `research-preview`: no hay evidencia de uso en producción.
- No se publican requisitos de hardware, latencias ni throughput de los adaptadores.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/kd-4b-ko-v0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- TypeSafe AI Jev: https://huggingface.co/typesafe-ai/jev
- laya-multilingual: https://huggingface.co/convaiinnovations/laya-multilingual
- KoBEST: no disponible en la información proporcionada
- KLUE: no disponible en la información proporcionada
- AI Hub (한국지능정보사회진흥원): no disponible en la información proporcionada
