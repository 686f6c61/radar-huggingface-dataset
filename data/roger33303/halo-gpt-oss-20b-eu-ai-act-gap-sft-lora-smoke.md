# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-smoke

## Resumen

Este repositorio contiene un adaptador LoRA sobre el modelo base `openai/gpt-oss-20b`, publicado por el usuario roger33303 bajo licencia Apache 2.0. Segun la propia model card, no se trata de un modelo utilizable: es un *smoke test* de cinco pasos del pipeline de entrenamiento SFT (supervised fine-tuning) v1 y v2, ejecutado en Hugging Face Jobs sobre 2 GPU H200 con la version 1.3.0 de la herramienta Halo. Su unico proposito es verificar que el flujo completo funciona de extremo a extremo: carga de datos, evaluacion, guardado de checkpoints, recarga del mejor checkpoint y publicacion en el Hub.

El adaptador resultante esta apenas entrenado (cinco pasos), por lo que su calidad es practicamente identica a la del modelo base y no debe emplearse en produccion ni en evaluaciones de capacidad. Forma parte de un trabajo mayor orientado a auditar brechas de cumplimiento del Reglamento Europeo de IA (EU AI Act) con modelos gpt-oss, del que existen un run completo y una version enviada denominada "v5 Charlie", enlazados desde la propia model card.

Por su naturaleza de artefacto de prueba, la informacion tecnica disponible es escasa: se conoce el modelo base, la libreria (PEFT), el tamano del repositorio (12,3 GB) y la licencia, pero no hay datos publicados sobre arquitectura del adaptador, datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base `openai/gpt-oss-20b` (arquitectura del base: no disponible en esta ficha) |
| Parametros totales | no disponible (el repositorio ocupa 12,3 GB e incluye pesos del adaptador; el base gpt-oss-20b tiene 20 mil millones segun su denominacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, sin confirmar en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el repositorio incluye tambien logs de tensorboard |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la libreria PEFT sobre `openai/gpt-oss-20b`. Segun la model card, el entrenamiento consistio en un *smoke test* de cinco pasos ejecutado en Hugging Face Jobs (identificadores `6b13042c`, `6b132783` y `6b132c10` para las pruebas de correccion de plantilla) sobre 2 GPU H200 con la version 1.3.0 de Halo. El objetivo era validar el pipeline SFT v1 y v2: carga de datos, ejecucion de evaluacion, guardado de checkpoints, recarga del mejor checkpoint y push al Hub.

No se detalla la composicion del dataset, el numero de tokens de entrenamiento, ni si hubo etapas de RLHF o DPO. El adaptador resultante esta, en palabras del autor, "apenas entrenado" (*barely trained*), por lo que no incorpora capacidades nuevas respecto al modelo base. El interes tecnico del repositorio es exclusivamente como referencia de infraestructura: documenta que el pipeline de entrenamiento y publicacion funciona sobre hardware H200 con Halo 1.3.0.

## Capacidades

- Generacion de texto: heredada del modelo base `openai/gpt-oss-20b`, no verificada en este adaptador.
- Razonamiento y codigo: no evaluados en este adaptador; cualquier capacidad de este tipo procede del modelo base.
- Tool calling / function calling: no disponible para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del repositorio esta vacio).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Uso previsto real: verificacion del pipeline de entrenamiento SFT, no inferencia de calidad.

## Casos de uso

- Validacion de pipelines de entrenamiento: sirve como referencia para comprobar que un flujo SFT con PEFT, evaluacion y publicacion en el Hub se ejecuta de extremo a extremo en Hugging Face Jobs sobre GPU H200.
- Pruebas de integracion en CI: puede usarse como artefacto de prueba para verificar que el cargador de adaptadores PEFT de una plataforma de serving acepta un checkpoint LoRA sobre gpt-oss-20b.
- Reproduccion de infraestructura: documenta la configuracion (Halo 1.3.0, 2x H200) necesaria para replicar el smoke test en un entorno propio.
- Punto de partida para el run completo: el autor enlaza el entrenamiento completo (`halo-gpt-oss-20b-eu-ai-act-gap-sft-lora`) y la version enviada (v5 Charlie), que son los artefactos destinados a uso real.
- Auditoria de cumplimiento del EU AI Act: el trabajo del que forma parte este adaptador apunta a evaluar brechas de cumplimiento normativo con modelos gpt-oss; el smoke test valida la infraestructura de ese estudio.
- Docencia y formacion: util como ejemplo minimo de como estructurar un repositorio PEFT con metadatos de licencia, modelo base y logs de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el adaptador apenas ha sido entrenado y que no debe usarse, por lo que no existen metricas de calidad asociadas a este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base `openai/gpt-oss-20b` y de la cuantizacion elegida, dato no publicado en esta ficha.
- GPU utilizadas en el entrenamiento del smoke test: 2x NVIDIA H200, segun la model card.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, requiere cargarse junto al modelo base mediante la libreria PEFT; no se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-smoke` (este) | Adaptador sobre gpt-oss-20b | no disponible | apache-2.0 | Smoke test, no usable |
| `roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora` | Adaptador sobre gpt-oss-20b | no disponible | no disponible en esta ficha | Run completo del mismo autor |
| `roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c` | Adaptador sobre gpt-oss-20b | no disponible | no disponible en esta ficha | Version enviada ("v5 Charlie") |
| `openai/gpt-oss-20b` | 20 mil millones (segun denominacion) | no disponible en esta ficha | no disponible en esta ficha | Modelo base |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El autor advierte explicitamente: "Do not use it" (no lo uses). El adaptador apenas ha sido entrenado y no es un modelo utilizable.
- No apto para produccion: cinco pasos de entrenamiento no producen un ajuste funcional; cualquier salida refleja esencialmente el comportamiento del modelo base.
- Sin datos de evaluacion: no hay benchmarks, evaluaciones de sesgo ni pruebas de alucinacion publicadas para este artefacto.
- Idiomas no declarados: el campo de idiomas esta vacio en el repositorio, por lo que no se puede garantizar cobertura linguistica.
- Licencia Apache 2.0 declarada, pero al derivar de `openai/gpt-oss-20b` conviene verificar las condiciones del modelo base antes de cualquier uso comercial.
- El repositorio incluye logs de tensorboard y pesos del adaptador (12,3 GB), lo que puede complicar su descarga y almacenamiento si solo se necesita el adaptador.
- Para cualquier uso real, debe redirigirse al run completo o a la version v5 Charlie enlazados por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-smoke
- Run completo: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora
- Version enviada (v5 Charlie): https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Writeup (Space): https://huggingface.co/spaces/roger33303/charlie-eu-ai-act-gap-auditor
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
