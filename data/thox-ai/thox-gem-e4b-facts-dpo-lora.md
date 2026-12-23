# Thox-ai/thox-gem-e4b-facts-dpo-lora

## Resumen

`thox-gem-e4b-facts-dpo-lora` es un adaptador LoRA (PEFT) publicado por Thox-ai LLC que se aplica sobre el modelo base `google/gemma-4-E4B`. El adaptador se ha entrenado con DPO (Direct Preference Optimization) sobre un conjunto de datos denominado "THOX-facts (Gem-E4B)", orientado a inyectar conocimiento factual de la empresa en el modelo base. No se trata de un modelo completo, sino de un delta de pesos que requiere cargar primero `google/gemma-4-E4B` y despues aplicar el adaptador con `PeftModel`.

El repositorio tiene un tamano de 1,2 GB y esta etiquetado por el propio autor como `not-for-release`. La model card indica explicitamente que el adaptador falla la "THOX company-facts gate" y que no debe publicarse ni promocionarse; la nota de visibilidad de diciembre de 2026 aclara que el repositorio es publico en el Hub, pero que las restricciones de uso y licencia siguen vigentes. Su relevancia es limitada fuera del contexto interno de Thox-ai: sirve como ejemplo de adaptador DPO de rango 64 sobre un modelo Gemma de la generacion E4B y como referencia para evaluar tecnicas de ajuste factual con LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `google/gemma-4-E4B` |
| Parametros totales | No disponible (adaptador LoRA r=64, alpha=128; el modelo base no se detalla en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 con alpha 128 aplicado sobre `google/gemma-4-E4B`, un modelo de la familia Gemma de Google en su variante E4B. El entrenamiento se ha realizado mediante DPO (Direct Preference Optimization) sobre un dataset interno denominado "THOX-facts (Gem-E4B)", cuyo objetivo declarado es ajustar el comportamiento factual del modelo respecto a la informacion corporativa de Thox-ai. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la tasa de aprendizaje ni otros hiperparametros mas alla del rango y el alpha.

La innovacion tecnica relevante es el uso de DPO combinado con LoRA de rango medio (64) para modificar preferencias factuales sin reentrenar el modelo base. El adaptador se carga con `PeftModel.from_pretrained` sobre el modelo base en `transformers`, lo que permite mantener el modelo original congelado y distribuir unicamente el delta de pesos (1,2 GB en el repositorio). No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base `google/gemma-4-E4B`.
- Ajuste factual orientado a conocimiento corporativo de Thox-ai mediante DPO.
- Carga como adaptador PEFT sobre el modelo base, compatible con el ecosistema `transformers` y `peft`.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta capacidad multilingue mas alla del ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think).
- El autor marca el adaptador como `not-for-release` y fallido respecto a la puerta de calidad de hechos internos, por lo que sus capacidades factuales no estan validadas para uso externo.

## Casos de uso

- Evaluacion interna de tecnicas DPO con LoRA: el adaptador sirve como referencia para reproducir un pipeline de ajuste factual sobre un modelo Gemma E4B, cargando el base y aplicando el delta con `PeftModel`.
- Investigacion sobre inyeccion de conocimiento corporativo: permite estudiar como DPO con r=64 modifica respuestas factuales sin reentrenar el modelo base, comparando salidas antes y despues del adaptador.
- Analisis de fallos de puertas de calidad ("company-facts gate"): el propio autor documenta que el adaptador no supera la evaluacion, lo que lo convierte en un caso de estudio de deteccion de regresiones factuales en adaptadores LoRA.
- Pruebas de compatibilidad PEFT/transformers: util para validar flujos de carga de adaptadores safetensors sobre modelos Gemma en entornos de investigacion.
- Baseline negativo en experimentos de alineacion: al estar marcado como no apto para publicacion, puede usarse como referencia de un adaptador DPO que no alcanza el umbral de calidad esperado.
- Reproduccion de experimentos internos de Thox-ai: unicamente dentro del contexto de la organizacion, respetando la licencia Gemma y la nota de visibilidad del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones factuales cuantitativas; solo indica cualitativamente que el adaptador falla la "THOX company-facts gate".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. Depende del modelo base `google/gemma-4-E4B` y de la precision de carga; el adaptador anade 1,2 GB de pesos safetensors.
- GPU recomendadas: no disponibles en la informacion; al ser un adaptador sobre un modelo E4B, la viabilidad dependera de la VRAM requerida por el modelo base.
- Compatibilidad con GPU de consumo: no disponible; debe evaluarse segun el modelo base y la cuantizacion aplicada.
- Opciones de despliegue: carga mediante `transformers` + `peft` (`PeftModel.from_pretrained`) segun el ejemplo de la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-ai/thox-gem-e4b-facts-dpo-lora | Adaptador LoRA (r=64) sobre Gemma-4-E4B | No disponible | No disponible | gemma | Publico en HF Hub, marcado not-for-release |
| google/gemma-4-E4B | Modelo base | No disponible | No disponible | gemma | Publico en HF Hub |
| Otros adaptadores LoRA DPO sobre Gemma | Adaptadores PEFT | No disponible | No disponible | gemma | No disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor marca el adaptador como `not-for-release` y declara que falla la "THOX company-facts gate"; no debe publicarse ni promocionarse.
- La nota de visibilidad indica que el repositorio es publico en el Hub, pero las restricciones de uso y licencia de la model card siguen aplicandose.
- Licencia `gemma`: el uso comercial y la redistribucion estan sujetos a los terminos de la licencia Gemma de Google, que imponen obligaciones adicionales.
- Solo soporta ingles segun el campo `language: en`.
- No se documentan capacidades de tool calling, agentes, vision ni razonamiento extendido.
- Riesgo de alucinacion: no hay evaluaciones factuales cuantitativas publicadas y el propio autor reporta fallos en la puerta de hechos corporativos.
- Requiere cargar el modelo base `google/gemma-4-E4B`; el adaptador por si solo no es funcional.
- No se documentan sesgos conocidos ni limitaciones de contexto especificas en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/thox-gem-e4b-facts-dpo-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Documentacion de Thox-ai: https://docs.thox.ai
