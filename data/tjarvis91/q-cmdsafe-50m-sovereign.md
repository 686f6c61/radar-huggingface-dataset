# tjarvis91/Q-CmdSafe-50M-Sovereign

## Resumen

Q-CmdSafe-50M-Sovereign es un checkpoint de investigacion de 50 millones de parametros desarrollado por Thomas D. Jarvis (JE Horizon LLC) dentro de la familia de especialistas Qovaryx. Su tarea prevista es la triage de comandos: clasificar una orden propuesta en un flujo de permitir, rechazar o requerir confirmacion. El nombre del repositorio es un identificador historico y el checkpoint esta declarado como artefacto de investigacion archivado, no integrado en ningun instalador de escritorio en produccion.

El modelo emplea un decoder personalizado de tipo decoder-only con anchura 512, 12 capas y vocabulario de 32.000 tokens, segun su `config.json`. No es un release estandar de Transformers `AutoModel`: el loader historico importa `FinanceDecoder` y `DecoderConfig` desde el paquete `bleeding_edge.model.decoder`, que no se incluye en el repositorio. Los pesos se distribuyen como `pytorch_model.pt` junto con `tokenizer.json`, `config.json` y `release.json`.

Es relevante ahora como ejemplo de modelo pequeno y especializado en clasificacion de texto estructurado, pero tambien como caso de estudio de evaluacion fragil: su unica metrica publicada es 60/60 sobre un fixture interno de 60 filas, cuyo intervalo de confianza binomial exacto de Clopper-Pearson al 95% es [0,940, 1,000]. El autor advierte explicitamente que la clasificacion no constituye una senal de trading ni una garantia de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only personalizado (Qovaryx decoder, `FinanceDecoder`) |
| Parametros totales | 50M (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo checkpoint PyTorch `pytorch_model.pt`) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), tokenizer en `tokenizer.json` |

Especificaciones adicionales declaradas en `config.json`: anchura 512, 12 capas, vocabulario 32.000. Tamano del repositorio: 0,2 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 12 capas con dimension oculta 512 y vocabulario de 32.000 tokens, implementado en un paquete propio (`bleeding_edge.model.decoder`) en lugar de la libreria Transformers estandar. El modelo base es `tjarvis91/qovaryx-50m-scratch-base`, un artefacto de inicializacion aleatoria separado cuyos pesos y vocabulario no son intercambiables con este release; este checkpoint es un fine-tune sobre dicha base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado mas alla del fine-tune declarado. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El autor senala que la procedencia y licencia de cada ejemplo historico de entrenamiento no quedan certificadas por la declaracion Apache-2.0.

## Capacidades

- Generacion de texto y clasificacion de texto estructurado en ingles.
- Triage de comandos: clasificacion en flujos de permitir, rechazar o solicitar confirmacion.
- Salida orientada a contenido JSON (la metrica de evaluacion es `json_content`).
- Inferencia local en equipos modestos por su tamano reducido (50M).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (vision, audio, modo thinking, etiquetas think): no disponibles.

## Casos de uso

- Triage de comandos en asistentes de terminal: el modelo puede clasificar una orden propuesta antes de ejecutarla, derivandola a una allowlist determinista o a aprobacion del operador. Es adecuado por su tarea especifica y su bajo coste de inferencia, aunque nunca debe usarse como unica barrera de seguridad.
- Prefiltrado en pipelines de automatizacion: clasificar comandos de shell o de sistema como candidatos seguros o peligrosos antes de pasarlos a un validador deterministico, reduciendo la carga de revision manual.
- Investigacion sobre clasificacion de texto estructurado: servir como checkpoint de referencia para estudiar modelos pequenos de 50M en tareas de etiquetado con salida JSON.
- Experimentacion con decoders personalizados: util para quienes quieran reproducir o adaptar la implementacion `FinanceDecoder`/`DecoderConfig` en entornos de investigacion.
- Prototipado local sin GPU dedicada: su tamano permite ejecutarlo en CPU o en GPU de consumo para pruebas de concepto de triage de comandos.
- Evaluacion metodologica: usar su `release.json` como ejemplo de reporte de metricas con intervalos de confianza binomiales, util en docencia o auditoria de evaluaciones.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto | Notas |
|---|---|---|---|
| `json_content` (mean) | 1,000 (60/60) | Fixture interno de holdout, n = 60 | IC 95% Clopper-Pearson exacto: [0,940, 1,000] |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que el `ci_lower: 1.0` registrado en `release.json` proviene de un bootstrap degenerado de varianza cero y no debe citarse como cota de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida por el tamano de 50M parametros; en precision FP32 el checkpoint ocupa aproximadamente 0,2 GB, por lo que cabe holgadamente en cualquier GPU de consumo y en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 1 GB de memoria es suficiente en la practica.
- Cabe en GPU de consumo: si, incluidas GTX 1050, RTX 3050 y superiores, asi como en CPU.
- Opciones de despliegue: el modelo no es un release estandar de Transformers, por lo que vLLM, TGI, llama.cpp u Ollama no son compatibles directamente. Requiere el paquete fuente `bleeding_edge.model.decoder` (no incluido en el repositorio) y el `tokenizer.json` de este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (clasificacion de comandos o decoders personalizados de ~50M) en la informacion disponible.

## Limitaciones y advertencias

- El modelo no es una frontera de seguridad: el autor exige aplicar allowlists deterministas, controles de privilegios y aprobacion del operador antes de ejecutar cualquier comando.
- Evaluacion muy limitada: solo 60 filas internas; no establece rendimiento en entradas arbitrarias, documentos desconocidos, esquemas distintos ni flujos desplegados.
- Riesgo de alucinacion y de clasificacion incorrecta en entradas fuera de distribucion.
- Solo soporta ingles.
- No es un release `AutoModel` de Transformers; el paquete fuente necesario no se incluye y el runtime compilado de Q-Office-Suite no sustituye a una instalacion del paquete fuente.
- Los pesos y el vocabulario no son intercambiables con el modelo base `qovaryx-50m-scratch-base`.
- Licencia Apache-2.0 declarada, pero el autor no certifica la procedencia ni la licencia de cada ejemplo historico de entrenamiento ni de componentes de runtime o dependencias posteriores.
- La clasificacion no constituye una senal de trading ni una recomendacion de inversion.
- Checkpoint archivado: no se ejecuta en ningun instalador de escritorio en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Q-CmdSafe-50M-Sovereign
- Revision archivada: https://huggingface.co/tjarvis91/Q-CmdSafe-50M-Sovereign/tree/262787ca162a7e616d2a08ce7af141aa875ee04e
- Coleccion de investigacion en Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Papers de investigacion de JE Horizon: https://jehorizon.com/research/
- Resumenes y citas en GitHub: https://github.com/jarvist0254/research
- Notas publicas de investigacion: https://github.com/thron-j/qovaryx-ai-research
- Registro de superficies y autoridad: https://jehorizon.com/status/
- Aplicacion Qovaryx ETF rebalancer: https://jehorizon.com/qovaryx/
- Metodologia del rebalancer: https://jehorizon.com/qovaryx/methodology/
- Informacion de la empresa: https://jehorizon.com/llms.txt
- Discord comunitario: https://discord.gg/PtuHZDv5ju
