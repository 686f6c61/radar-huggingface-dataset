# vox-foundation/vox-mens-qwen3.5-2b

## Resumen

Vox Mens 2B es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-2B, desarrollado por vox-foundation, especializado en la generacion y reparacion de codigo en Vox (`.vox`), un lenguaje full-stack en el que un unico fichero define tablas de base de datos, consultas y mutaciones de backend, componentes de interfaz web y flujos de trabajo que compilan a Rust y TypeScript. El modelo resuelve el problema de que los modelos de proposito general tienden a generar sintaxis de Rust o TypeScript que no compila en Vox; este ajuste se entrena sobre ejemplos `.vox` verificados para producir codigo valido de forma local.

Con 1.881.825.088 parametros (aproximadamente 1,9 mil millones) y un repositorio de 11,7 GB, esta pensado como un modelo compacto que se ejecuta junto al editor y el navegador en portatiles Windows, Linux o Mac y GPUs de gama de entrada, con bajo consumo de memoria. Se distribuye con licencia Apache 2.0 y pesos en safetensors, y esta etiquetado como compatible con text-generation-inference, vLLM, Ollama y Candle.

Su relevancia actual radica en que ofrece asistencia de codigo especifica de dominio sin depender de APIs en la nube costosas por prompt, y en que declara una mejora sustancial en su banco de pruebas interno: de 0/52 (0,0 %) en el modelo base a 39/52 (75,0 %) de pass@1 en el conjunto held-out de 52 items. El modelo soporta modo thinking (con etiquetas think) y modo no-thinking, y esta etiquetado como `gate-passed` y `spoke-vox-lang` dentro del ecosistema de modelos Mens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (tag `qwen3_5_text`), con Gated Delta Networks segun tags |
| Parametros totales | 1.881.825.088 (aproximadamente 1,9 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona QLoRA y RS-LoRA en el entrenamiento; no se detallan formatos de cuantizacion de inferencia) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (con adaptadores PEFT segun la model card) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (revision `15852e8c16360a2fea060d615a32b45270f8a8fc`) y se ajusta mediante fine-tuning. Los tags de Hugging Face indican el uso de Gated Delta Networks en la arquitectura base, ademas de QLoRA y RS-LoRA (Rank-Stabilized LoRA) como tecnicas de ajuste eficiente. La model card menciona un pico de memoria medido de 22.537 MiB durante la ejecucion de QLoRA para la variante de 2B (`run_summary`).

El entrenamiento se realizo sobre el dataset `vox-foundation/vox-mens-data-vox-lang`, compuesto por ejemplos verificados de codigo Vox, y la evaluacion se hizo sobre `vox-foundation/vox-mens-eval-vox-lang-bench`. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. El modelo conserva las capacidades del base, incluyendo un modo thinking con etiquetas think y un modo no-thinking, tal como reflejan los benchmarks declarados (evaluaciones `qwen3_non_thinking_codegen_v1` y comprobaciones de regresion en thinking mode).

## Capacidades

- Generacion de codigo en Vox: funciones, tablas de base de datos, consultas, mutaciones, componentes de interfaz web y bloques `@test`.
- Reparacion de codigo Vox existente que no compila.
- Generacion de tests unitarios autocontenidos en Vox.
- Modo thinking (con etiquetas think) para razonamiento paso a paso y modo no-thinking para generacion directa de codigo.
- Razonamiento matematico y aritmetico en modo thinking (evaluado en gsm8k y math500).
- Capacidades conversacionales multi-turno (tag `conversational`).
- Compatibilidad con tool calling y function calling a traves de las APIs de inferencia compatibles con OpenAI (no se detalla soporte nativo explicito en la model card).
- Despliegue local mediante Ollama, vLLM, Candle, text-generation-inference y Python (transformers).
- Integracion con Hugging Face Inference Providers (`:auto`, `:featherless-ai`) mediante cliente compatible con OpenAI.
- Capacidades multilingues limitadas al ingles segun el campo `language`.

## Casos de uso

