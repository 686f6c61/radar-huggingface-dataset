# shahji007/multicrm-script-writer

## Resumen

`multicrm-script-writer` es un ajuste fino (fine-tune) del modelo Qwen2.5-3B-Instruct de Alibaba, desarrollado por el usuario shahji007 y publicado en Hugging Face. Su propósito es actuar como generador de guiones de ventas B2B en inglés para un sistema denominado Multi-CRM Orchestrator, concretamente para las acciones `CALL`, `EMAIL`, `SMS` y `PROPOSAL` cuando el modelo principal (Gemini) no está disponible.

El modelo se entrena mediante QLoRA sobre una versión cuantizada en 4 bits del base, con el objetivo de producir salidas JSON estructuradas y válidas según un esquema predefinido, respetando encabezados de sección exactos y límites de longitud. Es un caso de uso muy especializado: no es un modelo de propósito general, sino un componente de respaldo (fallback) para un pipeline de automatización comercial.

Con 3.000 millones de parámetros en su base, el modelo es lo suficientemente pequeño para desplegarse en hardware consumer, lo que lo hace relevante para equipos que necesitan un generador de contenido comercial determinista y de bajo coste sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3B (heredados del base Qwen2.5-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit NF4 (durante el entrenamiento QLoRA); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, una versión del Qwen2.5-3B-Instruct cuantizada en 4 bits con el formato NF4 de bitsandbytes. Sobre esa base se aplica QLoRA con rango de LoRA 16, alpha 32 y enmascaramiento de respuesta solo en el turno del asistente (assistant-only response masking), de modo que el modelo aprende a generar únicamente la parte de respuesta estructurada.

El conjunto de entrenamiento es muy reducido: 64 ejemplos de ventas B2B validados contra un esquema, divididos en 54 de entrenamiento y 10 de validación. Se entrenó durante 4 épocas con una tasa de aprendizaje de 0.0002 y programación coseno, alcanzando un pico de VRAM de 12,95 GB. No se menciona el uso de RLHF ni DPO; el ajuste es exclusivamente supervisado.

La innovación técnica principal no está en la arquitectura, sino en el objetivo de entrenamiento: forzar al modelo a emitir JSON válido con encabezados de sección exactos y límites de palabras/caracteres, lo que se evalúa explícitamente en la validación.

## Capacidades

- Generación de texto en inglés orientada a guiones de ventas B2B.
- Producción de salidas JSON estructuradas y validadas contra un esquema.
- Generación de contenido para cuatro acciones concretas: `CALL`, `EMAIL`, `SMS` y `PROPOSAL`.
- Cumplimiento de encabezados de sección exactos y límites de longitud (palabras y caracteres).
- Aplicación de reglas de grounding y seguridad (grounding & safety rules).
- Actúa como fallback cuando el modelo principal (Gemini) no está disponible.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- **Generación de guiones de llamada comercial:** el modelo produce el texto estructurado para una acción `CALL` a partir de un contexto de CRM, respetando el esquema JSON y los límites de longitud definidos, lo que permite integrarlo directamente en el orquestador sin post-procesado.
- **Redacción de correos de prospección:** para la acción `EMAIL`, el modelo genera el cuerpo y los encabezados de sección exactos que el pipeline espera, garantizando que el JSON resultante sea parseable por el sistema.
- **Mensajes SMS comerciales:** dado que el modelo fue entrenado con límites de palabras y caracteres, es adecuado para generar SMS que cumplan restricciones de longitud sin truncamientos.
- **Generación de propuestas comerciales:** para la acción `PROPOSAL`, el modelo produce secciones estructuradas con encabezados fijos, útil en flujos donde se requiere consistencia de formato entre propuestas.
- **Fallback en pipelines con dependencia de API externa:** cuando Gemini no está disponible, este modelo de 3B puede desplegarse localmente para mantener la continuidad del servicio con una tasa de cumplimiento del 100% en la validación reportada.
- **Automatización de CRM multi-canal:** al cubrir las cuatro acciones (`CALL`, `EMAIL`, `SMS`, `PROPOSAL`), el modelo puede servir como único punto de generación para un orquestador que enruta según el canal.
- **Entornos con requisitos de privacidad:** al ser un modelo pequeño y desplegable en local, permite generar contenido comercial sin enviar datos de clientes a APIs de terceros.

## Benchmarks y rendimiento

Se publican métricas de evaluación sobre el split de validación retenido (10 ejemplos), comparando el modelo base con el ajustado:

| Metrica | Modelo base | Fine-tuned |
|---|---:|---:|
| JSON valido | 70,0% | 100,0% |
| Encabezados de seccion exactos | 50,0% | 100,0% |
| Limites de palabras / caracteres | 50,0% | 100,0% |
| Reglas de grounding y seguridad | 100,0% | 100,0% |
| Cumplimiento total en produccion | 50,0% | 100,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La evaluación se limita a métricas de cumplimiento de esquema y formato sobre un conjunto de validación muy pequeño.

## Requisitos de hardware

- **VRAM estimada para inferencia:** no disponible de forma explícita. El entrenamiento alcanzó un pico de 12,95 GB, pero la inferencia con un modelo de 3B cuantizado en 4 bits suele requerir del orden de 2-4 GB, aunque este dato no está confirmado en la información proporcionada.
- **GPU recomendadas:** no especificadas. El pico de entrenamiento (12,95 GB) sugiere que el ajuste se realizó en una GPU con al menos 16 GB de VRAM.
- **Compatibilidad con GPU consumer:** no confirmada explícitamente, pero un modelo de 3B en 4 bits es compatible en principio con GPUs consumer de gama media-alta; no se dispone de datos concretos.
- **Opciones de despliegue:** no disponibles en la información proporcionada. Al estar en formato safetensors y derivar de Qwen2, sería compatible con frameworks estándar, pero no se documenta.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base `Qwen2.5-3B-Instruct` es el único punto de referencia documentado, y la comparativa publicada se limita a la tabla de evaluación base vs. fine-tuned mostrada en la sección de benchmarks.

## Limitaciones y advertencias

- **Conjunto de entrenamiento muy pequeño:** solo 64 ejemplos (54 de entrenamiento), lo que limita la generalización a contextos de ventas no representados en el dataset y aumenta el riesgo de sobreajuste.
- **Validación reducida:** las métricas del 100% se obtienen sobre 10 ejemplos de validación, por lo que la significación estadística es muy baja.
- **Idioma único:** solo inglés; no hay soporte multilingüe documentado.
- **Licencia no disponible:** no se especifica la licencia del modelo, lo que impide confirmar si se permite uso comercial. Dado que deriva de Qwen2.5-3B-Instruct, convendría verificar la licencia del modelo base antes de usarlo en producción.
- **Alcance restringido:** está diseñado exclusivamente como fallback para un orquestador concreto; no es un modelo de propósito general y su comportamiento fuera de ese esquema no está garantizado.
- **Riesgo de alucinación:** no se documenta evaluación de fidelidad factual más allá de las reglas de grounding; en un dominio comercial, el contenido generado debe revisarse.
- **Sin datos de contexto:** no se especifica la longitud de contexto efectiva tras el ajuste.
- **Formato de salida rígido:** el modelo está entrenado para emitir un esquema JSON concreto; cambios en el esquema o en los encabezados esperados pueden degradar el cumplimiento.

## Enlaces

- Hugging Face: https://huggingface.co/shahji007/multicrm-script-writer
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
