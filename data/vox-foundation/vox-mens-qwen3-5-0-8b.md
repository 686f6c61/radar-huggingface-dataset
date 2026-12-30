# vox-foundation/vox-mens-qwen3.5-0.8b

## Resumen

Vox Mens 0.8B es un ajuste fino (finetune) del modelo Qwen/Qwen3.5-0.8B desarrollado por vox-foundation, especializado en la generacion y escritura del lenguaje de programacion Vox (`.vox`), un lenguaje que compila a Rust y TypeScript. Con 0.8B parametros, el modelo esta disenado para ejecutarse en navegador o en portatiles sin GPU, ofreciendo una alternativa ligera frente a modelos generalistas que, segun el autor, tienden a confundir la sintaxis de Vox con la de Rust o TypeScript.

El modelo ha sido entrenado con tecnicas de QLoRA y rsLoRA sobre el checkpoint base, incorporando verificacion del compilador durante el ajuste para reducir errores sintacticos. Su caso de uso principal es la generacion de funciones cortas, tablas, consultas, mutaciones y helpers que pasan la comprobacion del compilador (`vox check`).

Es relevante ahora porque demuestra que un modelo de menos de mil millones de parametros puede alcanzar un 82.7% de pass@1 en un benchmark propio de generacion de codigo Vox (52 items), habilitando asistencia de codigo offline en dispositivos de bajos recursos y ofreciendo una API compatible con OpenAI a traves de Hugging Face Inference Providers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con gated delta networks (serie Qwen3.5); etiqueta `qwen3_5_text` |
| Parametros totales | no disponible (el recuento del Hub no esta verificado; inferir del tamano del repo de 5.7 GB) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento con QLoRA; no se listan formatos cuantizados) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (etiqueta del repo); incluye adaptadores PEFT segun la model card |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base Qwen/Qwen3.5-0.8B (commit `2fc06364715b967f1860aea9cf38778875588b17`) y se entrena como ajuste fino completo o adaptado sobre la arquitectura `qwen3_5_text`, que emplea gated delta networks segun las etiquetas del repositorio. La model card indica el uso de QLoRA y rsLoRA con verificacion del compilador Vox, de forma que el modelo aprende sintaxis de Vox validada, evitando construcciones erroneas tipicas de modelos generalistas (flechas, puntos y comas inventados). El pico de memoria medido durante el entrenamiento QLoRA fue de 13341 MiB.

No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Los datasets declarados son `vox-foundation/vox-mens-data-vox-lang` (entrenamiento) y `vox-foundation/vox-mens-eval-vox-lang-bench` (evaluacion). El autor menciona un "gate" de publicacion (etiqueta `gate-passed`) y un play del playground en Spaces.

## Capacidades

- Generacion de codigo en lenguaje Vox (`.vox`): funciones, tablas, consultas, mutaciones y helpers.
- Verificacion de sintaxis orientada al compilador (`vox check`), con salidas limpias sin marcadores de razonamiento cuando `enable_thinking=False`.
- Modo de razonamiento (etiquetas think) habilitado para preguntas de planificacion.
- Capacidades conversacionales y de dictado/limpieza de texto segun la model card.
- Compatibilidad con clientes OpenAI a traves de Hugging Face Inference Providers (`:auto`, `:featherless-ai`).
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- **Asistente de codigo offline en navegador**: el modelo cabe en una pestana (playground Space y ejecucion local) y genera funciones Vox sin conexion, ideal para entornos donde no se puede llamar a la nube.
- **Autocompletado de funciones cortas en editores**: con `enable_thinking=False` devuelve codigo `.vox` inmediato, reduciendo la latencia para sugerencias en linea.
- **Limpieza de dictado y generacion de texto breve**: la model card lo menciona explicitamente para tareas cortas y memoria minima.
- **Validacion de sintaxis en pipelines de compilacion**: al estar entrenado con retroalimentacion del compilador, puede integrarse como paso previo a `vox check` en CI para generar borradores que luego se verifican.
- **Playground y demos educativas**: el modelo se enlaza desde un Space publico, util para mostrar Vox a nuevos usuarios y prototipar ejemplos.
- **API compatible OpenAI**: mediante Hugging Face Inference Providers se puede invocar de forma remota con el cliente OpenAI, departamento de pruebas sin GPU local.
- **Evaluacion comparativa en lenguajes emergentes**: sirve como referencia para medir capacidades de modelos pequenos en lenguajes poco representados.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Vox code generation | Vox held-out bench (52 items) | pass@1 (`qwen3_non_thinking_codegen_v1`) | 0.8269 |
| Reasoning regression check (thinking) | gsm8k_think (128 items) | accuracy | 0.3594 |
| Reasoning regression check (thinking) | math500_think (128 items) | accuracy | 0.1641 |
| Reasoning regression check (thinking) | vox_think (128 items) | accuracy | 0.2188 |

La model card cita un salto desde 0/52 (0.0%) en el checkpoint base hasta 43/52 (82.7%) en pass@1 de codigo Vox. No se publican comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 0.8B parametros y formato safetensors, el modelo es compatible con ejecucion en CPU; la cuantizacion no se documenta.
- GPU recomendadas: no disponibles; el caso de uso declarado es CPU-only o navegador.
- Cabe en GPU de consumo: previsiblemente si por tamano, aunque no se detallan GPUs concretas.
- Opciones de despliegue: `vllm` (etiqueta del repo), transformers, clientes OpenAI contra Inference Providers de Hugging Face y un Space de demo. No se menciona llama.cpp, Ollama ni TGI.
- Memoria de entrenamiento: pico QLoRA de 13341 MiB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 Vox (bench propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vox Mens 0.8B | 0.8B | no disponible | 82.7% (43/52) | Apache 2.0 | Hub, Space, Inference Providers |
| Qwen3.5 base 0.8B | 0.8B | no disponible | 0.0% (0/52) | Segun Qwen | Hub |
| Otros modelos Vox 2B / 4B (lineup) | 2B / 4B | no disponible | no disponible | no disponible | Lineup proprio |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados.
- Riesgo de alucinacion: la model card advierte de que modelos pequenos generalistas inventan sintaxis; a efectos practicos se recomienda verificar las salidas con `vox check`.
- Limites de idioma: solo se declara ingles (`en`); el texto de prompts y respuestas esta en ingles.
- Restricciones de licencia: Apache 2.0, sin restricciones documentadas para uso comercial; respetar los terminos del modelo base Qwen.
- Cualquier uso en produccion debe tener en cuenta que los resultados de benchmark no estan verificados y proceden de datasets propios del autor; ademas, los ejemplos de la model card contienen salidas de codigo con posibles imprecisiones (por ejemplo, ordenacion en `reverse_list`), lo que refuerza la necesidad de validacion automatica.

## Enlaces

- [Hugging Face: vox-foundation/vox-mens-qwen3.5-0.8b](https://huggingface.co/vox-foundation/vox-mens-qwen3.5-0.8b)
- [Playground Space](https://huggingface.co/spaces/vox-foundation/vox-mens-playground?model=vox-foundation/vox-mens-qwen3.5-0.8b)
- [Documentacion de Vox](https://voxlang.org)
- [Referencia de modelos Vox Mens](https://voxlang.org/reference/mens-models/)
- [Dataset de evaluacion: vox-mens-eval-vox-lang-bench](https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench)
- [Dataset de entrenamiento: vox-mens-data-vox-lang](https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang)
- Modelo base: Qwen/Qwen3.5-0.8B (revision `2fc06364715b967f1860aea9cf38778875588b17`)
