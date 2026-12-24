# SZLHOLDINGS/oac-system-health-v1

## Resumen
OAC System Health v1 es un artefacto de clasificacion tabular muy pequeno publicado por SZLHOLDINGS bajo el identificador `SZLHOLDINGS/oac-system-health-v1`. Se trata de una regresion logistica sin dependencias externas, serializada en JSON y disenada para puntuar telemetria operativa de transporte **sintetica** con un esquema fijo de ocho campos. Su salida es un aviso no vinculante de atencion para operadores, no una probabilidad calibrada ni una senal de produccion.

El repositorio no contiene pesos de un modelo de deep learning: segun la auditoria del propio autor (2026-12-21), aloja 7 archivos y 62117 bytes, ninguno de ellos pesos, y no carga con `AutoModel` ni con `pipeline()` de Transformers. El modelo se compone de `model.json`, `example_input.json` y un kernel en Python de biblioteca estandar (`oac_operational_health.py`) que ejecuta la inferencia. No requiere GPU.

Su relevancia es limitada y muy acotada: sirve para inspeccionar un artefacto reproducible con trazabilidad de recibos (SHA-256 de dataset, generador y esquema) y para reproducir metricas declaradas sobre un split sintetico. A pesar de la palabra "clinical" en el nombre del dataset asociado, el autor indica explicitamente que no contiene registros clinicos ni de pacientes y que el modelo no debe recibir PHI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica sobre datos tabulares (JSON, sin framework de deep learning) |
| Parametros totales | No disponible (artefacto JSON; no se declara recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion tabular con esquema fijo de 8 campos) |
| Tipos de cuantizacion | No aplica (no hay pesos en formato tensor; artefacto JSON) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (`model.json`), sin safetensors ni GGUF |

## Arquitectura y entrenamiento
La arquitectura es una regresion logistica clasica aplicada a features tabulares definidas por un esquema de ocho campos. La inferencia se realiza mediante un kernel escrito en Python de biblioteca estandar, `oac_operational_health.py`, que acompaña a `model.json`. No hay transformer, embeddings, atencion ni componente neuronal; el modelo no acepta texto libre ni secuencias.

El entrenamiento se ejecuta con `tools/train_operational_health_model.py` dentro del repositorio `szl-holdings/szl-forge` (directorio `clinical-gateway/huggingface/model/oac-system-health-v1`). Los datos proceden del dataset `SZLHOLDINGS/oac-clinical-transport-observability-synthetic`, una telemetria operativa sintetica con semilla fija (seed 2500 en el split de test). El autor proporciona recibos SHA-256 del paquete de datos, del generador y del esquema, y fija revisiones concretas en el Hub tanto del modelo como del dataset. No se documenta uso de RLHF, DPO ni tecnicas de alineacion; tampoco se detalla el numero de ejemplos ni la composicion del dataset en la informacion disponible.

## Capacidades
- Clasificacion tabular binaria sobre telemetria operativa de transporte sintetica con un esquema rigido de ocho campos.
- Emision de un aviso de atencion para operadores, explicitamente no autoritativo.
- Ejecucion sin dependencias externas: el kernel usa solo la biblioteca estandar de Python.
- Inferencia en CPU, sin necesidad de GPU ni de aceleradores.
- Reproducibilidad verificable mediante recibos SHA-256 y un flujo `--verify` descrito en la tarjeta del dataset companion.
- Trazabilidad de procedencia hacia commits concretos de `szl-forge` y revisiones fijadas en el Hub.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso
- Reproduccion de metricas academicas: permite reejecutar el split de test sintetico (seed 2500, revision `f7ab6170`) y verificar los valores ROC AUC, balanced accuracy, recall, precision y F1 declarados en el model-index.
- Auditoria de artefactos ligeros: sirve como ejemplo de publicacion reproducible con recibos SHA-256 de dataset, generador y esquema, util para equipos que quieran definir un estandar minimo de trazabilidad.
- Inspeccion de kernels sin dependencias: el codigo `oac_operational_health.py` puede revisarse como referencia de inferencia en biblioteca estandar, sin numpy ni frameworks de ML.
- Prototipado de scoring tabular en entornos restringidos: un entorno sin acceso a instalar paquetes puede ejecutar el kernel directamente si dispone de Python 3.
- Pruebas de integracion de pipelines de observabilidad: puede actuar como elemento de prueba en un pipeline de telemetria sintetica para validar formatos de entrada y salida sin tocar datos reales.
- Validacion de separacion de entornos: como el modelo no puede procesar PHI, puede usarse para verificar que un pipeline rechaza datos clinicos y solo admite telemetria sintetica conforme al esquema.

