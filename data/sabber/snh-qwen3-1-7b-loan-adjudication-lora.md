# sabber/snh-qwen3-1.7b-loan-adjudication-lora

## Resumen

El modelo `sabber/snh-qwen3-1.7b-loan-adjudication-lora` es un adaptador LoRA (PEFT) desarrollado por el usuario sabber sobre el modelo base Qwen/Qwen3-1.7B. Su proposito es convertir un conjunto de reglas de prestamos personales y un dialogo multi-turno de solicitud en un objeto JSON de estructura fija que contiene diez campos normalizados, una decision preliminar (shadow decision), los identificadores de reglas incumplidas y una explicacion breve. El adaptador forma parte de un sistema hibrido en el que un motor de reglas determinista debe recalcular la decision final, las citas normativas y la explicacion al cliente.

Se trata de un artefacto de investigacion entrenado exclusivamente con datos sinteticos (4.000 registros de entrenamiento y 500 de validacion), no de un modelo de scoring crediticio validado. La relevancia actual reside en su enfoque de salida estructurada y verificacion determinista, un patron que esta ganando traccion para integrar LLM en dominios regulados donde la trazabilidad y la reproducibilidad son requisitos. La arquitectura subyacente es la de Qwen3-1.7B (transformer denso), y el adaptador anade un pequeno conjunto de pesos LoRA de rango 16.

