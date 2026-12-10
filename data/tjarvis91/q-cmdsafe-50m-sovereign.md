# tjarvis91/Q-CmdSafe-50M-Sovereign

## Resumen

Q-CmdSafe-50M-Sovereign es un checkpoint de investigación de la familia de especialistas Qovaryx, desarrollado por tjarvis91 (JE Horizon). Su tarea declarada es la clasificación de comandos propuestos en tres flujos posibles: permitir, rechazar o requerir confirmación. El identificador "Sovereign" del repositorio es histórico y no implica ninguna capacidad adicional sobre otros checkpoints de la familia.

El modelo es un decodificador de transformer personalizado con anchura 512, 12 capas y un vocabulario de 32.000 tokens, lo que sitúa el total en torno a los 50 millones de parámetros. Se trata de un fine-tuning sobre el checkpoint base `tjarvis91/qovaryx-50m-scratch-base`. No es un modelo `AutoModel` estándar de Transformers: requiere el paquete fuente `bleeding_edge.model.decoder` con las clases `FinanceDecoder` y `DecoderConfig`, que no se incluye en el repositorio.

La relevancia de esta ficha es fundamentalmente documental: el autor ha archivado explícitamente el checkpoint como artefacto de investigación exploratoria (diciembre de 2026) y advierte de que no forma parte de ningún instalador de escritorio en producción. El producto comercial actual de JE Horizon es un rebalanceador de carteras ETF determinista y sin IA, por lo que este modelo no debe confundirse con el producto ni interpretarse como señal de trading.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer personalizado (`FinanceDecoder`, anchura 512, 12 capas) |
| Parametros totales | ~50M (denominacion del repositorio; no se detalla el recuento exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publica `pytorch_model.pt` en fp32 presumiblemente) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), mas `config.json`, `tokenizer.json` y `release.json` |
| Vocabulario | 32.000 tokens |
| Tamano del repositorio | 0,2 GB |
| Modelo base | `tjarvis91/qovaryx-50m-scratch-base` (fine-tune) |

## Arquitectura y entrenamiento

La arquitectura es un decodificador transformer de tipo GPT con anchura oculta de 512 y 12 capas, implementado en el paquete propietario `bleeding_edge.model.decoder` mediante las clases `FinanceDecoder` y `DecoderConfig`. El vocabulario de 32.000 tokens y el nombre "FinanceDecoder" sugieren un preentrenamiento orientado a texto financiero o estructurado, aunque la model card no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

El checkpoint es un fine-tune del modelo base `qovaryx-50m-scratch-base`, del que el autor advierte explicitamente que es un artefacto separado con vocabulario y pesos no intercambiables. La evaluacion registrada en `release.json` corresponde a un fixture interno de 60 filas con metrica `json_content`, obteniendo 60/60 (media 1,000). El autor aclara que el intervalo de confianza bootstrap original era degenerado (varianza cero) y que el intervalo binomial exacto de Clopper-Pearson al 95% es [0,940, 1,000], por lo que no debe citarse 1,0 como cota de confianza.

## Capacidades

- Clasificacion de comandos propuestos en tres categorias: permitir, rechazar o requerir confirmacion.
- Generacion de texto (pipeline declarado `text-generation`), aunque el uso previsto es la clasificacion estructurada.
- Salida en formato JSON estructurado (metrica de evaluacion `json_content`).
- Procesamiento de texto en ingles unicamente.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documenta capacidad multilingue ni de contexto largo.

## Casos de uso