## Benchmarks y rendimiento
Resultados declarados por el autor en el model-index, evaluados exclusivamente sobre el split de test sintetico del dataset `SZLHOLDINGS/oac-clinical-transport-observability-synthetic` (seed 2500, revision `f7ab6170bf78138b187b8cb707d374a25ad85375`). El campo `verified` es `false` en todas las metricas.

| Metrica | Valor | Ambito |
|---|---|---|
| ROC AUC | 0.830169 | Sintetico |
| Balanced accuracy (umbral 0.16) | 0.741363 | Sintetico |
| Recall | 0.784314 | Sintetico |
| Precision | 0.412371 | Sintetico |
| F1 | 0.540541 | Sintetico |

No hay comparaciones con modelos similares en la informacion proporcionada.

## Requisitos de hardware
- VRAM: no aplica; el artefacto es un JSON y el kernel corre en CPU con la biblioteca estandar.
- GPU: ninguna requerida ni recomendada.
- Compatibilidad con GPU de consumo: si, innecesaria; el modelo cabe en cualquier CPU, incluso en entornos muy limitados en memoria.
- Opciones de despliegue: ejecucion directa en Python 3 con `oac_operational_health.py`; no es compatible con vLLM, llama.cpp, Ollama ni TGI porque no es un checkpoint de transformer ni un GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser una regresion logistica tabular sobre ocho campos, no requiere aceleracion por hardware.

## Comparativa con modelos similares
No disponible. El artefacto no es comparable con modelos de lenguaje ni con clasificadores neuronales; se trata de una regresion logistica en JSON orientada a un esquema tabular sintetico especifico sin alternativas publicas equivalentes en la informacion disponible.

## Limitaciones y advertencias
- Todos los numeros publicados son sinteticos: el propio autor etiqueta el split como "SYNTHETIC test split only (seed 2500; not real-world telemetry)".
- Las metricas estan marcadas como no verificadas (`verified: false`) en el model-index.
- El modelo emite un aviso no autoritativo de atencion para operadores; no es un monitor de produccion ni una probabilidad calibrada.
- Precision baja (0.412371) y F1 moderado (0.540541) implican una tasa alta de falsos positivos si se usa sin umbral ajustado.
- No es un modelo medico, diagnostico, pronostico, de triage ni de tratamiento; no fue entrenado ni validado con pacientes ni datos clinicos.
- Nunca debe recibir PHI ni contenido clinico o de resultados.
- No puede aceptar, rechazar o reconocer mensajes HL7, ni comandar o identificar dispositivos medicos, ni interpretar, validar, autoaprobar, enrutar o liberar resultados, ni autorizar uso clinico.
- El repositorio no contiene pesos de un modelo de deep learning; no funciona con `AutoModel` ni con `pipeline()`.
- El nombre del dataset contiene la palabra "clinical" como rastro historico; los archivos son telemetria operativa sintetica sin registros clinicos.
- La licencia Apache 2.0 permite uso comercial, pero la propia tarjeta acota el alcance a los usos descritos y excluye explicitamente los fines clinicos.
- La ficha se apoya en una auditoria interna del autor (2026-12-21) que describe el repositorio como "card-only" respecto a pesos, es decir, sin pesos publicados en este espacio de nombres.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/SZLHOLDINGS/oac-system-health-v1
- Revision del Hub del modelo: https://huggingface.co/SZLHOLDINGS/oac-system-health-v1/tree/57540238b643f122578a381d3de56db3b7aa762a
- Dataset companion: https://huggingface.co/datasets/SZLHOLDINGS/oac-clinical-transport-observability-synthetic
- Revision del dataset: https://huggingface.co/datasets/SZLHOLDINGS/oac-clinical-transport-observability-synthetic/tree/c4ddeffd6aa75b744b876eededd7854dfb818849
- Revision historica del dataset citada en el model-index: https://huggingface.co/datasets/SZLHOLDINGS/oac-clinical-transport-observability-synthetic/tree/f7ab6170bf78138b187b8cb707d374a25ad85375
- Repositorio fuente (szl-forge, commit b25c9689): https://github.com/szl-holdings/szl-forge/commit/b25c9689b1fff22698551f600b6b34c2edf77097
- Repositorio fuente (szl-forge, commit 0e9812f9): https://github.com/szl-holdings/szl-forge/commit/0e9812f989b3548ddcff7e24443da3cb5764cf50
- Directorio clinical-gateway en szl-forge: https://github.com/szl-holdings/szl-forge/tree/0e9812f989b3548ddcff7e24443da3cb5764cf50/clinical-gateway
- Auditoria de la organizacion (referencia citada en la tarjeta): SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-21/org-model-audit/`
- Referencia arXiv presente en los tags: https://arxiv.org/abs/2308.07832
