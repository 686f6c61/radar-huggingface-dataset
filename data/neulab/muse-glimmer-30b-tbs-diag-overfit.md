# neulab/muse-glimmer-30b-tbs-diag-overfit

## Resumen

Muse-Glimmer-30B-tbs-diag-overfit es un checkpoint de ajuste fino supervisado (SFT) derivado del modelo base meta-models/Muse-Glimmer-30B, publicado por el laboratorio neulab. No es un modelo destinado a produccion ni a evaluacion de capacidades: es un artefacto de diagnostico interno disenado deliberadamente para sobreajustar (overfit) un conjunto muy reducido de tareas y verificar que la cadena completa de entrenamiento, exportacion, servicio y evaluacion es capaz de reproducir trayectorias ya vistas. El autor lo declara explicitamente como "diagnostic checkpoint, deliberately overfit on its own training tasks. It is not a result model".

El modelo conserva la arquitectura y el tokenizador del modelo base (29.776.626.688 parametros, pesos en bf16) y solo modifica los pesos mediante un SFT de parametros completos sobre 72 datums derivados de 41 tareas de entrenamiento propias. Con 4 epochs a learning rate constante de 1e-5, el entrenamiento supone 288 filas, 72 actualizaciones y 4.586.732 tokens supervisados. Su relevancia es metodologica, no de rendimiento: sirve como control de calidad del pipeline y como referencia para interpretar los resultados de otros checkpoints de la misma familia (por ejemplo, muse-glimmer-30b-tbs-sft-rft1).

Al tratarse de un checkpoint de diagnostico, sus puntuaciones sobre las 41 tareas miden memorizacion, no capacidad. No se reclaman resultados de benchmarks y los datos de entrenamiento no se publican. Cualquier uso fuera de la verificacion interna del pipeline carece de sentido practico y puede inducir a conclusiones erroneas sobre las capacidades reales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base meta-models/Muse-Glimmer-30B; no se detalla en la informacion proporcionada) |
| Parametros totales | 29.776.626.688 |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (bf16; conversion desde Megatron torch-DCP con TP4) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base meta-models/Muse-Glimmer-30B (revision base `a4e59da52a7bc87ae7251dd5545c0dd437c44b68`), con nombres de tensor, formas y dtype (bf16) identicos al original. La configuracion, el tokenizador y la plantilla de chat se copian del modelo base. La conversion se realiza desde Megatron torch-DCP con tensor parallelism 4 a safetensors de Hugging Face mediante el mismo conversor que la exportacion v2. No se detalla en la informacion disponible la naturaleza interna de la arquitectura (transformer denso, MoE, hibrida, etc.).

El entrenamiento es un SFT de parametros completos sobre 72 datums extraidos de las trayectorias exitosas del propio modelo base en OpenHands sobre las 41 tareas de entrenamiento de rft-pilot-01 (los datos de neulab/muse-glimmer-30b-tbs-sft-rft1). Se seleccionan las trayectorias con recompensa 1 por el grader de la tarea y finalizacion limpia, con ids exactos de prompt y output del servidor, excluyendo las 6 respuestas que el parser de servicio no pudo convertir en llamada a herramienta. La supervision es completa sobre los turnos del propio modelo, incluido el canal de razonamiento. Se realizan 4 epochs con learning rate constante de 1e-5, batch 4, semilla 42 y grad clip 1.0, lo que equivale a 288 filas, 72 actualizaciones y 4.586.732 tokens supervisados. El entrenamiento se ejecuta en AMD 8xMI350X (job 595730, run O-full). El manifiesto `export-manifest.json` incluye el sha256 por fichero y el cambio relativo de pesos por tensor respecto al base.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base, pero no evaluadas de forma independiente en este checkpoint.
- Razonamiento multi-paso y uso de herramientas: el entrenamiento se realiza sobre trayectorias OpenHands con llamadas a herramienta, por lo que el modelo reproduce ese formato en las tareas vistas.
- Tool calling / function calling: presente en el formato de entrenamiento (turnos con llamadas a herramienta parseables por el servidor).
- Canal de razonamiento: la supervision incluye el canal de razonamiento del modelo base (etiquetas think).
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Memoria: el modelo esta sobreajustado a las 41 tareas de entrenamiento; su capacidad de generalizacion a tareas nuevas no esta caracterizada y no debe asumirse.

