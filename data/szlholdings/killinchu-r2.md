# SZLHOLDINGS/killinchu-r2

## Resumen

killinchu-r2 (nombre de visualizacion "Llamk'aq killinchu-r2") es un adaptador LoRA PEFT entrenado sobre el modelo base Qwen3.5-0.8B, publicado por SZL Holdings. No es un modelo completo, sino un adaptador de rango 8 con rsLoRA entrenado sobre las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj) mediante QLoRA con Unsloth. El objetivo declarado es un ajuste vertical ("estate-vertical") sobre el dataset SZLHOLDINGS/szl-1-doctrine-sft, con un perfil de "OSINT courier class: attention-only" que restringe la capacidad del adaptador a atencion.

El entrenamiento consta de 120 pasos sobre 59 filas del dataset, con una perdida final registrada de 1.6929 y semilla 20260721. El autor indica explicitamente que la finalizacion del entrenamiento no equivale a aprobacion de despliegue: el modelo no esta desplegado y el despliegue esta condicionado a revision del propietario y a una evaluacion sustantiva. El adaptador se publica bajo licencia Apache 2.0 y se distribuye en formato safetensors compatible con PEFT.

La relevancia de esta ficha es limitada: se trata de un adaptador de nicho, con muy pocos datos de entrenamiento, sin evaluaciones de rendimiento publicadas y con un modelo base de 0.8B parametros. Es util como ejemplo de flujo de trabajo de ajuste LoRA con trazabilidad de recibos (receipts) y auditoria, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre transformer Qwen3.5-0.8B; rsLoRA rango 8, alpha 16, en q_proj, k_proj, v_proj, o_proj |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el entrenamiento fue QLoRA) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) mediante QLoRA con Unsloth. La configuracion LoRA es rsLoRA de rango 8 y alpha 16 aplicada unicamente a las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj). El autor describe esta restriccion como "attention-only (chaski pattern)" para evitar que el runner pueda autorar payloads, es decir, una medida de contencion de capacidades.

El dataset de entrenamiento es SZLHOLDINGS/szl-1-doctrine-sft (revision 903c5e9dd8c4c88b86cbeb8ea38ae36dfa42c7fb), con 59 filas y 120 pasos de entrenamiento. La perdida de entrenamiento registrada es 1.6929. El repositorio incluye recibos de entrenamiento (training_receipt.unsloth.json, adapter-unsloth/training_receipt.json) con esquema szl.training_receipt.v2 y estado MEASURED, ademas de un smoke eval (evaluations/smoke-eval-r1.json) que registra salidas medidas pero no reclama puntuaciones. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Ajuste vertical sobre el dataset de doctrina SZL; capacidades especificas del vertical no documentadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Restriccion declarada de capacidades: el adaptador es attention-only, disenado para no autorar payloads.

## Casos de uso

- Evaluacion de flujos de ajuste LoRA con trazabilidad: el repositorio incluye recibos de entrenamiento y auditoria, por lo que es util como referencia para reproducir un pipeline QLoRA con Unsloth y verificacion de recibos.
- Prototipado de asistentes conversacionales de nicho sobre modelos de 0.8B: el adaptador puede cargarse con transformers + peft para experimentar con respuestas ajustadas al dataset de doctrina SZL en entornos de bajo coste.
- Investigacion sobre contencion de capacidades: el patron attention-only permite estudiar como restringir la superficie de generacion de un adaptador LoRA.
- Pruebas de integracion PEFT en pipelines existentes: al ser un adaptador estandar (adapter_model.safetensors, adapter_config.json), sirve para validar carga, fusion y despliegue con librerias PEFT.
- Docencia y formacion en ajuste fino: el caso documenta hiperparametros concretos (rango 8, alpha 16, 120 pasos, 59 filas) utiles como ejemplo didactico de QLoRA.
- Auditoria de modelos: los recibos con hashes sha256 y comprobaciones de reclamos (claim check VERIFIED) permiten practicar verificacion de procedencia de artefactos en el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un smoke eval (evaluations/smoke-eval-r1.json) que registra salidas medidas pero no reclama puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al tratarse de un adaptador sobre un modelo base de 0.8B, la inferencia en precision completa requiere del orden de 2 GB de VRAM, y en cuantizacion de 4 bits del orden de 1 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles; el modelo base de 0.8B cabe en GPU consumer.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM, aunque no hay datos confirmados.
- Opciones de despliegue: carga mediante transformers + peft (documentado en el quickstart del repositorio); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El autor declara explicitamente que la finalizacion del entrenamiento no equivale a aprobacion de despliegue y que el modelo no esta desplegado; el despliegue esta condicionado a revision del propietario y a una evaluacion sustantiva.
- Dataset de entrenamiento muy pequeno (59 filas, 120 pasos), lo que limita la generalizacion y aumenta el riesgo de sobreajuste.
- No hay evaluaciones de rendimiento publicadas; solo un smoke eval sin puntuaciones.
- El adaptador es attention-only por diseno (patron chaski), lo que restringe su capacidad de generacion.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto.
- Riesgo de alucinacion: no evaluado; al ser un ajuste sobre 59 filas, el riesgo es alto en dominios fuera del dataset.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene sus propias condiciones que deben respetarse.
- El nombre de visualizacion en quechua ("Llamk'aq") es solo de visualizacion; el ID del repositorio no cambia.
- El repositorio indica "publication_eligible: UNKNOWN" y "producer_verified is not claimed here".

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/killinchu-r2
- Dataset: SZLHOLDINGS/szl-1-doctrine-sft (referenciado en la model card)
- Modelo base: unsloth/Qwen3.5-0.8B (referenciado en la model card)
- GitHub (wiring canonico): https://github.com/szl-holdings/killinchu
- Registro de activos: https://github.com/szl-holdings/szl-asset-registry
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/killinchu-r2/blob/3825a37d53c6bc3f5d9fdeed8234f52c240d7edc/adapter-unsloth/training_receipt.json
- Smoke eval: https://huggingface.co/SZLHOLDINGS/killinchu-r2/blob/3825a37d53c6bc3f5d9fdeed8234f52c240d7edc/evaluations/smoke-eval-r1.json