- Asistencia de codigo en el editor: el modelo se ejecuta localmente junto al editor y el navegador en portatiles y GPUs de entrada, generando funciones Vox y bloques `@test` a partir de un prompt en lenguaje natural, con bajo consumo de memoria.
- Generacion de esquemas de base de datos: a partir de una descripcion, produce tablas Vox con sus consultas y mutaciones asociadas, aprovechando que el modelo esta entrenado sobre ejemplos verificados del lenguaje.
- Reparacion de codigo que no compila: dado un fragmento `.vox` con errores de sintaxis (por ejemplo, sintaxis de Rust o TypeScript filtrada por modelos generales), el modelo lo reescribe en Vox valido.
- Creacion de tests unitarios: genera bloques `@test` autocontenidos que llaman a funciones y verifican resultados, como muestra el ejemplo `smoke` de la model card.
- Pipelines de integracion continua: al ser compatible con vLLM y text-generation-inference, puede servir lotes de alta throughput para validar o autogenerar codigo Vox en un pipeline de CI/CD.
- Prototipado rapido de aplicaciones full-stack: un unico fichero Vox puede definir tablas, backend y UI; el modelo ayuda a redactar ese fichero completo en tareas pequenas y autocontenidas.
- Despliegue sin coste por prompt: mediante Ollama o `vox mens serve` local, o mediante Hugging Face Inference Providers, evitando tarifas de APIs en la nube por cada peticion.
- Evaluacion y regresion de modelos: el banco held-out de 52 items y las comprobaciones de regresion en thinking mode permiten medir el impacto de cambios en el ajuste.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Generacion de codigo Vox | Vox held-out bench (52 items) | pass@1 (qwen3_non_thinking_codegen_v1) | 0,7500 (39/52) |
| Comprobacion de regresion en razonamiento (thinking mode) | gsm8k_think (128 items) | accuracy | 0,5391 |
| Comprobacion de regresion en razonamiento (thinking mode) | math500_think (128 items) | accuracy | 0,3359 |
| Comprobacion de regresion en razonamiento (thinking mode) | vox_think (128 items) | accuracy | 0,4062 |

La model card indica ademas que el modelo base obtenia 0/52 (0,0 %) en el mismo banco held-out de 52 items, frente a 39/52 (75,0 %) del modelo ajustado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con aproximadamente 1,9 B de parametros, en precision completa (fp16) los pesos ocupan alrededor de 3,8 GB, y en cuantizaciones de 8 o 4 bits se reduce aproximadamente a la mitad o a un cuarto, aunque estos valores son estimaciones y no datos publicados.
- Memoria de entrenamiento: la model card reporta un pico de 22.537 MiB durante el ajuste con QLoRA de la variante 2B.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que esta pensado para portatiles y GPUs de gama de entrada, junto con opciones de mayor capacidad para lotes de alto throughput.
- GPU de consumo: la model card afirma que se ejecuta en portatiles Windows, Linux o Mac y GPUs de entrada, pero no detalla modelos concretos como RTX 4090 u otros.
- Opciones de despliegue: Ollama (`ollama run hf.co/vox-foundation/vox-mens-qwen3.5-2b`), vLLM, Candle, text-generation-inference, Python (transformers) y `vox mens serve`; tambien Hugging Face Inference Providers con cliente compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vox Mens 2B (este modelo) | 1,88 B | No disponible | pass@1 75,0 % en held-out Vox (52 items) | Apache 2.0 | Hugging Face, Ollama, vLLM, Inference Providers |
| Qwen/Qwen3.5-2B (modelo base) | No disponible | No disponible | 0/52 (0,0 %) en el mismo banco held-out segun la model card | No disponible en la informacion | Hugging Face |
| Vox Mens 0.8B (mencionado por el autor) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Vox Mens 4B y 9B (mencionados por el autor) | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card menciona variantes de 0.8B, 4B y 9B dentro de la familia Vox Mens, pero no proporciona especificaciones ni resultados comparables de las mismas en la informacion disponible.

## Limitaciones y advertencias

- Idioma: el modelo esta declarado unicamente para ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- Especializacion de dominio: esta ajustado para Vox; su rendimiento en lenguajes de proposito general puede degradarse respecto al modelo base, aunque no se aportan datos al respecto.
- Longitud de contexto: no disponible; no se puede garantizar el manejo de ficheros Vox muy extensos.
- Alucinacion: como todo modelo generativo, puede producir sintaxis Vox invalida o APIs inexistentes; la model card recomienda verificar el codigo con el compilador de Vox.
- Benchmarks no verificados: todos los resultados declarados en el model-index estan marcados como `verified: false` y proceden del propio autor.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-2B y de los datasets asociados.
- Produccion: el modelo esta etiquetado como `gate-passed`, pero no se detallan garantias de estabilidad, latencia ni calidad en entornos de produccion de alta carga.
- Cuantizacion: no se especifican formatos de cuantizacion soportados ni su impacto en la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vox-foundation/vox-mens-qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Documentacion de modelos Mens: https://voxlang.org/reference/mens-models/
- Lenguaje Vox: https://voxlang.org
- Playground (Space): https://huggingface.co/spaces/vox-foundation/vox-mens-playground
- Dataset de evaluacion: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
