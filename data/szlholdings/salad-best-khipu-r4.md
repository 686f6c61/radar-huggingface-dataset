# SZLHOLDINGS/salad-best-khipu-r4

## Resumen

salad-best-khipu-r4 es un adaptador PEFT (LoRA/QLoRA, segun la libreria declarada `peft`) publicado por SZLHOLDINGS sobre el modelo base SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1, de aproximadamente 4.000 millones de parametros. El repositorio contiene unicamente los pesos del adaptador y el tokenizador, con un tamano total de 0,4 GB, y expone el pipeline `text-generation`. Su autoria y su gobernanza son internas del denominado "SZL Holdings estate": la propia model card lo clasifica como artefacto historico ya superado por la linea frontera actual.

El activo tiene escasa relevancia publica desde el punto de vista tecnico: 0 descargas y 0 likes en el momento de la consulta, y la model card reconoce que se trata de un artefacto de linaje interno. Su interes practico radica en que documenta un procedimiento de carga no trivial (los ficheros del adaptador viven en subcarpetas `checkpoint-25/`, `checkpoint-50/`, `checkpoint-75/`, `checkpoint-100/` y `final/`, por lo que una llamada a la raiz del repositorio falla) y sirve como ejemplo de adaptacion parametro-eficiente sobre un modelo Nemotron Mini de 4B.

La model card incluye una verificacion de ejecucion en CPU fechada el 2026-12-08: carga del adaptador y del tokenizador desde el propio repo id y generacion ejecutada, con la salida de muestra `'operational'`. No se publican datos de arquitectura del adaptador, hiperparametros de entrenamiento, corpus utilizado ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT sobre transformer denso (modelo base Nemotron Mini 4B); rango y modulos adaptados no disponibles |
| Parametros totales | No disponible para el adaptador; modelo base de ~4.000 millones de parametros (denominacion "4B") |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles; la verificacion citada carga el base en `bfloat16` |
| Idiomas soportados | No disponibles |
| Licencia | `other` / NVIDIA Open Model License (junio de 2024) |
| Formato de pesos | Safetensors (adaptador PEFT), con subcarpetas `checkpoint-25/`, `checkpoint-50/`, `checkpoint-75/`, `checkpoint-100/` y `final/` |

## Arquitectura y entrenamiento

El repositorio distribuye un adaptador PEFT pensado para acoplarse al modelo base SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1, que hereda la familia Nemotron Mini de NVIDIA (transformer decoder-only denso de aproximadamente 4B parametros). El tamano del repo (0,4 GB) y el recuento de 21 ficheros de pesos en el arbol recursivo son coherentes con un adaptador y no con un ajuste completo. La model card indica que la carga debe hacerse con `PeftModel.from_pretrained` apuntando a la subcarpeta `final` (o a alguno de los checkpoints intermedios) y que el base registrado en `adapter_config.json` es el id de SZL-Nemotron-Mini-4B-Estate-v1, aunque un ejemplo de la propia card muestra `Qwen/Qwen3.5-9B` como base alternativo, lo que introduce una ambiguedad no resuelta por el autor.

No se especifican hiperparametros (rango, alpha, dropout, modulos objetivo), volumen o composicion de los datos de entrenamiento, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La unica evidencia operativa publicada es una ejecucion de carga y generacion en CPU con salida `'operational'` y un rastreo de auditoria en SZLHOLDINGS/wave-logs (lap105 y lap108), junto con un escaneo de secretos sobre los ficheros de texto y el historial de git con cero coincidencias.

## Capacidades

- Generacion de texto autoregresiva mediante el pipeline `text-generation`, heredando las capacidades del modelo base.
- Razonamiento y generacion de codigo: capacidades esperables del base, no verificadas ni documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas figura como no disponible).
- Capacidades especiales (modo thinking, vision, audio, decodificacion especulativa): no disponibles.
- Carga deliberadamente manual: requiere seleccionar subcarpeta (`final` o `checkpoint-*`) por la estructura del repositorio.

## Casos de uso

