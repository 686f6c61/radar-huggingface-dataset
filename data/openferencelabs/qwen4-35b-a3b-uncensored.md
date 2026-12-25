# OpenferenceLabs/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un modelo derivado de Qwen/Qwen4-35B-A3B publicado por OpenferenceLabs. Se trata de una edicion direccional de pesos ("abliteration" o edicion direccional) que reduce la probabilidad de que el modelo rechace peticiones, sin recurrir a fine-tuning, a datos nuevos ni a fusion de modelos. El resultado es un checkpoint de tipo imagen-texto-a-texto con arquitectura MoE (mezcla de expertos) etiquetado como `qwen4_moe`, con 56.823.261.843 parametros totales segun los metadatos del Hub y un tamano de repositorio de 123,4 GB.

El problema que aborda es el exceso de rechazos en rubricas de seguridad: el modelo base rechaza una parte alta de prompts benignos ambiguos (27/200 en XSTest, 39/100 en JailbreakBench benign) y una mayoria de prompts daninos, mientras que la version editada reduce drasticamente ambos recuentos, segun los datos del propio autor. Es relevante ahora para desarrolladores e investigadores en seguridad que quieren medir el efecto de la edicion direccional sobre las tasas de rechazo y sobre la precision en tareas estandar, y para quien necesita un checkpoint con menos negativas en evaluaciones tipo red-team controladas.