El modelo esta publicado con licencia Apache 2.0, ocupa 0,1 GB en el repositorio y solo declara soporte para ingles. No debe emplearse de forma autonoma para aprobar o rechazar credito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 1,7 mil millones en el modelo base; el adaptador LoRA es un conjunto adicional de pesos de bajo rango (tamano de repo 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenamiento con QLoRA NF4 y doble cuantizacion; el adaptador se distribuye en safetensors (sin cuantizacion propia) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer denso de 1,7 mil millones de parametros. El ajuste fino emplea QLoRA con cuantizacion NF4 y doble cuantizacion, con rango LoRA 16, alpha 32 y dropout 0,05. El entrenamiento efectivo usa batch de 32, computo en BF16 sobre una unica RTX 5090 y duro 38 minutos y 44 segundos, con dos epocas y 250 pasos de optimizador sobre 4.000 registros sinteticos de entrenamiento y 500 de validacion.

El dataset de entrenamiento es `sabber/snh-loan-adjudication-synthetic`, generado a partir de plantillas sinteticas de reglas de prestamos y dialogos de solicitud. La innovacion tecnica principal no esta en la arquitectura sino en el contrato de salida: el modelo debe emitir un JSON con diez campos normalizados y un conjunto completo de identificadores de reglas incumplidas, y la generacion debe ser determinista (`do_sample=False`) con las etiquetas think desactivadas en la plantilla de chat de Qwen. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional orientada a dialogos multi-turno de solicitud de prestamos.
- Produccion de salida estructurada en JSON con esquema fijo de diez campos normalizados.
- Extraccion y normalizacion de datos del solicitante a partir de respuestas en lenguaje natural.
- Emision de una decision preliminar (shadow decision) entre cuatro clases.
- Identificacion del conjunto completo de reglas incumplidas (failed rule IDs) para su verificacion posterior.
- Generacion de una explicacion breve asociada a la decision.
- Integracion en pipelines hibridos con motor de reglas determinista para recálculo y validacion.
- Capacidades multilingues: solo ingles declarado.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Prototipado de sistemas de adjudicacion de prestamos: el adaptador convierte el dialogo de solicitud en un JSON normalizado que alimenta un motor de reglas, lo que permite iterar sobre el contrato de datos antes de invertir en un modelo de mayor tamano.
- Extraccion estructurada en formularios financieros: dado un dialogo multi-turno, el modelo rellena los diez campos normalizados (por ejemplo, ingresos, plazo, finalidad) que despues se validan contra reglas de negocio.
- Generacion de citas normativas para auditoria: el modelo propone los identificadores de reglas incumplidas, que el motor determinista verifica y corrige, facilitando la trazabilidad exigida en entornos regulados.
- Investigacion sobre salida estructurada y verificacion determinista: sirve como banco de pruebas para medir la brecha entre un LLM pequeno y un motor de reglas en tareas de adjudicacion.
- Evaluacion de robustez ante dialogos adversarios: los conjuntos Test-2 y Test-3 permiten analizar como degrada el modelo con respuestas ambiguas, contradictorias o cambios de politica.
- Educacion y demostraciones de QLoRA en dominios financieros: el adaptador y su repositorio de evaluacion documentan un flujo completo de ajuste fino con datos sinteticos y metricas por clase.
- Preprocesamiento en pipelines de atencion al cliente financiera: el modelo puede resumir y estructurar la conversacion antes de derivarla a un humano o a un sistema de decision.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el modelo (antes de la correccion determinista) con el motor determinista sobre tres conjuntos de 500 registros cada uno.

| Conjunto de evaluacion | Macro F1 del modelo | Exact match de citas del modelo | Macro F1 determinista | Exact match de citas determinista |
|---|---:|---:|---:|---:|
| Test-1, casos estandar no vistos | 0,9944 | 95,8 % | 1,0000 | 100,0 % |
| Test-2, dialogo adversario | 0,8729 | 91,8 % | 0,8880 | 95,6 % |
| Test-3, cambios de reglas no vistos | 0,7506 | 53,0 % | 0,9462 | 75,4 % |

El macro F1 asigna el mismo peso a las cuatro clases de decision; el exact match de citas exige el conjunto completo de identificadores de reglas incumplidas. El autor advierte que estas metricas no descartan sobreajuste, ya que el conjunto estandar comparte plantillas de generacion sintetica con el entrenamiento, y que la linea base del modelo base uso 100 registros de validacion frente a los 500 del adaptador, por lo que no constituyen una estimacion emparejada de la mejora.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,7 mil millones de parametros en BF16 requiere aproximadamente 3,4 GB solo para pesos; en cuantizacion de 8 bits, unos 1,7 GB; en 4 bits, alrededor de 0,9 GB. El adaptador LoRA anade un consumo marginal (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM es suficiente para BF16; una RTX 4090, RTX 3090 o RTX 5090 ofrece margen amplio. Para despliegue en servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 6-8 GB o mas, incluidas RTX 3060, RTX 4060, RTX 4070 y equivalentes.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card), vLLM, TGI y llama.cpp/Ollama previa fusion del adaptador con el modelo base y conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| snh-qwen3-1.7b-loan-adjudication-lora | 1,7 B (base) + LoRA | No disponible | Ajuste fino LoRA para salida JSON de adjudicacion | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7 B | No disponible | Modelo generalista de proposito general | Apache 2.0 | Hugging Face |
| Adaptadores LoRA financieros de la comunidad sobre Qwen | Variable | Variable | Ajustes especificos de dominio | Variable | Hugging Face |

La comparacion con alternativas de la misma tarea es limitada: no se dispone de datos publicados de otros adaptadores de adjudicacion de prestamos con el mismo contrato de salida. Frente al modelo base, la diferencia medible es la capacidad de producir el JSON estructurado con citas de reglas, aunque el autor no reporta una comparacion emparejada de mejora.

## Limitaciones y advertencias

- Es un artefacto de investigacion con datos sinteticos; no ha sido validado con solicitantes reales, calibrado para riesgo de credito, auditado en equidad ni aprobado para produccion.
- No debe usarse de forma autonoma para aprobar o rechazar credito; requiere revision humana y verificacion determinista.
- Puede alucinar campos cuando las respuestas son ambiguas o contradictorias, como evidencio el Test-2.
- Degrada notablemente ante cambios de reglas no vistos (Test-3): a veces elimina valores del solicitante que una politica modificada ya no permite, en lugar de preservarlos para la evaluacion determinista.
- Riesgo de sobreajuste a las plantillas sinteticas de generacion del conjunto de entrenamiento.
- Solo soporta ingles; no se declara soporte multilingue.
- La generacion debe ser determinista y con las etiquetas think desactivadas; un uso fuera de ese contrato puede degradar la calidad de la salida.
- No se documentan sesgos conocidos ni evaluaciones de equidad, lo que constituye una limitacion relevante para cualquier uso financiero.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero las restricciones regulatorias del dominio crediticio siguen aplicando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sabber/snh-qwen3-1.7b-loan-adjudication-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset sintetico: https://huggingface.co/datasets/sabber/snh-loan-adjudication-synthetic
- Repositorio del proyecto: https://github.com/msahamed/snh-loan-adjudication
