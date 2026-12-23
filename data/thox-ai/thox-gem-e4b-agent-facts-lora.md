# Thox-ai/thox-gem-e4b-agent-facts-lora

## Resumen

`thox-gem-e4b-agent-facts-lora` es un adaptador LoRA (PEFT) desarrollado por Thox-ai LLC sobre el modelo base `google/gemma-4-E4B-it`. Se trata de un ajuste fino supervisado (SFT) orientado a inyectar «hechos de agente» (agent facts) propios de la empresa THOX en el comportamiento del modelo base, con el objetivo de que el asistente conozca y respete el contexto factual de la organizacion en flujos conversacionales y de agente.

El adaptador tiene rango r=16 con alpha=32 y se distribuye en formato safetensors bajo la libreria PEFT, con un tamano de repositorio de 0,6 GB. El modelo base Gemma-4-E4B-it es un modelo de la familia Gemma 4 en su variante E4B (orientada a eficiencia), de la que no se detallan en la informacion disponible el numero exacto de parametros ni la longitud de contexto.

Su relevancia es limitada: la propia model card lo marca como «not-for-release» e «internal only» porque no supera el control de calidad de hechos corporativos de THOX (company-facts gate). Ademas, el repositorio paso a ser publico en el Hub el 23 de diciembre de 2026, aunque el texto original lo describia como interno. Es, por tanto, un adaptador experimental de uso interno, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (base: google/gemma-4-E4B-it) |
| Parametros totales | no disponible (adaptador LoRA r=16, alpha=32; tamano de repo 0,6 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 32 que se aplica sobre las capas del modelo base `google/gemma-4-E4B-it`. No se trata de un modelo entrenado desde cero, sino de un ajuste fino supervisado (SFT) cuyo objetivo declarado es incorporar «agent facts» de THOX: hechos y reglas de la empresa que el agente debe conocer al responder.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.) mas alla del propio esquema LoRA. El autor indica explicitamente que el adaptador no supera el control de calidad de hechos corporativos de THOX, lo que sugiere que el entrenamiento no logro el comportamiento factual deseado.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Gemma-4-E4B-it.
- Inyeccion de hechos y reglas de agente especificos de THOX mediante el adaptador LoRA.
- Soporte de pipeline `text-generation` y carga mediante la libreria PEFT.
- Capacidades de tool calling, razonamiento multi-paso, matematicas o codigo: no disponibles en la informacion proporcionada (dependerian del modelo base, pero no se documentan aqui).
- Capacidades multilingues: solo se declara ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipado interno de agentes conversacionales de THOX: el adaptador permite experimentar con la inyeccion de hechos corporativos sobre Gemma-4-E4B-it sin reentrenar el modelo base, cargandolo con `PeftModel.from_pretrained`.
- Evaluacion de tecnicas LoRA para knowledge injection: util como caso de estudio de como un adaptador de rango 16 modifica el comportamiento factual de un modelo base y por que puede fallar un control de calidad.
- Pruebas de regresion de hechos corporativos: sirve como referencia negativa para comparar con adaptadores posteriores que si superen el company-facts gate.
- Investigacion sobre SFT de bajo coste: el reducido tamano del adaptador (0,6 GB) facilita experimentos repetidos sobre el mismo modelo base en entornos de investigacion.
- Integracion en pipelines de generacion de texto en ingles: al ser compatible con `transformers` y `peft`, puede cargarse en scripts de inferencia existentes que ya usen el modelo base.
- Base para ajustes posteriores: al estar publicado en el Hub, otros equipos pueden partir de este adaptador o inspeccionar sus pesos para entender el efecto del SFT sobre los hechos de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que el adaptador no supera el control de calidad de hechos corporativos de THOX (company-facts gate), sin cifras asociadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 0,6 GB y requiere cargar ademas el modelo base Gemma-4-E4B-it, por lo que la VRAM dependera del modelo base y de la cuantizacion elegida.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de su cuantizacion.
- Opciones de despliegue: carga mediante `peft` y `transformers` (ejemplo oficial con `AutoModelForCausalLM` y `PeftModel.from_pretrained`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el adaptador se compara con el propio modelo base y con otros adaptadores LoRA sobre la misma familia:

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| thox-gem-e4b-agent-facts-lora | Adaptador LoRA (r=16) sobre Gemma-4-E4B-it | no disponible (repo 0,6 GB) | no disponible | gemma | not-for-release, falla el company-facts gate |
| google/gemma-4-E4B-it | Modelo base | no disponible | no disponible | gemma | Publico, modelo base oficial |
| Otros adaptadores LoRA sobre Gemma-4-E4B-it | Adaptador LoRA | no disponible | no disponible | gemma | no disponible |

## Limitaciones y advertencias

- El autor marca el adaptador como «not-for-release» e «internal only»: no supera el control de calidad de hechos corporativos de THOX y no debe publicarse ni promocionarse.
- El repositorio es publico en el Hub desde el 23 de diciembre de 2026, aunque el texto original de la model card lo describia como interno o no publicado.
- Solo se declara soporte para ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion y sesgos: no documentados, pero heredados del modelo base Gemma-4-E4B-it y del SFT aplicado.
- La licencia es la licencia Gemma, con las restricciones de uso comercial que esta establece; debe revisarse antes de cualquier uso en produccion.
- Al ser un adaptador PEFT, requiere cargar el modelo base `google/gemma-4-E4B-it`; no es un modelo autonomo.
- No se documentan benchmarks, contexto maximo ni requisitos de hardware, lo que dificulta su evaluacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-gem-e4b-agent-facts-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Documentacion de THOX: https://docs.thox.ai
