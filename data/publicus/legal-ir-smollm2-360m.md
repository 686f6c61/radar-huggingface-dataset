# Publicus/legal-ir-smollm2-360m

## Resumen

`legal-ir-smollm2-360m` es un ajuste fino (fine-tuning) del modelo base `HuggingFaceTB/SmolLM2-360M-Instruct` desarrollado por Publicus, orientado a la autoformalizacion legal bilateral: la tarea de traducir texto legal o normativo a Lean 4 (`formalize`) y de traducir formalizaciones en Lean 4 de vuelta a lenguaje natural (`verbalize`). El modelo tiene 360 millones de parametros, una ventana de contexto no disponible en la informacion publicada y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en el enfoque de verificacion: la model card documenta un proceso con hashes sha256 verificados para los datos de entrenamiento (220.104 ejemplos bilaterales), un registro de pasos, sondas por direccion y resultados de validacion. Es un ejemplo de ajuste fino pequeno pero trazable sobre un modelo de 360M, pensado para un dominio muy concreto (ir/documentos legales a Lean 4) en lugar de capacidades generales.

El repositorio ocupa 2.3 GB y fue creado el 26 de diciembre de 2026. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 360 millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM2-360M-Instruct` (revision `a10cc151…`), con un tokenizador v5 personalizado, verificado como byte-identico al tokenizador original de SmolLM2, con vocabulario de 49.152 tokens. El ajuste fino se realizo sobre el manifiesto de pares `Publicus/autoformalization-artifacts` (`releases/uslm-119-102-files-v1/unified/v3`), compuesto por 220.104 ejemplos bilaterales, cada fichero verificado con sha256 al cargar.

El entrenamiento consta de 13.757 pasos con batch 16, optimizador AdamW con tasa de aprendizaje 2e-4 y precision bf16, ejecutado en una NVIDIA GB10. La perdida de entrenamiento descendio de 1.966 a 0.007 y la perdida de validacion se situa en 0.0019. Las sondas en datos reservados (semilla 999, filas de validacion) arrojan 15/16 en `formalize` y 16/16 en `verbalize`. El repositorio incluye un fichero `receipt.json` con el registro completo de pasos, sondas por direccion y hashes, y un script `train_bilateral.py` con la receta exacta.

El formato de inferencia documentado es:

```
<|im_start|>formalize:
<source text><|im_end|>
<|im_start|>answer:
```

El modelo completa con la formalizacion en Lean (o la verbalizacion en el caso de `verbalize`).

## Capacidades

- Generacion de formalizaciones en Lean 4 a partir de texto legal o normativo (`formalize`).
- Verbalizacion: conversion de formalizaciones en Lean 4 a texto en lenguaje natural (`verbalize`).
- Generacion de texto autoregresiva heredada del modelo base SmolLM2-360M-Instruct.
- Soporte para el formato de chat con etiquetas `im_start` y `im_end` (segun el formato documentado).
- No hay evidencia publicada de soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Formalizacion de clausulas legales para verificacion formal: el modelo traduce texto normativo a enunciados en Lean 4 que despues pueden elaborarse y revisarse con el proof assistant, lo que encaja en pipelines de auditoria de normativa o documentacion contractual.
- Generacion de explicaciones en lenguaje natural a partir de formalizaciones: la direccion `verbalize` permite convertir enunciados en Lean 4 en texto legible para abogados o analistas no tecnicos.
- Asistencia a la investigacion en autoformalizacion: el modelo sirve como linea base reproducibles (con `receipt.json` y receta de entrenamiento) para comparar estrategias de ajuste fino en modelos de 360M sobre tareas de traduccion formal.
- Analisis de documentos legales estructurados: al haberse entrenado sobre un manifiesto de pares verificados, puede aplicarse a la conversion de conjuntos documentales en representaciones formales auditables.
- Prototipado de sistemas de verificacion de contratos: combinado con un elaborador de Lean 4, permite comprobar propiedades de clausulas en entornos de pruebas con recursos limitados (un solo modelo de 360M).
- Evaluacion de tecnicas de trazabilidad en entrenamiento: el repositorio documenta hashes de datos y pesos, por lo que puede reutilizarse como ejemplo de buena practica en reproducibilidad de ajustes finos, o como objeto de estudio de pipelines de datos legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unico datos de rendimiento documentados son los del propio entrenamiento y las sondas internas:

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento inicial | 1.966 |
| Perdida de entrenamiento final | 0.007 |
| Perdida de validacion | 0.0019 |
| Sonda `formalize` (semilla 999) | 15/16 |
| Sonda `verbalize` (semilla 999) | 16/16 |
| Pasos de entrenamiento | 13.757 (batch 16, lr 2e-4, bf16) |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 360 millones de parametros; en bf16 los pesos ocupan aproximadamente 0,7 GB, y en cuantizaciones de 8 y 4 bits el requisito baja a unos cientos de MB. No se documentan cuantizaciones oficiales.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA GB10; para inferencia cualquier GPU con al menos 1-2 GB de VRAM libre deberia ser suficiente, aunque no se especifican requisitos oficiales.
- Cabe en GPU de consumo: si, por el tamano del modelo (360M) es plausible en tarjetas consumer, aunque la informacion disponible no detalla pruebas.
- Opciones de despliegue: no se documentan en la model card; al ser un transformers con safetensors es compatible con pipelines de Hugging Face, y su tamano permitiria vLLM o llama.cpp si se dispone de pesos convertidos, pero no se indica nada al respecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo se construye sobre `HuggingFaceTB/SmolLM2-360M-Instruct` (360M, licencia Apache 2.0), del que hereda arquitectura y tokenizador; el resto de alternativas especificas de autoformalizacion legal no estan disponibles en la informacion.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| legal-ir-smollm2-360m | 360M | no disponible | Apache 2.0 | Hugging Face (Publicus) |
| SmolLM2-360M-Instruct (base) | 360M | no disponible | Apache 2.0 | Hugging Face (HuggingFaceTB) |

## Limitaciones y advertencias

- La model card indica explicitamente que las propiedades verificadas son solo las registradas en el receipt (perdidas, puntuaciones de sondas y hashes); nada de ello resuelve interpretacion legal.
- El Lean generado debe elaborarse y revisarse antes de cualquier uso en produccion.
- No se documentan sesgos conocidos, pero al tratarse de un ajuste sobre un corpus legal concreto, el dominio y la distribucion de los datos pueden limitar la generalizacion fuera de ese corpus.
- Riesgo de alusionacion: un modelo de 360M tiene capacidad limitada para razonamiento complejo; las formalizaciones pueden ser sintacticamente validas pero semanticamente incorrectas.
- Limitaciones de idioma: los idiomas soportados no estan disponibles en la informacion, por lo que no se puede garantizar cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las obligaciones de la licencia antes de integrarlo en un producto.
- El modelo fue creado el 26 de diciembre de 2026 y no tiene descargas ni likes; no hay evidencia externa de uso en produccion.
- La ventana de contexto no esta documentada, lo que impide planificar entradas largas (documentos legales extensos) sin verificacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Publicus/legal-ir-smollm2-360m
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset de artefactos de autoformalizacion: https://huggingface.co/datasets/Publicus/autoformalization-artifacts
- Repositorio secundario citado en la model card: Publicus/legal-ir-autoencoder
- No se han encontrado otros enlaces (papers, blogs, demos, repositorios) en la informacion disponible.
