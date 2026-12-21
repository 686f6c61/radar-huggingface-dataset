# wesjos/Qwen4-35B-A3B-HTML

## Resumen

Qwen4-35B-A3B-HTML es un ajuste fino (fine-tuning) del modelo base `unsloth/Qwen4-35B-A3B`, publicado por el usuario `wesjos` en Hugging Face. Se trata de un export en 16 bits (bf16) en el que se ha fusionado (merged) una LoRA de rango 16 y alpha 32, denominada `wesjos/Qwen4-35B-A3B-Mario-HTML-r830-LoRA`, sobre el modelo base. El sufijo "HTML" del nombre sugiere una especializacion en generacion o manipulacion de codigo HTML, aunque la model card no detalla el dataset ni la tarea concreta de entrenamiento.

El modelo pertenece a la familia Qwen4 en su variante MoE (Mixture of Experts) de 35B parametros totales y 3B parametros activos, segun indica el propio nombre del identificador. La relevancia de este repositorio es limitada: se trata de un experimento comunitario con 0 descargas y 0 likes en el momento de la consulta, sin documentacion tecnica adicional, benchmarks ni detalles del proceso de entrenamiento. Su interes principal es como ejemplo de un pipeline de fine-tuning con LoRA fusionada sobre un modelo MoE grande, distribuido bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun el identificador del modelo; detalles internos no disponibles |
| Parametros totales | 35B (segun el identificador) |
| Parametros activos | 3B (segun el identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en 16 bits / bf16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, export de 16 bits) |

## Arquitectura y entrenamiento

El modelo se basa en `unsloth/Qwen4-35B-A3B`, un modelo de la familia Qwen4 con arquitectura MoE de 35B parametros totales y 3B activos. Sobre ese modelo base se ha entrenado una LoRA de rango 16 y alpha 32 (`wesjos/Qwen4-35B-A3B-Mario-HTML-r830-LoRA`), que posteriormente se ha fusionado en los pesos base en precision bf16 para generar este export de 16 bits. El tag `r830` de la LoRA podria indicar el numero de pasos o la iteracion del entrenamiento, aunque no hay confirmacion en la informacion disponible.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni otras innovaciones tecnicas. Tampoco se documenta si el fine-tuning se realizo con tecnicas de cuantizacion (QLoRA) o en precision completa. El unico dato tecnico explicito es la configuracion de la LoRA (r=16, alpha=32) y el hecho de que el export final esta en bf16.

## Capacidades

- Generacion de texto y codigo, heredadas del modelo base Qwen4-35B-A3B.
- Especializacion probable en HTML (generacion, edicion o manipulacion de marcado), inferida del sufijo del nombre y del nombre de la LoRA; no confirmada por la model card.
- Razonamiento y matematicas: capacidades del modelo base, no documentadas especificamente para este fine-tuning.
- Tool calling / function calling: no disponible (no se documenta si el modelo base lo soporta y si el fine-tuning lo preserva).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo "thinking" / etiquetas think: no disponible.
- Vision y audio: no disponible.

## Casos de uso

- Generacion de plantillas HTML: el modelo puede producir fragmentos de HTML a partir de descripciones en lenguaje natural, aprovechando el supuesto fine-tuning en HTML. Adecuado para prototipado rapido de interfaces, aunque sin benchmarks que validen la calidad.
- Edicion y refactorizacion de marcado: dado un documento HTML, el modelo podria reescribir secciones, corregir etiquetas mal cerradas o aplicar cambios estructurales. Util en pipelines de limpieza de contenido web.
- Extraccion de datos estructurados desde HTML: convertir tablas o listas HTML en JSON o CSV, aprovechando la ventana de contexto del modelo base (longitud no disponible).
- Generacion de correos HTML y newsletters: produccion de plantillas de correo con estilos inline a partir de especificaciones textuales.
- Asistencia en documentacion tecnica web: generacion de fragmentos de documentacion con ejemplos HTML embebidos.
- Experimentacion academica con fine-tuning de MoE: el repositorio sirve como referencia de un pipeline LoRA fusionada sobre un modelo MoE de 35B, replicable para otros dominios.
- Integracion en herramientas de desarrollo: como autocompletado de HTML en editores, siempre que se valide la latencia y la calidad (no disponibles).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de generacion HTML. Tampoco se comparan resultados con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo contiene pesos en bf16 (16 bits) de un modelo de 35B parametros totales, lo que requiere aproximadamente 70 GB de VRAM solo para los pesos, mas overhead de activaciones y KV cache. Con cuantizacion a 8 bits (no disponible en el repo) serian unos 35 GB; a 4 bits, unos 18-20 GB.
- GPU recomendadas: para bf16, GPUs con 80 GB como A100 80GB o H100; para cuantizacion 4/8 bits, GPUs consumer como RTX 4090 (24 GB) podrian ser suficientes en 4 bits, aunque no hay confirmacion de soporte de cuantizacion para esta arquitectura MoE.
- Cabe en consumer GPU: posiblemente en RTX 4090 con cuantizacion 4 bits, no confirmado.
- Opciones de despliegue: vLLM, TGI o llama.cpp si soportan la arquitectura MoE de Qwen4; no hay informacion de compatibilidad verificada.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con 3B parametros activos, el throughput por token deberia ser favorable respecto a un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HTML (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Fine-tuning LoRA fusionada en HTML |
| unsloth/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible en la informacion | Hugging Face | Modelo base sin fine-tuning especifico |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con otros modelos de la misma categoria (MoE de ~35B) en terminos de rendimiento o benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un fine-tuning sobre un modelo base no documentado, los sesgos del modelo base se heredan sin evaluacion.
- Riesgo de alucinacion: no evaluado; los fine-tunings en dominios especificos (como HTML) pueden aumentar la confianza en dominios fuera de su especialidad.
- Limitaciones de contexto o idioma: no disponibles; se desconoce la ventana de contexto efectiva y los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; sin embargo, la licencia del modelo base (`unsloth/Qwen4-35B-A3B`) no se detalla en la informacion proporcionada y podria imponer condiciones adicionales.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, sin documentacion tecnica ni benchmarks; no es recomendable para produccion sin evaluacion previa. La model card es minima y no describe el dataset de entrenamiento, lo que impide auditar la calidad y los sesgos del fine-tuning.
- El export en 16 bits (23.1 GB en el repo) requiere hardware de gama alta para inferencia en precision completa.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/Qwen4-35B-A3B-HTML
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- LoRA referenciada en la model card: `wesjos/Qwen4-35B-A3B-Mario-HTML-r830-LoRA` (sin URL directa proporcionada; se asume en el mismo espacio de nombres de Hugging Face)
