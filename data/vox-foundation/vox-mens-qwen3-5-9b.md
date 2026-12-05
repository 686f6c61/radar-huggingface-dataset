# vox-foundation/vox-mens-qwen3.5-9b

## Resumen

Vox Mens 9B es un ajuste fino del modelo base Qwen/Qwen3.5-9B desarrollado por vox-foundation, especializado en la generacion y reparacion de codigo en Vox (`.vox`), un lenguaje full-stack en el que un unico fichero define tablas de base de datos, consultas y mutaciones de backend, componentes de interfaz web y workflows que compilan a Rust y TypeScript. El modelo resuelve un problema concreto: al ser Vox un lenguaje mas reciente que los mainstream, los modelos generalistas tienden a generar sintaxis de Rust o TypeScript que no compila; este ajuste se entrena sobre ejemplos `.vox` verificados para producir codigo valido de forma local.

El modelo tiene 8.953.803.264 parametros (aproximadamente 8,95 mil millones), se distribuye bajo licencia Apache 2.0, esta etiquetado para ingles y se publica en formato safetensors con soporte para transformers, vLLM y text-generation-inference. La model card lo posiciona para GPU de escritorio, portatiles de alta memoria y endpoints de inferencia alojados, con un enfoque en workflows multi-paso, maquinas de estado y ficheros con multiples handlers.

La relevancia actual del modelo radica en su rendimiento declarado en el banco held-out propio: pasa de 9/52 (17,3%) con el modelo base sin adaptar a 40/52 (76,9%) con el ajuste, manteniendo ademas comprobaciones de regresion en modo razonamiento sobre GSM8K, MATH500 y un benchmark propio `vox_think`. Es, por tanto, una herramienta de nicho pero muy afinada para un dominio de lenguaje especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5, con Gated Delta Networks (segun tags del autor) |
| Parametros totales | 8.953.803.264 (aprox. 8,95 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento con QLoRA y RsLoRA; no se detallan formatos de cuantizacion de inferencia) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); PEFT declarado en la model card |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) y se obtiene mediante ajuste fino supervisado con QLoRA y RsLoRA, segun los tags y la model card. Los tags incluyen `gated-delta-networks`, lo que sugiere que la arquitectura del modelo base incorpora capas de estado recurrente con compuertas delta, aunque la ficha del autor no detalla la composicion exacta de capas ni la proporcion entre atencion y estado. El pico de memoria medido durante el entrenamiento QLoRA del modelo de 9B fue de 45.865 MiB, dato aportado en el `run_summary` de la model card.

El entrenamiento se apoya en el dataset `vox-foundation/vox-mens-data-vox-lang` y la evaluacion en `vox-foundation/vox-mens-eval-vox-lang-bench`. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO; solo indica que el modelo ha superado un control de release (`gate-passed`) y que se entreno sobre ejemplos `.vox` verificados. Entre las innovaciones destacables del ecosistema figura el uso de bucles de reparacion con `vox check` y tareas multi-paso de tipo `state_machine` y `workflow`, que el modelo aprende a resolver junto con tareas de tool calling.

## Capacidades

- Generacion de codigo en Vox (`.vox`): funciones, tests, workflows, activities, tools y maquinas de estado, con sintaxis verificada.
- Reparacion de codigo: resolucion de errores de compilacion mediante bucles de reparacion asistidos por `vox check`.
- Razonamiento en modo thinking: la model card reporta comprobaciones de regresion en modo razonamiento sobre GSM8K, MATH500 y `vox_think`.
- Tool calling: los ejemplos de la model card incluyen definiciones de `tool` con firmas tipadas y uso dentro de funciones.
- Razonamiento multi-paso: soporte para workflows con `activity`, encadenamiento con operador `?` y retorno de `Result`.
- Capacidades conversacionales: etiquetado como `conversational` y `text-generation`.
- Generacion de tests: el ejemplo de smoke test muestra la generacion de bloques `@test` con aserciones.
- Multilingue: limitado a ingles segun el campo `language` de la model card.

## Casos de uso

