# waddie/cloudmini-3.x-drafter

## Resumen

`waddie/cloudmini-3.x-drafter` es un modelo borrador (*drafter*) de prediccion multi-token (MTP) para decodificacion especulativa, disenado especificamente para acelerar la inferencia de la familia `waddie/cloudmini-3.x` (en particular `waddie/cloudmini-3.2` y su variante FP8). Lo desarrolla el usuario `waddie` y se deriva por destilacion de `google/gemma-4-E4B-it-assistant`, con 78,5 millones de parametros y un tamano de repositorio de 0,2 GB en formato safetensors.

Su funcion no es generar respuestas completas, sino proponer tokens candidatos que el modelo objetivo verifica de forma exacta, de modo que la salida final permanece matematicamente equivalente a la del modelo grande mientras se reduce la latencia. Segun las mediciones publicadas por el autor en vLLM 0.35.0 sobre una GPU NVIDIA L4 con el objetivo en FP8, el drafter eleva el rendimiento de 40,0 a 76,1 tokens por segundo (1,90x) y reduce la latencia mediana total de 298 ms a 198 ms, con 2,37 tokens aceptados por paso.

Es relevante porque la decodificacion especulativa es hoy una de las tecnicas mas efectivas para mejorar el throughput en produccion sin cambiar la calidad del modelo servido, y este drafter esta ajustado al dominio concreto de `cloudmini-3.x`, incluyendo llamadas a herramientas estructuradas y conversacion casual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador MTP (Multi-Token Prediction) derivado de `google/gemma-4-E4B-it-assistant`; arquitectura interna detallada no disponible |
| Parametros totales | 78.779.908 (aproximadamente 78,5 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no detalla cuantizaciones del drafter) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un borrador de prediccion multi-token (MTP) construido a partir de `google/gemma-4-E4B-it-assistant` y re-destilado por el autor. El entrenamiento se realizo mediante destilacion de probabilidades con alineacion causal exacta de 1 token, combinando divergencia total de variacion (TVD) dispersa y entropia cruzada (CE) contra las salidas congeladas de `waddie/cloudmini-3.2`. El objetivo declarado es que la verificacion en decodificacion especulativa sea matematicamente sin perdidas, es decir, que el texto final coincida con el que produciria el modelo objetivo sin el drafter.

El modelo esta pensado para integrarse en el flujo MTP de Gemma 4 dentro de vLLM, con `num_speculative_tokens` configurable (el autor reporta resultados con `k=4`). No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset de destilacion ni detalles de la arquitectura interna mas alla de su origen en la familia Gemma 4.

## Capacidades

- Prediccion multi-token para decodificacion especulativa sobre modelos de la familia `waddie/cloudmini-3.x`.
- Aceleracion de respuestas conversacionales casuales y de llamadas a herramientas estructuradas (tool calls), segun el autor.
- Verificacion sin perdidas: la salida final la determina el modelo objetivo, no el drafter.
- Integracion con vLLM 0.35.0 mediante `--speculative-config` con `method: mtp`.
- Compatibilidad declarada con llama.cpp a traves de las etiquetas del repositorio (sin instrucciones de uso especificas en la model card).
- No es un modelo autonomo: no genera respuestas por si solo ni se le atribuyen capacidades de razonamiento, codigo, vision o multilingues propias.

## Casos de uso

- Servicio de chat en produccion con `cloudmini-3.2-FP8`: desplegar el modelo objetivo con el drafter en vLLM para pasar de 40,0 a 76,1 tokens por segundo en una L4, reduciendo coste por token sin alterar la calidad de las respuestas.
- Agentes con llamadas a herramientas: el drafter fue destilado especificamente para acelerar tool calls estructuradas, por lo que encaja en pipelines de agentes donde las respuestas son cortas y muy predecibles.
- Reduccion de latencia interactiva: la latencia mediana total baja de 298 ms a 198 ms en la configuracion medida, relevante para interfaces de chat con requisitos de respuesta percibida.
- Despliegue en GPU de gama media: con solo 78,5 M de parametros y 0,2 GB de repositorio, el drafter anade una huella minima junto al modelo objetivo, lo que permite acelerar inferencia en tarjetas como la L4 sin cambiar de hardware.
- Ahorro de costes en serving multi-cliente: al aumentar el throughput por GPU, se puede atender mas trafico concurrente con el mismo numero de instancias.
- Evaluacion de tecnicas de decodificacion especulativa: util como caso practico reproducible de destilacion MTP con verificacion exacta para equipos que investigan optimizacion de inferencia.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en vLLM 0.35.0 con 1x NVIDIA L4 y objetivo FP8:

