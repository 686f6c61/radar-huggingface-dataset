# SZLHOLDINGS/terra-r2

## Resumen

terra-r2 (nombre de visualizacion: Llamk'aq terra-r2) es un adaptador LoRA de tipo PEFT publicado por SZL Holdings sobre el modelo base unsloth/Qwen3.5-0.8B. Se trata de un ajuste fino ligero (rsLoRA de rango 8 y alpha 16 sobre las proyecciones de atencion y MLP) entrenado con QLoRA sobre el dataset SZLHOLDINGS/szl-1-doctrine-sft y turnos verticales gobernados, en el marco de un pipeline interno denominado "M5 verticals".

El modelo resuelve un problema muy acotado: adaptar un modelo base de 0,8 mil millones de parametros a un dominio vertical concreto ("Territorial lane", dentro de la familia "a11oy-estate") sin necesidad de reentrenar el modelo completo. Su relevancia practica es limitada fuera de ese contexto: el propio autor indica que el entrenamiento no equivale a aprobacion de despliegue y que el adaptador no esta desplegado, quedando sujeto a revision del propietario y a una evaluacion sustantiva.

Al tratarse de un adaptador y no de un modelo completo, no anade parametros al modelo base de forma significativa (el repositorio ocupa 0,0 GB) y hereda del base tanto la arquitectura como la ventana de contexto y las capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, rango 8, alpha 16) sobre transformer Qwen3.5-0.8B; proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Parametros totales | No disponible (adaptador sobre un base de 0,8B; el repo ocupa 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible; el entrenamiento se realizo con QLoRA, pero no se documentan cuantizaciones publicadas del adaptador |
| Idiomas soportados | No disponible (el campo de idiomas no esta informado en el repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (adapter_model.safetensors, adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) mediante rsLoRA de rango 8 y alpha 16 en las siete proyecciones estandar de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). El entrenamiento se ejecuto con Unsloth y QLoRA, con semilla 20260721, empaquetado automatico y un "cut" o carril territorial. La ejecucion se identifica como terra-r2-20261126T060223Z.

Los datos de entrenamiento proceden de SZLHOLDINGS/szl-1-doctrine-sft (revision 903c5e9dd8c4c88b86cbeb8ea38ae36dfa42c7fb) mas turnos verticales gobernados. El recibo de entrenamiento registra 59 filas, 120 pasos y una perdida de entrenamiento medida de 0,7501. El autor publica recibos verificables (training_receipt.json, training_receipt.unsloth.json y smoke-eval-r1.json) con esquema szl.training_receipt.v2 y estado MEASURED, y una auditoria de recibos con resultado VERIFIED para la afirmacion MEASURED. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (text-generation, conversational).
- Ajuste de dominio vertical: el adaptador esta entrenado para el carril "Territorial" de la familia a11oy-estate, con doctrina SFT propia.
- Capacidades heredadas del modelo base Qwen3.5-0.8B (razonamiento, codigo, matematicas, multilingue), aunque no se documenta su grado de conservacion tras el ajuste.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de un asistente vertical de dominio inmobiliario o territorial: el adaptador puede cargarse sobre Qwen3.5-0.8B con transformers y peft para responder consultas dentro del carril "Territorial" definido por el autor, usando el dataset doctrinal SFT como guia de estilo y contenido.
- Evaluacion de tecnicas de ajuste ligero: sirve como ejemplo reproducible de rsLoRA de rango 8 con QLoRA y Unsloth, con recibos de entrenamiento auditables (59 filas, 120 pasos, perdida 0,7501), util para comparar metodologias de fine-tuning en modelos sub-1B.
- Experimentacion en entornos con recursos muy limitados: al ser un adaptador sobre un base de 0,8B, puede ejecutarse en GPU de consumo e incluso en CPU con cuantizacion del base, lo que facilita pruebas rapidas sin infraestructura dedicada.
- Base para iteraciones de dominio: el adaptador puede combinarse o sustituirse por otros adaptadores de la misma familia (linea E de Llamk'aq) para cubrir carriles distintos sin duplicar el modelo base.
- Auditoria de gobernanza de modelos: los recibos y la seccion de claim check permiten verificar trazabilidad de entrenamiento, util en organizaciones que exigen evidencia documental antes de aprobar un despliegue.
- Investigacion sobre alineacion doctrinal: el uso de un dataset SFT de "doctrina" con turnos gobernados resulta interesante para estudiar como un adaptador pequeno modifica el comportamiento conversacional de un modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor incluye una evaluacion de humo (evaluations/smoke-eval-r1.json) con salidas medidas pero sin puntuaciones declaradas ("no scores claimed").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 0,8B, la huella dominante es la del base (del orden de 1,6 GB en fp16 y menos de 1 GB en cuantizacion de 4 bits, estimacion orientativa no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada.
- GPU de consumo: por el tamano del base (0,8B), es plausible su ejecucion en GPUs de consumo como RTX 3060, RTX 4060 o superiores, aunque el autor no lo documenta.
- Opciones de despliegue: carga mediante transformers + peft segun el quickstart del autor; no se documentan instrucciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| terra-r2 (este) | Adaptador sobre base 0,8B | No disponible | Apache 2.0 | PEFT / safetensors | Ajuste vertical con recibos auditados; no desplegado |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible en esta ficha | Safetensors | Modelo base sin ajuste de dominio |
| Otros adaptadores LoRA de dominio | No disponible | No disponible | Variable | PEFT | No se dispone de comparativas publicadas |

No se dispone de datos de benchmarks ni de comparativas publicadas que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El autor declara explicitamente que el entrenamiento no constituye aprobacion de despliegue y que el modelo no esta desplegado; cualquier uso en produccion requiere revision del propietario y una evaluacion sustantiva.
- El dataset de entrenamiento es muy pequeno (59 filas, 120 pasos), lo que limita la generalizacion y aumenta el riesgo de sobreajuste al dominio vertical.
- No se han publicado puntuaciones de evaluacion; la evaluacion de humo solo registra salidas sin metricas.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento fuera del carril "Territorial".
- Riesgo de alucinacion: no evaluado en la informacion disponible; al heredar el comportamiento del modelo base de 0,8B, es esperable una capacidad limitada de razonamiento factual.
- Licencia Apache 2.0 en el adaptador, pero las condiciones del modelo base deben verificarse por separado antes de uso comercial.
- El campo de idiomas no esta informado, por lo que no se garantiza soporte multilingue mas alla del base.
- La nomenclatura y la documentacion (familia Llamk'aq, linea E, etiquetas szl-*) son internas del autor y no facilitan la interoperabilidad con ecosistemas estandar.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/terra-r2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Repositorio de recetas: https://github.com/szl-holdings/szl-vertical-forge
- Registro de activos: https://github.com/szl-holdings/szl-asset-registry
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/terra-r2/blob/2147e3ce66836e0ef3e2cff359d71cc9df4dc37e/adapter-unsloth/training_receipt.json
- Evaluacion de humo: https://huggingface.co/SZLHOLDINGS/terra-r2/blob/2147e3ce66836e0ef3e2cff359d71cc9df4dc37e/evaluations/smoke-eval-r1.json
- Recibo Unsloth: https://huggingface.co/SZLHOLDINGS/terra-r2/blob/2147e3ce66836e0ef3e2cff359d71cc9df4dc37e/training_receipt.unsloth.json
