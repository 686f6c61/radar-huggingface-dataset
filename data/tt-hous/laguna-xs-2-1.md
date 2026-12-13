# tt-hous/laguna-xs-2.1

## Resumen

Laguna-XS-2.1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado originalmente por poolside, orientado a programación agéntica y uso de herramientas. Cuenta con 33.000 millones de parámetros totales y 3.000 millones activos por token, lo que le permite ofrecer una calidad de razonamiento de un modelo grande con un coste computacional de inferencia propio de un modelo pequeño. Su ventana de contexto alcanza los 131.072 tokens, adecuada para tareas de ingeniería de software con repositorios extensos.

El repositorio `tt-hous/laguna-xs-2.1` no contiene una versión reentrenada del modelo, sino un paquete de despliegue para hardware Tenstorrent: empaqueta los pesos originales de `poolside/Laguna-XS-2.1` (revisión `c5f36269`) con una imagen Docker y perfiles de servicio vLLM optimizados para placas P150. Es relevante ahora porque demuestra la portabilidad de un modelo MoE de 33B a aceleradores no GPU (ASIC Tenstorrent) manteniendo una API compatible con OpenAI.

El paquete expone servicio de chat completions, completions y `/v1/models`, con soporte de tool calling y salida de razonamiento separada. La licencia es OpenMDW-1.1, lo que condiciona el uso comercial según los términos de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo transformer, según modelo base poolside/Laguna-XS-2.1 |
| Parametros totales | 33.000 millones |
| Parametros activos | 3.000 millones |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | no disponible (el paquete sirve los pesos originales vía vLLM; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (pesos de poolside/Laguna-XS-2.1 descargados al caché de HF; no incluidos en la imagen Docker) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos: 33B parámetros totales con 3B activos por token. El paquete de Tenstorrent no aporta detalles adicionales sobre la composición del dataset, el número de tokens de entrenamiento ni las etapas de alineación (RLHF/DPO); la model card remite a la ficha original de poolside para esos datos. La innovación destacable del paquete es de despliegue, no de entrenamiento: integración con vLLM 0.24.0 sobre mallas P150x2 y P150x4, con parsers específicos `poolside_v1` para tool calling y para separar el razonamiento del contenido final.

El paquete se publica con tt-model-manager 0.1.0 (esquema de manifiesto 5.1) e incluye dos perfiles de servicio. El perfil `p150x2` (por defecto) usa dos ASIC P150 con fabric de anillo y dos enlaces, `max_num_seqs=1` y caché de prefijos canónica activada. El perfil `p150x4` usa cuatro P150 (o dos P300C, QuietBox 2), admite `max_num_seqs=8` y desactiva explícitamente la caché de prefijos. En ambos casos `max_model_len` es 131.072.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento separado: el texto de razonamiento llega en el campo `reasoning`, aparte de `content`.
- Programación y tareas de ingeniería de software: el modelo base reporta resultados en SWE-bench Verified, SWE-bench Multilingual, SWE-Bench Pro y Terminal-Bench 2.0.
- Tool calling / function calling: si la petición incluye `tools`, la respuesta devuelve `tool_calls` y `finish_reason: tool_calls` mediante el parser `poolside_v1`.
- Flujos agénticos multi-paso: el uso previsto declarado es programación agéntica a través de una API compatible con OpenAI.
- Contexto largo: hasta 131.072 tokens, útil para repositorios y trazas extensas.
- API compatible con OpenAI: chat completions, completions y `/v1/models` en el puerto 20000 (o el siguiente libre).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de programación sobre repositorios: con 131.072 tokens de contexto puede ingerir varios ficheros y trazas de error en una sola petición y proponer parches; el soporte de tool calling permite encadenar lecturas de ficheros y ejecuciones de tests.
- Automatización de revisión de código en CI/CD: el servidor compatible con OpenAI se integra como paso de pipeline que recibe el diff y devuelve sugerencias estructuradas mediante `tool_calls`.
- Resolución de incidencias tipo SWE-bench: el modelo base reporta 70,9% en SWE-bench Verified con pensamiento activado, lo que lo hace adecuado para agentes que localizan y corrigen bugs en un repositorio.
- Asistente de terminal: Terminal-Bench 2.0 al 37,5% en el modelo base indica viabilidad para tareas de shell multi-paso, siempre que se acepte la latencia del hardware Tenstorrent.
- Evaluación de modelos en hardware alternativo: investigadores pueden medir el comportamiento de un MoE de 33B sobre ASIC sin GPU, con métricas de TTFT y throughput publicadas por perfil.
- Procesamiento por lotes de documentos largos: en el perfil `p150x4`, con `max_num_seqs=8`, se pueden servir hasta 8 secuencias concurrentes para tareas de resumen o extracción sobre contextos de decenas de miles de tokens.
- Despliegue on-premise con API estándar: organizaciones con placas Tenstorrent pueden levantar un endpoint compatible con OpenAI mediante `tt serve tt-hous/laguna-xs-2.1` sin reescribir clientes.

## Benchmarks y rendimiento

Evaluaciones ejecutadas sobre el paquete (p150x2, 30 de septiembre de 2026, lm-evaluation-harness vía API de chat, pensamiento desactivado, 0-shot, una petición a la vez):

| Eval | Resultado | Prompts | Notas |
|---|---:|---|---|
| GPQA Diamond (exact match) | 42,5% | 40 de 198 | error estándar 7,9 |
| IFEval prompt-level strict / loose | 73,0% / 76,0% | 100 de 541 | error estándar 4,5 (strict) |
| IFEval instruction-level strict | 81,6% | 100 de 541 | — |

Resultados del modelo base reportados en su ficha original (pensamiento activado; no ejecutados sobre este paquete): SWE-bench Verified 70,9%, SWE-bench Multilingual 63,1%, SWE-Bench Pro (dataset público) 47,6%, Terminal-Bench 2.0 37,5%.

Rendimiento de servicio (vLLM 0.24.0, OSL 512, concurrencia 1, una ejecución por fila):

| Perfil | ISL | TTFT (ms) | Prefill tok/s/u | Decode tok/s/u | E2EL (s) |
|---|---:|---:|---:|---:|---:|
| p150x2 | 128 | 215 | 595 | 20,0 | 25,80 |
| p150x2 | 4.096 | 8.984 | 456 | 19,8 | 34,82 |
| p150x2 | 32.768 | 67.812 | 483 | 19,4 | 94,18 |
| p150x2 | 130.048 | 380.812 | 342 | 18,1 | 408,97 |
| p150x4 | 128 | 129 | 992 | 29,0 | 17,75 |
| p150x4 | 4.096 | 4.975 | 823 | 28,6 | 22,85 |
| p150x4 | 32.768 | 66.650 | 492 | 26,7 | 85,76 |
| p150x4 | 130.048 | 206.156 | 631 | 21,9 | 229,48 |

## Requisitos de hardware

- VRAM: no aplica; el modelo se sirve sobre ASIC Tenstorrent P150, no sobre GPU. Una sola P150 no es suficiente: el modelo no cabe en su memoria.
- Perfil mínimo: `p150x2`, es decir, dos placas P150 o una P300C.
- Perfil ampliado: `p150x4`, cuatro placas P150 o dos P300C (QuietBox 2), con `max_num_seqs=8`.
- GPU: no disponible; el paquete está empaquetado específicamente para hardware Tenstorrent y no documenta despliegue en A100, H100 ni RTX 4090.
- Despliegue: `tt serve tt-hous/laguna-xs-2.1` (requiere Tenstorrent CLI, Docker y hardware P150) o `tt-model serve tt-hous/laguna-xs-2.1` sin tt-cli. El servidor escucha en el puerto 20000. El primer arranque compila kernels y tarda varios minutos.
- Throughput y latencia: decodificación de 18,1 a 20,0 tok/s por usuario en `p150x2` y de 21,9 a 29,0 tok/s por usuario en `p150x4`. El TTFT crece de forma aproximadamente lineal con la longitud de entrada: 381 s para 130.048 tokens en `p150x2` frente a 206 s en `p150x4`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Despliegue destacado |
|---|---|---|---|---|---|
| laguna-xs-2.1 (este paquete) | 33B | 3B | 131.072 | openmdw-1.1 | Tenstorrent P150x2/P150x4 vía vLLM; API OpenAI |
| poolside/Laguna-XS-2.1 (base) | 33B | 3B | 131.072 | openmdw-1.1 | Pesos originales; despliegue no especificado en la información disponible |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de modelos competidores comparables, por lo que la comparativa cuantitativa queda limitada al modelo base.

## Limitaciones y advertencias

- Una sola placa P150 no soporta el modelo por falta de memoria; el mínimo es `p150x2`.
- La precisión se midió sobre subconjuntos (40 prompts de GPQA Diamond y 100 de IFEval), con pensamiento desactivado y solo en `p150x2`. No se ejecutó ningún benchmark de programación agéntica sobre este paquete.
- La velocidad se midió con una única petición concurrente, aunque `p150x4` admite 8; no hay datos de concurrencia superior a 1.
- No apto para uso interactivo con prompts largos en `p150x2`: 32.768 tokens de entrada suponen unos 68 s hasta el primer token y 130.048 tokens unos 381 s.
- El perfil `p150x4` desactiva la caché de prefijos, por lo que cada petición paga un prefill completo.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el comportamiento general del modelo base.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe más allá de la referencia del modelo base.
- Licencia OpenMDW-1.1: es necesario revisar sus términos antes de un uso comercial; no se detallan restricciones específicas en la información proporcionada.
- Los pesos no van dentro de la imagen Docker: se descargan de Hugging Face al caché local en el primer arranque, lo que exige conectividad y espacio en disco (el repositorio ocupa 4,5 GB).
- El cliente debe enviar `"model": "poolside/Laguna-XS-2.1"`, no el nombre del paquete.

## Enlaces

- Repositorio del paquete: https://huggingface.co/tt-hous/laguna-xs-2.1
- Modelo base: https://huggingface.co/poolside/Laguna-XS-2.1
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