- Triaje de comandos en asistentes de escritorio: el modelo puede clasificar una orden propuesta por el usuario antes de ejecutarla, derivando a un flujo de confirmacion o rechazo segun la politica definida. Adecuado por su tamano reducido y su tarea especifica de clasificacion.
- Filtro previo en pipelines de automatizacion: integrado como primer paso para descartar comandos no permitidos antes de llegar a un ejecutor con privilegios, siempre acompanado de allowlists deterministas.
- Investigacion sobre clasificacion de texto estructurado: sirve como checkpoint de referencia para estudiar decodificadores pequenos entrenados en dominios financieros o de comandos.
- Prototipado de flujos de aprobacion humana: el modelo puede generar la etiqueta de "requiere confirmacion" para alimentar interfaces de operador en herramientas internas.
- Evaluacion de tecnicas de fine-tuning sobre modelos de 50M: util como caso de estudio de ajuste fino desde un modelo base de scratch con vocabulario propio.
- Docencia y experimentacion con arquitecturas transformer personalizadas: permite ilustrar el ciclo completo de preentrenamiento, fine-tuning y evaluacion con intervalos de confianza binomiales.
- No es adecuado para produccion sin controles deterministas adicionales, dado que el propio autor lo declara archivado y no apto como frontera de seguridad.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| `json_content` (fixture interno) | 60/60 (media 1,000) | Holdout interno de n=60 filas |
| Intervalo de confianza 95% (Clopper-Pearson) | [0,940, 1,000] | Calculo exacto binomial sobre 60/60 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de evaluacion es el fixture interno de 60 filas, que el autor califica de insuficiente para establecer rendimiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para ~50M de parametros (0,2 GB de pesos), mas overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3060 y superiores; tambien en CPU.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El modelo requiere el paquete fuente `bleeding_edge.model.decoder` con `FinanceDecoder` y `DecoderConfig`, no incluido en el repositorio. El runtime compilado de Q-Office-Suite no sustituye a la instalacion del paquete fuente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Q-CmdSafe-50M-Sovereign | ~50M | no disponible | Apache-2.0 | Pesos PyTorch, requiere paquete fuente propietario |
| tjarvis91/qovaryx-50m-scratch-base | ~50M | no disponible | no disponible | Pesos publicos, inicializacion aleatoria segun el autor |
| Modelos de clasificacion de texto tipo DistilBERT | ~66M | 512 tokens | Apache-2.0 | Estandar en Transformers, ampliamente soportado |

La comparativa con alternativas genericas de clasificacion no es directa: Q-CmdSafe-50M-Sovereign usa un decodificador personalizado no compatible con `AutoModel` y carece de benchmarks publicos comparables. No se dispone de datos de rendimiento frente a modelos de la misma categoria.

## Limitaciones y advertencias

- Checkpoint archivado: el autor lo declara artefacto de investigacion exploratoria (diciembre de 2026) y confirma que no se ejecuta en ningun instalador de escritorio en produccion.
- No es una frontera de seguridad: el propio autor exige allowlists deterministas, controles de privilegios y aprobacion del operador antes de ejecutar comandos.
- Evaluacion insuficiente: el fixture de 60 filas no establece rendimiento en entradas arbitrarias, documentos desconocidos, esquemas distintos o flujos desplegados.
- Clasificacion no equivale a senal de trading: las salidas de clasificacion no constituyen recomendacion de inversion ni senal financiera.
- Dependencia de codigo no incluido: el paquete `bleeding_edge.model.decoder` no esta en el repositorio, lo que impide cargar el modelo sin acceso a ese codigo fuente.
- Solo ingles: la model card declara unicamente el idioma `en`.
- Sin datos de sesgos, alucinacion o contexto maximo documentados.
- Licencia Apache-2.0 declarada, pero el autor no certifica la procedencia ni licencia de cada ejemplo de entrenamiento historico ni de dependencias de runtime.
- El nombre del repositorio es un identificador historico y no debe interpretarse como indicacion de capacidades adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/tjarvis91/Q-CmdSafe-50M-Sovereign
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Registro canonico de superficies y autoridad: https://jehorizon.com/status/
- Producto Qovaryx (rebalanceador ETF): https://jehorizon.com/qovaryx/
- Metodologia del producto: https://jehorizon.com/qovaryx/methodology/
- Notas de investigacion publicas: https://github.com/thron-j/qovaryx-ai-research
- Informacion de la empresa: https://jehorizon.com/llms.txt
- Discord comunitario: https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
