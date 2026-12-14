# nerun/Nemotron-3.5-Bolt-E4B-MTP-Drafter-GGUF

## Resumen

Nemotron-3.5-Bolt-E4B-MTP-Drafter-GGUF es una cuantización en formato GGUF del modelo borrador (drafter) hyukudan/Nemotron-3.5-Bolt-E4B-MTP-Drafter, publicada por el usuario nerun. No es un modelo generativo generalista, sino un drafter de decodificación especulativa basado en Multi-Token Prediction (MTP) entrenado específicamente para acelerar la inferencia del modelo objetivo NVIDIA-Nemotron-3.5-Bolt-E4B. Su función es proponer varios tokens candidatos por paso que el modelo principal verifica en paralelo, reduciendo la latencia de generación sin alterar la distribución de salida del modelo objetivo.

El repositorio ocupa 1,1 GB y contiene pesos en GGUF listos para usarse con llama.cpp y su servidor `llama serve`. La model card documenta mediciones reproducibles en una GPU AMD RX 6600M de 8 GB con backend Vulkan, donde el drafter en Q8_0 alcanza hasta 2,06× de aceleración sobre la inferencia sin borrador (97,12 t/s frente a 47,07 t/s) con n-max 4 y una tasa de aceptación del 56 %. Es relevante ahora porque la decodificación especulativa con drafters MTP dedicados se ha convertido en una de las técnicas más efectivas para mejorar el throughput en GPUs de consumo, y este repositorio ofrece una variante cuantizada que supera al DFlash distribuido junto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (drafter MTP para decodificación especulativa; el modelo objetivo es de la familia Nemotron-3.5-Bolt-E4B) |
| Parametros totales | no disponible (el recuento de parámetros del repositorio no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el drafter; en los ejemplos de uso se configura el modelo objetivo con `-c 65536` |
| Tipos de cuantizacion | GGUF; la model card reporta mediciones con F32, F16, BF16 y Q8_0, y recomienda Q8_0 |
| Idiomas soportados | en, es, ja, zh, fr, de, it, pt |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un drafter de Multi-Token Prediction (MTP) entrenado específicamente para el modelo objetivo Nemotron-3.5-Bolt-E4B, según indica la model card. En decodificación especulativa, el drafter propone secuencias cortas de tokens candidatos y el modelo principal las verifica en una sola pasada; el parámetro `--spec-draft-n-max` controla cuántos tokens se proponen por paso (la model card recomienda empezar con 4 y experimentar).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones de arquitectura interna del drafter más allá de su naturaleza MTP. El repositorio es una cuantización del modelo base hyukudan/Nemotron-3.5-Bolt-E4B-MTP-Drafter, con relación `base_model_relation: quantized`; el autor de la cuantización es nerun.

## Capacidades

- Decodificación especulativa: propone tokens candidatos que el modelo objetivo Nemotron-3.5-Bolt-E4B verifica, acelerando la generación.
- Integración con llama.cpp mediante el tipo de borrador `draft-mtp` (`--spec-type draft-mtp`).
- Ajuste del número máximo de tokens propuestos por paso (`--spec-draft-n-max`, probado de 1 a 5).
- Uso con el modelo objetivo en cuantización Q4_K_XL de unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF, tal como se documenta en los ejemplos.
- No es un modelo conversacional ni genera texto de forma autónoma: su capacidad es exclusivamente la de borrador para decodificación especulativa.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento propias del drafter.

## Casos de uso

- Aceleración de inferencia local en GPU de consumo: con una RX 6600M de 8 GB y Vulkan, el drafter Q8_0 con n-max 4 eleva el throughput de 47,07 a 97,12 t/s (2,06×) sobre el modelo objetivo, lo que hace viable la generación interactiva en hardware modesto.
- Servidores de chat de baja latencia: desplegando `llama serve` con el modelo objetivo y el drafter, se reduce el tiempo hasta el primer token percibido en conversaciones multi-turno con contexto configurado de 65 536 tokens.
- Generación de código asistida: el prompt de benchmark de la model card (una función Python que parsea INI sin configparser) muestra el escenario típico de autocompletado y generación de código, donde la aceleración especulativa reduce la espera por respuesta.
- Pipelines de evaluación y benchmarking: el script de la model card (10 ejecuciones con `seed: 42`, `temperature: 0`, `cache_prompt: false` y agregación de `predicted_per_second`, `draft_n` y `draft_n_accepted`) sirve como plantilla reproducible para medir la ganancia del drafter en un hardware concreto antes de adoptarlo.
- Sustitución del DFlash por defecto: la model card concluye que este MTP en Q8_0 supera en velocidad al DFlash incluido en la distribución de Unsloth, por lo que es un candidato directo para reemplazarlo en despliegues ya existentes de Nemotron-3.5-Bolt-E4B.
- Ajuste fino de parámetros de especulación en producción: permite barrer n-max de 1 a 5 y elegir el punto de equilibrio entre tasa de aceptación y velocidad; en Q8_0, n-max 4 da 2,06× con aceptación 0,56, mientras que n-max 1 da 1,58× con aceptación 0,81.
- Despliegue multilingüe: el modelo base declara soporte para en, es, ja, zh, fr, de, it y pt, por lo que la aceleración aplica a flujos en esos ocho idiomas.

## Benchmarks y rendimiento

Los datos de la model card miden velocidad de generación (tokens por segundo) en una AMD RX 6600M de 8 GB con Vulkan, llama.cpp 1.1.1-dev (build 13171, commit 88405c1af), modelo objetivo unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF:Q4_K_XL, prompt de generar una función Python que parsea INI sin configparser, 10 ejecuciones, `max_tokens: 512`, `seed: 42`, `temperature: 0`. No son benchmarks de calidad (MMLU, HumanEval, GSM8K): son mediciones de throughput del drafter.

| Config | Runs | Mean (t/s) | Std dev | Acceptance | Speedup |
|---|---|---|---|---|---|
| no-draft | 10 | 47,07 | 0,07 | — | 1,00× |
| DFlash Q8_0 n-max 4 | 10 | 71,48 | 0,23 | 0,68 | 1,52× |
| MTP F32 n-max 4 | 10 | 85,77 | 0,14 | 0,56 | 1,82× |
| MTP F16 n-max 4 | 10 | 93,03 | 0,11 | 0,56 | 1,98× |
| MTP BF16 n-max 4 | 10 | 92,98 | 0,24 | 0,56 | 1,98× |
| MTP Q8_0 n-max 4 | 10 | 97,12 | 0,46 | 0,56 | 2,06× |

Resultados completos por n-max para MTP Q8_0:

| Config | Runs | Mean (t/s) | Std dev | Acceptance | Speedup |
|---|---|---|---|---|---|
| n-max 1 | 10 | 74,53 | 0,21 | 0,81 | 1,58× |
| n-max 2 | 10 | 91,45 | 0,23 | 0,73 | 1,94× |
| n-max 3 | 10 | 96,01 | 0,18 | 0,63 | 2,04× |
| n-max 4 | 10 | 97,12 | 0,46 | 0,56 | 2,06× |
| n-max 5 | 10 | 95,98 | 0,21 | 0,53 | 2,04× |

Conclusión del autor: usar Q8_0, que es más rápido que DFlash y que las demás cuantizaciones del MTP, pese a que todas tienen menor tasa de aceptación que el DFlash distribuido con Nemotron.

## Requisitos de hardware

- VRAM del drafter: no disponible de forma explícita; el repositorio completo ocupa 1,1 GB y la model card recomienda la variante Q8_0.
- Hardware de referencia en las mediciones: AMD RX 6600M con 8 GB de VRAM y backend Vulkan, ejecutando el modelo objetivo en Q4_K_XL junto con el drafter.
- GPU recomendadas: no se especifican modelos concretos; las mediciones se hicieron en una GPU de consumo de 8 GB, por lo que cabe en GPUs consumer de gama media.
- Despliegue: llama.cpp (`llama serve`), con `-ngl all`, `-c 65536`, `-fa on`, `-ub 1024`, `--spec-type draft-mtp` y `--spec-draft-ngl all`.
- Latencia y throughput: 97,12 t/s de media con n-max 4 en Q8_0 frente a 47,07 t/s sin borrador (2,06×) en el hardware de referencia.
- El rendimiento puede variar según el hardware; el autor indica que el número óptimo de tokens propuestos (n-max) depende del hardware y recomienda empezar por 4.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del repo | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-E4B-MTP-Drafter-GGUF (Q8_0) | Drafter MTP cuantizado | 1,1 GB | 97,12 t/s (n-max 4), aceptación 0,56, 2,06× | apache-2.0 | Hugging Face |
| DFlash Q8_0 (Unsloth) | Drafter incluido en la distribución de Unsloth | no disponible | 71,48 t/s (n-max 4), aceptación 0,68, 1,52× | no disponible | Hugging Face (dentro de la distribución de Unsloth) |
| hyukudan/Nemotron-3.5-Bolt-E4B-MTP-Drafter | Modelo base sin cuantizar del que deriva este repositorio | no disponible | no disponible | no disponible | Hugging Face |

No hay datos de otros drafters comparables en la información disponible.

## Limitaciones y advertencias

- El modelo no es un generador de texto autónomo: solo funciona como borrador de decodificación especulativa junto al modelo objetivo Nemotron-3.5-Bolt-E4B en llama.cpp con `--spec-type draft-mtp`.
- Las mediciones de rendimiento provienen de un único hardware (AMD RX 6600M, 8 GB, Vulkan) y de un único prompt de prueba; el n-max óptimo depende del hardware y debe revalidarse en el entorno de producción.
- La tasa de aceptación del MTP Q8_0 (0,56 con n-max 4) es inferior a la del DFlash (0,68 con n-max 4), aunque la velocidad final es mayor; no se garantiza que esa ventaja se mantenga en todos los modelos objetivo o configuraciones.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma específicas del drafter; cualquier sesgo del sistema recae sobre el modelo objetivo.
- Licencia Apache 2.0, permisiva para uso comercial, pero deben verificarse también las condiciones de la licencia del modelo objetivo con el que se combine.
- El repositorio tiene 0 likes y 1217 descargas en el momento de la consulta; no hay evidencia de validación por parte de la comunidad más allá de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/nerun/Nemotron-3.5-Bolt-E4B-MTP-Drafter-GGUF
- Modelo base: https://huggingface.co/hyukudan/Nemotron-3.5-Bolt-E4B-MTP-Drafter
- Modelo objetivo en GGUF (Unsloth), referenciado en los ejemplos: https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
