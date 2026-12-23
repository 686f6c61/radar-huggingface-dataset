# Thox-ai/thox-gem-e4b-agent-facts-dpo-lora

## Resumen

`thox-gem-e4b-agent-facts-dpo-lora` es un adaptador LoRA (PEFT) desarrollado por Thox-ai LLC sobre el modelo base `google/gemma-4-E4B-it`. No es un modelo completo, sino un conjunto de pesos incrementales de rango 16 y alfa 32 que se cargan sobre el modelo base para especializarlo mediante DPO (Direct Preference Optimization) en un dominio concreto: hechos internos de la empresa ("agent facts"). El repositorio ocupa 0,3 GB y se distribuye en formato safetensors compatible con la librería `peft`.

El adaptador esta marcado por el propio autor como "not-for-release" y "internal only": segun la model card, no supera el filtro de calidad de hechos corporativos de THOX ("fails the THOX company-facts gate"), por lo que se desaconseja su publicacion o promocion. La model card incluye ademas una nota de visibilidad (2026-12-23) indicando que el repositorio es publico en Hugging Face Hub aunque el texto original lo describia como privado o interno; las restricciones de uso y la licencia siguen aplicando.

Es relevante ahora como ejemplo de adaptador DPO de bajo coste para alinear respuestas factuales sobre una base Gemma 4 E4B, y como caso practico de gestion de calidad de adaptadores internos en un pipeline de agentes. Con solo 3 descargas y 0 likes, su difusion es practicamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `google/gemma-4-E4B-it` |
| Parametros totales | No disponible (adaptador LoRA r=16, α=32; tamano del repo 0,3 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (pesos safetensors del adaptador) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alfa 32 entrenado con DPO sobre `google/gemma-4-E4B-it`. La arquitectura subyacente es la del modelo base Gemma 4 E4B en su variante instruct (`-it`), que no se describe en detalle en la informacion disponible. El adaptador no modifica la arquitectura del modelo base: se inyecta en las capas lineales seleccionadas y se carga con `PeftModel.from_pretrained` sobre el modelo Gemma descargado aparte.

El entrenamiento se orienta a "agent facts" de la empresa THOX mediante DPO, una tecnica de optimizacion de preferencias que ajusta el modelo para favorecer respuestas correctas frente a incorrectas sin necesidad de un modelo de recompensa explicito. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la duracion del entrenamiento, hiperparametros de DPO (beta, learning rate, epocas) ni sobre si se aplicaron tecnicas adicionales como decodificacion especulativa o atencion lineal. Tampoco se documenta el proceso de evaluacion que determino que el adaptador falla el filtro de calidad de hechos corporativos.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base `google/gemma-4-E4B-it`.
- Especializacion en respuestas factuales sobre hechos internos de la empresa THOX ("agent facts"), objetivo del entrenamiento DPO.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Carga como adaptador PEFT mediante la libreria `peft` y `transformers`.

## Casos de uso

- Agentes internos de atencion al empleado: el adaptador puede integrarse en un asistente que responda preguntas sobre politicas y hechos corporativos de THOX, aprovechando el ajuste DPO para preferir respuestas factuales correctas frente a incorrectas. Su uso queda restringido a entornos internos por el estado "not-for-release".
- Evaluacion de pipelines de alineacion DPO: sirve como caso de estudio para medir como un adaptador LoRA r=16/α=32 sobre Gemma 4 E4B afecta a la factualidad en un dominio cerrado, comparando respuestas antes y despues de aplicar el adaptador.
- Base para iteraciones de adaptadores: al ser un adaptador pequeno (0,3 GB) y cargable con PEFT, puede usarse como punto de partida para reentrenar o corregir el adaptador con un dataset de hechos mejor curado que supere el filtro de calidad fallido.
- Pruebas de regresion de calidad: el propio fallo del filtro de hechos corporativos lo convierte en un fixture util para validar que los sistemas de evaluacion detectan adaptadores que degradan la factualidad.
- Prototipado de asistentes con conocimiento propietario: en un entorno de desarrollo interno, permite experimentar con la inyeccion de hechos de empresa mediante DPO sin reentrenar el modelo base completo.
- Investigacion sobre DPO en modelos pequenos: util para estudiar el efecto de DPO con LoRA de rango bajo en modelos de ~4B parametros, comparando con adaptadores de mayor rango o con fine-tuning completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de factualidad; solo indica que el adaptador no supera el filtro de hechos corporativos de THOX.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 0,3 GB en disco y se suma a la memoria del modelo base `google/gemma-4-E4B-it`, cuyo requisito de VRAM no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base Gemma 4 E4B, no documentado aqui.
- Opciones de despliegue: carga mediante `peft` y `transformers` con `PeftModel.from_pretrained` y `device_map="auto"`, segun el ejemplo de la model card. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Estado "not-for-release" e "internal only": el autor indica explicitamente que el adaptador falla el filtro de hechos corporativos de THOX y desaconseja publicarlo o promocionarlo. No debe usarse en produccion sin una reevaluacion.
- Licencia Gemma: el uso comercial y la redistribucion estan sujetos a los terminos de la licencia Gemma, que imponen condiciones especificas (uso aceptable, atribucion y obligaciones de distribucion).
- Idioma: solo ingles segun la etiqueta `language: en`; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: el adaptador esta entrenado para hechos de una empresa concreta y puede producir respuestas incorrectas o inventadas fuera de ese dominio; el fallo del filtro de calidad sugiere problemas de factualidad incluso dentro del dominio.
- Contexto: la longitud de contexto no se documenta y depende del modelo base.
- Visibilidad: la model card aclara que el repositorio es publico en Hugging Face Hub aunque el texto original lo describia como privado; las restricciones de uso y la licencia siguen aplicando.
- Sin datos de entrenamiento ni evaluacion: no se documentan hiperparametros, dataset ni metricas, lo que dificulta reproducir o auditar el adaptador.
- Dependencia del modelo base: requiere descargar `google/gemma-4-E4B-it` y cargarlo con `peft`; no es un modelo autonomo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/thox-gem-e4b-agent-facts-dpo-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Documentacion de THOX: https://docs.thox.ai