- Evaluacion de adaptadores PEFT en pipelines propios: el repositorio sirve como caso de referencia para comprobar el flujo `AutoModelForCausalLM` + `PeftModel.from_pretrained(..., subfolder="final")`, util en equipos que auditan artefactos de terceros antes de adoptarlos.
- Experimentacion academica con ajuste parametro-eficiente sobre bases de 4B: el adaptador permite comparar el efecto de un LoRA sobre un Nemotron Mini sin necesidad de reentrenar, siempre que se disponga del base privado o replicable.
- Generacion de texto en entornos con VRAM limitada: al combinar un base de ~4B con un adaptador de 0,4 GB en `bfloat16`, el conjunto queda al alcance de GPU de consumo alta de gama, lo que facilita pruebas de concepto locales.
- Auditoria de cadena de suministro de modelos: el repo documenta procedencia, escaneo de secretos y recibos de ejecucion, por lo que se puede usar como ejemplo de trazabilidad de artefactos en un catalogo interno.
- Reproduccion de verificaciones en CPU: la card aporta un procedimiento literal ejecutado en CPU, util para pruebas de humo de infraestructura de carga de adaptadores sin GPU.
- Base para tareas de dominio interno del autor (el repositorio esta etiquetado como `szl-estate`): el adaptador se integra en los flujos del "estate" de SZLHOLDINGS, no en aplicaciones publicas de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita para el adaptador. Como referencia a partir del tamano del base, un modelo denso de ~4B en `bfloat16` requiere del orden de 8 GB de pesos mas memoria para el contexto KV; en cuantizacion de 8 bits se situaria alrededor de 4-5 GB y en 4 bits alrededor de 2,5-3 GB, sumando la del adaptador (0,4 GB en el repo). Estos valores son estimaciones derivadas del tamano, no medidas publicadas.
- GPU recomendadas: el autor solo verifica ejecucion en CPU; no se especifican GPU recomendadas.
- Encaje en GPU de consumo: no documentado. Por tamano del base (4B) es plausible en tarjetas de consumo de gama alta, pero no hay confirmacion del autor.
- Opciones de despliegue: carga via `transformers` + `peft` (unica ruta verificada). No se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni soporte GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| salad-best-khipu-r4 (adaptador) | Adaptador PEFT sobre base ~4B | No disponible | NVIDIA Open Model License (junio 2024) | Repo publico HF, 0 descargas | Artefacto interno del "estate"; requiere subcarpeta y base especifico |
| SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1 | ~4B | No disponible | No disponible en la informacion | Repo base referenciado | Modelo base sobre el que se aplica el adaptador |
| Qwen/Qwen3.5-9B | ~9B | No disponible | No disponible en la informacion | Publico | Aparece como base de ejemplo en la propia card del adaptador; mayor tamano |
| Nemotron Mini 4B (familia NVIDIA) | ~4B | No disponible | NVIDIA Open Model License | Publico | Familia de referencia; no se han contrastado resultados por falta de benchmarks |

No hay datos de rendimiento comparativo publicados, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Estado obsoleto declarado por el autor: la card lo marca como "historical/superseded frontier artifact", sustituido por la linea frontera actual. No es recomendable para nuevos proyectos.
- Procedencia interna y no verificable externamente: la gobernanza, los recibos de auditoria (`SZLHOLDINGS/wave-logs`, lap105 y lap108) y el "measured truth doctrine" son documentos del propio autor; no hay evaluacion independiente.
- Estructura del repositorio poco convencional: el adaptador no esta en la raiz, por lo que las llamadas estandar fallan; hay que indicar `subfolder="final"` o un `checkpoint-*`.
- Inconsistencia en el modelo base: la card cita SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1 en los metadatos y en el quickstart, pero el ejemplo de carga posterior muestra `Qwen/Qwen3.5-9B`. Debe comprobarse `adapter_config.json` antes de usar en produccion.
- Ausencia total de datos de entrenamiento, idiomas, contexto y evaluaciones: imposibilidad de justificar calidad o sesgos.
- Riesgo de alucinacion no cuantificado: plausible como en cualquier decodificador de ~4B sin alineamiento documentado.
- Restricciones de licencia: se declara NVIDIA Open Model License (junio 2024) con campo `license: other`; deben revisarse las condiciones de uso comercial y de redistribucion del acuerdo, y se desconoce si la licencia del adaptador se hereda del base.
- Cero descargas y cero likes en el momento de la consulta: no existe comunidad ni soporte.
- Las etiquetas `szl-kind:adapter` y `szl-audit:2026-12-21` no aportan garantias tecnicas externas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-best-khipu-r4
- Modelo base en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1
- Indice de gobernanza (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organizacion en GitHub: https://github.com/szl-holdings
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Logs de auditoria citados (no enlazados en la informacion): SZLHOLDINGS/wave-logs, lap105 y lap108
