# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4-smoke

## Resumen

Este repositorio contiene un adaptador LoRA de tipo smoke test sobre el modelo base `openai/gpt-oss-20b`, desarrollado por el usuario roger33303 en el contexto de la competición White Circle Halo (pista `ft-gpt-oss`). El autor lo describe explícitamente como una prueba de humo del pipeline de entrenamiento v4: un chequeo de 5 pasos ejecutado en HF Jobs sobre 2 GPU H200 con Halo 1.3.0, cuyo objetivo es verificar que la carga de datos, la evaluación, el guardado, la recarga del mejor checkpoint y el push a Hugging Face funcionan correctamente. No es un modelo utilizable.

El adaptador apenas ha sido entrenado y el propio autor advierte que no debe usarse. Su interés es, por tanto, exclusivamente documental: sirve como referencia de la infraestructura de fine-tuning empleada en el proyecto Charlie, un auditor de brechas del Reglamento Europeo de IA (EU AI Act). Para el modelo completo entrenado, el autor remite al adaptador v4 y al modelo enviado a la competición, denominado v5 Charlie.

La relevancia de esta ficha es limitada desde el punto de vista de evaluación de capacidades, ya que no se han publicado resultados de benchmarks ni datos de rendimiento. Se documenta aquí por completitud del ecosistema de fine-tuning sobre gpt-oss-20b y como ejemplo de flujo de trabajo LoRA con PEFT en infraestructura de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso `openai/gpt-oss-20b` |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 20B) |
| Parametros activos | no aplica (el modelo base no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la libreria PEFT sobre el modelo base `openai/gpt-oss-20b`. El entrenamiento se realizo con el framework Halo 1.3.0 en su version estandar, ejecutado en HF Jobs (identificador `6b1443cd`) sobre 2 GPU H200. Se trata de un smoke test de 5 pasos: carga de datos, evaluacion, guardado, recarga del mejor checkpoint y push al Hub.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, el uso de RLHF o DPO, ni sobre innovaciones tecnicas del adaptador. El autor indica que el adaptador esta "apenas entrenado", por lo que los pesos resultantes no representan un ajuste funcional del modelo base.

## Capacidades

- No se puede atribuir ninguna capacidad funcional al adaptador: el autor declara explicitamente que no es un modelo utilizable.
- Las capacidades teoricas serian las del modelo base `openai/gpt-oss-20b`, no documentadas en la informacion proporcionada.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Verificacion de pipelines de fine-tuning: el adaptador sirve como artefacto de prueba para comprobar que un flujo LoRA completo (carga, evaluacion, guardado, recarga y publicacion) funciona de extremo a extremo antes de lanzar entrenamientos costosos.
- Validacion de infraestructura en HF Jobs: permite confirmar la configuracion de 2 GPU H200 y la integracion con Halo 1.3.0 en un entorno de produccion.
- Plantilla para experimentos de fine-tuning sobre gpt-oss-20b: el repositorio documenta la estructura de un adaptador PEFT compatible con el modelo base, reutilizable como esqueleto para nuevos entrenamientos.
- Referencia de trazabilidad en competiciones: sirve para auditar el proceso seguido por el equipo en la pista `ft-gpt-oss` de la White Circle Halo Competition.
- Base para comparativas de versiones: al existir variantes v4 y v5, el smoke test ayuda a verificar que las diferencias entre versiones se deben al entrenamiento y no a errores de infraestructura.
- Documentacion de buenas practicas de publicacion: el push del adaptador al Hub con licencia apache-2.0 y metadatos PEFT puede tomarse como ejemplo de empaquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 1.8 GB en el repositorio, pero requiere cargar el modelo base `openai/gpt-oss-20b` para su uso.
- VRAM estimada para inferencia: no disponible (depende del modelo base y de la cuantizacion empleada, no especificada).
- GPU recomendadas: no disponibles; el entrenamiento del smoke test se ejecuto sobre 2 GPU H200.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles (el autor no recomienda su despliegue).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA de smoke test sobre gpt-oss-20b).

## Limitaciones y advertencias

- El autor declara explicitamente que el adaptador "apenas esta entrenado" y que "no debe usarse" ("Do not use it").
- No es apto para produccion ni para evaluacion de capacidades: es unicamente una prueba de humo del pipeline.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- La licencia apache-2.0 permite uso comercial del adaptador, pero al estar sobre el modelo base `openai/gpt-oss-20b` conviene verificar la licencia y condiciones de dicho modelo base antes de cualquier uso derivado.
- El repositorio tiene muy poca actividad (17 descargas, 0 likes) y no cuenta con validacion externa.
- Para cualquier uso real, el autor remite a las variantes v4 y v5c, no a este artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4-smoke
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Entrenamiento completo v4: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4
- Modelo enviado v5 Charlie: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Writeup (Space): https://huggingface.co/spaces/roger33303/charlie-eu-ai-act-gap-auditor
- Framework Halo: https://github.com/whitecircle/halo