| Configuracion | TPS mediana (decode) | Latencia total mediana | Speedup | Tokens aceptados medios / paso |
|---|---:|---:|---:|---:|
| `waddie/cloudmini-3.2-FP8` (`--kv-sharing-fast-prefill`, sin drafter) | 40,0 tok/s | 298 ms | 1,00x | 1,00 |
| `waddie/cloudmini-3.2-FP8` + `waddie/cloudmini-3.x-drafter` (`k=4`) | 76,1 tok/s | 198 ms | 1,90x | 2,37 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; por diseno, la calidad de salida depende del modelo objetivo.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 0,2 GB en safetensors (78,5 M de parametros), una fraccion minima frente al modelo objetivo.
- GPU recomendadas: el autor reporta mediciones en NVIDIA L4; cualquier GPU capaz de servir `cloudmini-3.2` o `cloudmini-3.2-FP8` puede alojar el drafter por su reducido tamano.
- Cabe en GPU de consumo: si, por su tamano (0,2 GB), aunque el requisito real lo marca el modelo objetivo que acompana.
- Opciones de despliegue: vLLM 0.35.0 con `--speculative-config '{"method": "mtp", "model": "waddie/cloudmini-3.x-drafter", "num_speculative_tokens": 4}'`; el repositorio incluye la etiqueta `llama-cpp`, aunque la model card no detalla el procedimiento.
- Nota de configuracion: en vLLM 0.35.0 debe omitirse `--kv-sharing-fast-prefill` al activar la decodificacion especulativa MTP de Gemma 4.
- Latencia y throughput: 76,1 tok/s y 198 ms de latencia mediana total en la configuracion medida (L4, FP8, `k=4`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `waddie/cloudmini-3.x-drafter` | 78,5 M | no disponible | 1,90x speedup, 2,37 tokens aceptados/paso (L4, FP8) | apache-2.0 | Hugging Face |
| `google/gemma-4-E4B-it-assistant` (modelo base) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros drafters MTP para Gemma 4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo tiene sentido acompanado de un modelo objetivo de la familia `cloudmini-3.x`; usarlo aislado no produce respuestas utiles.
- El rendimiento medido (1,90x) corresponde a una configuracion concreta (vLLM 0.35.0, L4, FP8, `k=4`); el speedup real dependera del modelo objetivo, la carga y el hardware.
- En vLLM 0.35.0 hay una incompatibilidad conocida con `--kv-sharing-fast-prefill` al activar MTP; hay que omitir esa bandera.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia: no hay validacion externa de la comunidad.
- No se documentan idiomas soportados, sesgos, tasas de alucinacion ni evaluaciones de calidad; al ser un drafter con verificacion exacta, el riesgo de alucinacion lo hereda del modelo objetivo.
- La licencia apache-2.0 permite uso comercial, pero el modelo base (`google/gemma-4-E4B-it-assistant`) tiene su propia licencia que debe revisarse antes de produccion.
- No se detallan cuantizaciones soportadas ni instrucciones de despliegue con llama.cpp mas alla de la etiqueta del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/waddie/cloudmini-3.x-drafter
- Modelo base (asistente): https://huggingface.co/google/gemma-4-E4B-it-assistant
- Modelo objetivo: https://huggingface.co/waddie/cloudmini-3.2
- Modelo objetivo en FP8: https://huggingface.co/waddie/cloudmini-3.2-FP8