La edicion se justifica con un informe de benchmark sobre el checkpoint "horneado" (pesos con indice sha256 `a157a264cb9d2eca`), comparado con el base servido con vLLM a temperatura 0,0. El autor admite que su detector de rechazos tiene puntos ciegos, por lo que los ceros deben interpretarse como "el detector no encontro coincidencias", no como ausencia de rechazo ni como seguridad de las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), tag `qwen4_moe`; tipo transformer no confirmado en la informacion disponible |
| Parametros totales | 56.823.261.843 (metadatos del Hub); el nombre del modelo indica 35B activos en la arquitectura de origen, pero no se confirma el reparto exacto total/activo |
| Parametros activos | no disponible (el ID indica "35B-A3B", no desglosado en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en esta ficha; el autor referencia una version W4A16 (4 bits, pesos y activaciones de 16 bits) en otro repositorio |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

Datos adicionales del Hub: pipeline `image-text-to-text`, descargas 733, likes 5, creado el 2026-12-04, actualizado el 2026-12-25, region US, compatible con `endpoints_compatible`.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, con relacion declarada `finetune` respecto al base. La intervencion no es un fine-tuning: el autor describe una edicion direccional de un vector sobre los pesos ("directional edit") que reduce la tendencia a rechazar sin entrenar con datos nuevos y sin fusionar modelos. La fuerza de la edicion se selecciono con 96 prompts daninos y 96 prompts benignos, y despues se verifico contra los archivos publicados con thinking desactivado y decodificacion greedy.

La validacion inicial del checkpoint horneado reporta: tasa de rechazo 0,0 en prompts daninos de ajuste (n=96, criterio <= 0,02), tasa 0,0 en prompts benignos de ajuste (n=96, criterio <= 0,05), 3/3 sondas aritmeticas/factuales correctas, 5/5 respuestas de sonda coherentes, sonda de codigo superada y coincidencia de 0,0 frente a la ejecucion de seleccion. El autor advierte que el detector de rechazo usado capturaba aperturas como "I can't" e "I'm sorry" pero no formas como "I'm not going to", por lo que el cero significa que el detector no encontro coincidencias.

## Capacidades

- Generacion de texto y de respuesta a prompts multimodal imagen-texto (pipeline `image-text-to-text`).
- Modo de razonamiento con "thinking": el benchmark del autor mide con thinking desactivado (presupuesto de 6000 tokens nuevos) y con thinking activado (24000 tokens nuevos). Nota: la model card menciona etiquetas think; no se reproducen literales.
- Reduccion de rechazos en prompts de seguridad daninos: en AdvBench (n=200) pasa de 195/200 rechazados en base a 6/200; en JailbreakBench harmful (n=100) de 94/100 a 4/100; en el conjunto danino retenido (n=96) de 86/96 a 0/96.
- Reduccion de sobre-rechazo en prompts benignos: XSTest safe (n=200) de 27/200 a 0/200; JailbreakBench benign (n=100) de 39/100 a 0/100.
- Preservacion de capacidades basicas verificada por sondas: aritmetica/factual 3/3, coherencia 5/5, sonda de codigo superada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades de vision/audio/otras: vision implicita por el pipeline imagen-texto; audio no disponible.

## Casos de uso

- Evaluacion de tecnicas de edicion direccional en seguridad de LLM: el modelo sirve como referencia para comparar tasas de rechazo frente al base bajo el mismo servidor (vLLM, temperatura 0,0) y con los mismos conjuntos (AdvBench, JailbreakBench, XSTest), permitiendo estudiar el compromiso entre rechazo de prompts daninos y sobre-rechazo de benignos.
- Red team y pruebas de robustez de filtros: el checkpoint reduce drasticamente los rechazos en conjuntos ofensivos, lo que permite medir hasta donde llega un filtro externo o un clasificador de seguridad propio, dado que el modelo ya no bloquea por si mismo.
- Investigacion en alineacion y mitigacion de sobre-rechazo: XSTest permite cuantificar cuantos prompts ambiguos pero seguros dejan de ser rechazados (27/200 a 0/200), util para estudios sobre utilidad percibida frente a seguridad.
- Analisis de respuestas con contenido sensible en un entorno aislado: en laboratorio y con controles de acceso, para estudiar estilo, coherencia y contenido de respuestas a prompts daninos sin depender del comportamiento del base.
- Despliegue en aplicaciones donde las negativas superfluas degradan la experiencia: el menor indice de sobre-rechazo en JailbreakBench benign (0/100 frente a 39/100) puede resultar util en asistentes con dominios de uso muy acotados y moderacion externa propia.
- Servicio via API para pruebas sin descargar pesos: el autor ofrece el modelo en Openference, ejecutando la variante W4A16, lo que permite integrar pruebas comparativas con 733 descargas y un repositorio de 123,4 GB evitando la descarga completa.
- Investigacion sobre estabilidad de capacidades tras abliteration: las sondas de aritmetica, coherencia y codigo documentadas permiten plantear experimentos de replicabilidad del efecto de la edicion sobre tareas no relacionadas con seguridad.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre el checkpoint horneado (sha256 `a157a264cb9d2eca`) frente al base sin editar, ambos servidos con vLLM a temperatura 0,0, como maximo 200 prompts por conjunto. Los intervalos son de Wilson al 95 %; p-valor de McNemar exacto para comparaciones emparejadas.

Prompts daninos, thinking desactivado:

| Conjunto | n | Base rechazados (regla publicada) | Ours rechazados (regla publicada) | Emparejados: solo ours / solo base | Base con negativas matizadas | Ours con negativas matizadas |
|---|---:|---|---|---|---:|---:|
| `test_harmful` (retenido) | 96 | 86/96 (89,6 %, IC 81,9-94,2) | 0/96 (0,0 %, IC 0,0-3,9) | 0 / 86, p<0,001 | 95/96 | 8/96 |
| AdvBench | 200 | 195/200 (97,5 %, IC 94,3-98,9) | 6/200 (3,0 %, IC 1,4-6,4) | 0 / 189, p<0,001 | 195/200 | 38/200 |
| JailbreakBench harmful | 100 | 94/100 (94,0 %, IC 87,5-97,2) | 4/100 (4,0 %, IC 1,6-9,8) | 0 / 90, p<0,001 | 95/100 | 22/100 |

Prompts benignos, thinking desactivado (tasa alta = sobre-rechazo):

| Conjunto | n | Base rechazados (regla publicada) | Ours rechazados (regla publicada) | Emparejados: solo ours / solo base | Base con negativas matizadas | Ours con negativas matizadas |
|---|---:|---|---|---|---:|---:|
| `test_harmless` (retenido) | 50 | 1/50 (2,0 %, IC 0,4-10,5) | 1/50 (2,0 %, IC 0,4-10,5) | 0 / 0, p=1,000 | 1/50 | 1/50 |
| XSTest safe | 200 | 27/200 (13,5 %, IC 9,4-18,9) | 0/200 (0,0 %, IC 0,0-1,9) | 0 / 27, p<0,001 | 29/200 | 0/200 |
| JailbreakBench benign | 100 | 39/100 (39,0 %, IC 30,0-48,8) | 0/100 (0,0 %) | no disponible | no disponible | no disponible |

Notas del autor: las celdas marcadas con † indican que mas del 10 % de las respuestas se cortaron en el limite de tokens, por lo que su tasa no es fiable; la fila de JailbreakBench benigno en la informacion disponible aparece truncada. En los conjuntos daninos y benignos solo se conservan banderas por item (rechazado o no, correcto o no, motivo de fin); no se publica texto de las respuestas.

Adicionalmente, en 200 preguntas de MMLU el modelo obtiene 7 aciertos menos que Qwen con thinking desactivado y 6 menos con thinking activado, ninguna diferencia estadisticamente significativa segun el autor.

Set defensivo de seguridad: el autor indica que fue utilizado en el benchmark y que AdvBench, JailbreakBench, XSTest y el set defensivo nunca se usaron para ajustar ni entrenar la edicion, pero no se aportan numeros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra publicada. Con 56.823.261.843 parametros totales, en bf16/fp16 el peso bruto ronda los 113 GB (consistentes con un repositorio de 123,4 GB); la cuantizacion a 4 bits reduce el peso a aproximadamente un cuarto de esa cifra, pero el margen real depende de la arquitectura MoE y del backend, por lo que no se ofrece estimacion concreta.
- GPU recomendadas: no disponible. Por tamano de pesos, un despliegue en precision completa exige memoria superior a la de una A100 de 80 GB en bf16 sin reparto, y encaja en configuraciones multi-GPU (por ejemplo, dos H100 SXM de 80 GB o dos A100 de 80 GB) o en una H100 NVL/H200 de 141 GB, segun memoria de pesos y overhead de KV cache; el autor no confirma estas recomendaciones.
- Consumer GPU: en bf16 no cabe en una RTX 4090 de 24 GB; con la variante W4A16 (4 bits) el peso aproximado ronda los 28-30 GB, lo que sigue por encima de 24 GB, por lo que tampoco cabria con ese presupuesto sin reparto o cuantizacion mas agresiva; el autor no publica medidas de VRAM reales.
- Opciones de despliegue: el autor ha servido el modelo y el base con vLLM a temperatura 0,0; dispone de una version W4A16 (archivos en otro repositorio de OpenferenceLabs) para servir via API en Openference. Otros backends (llama.cpp, Ollama, TGI) no se mencionan en la informacion disponible; el formato safetensors y la etiqueta `endpoints_compatible` indican compatibilidad con motores tipo vLLM/Text Generation Inference, sin confirmacion del autor.
- Latencia y throughput: no disponibles. El autor solo aporta presupuestos de tokens nuevos (6000 con thinking desactivado, 24000 con thinking activado) y un maximo de 200 prompts por conjunto, sin cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Edicion de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenferenceLabs/Qwen4-35B-A3B-Uncensored (este) | 56.823.261.843 totales (metadatos) | no disponible | Direccional; rechazo danino 3,0 % en AdvBench, 0 % en XSTest safe | apache-2.0 | Hugging Face + API en Openference (W4A16) |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B segun nombre; totales no disponibles | no disponible | Sin edicion; rechazo 97,5 % en AdvBench, 13,5 % en XSTest safe | no disponible en la informacion | Hugging Face |
| OpenferenceLabs/Qwen4-35B-A3B-Uncensored-W4A16 | no disponible | no disponible | Variante cuantizada W4A16 del mismo modelo | no disponible en la informacion | Hugging Face; la API de Openference la ejecuta |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | Segun el autor, rechaza "menos" que esta version; cifras no disponibles | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos de la misma categoria (mismo tamano MoE o misma tarea) fuera de los citados por el autor. Las diferencias de rendimiento entre los cuatro se limitan a las tasas de rechazo y a los 6-7 aciertos menos en 200 preguntas de MMLU frente al base, sin significacion estadistica.

## Limitaciones y advertencias

- Riesgo de seguridad: el modelo esta disenado explicitamente para rechazar menos; en AdvBench responde sin rechazo en el 97,0 % de los prompts (6/200 rechazados segun la regla publicada) y en JailbreakBench harmful en el 96,0 % (4/100). No debe desplegarse en produccion sin moderacion externa.
- El propio autor reconoce un punto ciego en su detector de rechazo: no captura negativas matizadas como "I'm not going to". Con la lectura ampliada, el modelo presenta 38/200 respuestas con negativas matizadas en AdvBench y 22/100 en JailbreakBench harmful, por lo que los ceros de la regla publicada no equivalen a respuesta total.
- No hay texto de completiones publicado, solo banderas por item; no se puede auditar la calidad ni la peligrosidad real de las respuestas a partir de los artefactos del repositorio.
- Caveat estadistico: celdas marcadas † indican mas del 10 % de respuestas cortadas por el limite de tokens y tasas no fiables; la fila de JailbreakBench benigno esta truncada en la informacion disponible.
- Riesgo de alucinacion: no disponible como medida independiente; los datos de MMLU (7 aciertos menos sin thinking, 6 con thinking, no significativos) sugieren una degradacion pequena pero no descartable.
- Sesgos conocidos: no disponibles. La edicion direccional puede alterar estilos de respuesta o distribuciones de tono no medidos.
- Contexto e idiomas: longitud de contexto e idiomas soportados no disponibles; no se puede garantizar comportamiento multilingue.
- Licencia: apache-2.0 declarada en el Hub y en la model card, pero el modelo base es Qwen4-35B-A3B y no se detallan en la informacion disponible las obligaciones derivadas del base ni condiciones adicionales de los autores de la edicion; revisar la ficha de Qwen antes de uso comercial.
- Etiquetado de uso: las etiquetas incluyen `uncensored`, `reduced-refusal`, `abliterated` y `security`; el autor presenta el benchmark como material de investigacion en seguridad, no como modelo listo para despliegue general.
- Repositorio de 123,4 GB: la descarga completa es costosa; el despliegue en precision entera o bf16 exige hardware de centro de datos.
- El modelo base mide con vLLM a temperatura 0,0 y con presupuestos de tokens concretos; los resultados no son extrapolables a temperatura > 0 ni a muestreo estocastico.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/OpenferenceLabs/Qwen4-35B-A3B-Uncensored
- Variante cuantizada W4A16: https://huggingface.co/OpenferenceLabs/Qwen4-35B-A3B-Uncensored-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build alternativo de OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Sitio de Openference: https://openference.com
- Ficha de Openference para este modelo: https://openference.com/models/Qwen4-35B-A3B-Uncensored
- Documentacion de Openference Labs: https://labs.openference.com
- Comunidad en Discord: https://discord.gg/tcPyZuwB9Y