- Generacion de codigo Vox en produccion: el modelo produce ficheros `.vox` completos con tablas, consultas y componentes de UI, lo que permite integrarlo en pipelines de CI/CD que compilen y validen con `vox check` antes de desplegar.
- Reparacion automatica de errores de compilacion: dado un error de tipos o de sintaxis, el modelo propone parches sobre el fichero `.vox`, adecuado para bucles de reparacion automatizados en entornos de desarrollo.
- Asistencia en editores locales: al ejecutarse en GPU de escritorio o portatiles de alta memoria mediante Ollama o vLLM, permite autocompletar y corregir codigo Vox sin enviar codigo a APIs en la nube.
- Generacion de workflows y maquinas de estado: el modelo esta entrenado especificamente para tareas `workflow` y `state_machine`, util para definir procesos de negocio multi-paso dentro de un unico fichero Vox.
- Creacion de tests automatizados: genera bloques `@test` con aserciones a partir de descripciones en lenguaje natural, como muestra el ejemplo de smoke test de la model card.
- Prototipado de asistentes con tool calling: los ejemplos incluyen un asistente de IA con definicion de `tool` y llamadas tipadas, reutilizable como plantilla para agentes conversacionales.
- Despliegue en endpoints compatibles con OpenAI: mediante Hugging Face Inference Providers (`:auto` o `:featherless-ai`) o vLLM, se integra en clientes OpenAI-compatibles para generacion de codigo a escala.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Generacion de codigo Vox | Vox held-out bench (52 items) | pass@1 (qwen3_non_thinking_codegen_v1) | 0,7692 (40/52) |
| Comprobacion de regresion en modo thinking | gsm8k_think (128 items) | accuracy | 0,8281 |
| Comprobacion de regresion en modo thinking | math500_think (128 items) | accuracy | 0,6250 |
| Comprobacion de regresion en modo thinking | vox_think (128 items) | accuracy | 0,9141 |

La model card indica ademas que el modelo base sin adaptar obtiene 9/52 (17,3%) en el mismo banco held-out, frente a 40/52 (76,9%) del modelo ajustado. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K completo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el pico de memoria medido durante el entrenamiento QLoRA fue de 45.865 MiB (aprox. 44,8 GiB), lo que da una referencia del orden de magnitud para cargas de ajuste, no de inferencia.
- GPU recomendadas: el autor orienta el modelo a GPU de escritorio, portatiles de alta memoria y endpoints alojados; no especifica modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, segun la model card esta pensado para GPU de escritorio y portatiles de alta memoria, aunque no se detalla la cuantizacion minima necesaria.
- Opciones de despliegue: Ollama, vLLM, text-generation-inference, transformers, Python, `vox mens serve` y Hugging Face Inference Providers (`:auto`, `:featherless-ai`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vox Mens 9B | 8,95 B | no disponible | 76,9% pass@1 en Vox held-out (52 items); 82,81% GSM8K think; 62,5% MATH500 think | apache-2.0 | Hugging Face, Inference Providers, playground |
| Qwen/Qwen3.5-9B (base) | aprox. 9 B | no disponible | 17,3% pass@1 en Vox held-out (52 items) | no disponible en esta ficha | Hugging Face |
| Vox Mens 4B (mencionado en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Vox Mens 27B (mencionado en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona variantes de 4B y 27B dentro de la familia Vox Mens, pero no aporta especificaciones ni resultados de esas variantes en la informacion disponible.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para Vox y puede degradar su rendimiento en otros lenguajes o tareas generales frente al modelo base.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir APIs, funciones o construcciones de Vox inexistentes; se recomienda validar siempre con `vox check`.
- Benchmarks no verificados: los resultados del model-index tienen `verified: false`, por lo que deben tratarse como declaraciones del autor.
- Contexto: la longitud de contexto no se especifica, lo que impide planificar tareas de ficheros muy largos o repositorios completos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones adicionales que conviene revisar antes de produccion.
- Cuantizacion: no se documentan formatos GGUF ni cuantizaciones oficiales, lo que puede complicar el despliegue en hardware de baja VRAM.
- Datos de entrenamiento: no se detalla la composicion ni el volumen del dataset, lo que limita la evaluacion de sesgos y cobertura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vox-foundation/vox-mens-qwen3.5-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Documentacion de modelos Mens: https://voxlang.org/reference/mens-models/
- Referencia del lenguaje Vox: https://voxlang.org
- Playground: https://huggingface.co/spaces/vox-foundation/vox-mens-playground?model=vox-foundation/vox-mens-qwen3.5-9b
- Dataset de evaluacion: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
