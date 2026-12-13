# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3-smoke

## Resumen

`halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3-smoke` es un adaptador LoRA de tipo *smoke test* publicado por el usuario roger33303 sobre el modelo base `openai/gpt-oss-20b`. No se trata de un modelo utilizable: segun la propia model card del autor, es una prueba de cinco pasos del pipeline de entrenamiento (carga de datos, evaluacion, guardado, recarga del mejor checkpoint y push al Hub) ejecutada con Halo 1.3.0 sobre 2x H200 en HF Jobs. El adaptador resultante esta "apenas entrenado" y el autor indica explicitamente que no debe usarse.

El interes de esta ficha es, por tanto, documental y de trazabilidad: sirve como evidencia de un flujo de SFT con PEFT/LoRA sobre gpt-oss-20b en el contexto de la competicion White Circle Halo (pista `ft-gpt-oss`), cuyo objetivo declarado es construir un auditor de brechas del Reglamento Europeo de IA (EU AI Act). El adaptador completo de la ejecucion real y el modelo enviado a la competicion se publican en otros repositorios enlazados desde la propia model card.

El modelo base, `openai/gpt-oss-20b`, es un transformer de tipo Mixture-of-Experts de OpenAI con 20 mil millones de parametros totales y aproximadamente 3,6 mil millones de parametros activos por token, disenado para inferencia en hardware de consumo. Este adaptador hereda las capacidades del base en la medida en que el entrenamiento LoRA las preserve, pero al ser un smoke test sin entrenamiento efectivo, su comportamiento practico es esencialmente el del modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `openai/gpt-oss-20b` |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene ~20 mil millones) |
| Parametros activos | no disponible (modelo base: ~3,6 mil millones por token) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); libreria `peft` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la herramienta Halo 1.3.0 (repositorio `whitecircle/halo`) sobre el modelo base `openai/gpt-oss-20b`. Segun la model card, la ejecucion consistio en un pipeline de cinco pasos ejecutado en HF Jobs (`6b141322`) sobre 2 nodos con GPU H200, cuyo proposito era verificar que la carga de datos, la evaluacion, el guardado del checkpoint, la recarga del mejor checkpoint y el push al Hub funcionan correctamente. No se especifican hiperparametros, rango del adaptador, numero de tokens de entrenamiento ni composicion del dataset.

No hay informacion sobre el dataset de SFT utilizado, mas alla del contexto tematico de la competicion (auditoria de brechas del EU AI Act). No se documentan tecnicas de RLHF, DPO ni innovaciones de decodificacion. La model card remite a la ejecucion completa (`halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3`) y al modelo enviado a la competicion (`v5 Charlie`) para obtener resultados reales de entrenamiento.

## Capacidades

- Las capacidades efectivas corresponden, en la practica, al modelo base `openai/gpt-oss-20b` sin ajuste, dado que el adaptador apenas ha sido entrenado.
- No se documenta ninguna capacidad especifica adquirida por este adaptador.
- No se confirma soporte de tool calling, function calling ni modos de agente en este artefacto concreto.
- No se confirman capacidades multilingues especificas del adaptador.
- No se documenta ningun modo especial (thinking, vision, audio) en la informacion disponible.
- El proposito declarado del proyecto es la auditoria de brechas del EU AI Act, pero este repositorio concreto no implementa esa funcionalidad de forma fiable.

## Casos de uso

- Verificacion de pipelines de SFT: sirve como referencia de como estructurar un smoke test de cinco pasos (carga, eval, save, reload, push) con Halo y HF Jobs antes de lanzar un entrenamiento completo.
- Reproducibilidad de infraestructura: permite comprobar la configuracion de 2x H200 y la version de Halo 1.3.0 usadas en la ejecucion real.
- Plantilla de configuracion PEFT: el repositorio puede consultarse para ver la estructura de un adaptador LoRA sobre gpt-oss-20b publicada con `peft`.
- Documentacion de competicion: util como evidencia del flujo de trabajo seguido en la pista `ft-gpt-oss` de White Circle Halo.
- No es adecuado para atencion al cliente, generacion de codigo, agentes, analisis de documentos ni ninguna tarea de produccion, segun la advertencia explicita del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion del adaptador ni del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base `gpt-oss-20b` esta disenado para ejecutarse en GPUs de consumo, pero no se aportan cifras concretas en la informacion.
- GPU recomendadas: la ejecucion de entrenamiento del smoke test uso 2x H200; para inferencia del base se desconoce la recomendacion oficial en esta ficha.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: el adaptador es compatible con la libreria `peft`; opciones como vLLM, llama.cpp, Ollama o TGI no se documentan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3-smoke` | Adaptador LoRA sobre ~20B (MoE) | no disponible | Apache 2.0 | Hugging Face | Smoke test, no usable |
| `charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3` | Adaptador LoRA sobre ~20B (MoE) | no disponible | no disponible | Hugging Face | Ejecucion completa del pipeline |
| `charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c` | Adaptador LoRA sobre ~20B (MoE) | no disponible | no disponible | Hugging Face | Modelo enviado a la competicion |
| `openai/gpt-oss-20b` | ~20B totales / ~3,6B activos (MoE) | no disponible | Apache 2.0 | Hugging Face | Modelo base sin ajustar |

## Limitaciones y advertencias

- El autor indica explicitamente que el adaptador "apenas ha sido entrenado" y que no debe usarse ("Do not use it").
- No es un modelo utilizable en produccion ni en evaluacion seria; su funcion es exclusivamente verificar el pipeline.
- No se documentan sesgos conocidos, pero al derivar de un modelo base de OpenAI heredaria los sesgos de este.
- Riesgo de alucinacion: alto en cualquier uso generativo, dado que no ha recibido entrenamiento efectivo.
- No se especifican limitaciones de contexto o idioma propias del adaptador.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero su falta de entrenamiento lo hace inutil para ese fin.
- Cualquier uso en produccion requeriria sustituir este adaptador por la version completa (`v3`) o la enviada a la competicion (`v5c`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3-smoke
- Ejecucion completa: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3
- Modelo enviado a la competicion: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Writeup / Space: https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Repositorio Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
