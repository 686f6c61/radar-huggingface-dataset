# syssec-utd/pylingual-shared-lora-statement-3.14-v3

## Resumen

`syssec-utd/pylingual-shared-lora-statement-3.14-v3` es un adaptador LoRA (Low-Rank Adaptation) desarrollado por el grupo syssec-utd para el modelo base congelado `pylingual-shared-statement-v3`. No se trata de un modelo de lenguaje generativo al uso, sino de un adaptador especializado que ajusta un backbone universal de PyLingual para trabajar con sentencias (statements) de Python 3.14. El backbone y el tokenizador nunca se modifican; el adaptador se aplica sobre las proyecciones `q` y `v` de la atencion.

El modelo forma parte de un estudio de "shared-backbone + per-version LoRA", en el que un unico backbone compartido se especializa por version de Python mediante adaptadores LoRA independientes. Este adaptador concreto cubre la version 3.14. El repositorio incluye tanto el checkpoint resumible (`last-checkpoint/`) como el adaptador final (`adapters/3.14/` y `family.json`).

Su relevancia es acotada y muy especifica: sirve para tareas de analisis o procesamiento de codigo Python 3.14 dentro del ecosistema PyLingual, no como modelo generalista. El tamano del repositorio es de 3,3 GB, coherente con un checkpoint resumible que incluye estado del optimizador ademas del adaptador final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre backbone transformer congelado (PyLingual shared statement backbone) |
| Parametros totales | no disponible (adaptador LoRA de rango 64; el backbone no se modifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a codigo Python 3.14) |
| Licencia | other |
| Formato de pesos | safetensors (adaptadores LoRA; checkpoint resumible en `last-checkpoint/`) |

Parametros del adaptador LoRA: rango 64, alpha 128, dropout 0,05, aplicado sobre las proyecciones `q` y `v`. Sin bindings de opcode (`opcode bindings {}`).

## Arquitectura y entrenamiento

El adaptador se entrena sobre el backbone congelado `syssec-utd/pylingual-shared-statement-v3` (revision `a20bc4d28fe8641df0f90aa3665431368930c329`, backbone_id `e64c9b6ed0422b957751f4b70e91df529949f4ea278af4cb87e8c56f5a993b54`). La estrategia es de backbone compartido con adaptadores LoRA por version de Python, de modo que el conocimiento comun reside en el backbone y cada version aporta su especializacion mediante un adaptador ligero de rango 64 sobre `q` y `v`.

Los datos de entrenamiento provienen del dataset `syssec-utd/pylingual-shared-encoded-v3`, split `adapter/3.14/statement/train` (revision `441d2a6536c0486aa00b2c522bbb71e08610d275`). La configuracion de entrenamiento es: 2,0 epocas, batch 36 con 2 pasos de acumulacion (batch efectivo 72), learning rate 2e-05, precision FP16 y semilla 20261020. No se documenta en la informacion disponible si hubo RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Ajuste especializado sobre el backbone PyLingual para sentencias de Python 3.14.
- Procesamiento de codigo a nivel de statement (sentencia), no de documento completo.
- Reutilizacion del tokenizador y backbone originales sin modificacion.
- Compatible con el esquema de adaptadores por version del estudio shared-backbone.
- Soporte de tool calling, agentes, vision, audio o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el foco es codigo Python 3.14.

## Casos de uso

- Analisis estatico de codigo Python 3.14: el adaptador puede integrarse en herramientas que procesan sentencias individuales para tareas de clasificacion o representacion, aprovechando el backbone compartido y la especializacion por version.
- Investigacion sobre adaptacion eficiente: sirve como referencia reproducible para estudiar el esquema shared-backbone + per-version LoRA con hiperparametros documentados (rango 64, alpha 128, LR 2e-05).
- Evaluacion comparativa entre versiones de Python: al existir adaptadores por version, permite medir como cambia el comportamiento del modelo entre 3.13 y 3.14 sobre el mismo backbone.
- Pipelines de representacion de codigo: util para generar embeddings o features de sentencias Python 3.14 en tareas downstream (deteccion de patrones, clasificacion de statements).
- Reproduccion de experimentos: el checkpoint resumible y la semilla fijada permiten reanudar o replicar el entrenamiento en entornos controlados.
- Base para fine-tuning adicional: al ser un adaptador LoRA ligero, puede combinarse o extenderse para tareas especificas dentro del ecosistema PyLingual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; depende del backbone `pylingual-shared-statement-v3`, cuyo tamano no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible. El adaptador LoRA en si es ligero (rango 64 sobre `q` y `v`), pero requiere cargar el backbone completo.
- Cabe en GPU consumer: no disponible; condicionado por el tamano del backbone.
- Opciones de despliegue: carga mediante `peft`/`transformers` sobre el backbone congelado; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| syssec-utd/pylingual-shared-lora-statement-3.14-v3 | LoRA sobre backbone congelado | rango 64 (adaptador) | no disponible | other | Especializado en Python 3.14 |
| syssec-utd/pylingual-shared-statement-v3 | Backbone congelado | no disponible | no disponible | no disponible | Modelo base del que depende este adaptador |
| Otros adaptadores por version del mismo estudio | LoRA | rango 64 | no disponible | other | Misma familia, distintas versiones de Python |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo generativo generalista: su uso esta restringido al backbone PyLingual y a sentencias Python 3.14.
- Licencia "other": es necesario revisar los terminos exactos en el repositorio antes de cualquier uso comercial.
- El backbone y el tokenizador no se modifican, por lo que las limitaciones del backbone se heredan integramente.
- El adaptador solo cubre la version 3.14; usarlo con otras versiones de Python no es su proposito.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluacion de robustez.
- El repositorio incluye un checkpoint resumible (`last-checkpoint/`) que puede no ser el adaptador final; debe usarse `adapters/3.14/` para inferencia.
- Sin datos de benchmarks ni de rendimiento publicados, no es posible garantizar calidad en produccion.
- El commit y la revision del backbone estan fijados; cambios en el backbone invalidarian el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syssec-utd/pylingual-shared-lora-statement-3.14-v3
- Backbone: https://huggingface.co/syssec-utd/pylingual-shared-statement-v3
- Dataset: https://huggingface.co/datasets/syssec-utd/pylingual-shared-encoded-v3
- Codigo: https://github.com/quinntyx/pylingual (rama `feat-shared-backbone-lora`, commit `368e29b9c9b02de8a3b383413683e938efe602dc`)