## Casos de uso

- Verificacion del pipeline de entrenamiento: usar el checkpoint para comprobar que el ciclo completo (entrenamiento, conversion Megatron a safetensors, servicio y evaluacion) reproduce trayectorias ya vistas con recompensa 1.
- Control de overfit en experimentos de SFT: servir como referencia superior de memorizacion frente a la que comparar checkpoints con menor sobreajuste, como muse-glimmer-30b-tbs-sft-rft1.
- Validacion del conversor Megatron a Hugging Face: comprobar que los nombres, formas y dtype de los tensores coinciden con el base y que el manifiesto de exportacion es consistente.
- Pruebas de integracion del parser de tool calls: verificar que el parser de servicio convierte correctamente las respuestas del modelo en llamadas a herramienta en el formato OpenHands.
- Depuracion de la plantilla de chat y del tokenizador: al copiarse del base, permite aislar problemas de formato de prompt frente a problemas de pesos.
- Auditoria de cambios de pesos: usar `export-manifest.json` para inspeccionar el cambio relativo por tensor y detectar anomalias en la exportacion.
- Reproducibilidad de experimentos: semilla 42, hiperparametros y job documentados permiten replicar el entrenamiento en hardware equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se reclaman resultados de benchmark y que las puntuaciones sobre las 41 tareas de entrenamiento miden memorizacion, no capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 60 GB solo para pesos (29.776.626.688 parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica requiere GPUs de 80 GB o multiples GPUs.
- Cuantizacion: no se publican variantes cuantizadas; habria que generarlas a partir de los safetensors bf16.
- GPU recomendadas: A100 80 GB, H100 80 GB, MI300X/MI350X (el entrenamiento se realizo en AMD 8xMI350X). No cabe en GPUs consumer de 24 GB en bf16.
- Despliegue: vLLM, TGI o SGLang para safetensors bf16; llama.cpp/Ollama solo si se genera previamente una cuantizacion GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neulab/muse-glimmer-30b-tbs-diag-overfit | 29,78 B | no disponible | Diagnostico (overfit deliberado) | other | Hugging Face |
| neulab/muse-glimmer-30b-tbs-sft-rft1 | no disponible | no disponible | SFT/RFT sobre las mismas 41 tareas | no disponible | Hugging Face (referenciado en la model card) |
| meta-models/Muse-Glimmer-30B | 29,78 B (heredado) | no disponible | Modelo base | no disponible | Hugging Face (referenciado como base) |

No se dispone de datos de rendimiento comparables entre estos checkpoints en la informacion proporcionada.

## Limitaciones y advertencias

- Sobreajuste deliberado: el modelo memoriza las 41 tareas de entrenamiento; sus puntuaciones en ellas no reflejan capacidad real.
- No es un modelo de resultados: el autor lo declara explicitamente como checkpoint de diagnostico y no debe usarse para evaluar capacidades ni para producir.
- Datos de entrenamiento no publicados: no es posible auditar la composicion exacta del dataset mas alla de la descripcion de la model card.
- Licencia "other": no se detallan los terminos; es imprescindible revisar las condiciones antes de cualquier uso, incluido el comercial.
- Idiomas y contexto no documentados: no se especifican idiomas soportados ni longitud de contexto.
- Riesgo de alucinacion: no caracterizado para este checkpoint; al estar sobreajustado, el comportamiento fuera de las tareas vistas es incierto.
- Sesgos: no documentados.
- Restricciones de produccion: no apto para despliegue en produccion; su uso previsto es la verificacion interna del pipeline.
- Dependencia del modelo base: cualquier cambio en la revision base o en el conversor puede invalidar la comparabilidad con otros checkpoints de la familia.

## Enlaces

- Hugging Face: https://huggingface.co/neulab/muse-glimmer-30b-tbs-diag-overfit
- Modelo base referenciado: meta-models/Muse-Glimmer-30B (revision `a4e59da52a7bc87ae7251dd5545c0dd437c44b68`)
- Checkpoint relacionado referenciado: neulab/muse-glimmer-30b-tbs-sft-rft1
- Manifiesto de exportacion: `export-manifest.json` en el repositorio del modelo (sha256 por fichero y cambio relativo por tensor)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
