# yousa0624/qingka-food-qwen35-2b-gguf

## Resumen

QingKa-Food-Qwen3.5-2B es un ajuste fino (LoRA + SFT) del modelo base Qwen3.5-2B, desarrollado por el usuario yousa0624 para la aplicación china QingKa (轻卡), orientada al registro dietético. El modelo resuelve dos tareas concretas: convertir descripciones en lenguaje natural de comidas en borradores estructurados JSON (`describe`) y estimar valores nutricionales a partir de un nombre de plato y una ración (`estimate`). Está entrenado exclusivamente en texto en chino.

El modelo se distribuye en formato GGUF cuantizado a Q4_K_M, pensado para inferencia local en CPU mediante llama.cpp o el runtime llamadart de la aplicación, sin dependencias de GPU. Es un modelo puramente textual: no incluye proyector visual (mmproj), por lo que no realiza OCR de etiquetas nutricionales ni reconocimiento de imágenes. Por su tamaño reducido (2B) y su contexto de 4096 tokens, está diseñado para ejecutarse en dispositivos con recursos limitados dentro de una app de escritorio o móvil.

Su relevancia práctica radica en el ajuste específico al esquema JSON de la aplicación: según la model card, pasa de un 50% de salida JSON estricta en el modelo base a un 100% en el modelo ajustado, y reduce el MAPE de estimación calórica de 76,1% a 8,5% en el conjunto de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B), ajuste fino LoRA r=16, alpha=16 |
| Parametros totales | 2B (según denominación del modelo base) |
| Parametros activos | No disponible (modelo denso) |
| Longitud de contexto | 4096 tokens (valor de ejecución indicado en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos safetensors del adaptador/base en el repo |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M) y safetensors |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-2B` y se ajusta con LoRA (`r=16, alpha=16`) durante 3 epochs mediante TRL `SFTTrainer` con la plantilla de conversación en modo no pensamiento (`enable_thinking: false`). El entrenamiento utilizó el framework de Unsloth (`FastVisionModel` con la capa visual congelada) sobre un conjunto de datos de aproximadamente 2.800 ejemplos textuales de comida china generados a partir del archivo interno `seed_foods.json`, estructurados en cuatro tipos de tarea: `describe`, `followup`, `estimate` y `profile`. Tras el ajuste, el adaptador se fusionó con el modelo base y se convirtió a GGUF con cuantización Q4_K_M.

La innovación principal no está en la arquitectura, sino en el ajuste al formato y al dominio: el modelo utiliza el prompt de sistema original de QingKa y produce salidas JSON con las claves `items / meal_type / reply`. La aplicación complementa las estimaciones del modelo sobrescribiendo valores cuando el nombre del plato coincide con su base de datos local de alimentos, lo que reduce el error final. El entrenamiento se realizó en una Google Colab T4 a float32, durante unos 70 minutos, con un pico de memoria de 11,2 GB.

## Capacidades

- Generación de texto conversacional en chino para el registro de comidas.
- Salida estructurada en JSON según el esquema de QingKa (`items / meal_type / reply`).
- Registro en una frase (`describe`): extracción de platos, tipo de comida y respuesta, con soporte de borradores multi-turno para añadir, eliminar o modificar.
- Estimación nutricional (`estimate`): cálculo de gramos, calorías y macronutrientes (proteínas, grasas y carbohidratos) a partir del nombre del plato y la ración.
- Modo no pensamiento (`enable_thinking: false`), pensado para respuestas rápidas y deterministas.
- Ejecución local en CPU mediante llama.cpp / llamadart.
- No soporta visión, OCR ni audio: es un modelo únicamente textual.
- Multilingüe: no disponible; solo chino.

## Casos de uso

- Registro dietético en una app móvil: el usuario escribe «desayuné dos huevos y un baozi» y el modelo devuelve un borrador JSON con los ítems y el tipo de comida, integrado en un flujo multi-turno.
- Corrección de borradores: el modelo permite añadir, eliminar o modificar ítems en llamadas sucesivas sobre el mismo esquema JSON.
- Estimación de nutrición para platos sin entrada en la base local: recibe el nombre del plato y la ración y devuelve gramos, calorías y macronutrientes.
- Inferencia offline sin GPU: el GGUF Q4_K_M se ejecuta en llama.cpp en CPU con `-c 4096 --temp 0.1`, adecuado para un endpoint local de la app.
- Preprocesado de diarios alimentarios: integración en pipelines que reciben texto libre del usuario y necesitan JSON estricto para bases de datos.
- Evaluación de salud personal con contexto de 4096 tokens: permite mantener una conversación de varias comidas sin pérdida de contexto razonable.
- Prototipado en T4/Colab: el entrenamiento completo del ajuste tomó unos 70 minutos con 11,2 GB de VRAM, reproducible para nuevas variantes.

## Benchmarks y rendimiento

La model card reporta una evaluación sobre una muestra de validación de 40 ejemplos, comparando el modelo ajustado con el modelo base:

| Metrica | QingKa-Food-Qwen3.5-2B (Q4_K_M) | Qwen3.5-2B base |
|---|---|---|
| JSON estricto | 100% | 50% |
| Cumplimiento de schema | 100% | 50% |
| Coincidencia exacta de nombre de plato | 100% | 0% |
| MAPE de calorías | ~8,5% | 76,1% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 1,4 GB en GGUF Q4_K_M, lo que orienta a un uso en CPU o en GPU de gama baja; el valor de memoria concreta no está declarado.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una T4 con 11,2 GB de pico (a float32). Para inferencia no se indica GPU recomendada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de memoria libre; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (`llama-cli -m QingKa-Food-Qwen3.5-2B-Q4_K_M.gguf -cnv -c 4096 --temp 0.1`) y llamadart en CPU; no se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste | Licencia |
|---|---|---|---|---|
| QingKa-Food-Qwen3.5-2B | 2B | 4096 | LoRA SFT en dominio de comida china, JSON en chino | Apache-2.0 |
| Qwen3.5-2B base | 2B | No disponible | Generalista | Apache-2.0 |
| Otros modelos GGUF de dominio alimentario | No disponible | No disponible | No disponible | No disponible |

No se encontraron otros modelos comparables de suficiente información en la fuente proporcionada; la comparación principal es contra el propio modelo base, donde la mejora es evidente en formato JSON y estimación calórica.

## Limitaciones y advertencias

- Modelo puramente textual: no incluye proyector visual (mmproj), por lo que no hace OCR de etiquetas ni reconocimiento de fotos.
- Solo chino: no se declara soporte de otros idiomas; en otros idiomas la calidad no está garantizada.
- Dominio acotado a comida china y esquema QingKa; fuera de ese esquema el modelo no está validado.
- Para platos no vistos durante el entrenamiento, las estimaciones dependen del conocimiento previo del modelo base, con mayor riesgo de error.
- La tarea `profile` (raciones típicas y unidades) tiene menor precisión que `describe`/`estimate`.
- Licencia Apache-2.0: uso comercial permitido, pero sin garantías ni aval del autor sobre el modelo.
- Se recomienda usar el prompt de sistema de QingKa para obtener salidas JSON estables, igual que durante el entrenamiento.
- Riesgo de alucinación en valores nutricionales sin base local que los sobrescriba.
- El tamaño de parámetros no está verificado y no debe inferirse cuantidad de peso o VRAM a partir del recuento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yousa0624/qingka-food-qwen35-2b-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
