# Thox-ai/thox-nova-12b-core-facts-dpo-lora

## Resumen

`thox-nova-12b-core-facts-dpo-lora` es un adaptador LoRA (PEFT) desarrollado por Thox-ai LLC sobre el modelo base `google/gemma-4-12b-it`. Su proposito es ajustar el modelo base mediante DPO (Direct Preference Optimization) sobre un conjunto de datos interno denominado "THOX-facts (Nova Core)" para alinear las respuestas del modelo con hechos corporativos especificos de la compania.

El adaptador tiene rango r=16 y alpha=32, y se distribuye en formato safetensors con un tamano de repositorio de aproximadamente 0,4 GB. El modelo esta etiquetado como `not-for-release` y la propia model card indica que falla la "THOX company-facts gate", por lo que no debe publicarse ni promocionarse. Aunque el repositorio es publico en Hugging Face Hub a fecha de 2026-12-23, las limitaciones de uso y la licencia siguen aplicando.

Su relevancia es limitada fuera del contexto interno de Thox-ai: se trata de un adaptador de investigacion/desarrollo con muy pocas descargas (9) y sin likes, orientado a un caso de uso muy concreto (hechos corporativos). No obstante, sirve como ejemplo de flujo de trabajo PEFT + DPO sobre un modelo Gemma de 12B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (base: google/gemma-4-12b-it) |
| Parametros totales | No disponible (adaptador LoRA r=16, alpha=32; base de 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-4-12b-it`, un modelo transformer decoder-only de 12B parametros. El ajuste se realiza mediante LoRA con rango 16 y alpha 32, lo que anade un conjunto reducido de parametros entrenables a las capas del modelo base sin modificar sus pesos originales.

El entrenamiento utiliza DPO (Direct Preference Optimization) sobre un dataset interno llamado "THOX-facts (Nova Core)", orientado a alinear las respuestas del modelo con hechos corporativos de Thox-ai. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases previas de SFT. La model card indica que el adaptador no supera la "THOX company-facts gate", lo que sugiere que los resultados de la evaluacion interna no alcanzaron el umbral de calidad requerido para su publicacion.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Gemma.
- Ajuste especifico para responder con hechos corporativos de Thox-ai (Nova Core), segun el dataset de DPO.
- Capacidad de razonamiento, codigo y matematicas potencialmente heredada del modelo base, aunque no documentada en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Asistente interno de atencion al empleado sobre politicas y hechos corporativos de Thox-ai: el adaptador esta entrenado con DPO sobre el dataset THOX-facts para responder con informacion factual de la compania, aunque la model card advierte que no supera la gate de calidad interna.
- Prototipado de flujos de alineacion con DPO: sirve como referencia tecnica para equipos que quieran replicar un pipeline PEFT + DPO sobre Gemma 12B con un dataset de hechos propio.
- Evaluacion de adaptadores LoRA de bajo rango: con r=16 y alpha=32 y un repositorio de 0,4 GB, es un caso practico para medir el impacto de adaptadores pequenos sobre un modelo base de 12B.
- Base para experimentos de investigacion sobre fidelidad factual: el objetivo declarado (hechos corporativos) lo hace adecuado para estudiar como DPO afecta a la precision factual en dominios cerrados.
- Integracion en pipelines de generacion de texto en ingles: al cargarse con PEFT sobre `google/gemma-4-12b-it`, puede integrarse en servicios de text-generation que ya usen el modelo base.
- Docencia y formacion tecnica: como ejemplo real de model card con etiquetas `not-for-release`, `lora`, `adapter` y avisos de visibilidad, es util para ensenar buenas practicas de documentacion de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una "THOX company-facts gate" que el adaptador no supera, pero no se proporcionan metricas numericas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador. Al requerir cargar el modelo base `google/gemma-4-12b-it` (12B parametros), se estima que en precision bf16/fp16 se necesitan aproximadamente 24 GB de VRAM solo para los pesos, mas memoria para el adaptador (0,4 GB) y el contexto.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo base, serian necesarias GPU con al menos 24 GB (por ejemplo, A100 40/80 GB, H100, o RTX 4090 24 GB en configuraciones ajustadas).
- Cabe en consumer GPU: posiblemente en RTX 4090 (24 GB) con cuantizacion del modelo base, aunque no se documenta.
- Opciones de despliegue: la model card muestra carga con `peft` y `transformers` (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thox-nova-12b-core-facts-dpo-lora | Adaptador LoRA sobre base de 12B | No disponible | No disponible (falla gate interna) | gemma | Publico en HF Hub, etiquetado not-for-release |
| google/gemma-4-12b-it (modelo base) | 12B | No disponible | No disponible en esta ficha | gemma | Publico en HF Hub |
| Otros adaptadores LoRA sobre Gemma 12B | No disponible | No disponible | No disponible | gemma | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La model card etiqueta el adaptador como `not-for-release` y advierte explicitamente que falla la "THOX company-facts gate"; no debe publicarse ni promocionarse.
- Aunque el repositorio es publico en Hugging Face Hub (aviso de visibilidad de 2026-12-23), el texto original lo describia como interno; las limitaciones de uso y la licencia siguen aplicando.
- Licencia `gemma`: el uso comercial y la redistribucion estan sujetos a los terminos de la licencia Gemma, que imponen restricciones y obligaciones adicionales.
- Solo soporta ingles segun la etiqueta de idioma; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad factual mas alla de la gate interna que no supera.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto: no disponible; depende del modelo base.
- Numero de descargas muy bajo (9) y sin likes, lo que sugiere ausencia de validacion por parte de la comunidad.
- No hay informacion sobre cuantizaciones, despliegue en servidores de inferencia ni metricas de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-nova-12b-core-facts-dpo-lora
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Documentacion de Thox-ai: https://docs.thox.ai
