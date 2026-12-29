# thiyanesh11/calcite-11b

## Resumen

Calcite 11B es un modelo de generacion de texto orientado a programacion y razonamiento, publicado por el usuario thiyanesh11 bajo el identificador `thiyanesh11/calcite-11b`. Se distribuye unicamente en formato GGUF y esta disenado para ejecutarse de forma local en Ollama, sin cuentas, tokens, telemetria ni inferencia en la nube. Su interfaz de uso es una etiqueta de Ollama (`calcite:q3`, `calcite:q4`, etc.), lo que simplifica el despliegue en equipos de desarrollo.

El modelo se presenta como una variante cuantizada de 11.000 millones de parametros con seis niveles de compresion (Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K y Q8_0), con tamanos que van de 4,16 GB a 11,87 GB. La model card lo declara como un fine-tune de `mistralai/Mistral-7B-Instruct-v0.2` entrenado sobre `HuggingFaceH4/ultrachat_200k`, aunque esta base no coincide con el tamano anunciado de 11B, lo que conviene tener en cuenta al evaluarlo.

Su relevancia actual radica en la propuesta de privacidad radical (backend unico en `http://127.0.0.1:11434`, cero telemetria, verificacion por conteo de bytes y SHA-256 en `MANIFEST.json`) y en el enfoque "local-first" para asistentes de codigo sin dependencia de servicios externos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral-7B-Instruct-v0.2 segun la model card; el autor no detalla la arquitectura del modelo de 11B) |
| Parametros totales | 11.000 millones (segun la model card; no se especifica la base real de 11B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (Modelfile generado por el instalador) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Tabla de cuantizaciones publicada por el autor:

| Tag | Quant | Bytes exactos | Tamano | RAM sugerida |
|---|---|---:|---:|---:|
| `calcite:q2` | Q2_K | 4.163.732.160 | 4,16 GB | 4-5 GB |
| `calcite:q3` | Q3_K_M | 5.404.336.832 | 5,40 GB | 8-10 GB |
| `calcite:q4` | Q4_K_M | 6.723.322.560 | 6,72 GB | 8-10 GB |
| `calcite:q5` | Q5_K_M | 7.906.247.360 | 7,91 GB | 10-12 GB |
| `calcite:q6` | Q6_K | 9.163.104.960 | 9,16 GB | 12-16 GB |
| `calcite:q8` | Q8_0 | 11.867.693.760 | 11,87 GB | 20-24 GB |

## Arquitectura y entrenamiento

La model card describe Calcite 11B como un modelo cuantizado de 11B orientado a codigo y razonamiento local. El campo `base_model` apunta a `mistralai/Mistral-7B-Instruct-v0.2`, lo que sugiere una arquitectura transformer decoder-only con atencion causal por ventana deslizante y RoPE, aunque el autor no publica detalles tecnicos especificos sobre la arquitectura del modelo de 11B ni sobre como se ha obtenido a partir de una base de 7B.

En cuanto a datos de entrenamiento, la unica referencia explicita es el dataset `HuggingFaceH4/ultrachat_200k`. No se documentan el numero total de tokens, la composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento posteriores. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card tambien advierte que el modelo puede equivocarse e inventar APIs, lo que es coherente con un fine-tune ligero sobre conversacion general.

## Capacidades

- Generacion de texto en ingles para tareas de programacion y conversacion tecnica.
- Asistente de codigo: la model card lo etiqueta como `coding` y `coding-assistant`, aunque no se aportan benchmarks que lo respalden.
- Razonamiento general conversacional, inferido del dataset de entrenamiento (`ultrachat_200k`).
- Ejecucion local completa en Ollama, sin llamadas a la nube ni telemetria.
- Modo offline y "privacy-first": los prompts, archivos y completions no salen de la maquina (`http://127.0.0.1:11434`).
- Verificacion de integridad: conteo exacto de bytes de cada GGUF y SHA-256 publicado en `MANIFEST.json`.
- Compatibilidad con cualquier cliente de Ollama (app de escritorio, CLI, API local en el puerto 11434).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo "thinking".

## Casos de uso

- Asistente de codigo local en entornos con requisitos de privacidad: al ejecutarse solo contra `127.0.0.1:11434`, resulta adecuado para equipos que trabajan con codigo propietario y no pueden enviar snippets a APIs externas. Se usaria mediante `ollama run calcite:q4` como chat interactivo o integrado en editores compatibles con la API de Ollama.
- Autocompletado y generacion de funciones en pipelines de desarrollo offline: la variante Q3_K_M (5,40 GB) cabe en equipos de 8-10 GB de RAM y permite obtener sugerencias de codigo sin conexion, por ejemplo en portatiles de desarrollo.
- Revision de codigo en entornos air-gapped: el modelo se puede instalar con un instalador firmado y verificar su integridad consigo mismo mediant SHA-256 (`MANIFEST.json`), lo que encaja en redes sin acceso a internet donde se exige trazabilidad del binario del modelo.
- Prototipado rapido de scripts en Rust, Python o shell: la etiqueta `rust` del autor sugiere un enfoque hacia ese lenguaje; se usaria para generar esqueletos de codigo y explicar APIs en sesiones de terminal.
- Educacion y aprendizaje de programacion en local: estudiantes que no quieren depender de servicios externos pueden usar la variante `calcite:q2` (4,16 GB) en maquinas modestas para explicaciones y ejercicios en ingles.
- Documentacion tecnica y resumenes de conversaciones: el entrenamiento sobre `ultrachat_200k` facilita tareas de dialogo multi-turno, util en la generacion de borradores de documentacion o respuestas a preguntas frecuentes sobre codigo.
- Evaluacion de riesgos de codigo generado en entornos de investigacion: al no enviar datos fuera, resulta apropiado para experimentar con modelos de codigo en proyectos academicos con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion (datos del autor):
  - Q2_K: 4-5 GB de RAM.
  - Q3_K_M: 8-10 GB de RAM (recomendado como "daily driver").
  - Q4_K_M: 8-10 GB de RAM.
  - Q5_K_M: 10-12 GB de RAM.
  - Q6_K: 12-16 GB de RAM.
  - Q8_0: 20-24 GB de RAM.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU consumer con 8 GB de VRAM (RTX 3060, RTX 4060) puede alojar las cuantizaciones Q2_K a Q4_K_M con contexto reducido; 12-16 GB (RTX 4080, RTX 4060 Ti 16 GB) son suficientes para Q5_K_M y Q6_K; 24 GB (RTX 3090, RTX 4090) admite Q8_0 con holgura.
- Cabe en GPU consumer: si, desde Q2_K hasta Q8_0 segun la VRAM disponible. La model card advierte de que en CPU sin GPU el modelo es lento.
- Opciones de despliegue: Ollama 0.40 o superior (interfaz principal, con Modelfile de 4.096 tokens), llama.cpp (los GGUF son compatibles) y cualquier cliente que consuma la API local de Ollama. No se documenta soporte oficial de vLLM ni TGI.
- Latencia y throughput: no disponibles. El autor no publica cifras; solo advierte de lentitud en hardware con CPU unicamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Rendimiento |
|---|---|---:|---|---|---|
| Calcite 11B (`thiyanesh11/calcite-11b`) | 11B (declarados) | 4.096 tokens | Apache 2.0 | GGUF / Ollama / llama.cpp | Sin benchmarks publicados |
| Mistral-7B-Instruct-v0.2 | 7,3B | 32.000 tokens | Apache 2.0 | Safetensors, GGUF, Ollama | Con benchmarks oficiales publicados por Mistral AI |
| Qwen2.5-Coder (7B / 14B) | 7B / 14B | hasta 128.000 tokens en variantes | Apache 2.0 en la mayoria de tamanos | Safetensors, GGUF | Benchmarks publicos de codigo (HumanEval, LiveCodeBench, etc.) |
| DeepSeek-Coder-V2-Lite-Instruct | 16B MoE (2,4B activos) | 128.000 tokens | Apache 2.0 | Safetensors, GGUF | Benchmarks publicos de codigo |

La comparacion directa es limitada porque Calcite no publica resultados de evaluacion y su base declarada (Mistral-7B-Instruct-v0.2) no coincide con el tamano anunciado de 11B. Frente a Mistral-7B-Instruct-v0.2, Calcite reduce la ventana de contexto a 4.096 tokens y solo soporta ingles. Frente a Qwen2.5-Coder o DeepSeek-Coder-V2-Lite, Calcite no aporta benchmarks ni soporte multilingue, aunque su propuesta diferencial es el despliegue local con verificacion de integridad y cero telemetria.

## Limitaciones y advertencias

- El modelo esta orientado unicamente a ingles (`language: en`); no hay soporte declarado de castellano ni otros idiomas.
- La longitud de contexto es de solo 4.096 tokens (segun el Modelfile generado por el instalador), insuficiente para repositorios medianos o conversaciones largas.
- Riesgo de alucinacion y de invencion de APIs explicitamente advertido por el autor: "It can be wrong, can invent APIs". Es necesario verificar el codigo antes de ejecutarlo.
- Discrepancia entre el nombre (11B) y el modelo base declarado (`Mistral-7B-Instruct-v0.2`): el autor no documenta como se ha construido el modelo de 11B.
- No se publican benchmarks, por lo que no hay evidencia objetiva de su calidad en tareas de programacion.
- No hay documentacion sobre tool calling, function calling, agentes, vision ni modo de razonamiento extendido.
- La distribucion de los GGUF se realiza a traves de Kaggle y de instaladores alojados en `calcite-ai.site`; conviene verificar las URLs y SHA-256 de `MANIFEST.json` antes de ejecutar los scripts.
- La licencia Apache 2.0 permite uso comercial, pero la falta de datos de entrenamiento detallados (composicion, tokens totales, filtros) limita la evaluacion de riesgos en produccion.
- Velocidad reducida en hardware solo-CPU, segun advertencia del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thiyanesh11/calcite-11b
- Sitio web: https://calcite-ai.site
- Documentacion: https://calcite-ai.site/docs.html
- Descarga: https://calcite-ai.site/download.html
- Changelog: https://calcite-ai.site/changelog.html
- Repositorio GitHub: https://github.com/THIYANESH113/calcite-ai
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Licencia: https://huggingface.co/thiyanesh11/calcite-11b/blob/main/LICENSE
- Descargas GGUF (Kaggle): https://www.kaggle.com/datasets/eveningsilverfoxesf/calcite-gguf y https://www.kaggle.com/datasets/eveningsilverfoxesf/calcite-gguf-small
