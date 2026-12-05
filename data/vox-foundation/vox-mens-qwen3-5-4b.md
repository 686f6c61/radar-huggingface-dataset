# vox-foundation/vox-mens-qwen3.5-4b

## Resumen

Vox Mens 4B es un ajuste fino (fine-tune) del modelo Qwen3.5-4B desarrollado por vox-foundation, especializado en la generacion y reparacion de codigo en Vox, un lenguaje full-stack en el que un unico fichero `.vox` define tablas de base de datos, consultas y mutaciones de backend, componentes de interfaz web y flujos de trabajo que compilan a Rust y TypeScript. El modelo parte de una base generalista de 4.205.751.296 parametros y se entrena con QLoRA y RS-LoRA sobre ejemplos verificados de Vox, de modo que evita el fallo tipico de los modelos generalistas, que tienden a inventar sintaxis de Rust o TypeScript que no compila en Vox.

La propuesta de valor es clara: un modelo pequeno, con licencia Apache 2.0, pensado para ejecutarse localmente en portatiles y equipos de sobremesa con GPU modesta o memoria de sistema suficiente, y que segun el autor pasa de 1/52 a 42/52 en un banco de pruebas retenido de generacion de codigo (pass@1 del 80,8 %). El modelo se distribuye en safetensors junto con adaptadores PEFT y esta etiquetado como compatible con text-generation-inference, vLLM y Ollama, ademas de ofrecer un playground en Hugging Face Spaces.

La relevancia actual radica en su enfoque de "hub-and-spoke": una unica base de 4B intercambia adaptadores especialistas, en este caso `vox-lang`, para cubrir ficheros `.vox` completos, y enruta el tool calling y el codigo Rust a traves de compuertas de calidad. El modelo se publico en noviembre de 2026 y se actualizo en diciembre de 2026, con 488 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con gated delta networks (etiqueta `qwen3_5_text`), ajuste fino con QLoRA y RS-LoRA |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona QLoRA para entrenamiento, no cuantizaciones publicadas de inferencia) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors + adaptadores PEFT |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`), un transformer de la familia Qwen3.5 que incorpora gated delta networks, segun las etiquetas de la model card. El ajuste fino emplea QLoRA con RS-LoRA sobre el dataset `vox-foundation/vox-mens-data-vox-lang`, compuesto por ejemplos verificados de `.vox` que cubren tablas, consultas y mutaciones de backend, componentes de UI reactivos y flujos de trabajo. El autor declara un pico de memoria de 42.708 MiB durante la ejecucion de QLoRA para la variante de 4B (`run_summary`).

La innovacion destacable no es arquitectonica sino de estrategia de despliegue: el esquema hub-and-spoke mantiene una base compartida de 4B e intercambia adaptadores especialistas, enruta el tool calling y el codigo Rust mediante compuertas de calidad y valida la release con un estado "gate-passed". No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de codigo en Vox (`.vox`): ficheros full-stack con tablas de base de datos, consultas y mutaciones, vistas web reactivas y flujos de trabajo.
- Reparacion de codigo Vox existente, segun la descripcion del autor ("writes and fixes").
- Razonamiento en modo thinking: la model card reporta comprobaciones de regresion con etiquetas think en GSM8K, MATH500 y un banco propio `vox_think`.
- Generacion de codigo en modo no thinking: el benchmark principal usa la variante `qwen3_non_thinking_codegen_v1`.
- Tool calling y function calling: el esquema hub-and-spoke enruta el tool calling a traves de compuertas de calidad.
- Capacidades conversacionales y de generacion de texto (etiquetas `conversational`, `text-generation`).
- Integracion con ecosistemas de despliegue: text-generation-inference, vLLM, Ollama, Candle y Python.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card.

## Casos de uso

- Generacion de ficheros `.vox` completos en local: un desarrollador puede pedir a un modelo de 4B que escriba una tabla, su mutacion y la vista asociada en un unico fichero, con la ventaja de que el ajuste fino evita la sintaxis inventada de Rust o TypeScript que producen los modelos generalistas.
- Reparacion de codigo que no compila: el modelo se entrena para "escribir y arreglar" Vox, por lo que encaja en un flujo donde se le pasa un fragmento con errores de compilacion y devuelve una version corregida, sin depender de una API en la nube.
- Asistente de autocompletado en el editor: al ejecutarse con Ollama o vLLM en un portatil con GPU modesta, permite sugerencias de codigo Vox con baja latencia y sin coste por prompt, algo relevante para equipos que iteran mucho sobre el mismo fichero.
- Generacion de algoritmos clasicos en Vox: los ejemplos de la model card (n-esimo primo, busqueda binaria, fusion de listas ordenadas) muestran su uso para producir funciones utilitarias con tipos, bucles y manejo de opciones propios del lenguaje.
- Tool calling en pipelines de agentes: el enrutado por compuertas de calidad permite integrar el modelo como paso de generacion de llamadas a herramientas dentro de un agente mayor, dejando la logica de sistema a un modelo de mayor tamano.
- Generacion de codigo Rust o TypeScript auxiliar: aunque el foco es Vox, el modelo se entrena sobre una base Qwen3.5 y el esquema enruta Rust por compuertas, por lo que puede asistir en fragmentos de esos lenguajes dentro del mismo proyecto full-stack.
- Prototipado de backend y UI en un solo fichero: equipos que evaluan Vox pueden generar un esqueleto funcional de tablas, mutaciones y vistas antes de escribir codigo a mano, reduciendo el tiempo de arranque.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Generacion de codigo Vox | Vox held-out bench (52 items) | pass@1 (qwen3_non_thinking_codegen_v1) | 0,8077 (42/52) |
| Comprobacion de regresion de razonamiento (thinking) | gsm8k_think (128 items) | accuracy | 0,8125 |
| Comprobacion de regresion de razonamiento (thinking) | math500_think (128 items) | accuracy | 0,5234 |
| Comprobacion de regresion de razonamiento (thinking) | vox_think (128 items) | accuracy | 0,6719 |

El autor indica ademas que la linea base sin ajuste obtenia 1/52 (1,9 %) en el banco retenido de codigo Vox, frente a 42/52 (80,8 %) tras el ajuste fino.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 4,2B parametros, en FP16 se situaria en torno a 8-9 GB solo de pesos, y en cuantizaciones de 4 bits en torno a 2,5-3 GB, mas el coste de KV cache y overhead; estas cifras no las publica el autor.
- Memoria de entrenamiento declarada: pico de 42.708 MiB durante la ejecucion de QLoRA del 4B (`run_summary`), lo que sugiere GPUs de 48 GB o superiores para reproducir el ajuste.
- GPU recomendadas: no disponibles de forma explicita. Por tamano, cabe esperar ejecucion comoda en RTX 4090, A100 y H100; el autor menciona portatiles y equipos de sobremesa con "GPU modesta o memoria de sistema suficiente".
- Cabe en GPU de consumo: si, segun la propia model card, que posiciona el 4B como opcion "everyday" para portatiles y equipos de sobremesa; las GPU concretas no se detallan.
- Opciones de despliegue: Ollama, vLLM, text-generation-inference, Candle, Python y `vox mens serve`, ademas de Hugging Face Inference Providers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vox-mens-qwen3.5-4b | 4,2B | no disponible | pass@1 80,8 % en Vox held-out bench (52 items) | apache-2.0 | Hugging Face + playground |
| Qwen/Qwen3.5-4B (base) | 4B (aprox.) | no disponible | 1/52 (1,9 %) en Vox held-out bench segun el autor | no disponible en la informacion | Hugging Face |
| Vox Mens 2B | no disponible | no disponible | no disponible | no disponible | mencionado por el autor |
| Vox Mens 9B | no disponible | no disponible | no disponible | no disponible | mencionado por el autor |
| Vox Mens 27B | no disponible | no disponible | no disponible | no disponible | mencionado por el autor |

La comparativa con modelos generalistas de tamano similar (por ejemplo, otros modelos de 4B de la familia Qwen o Llama) no esta disponible con datos en la informacion proporcionada; el unico punto de comparacion cuantitativo es la linea base Qwen3.5-4B sin ajuste en el banco propio de Vox.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre un dataset propio de Vox y con idioma declarado unicamente en ingles, es esperable un sesgo hacia ese dominio y ese idioma.
- Riesgo de alucinacion: el modelo esta especializado en Vox, pero sigue siendo un modelo de 4B; puede generar APIs o funciones inexistentes del lenguaje. El propio autor recomienda usar modelos mayores (9B, 27B) para logica multi-paso intrincada y un modelo grande en la nube para diseno de sistemas amplio.
- Limitaciones de contexto e idioma: la longitud de contexto no se publica y el unico idioma declarado es el ingles; no hay soporte declarado de castellano ni de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y de los adaptadores PEFT distribuidos.
- Caveats para produccion: los benchmarks son declarados por el autor y estan marcados como `verified: false`; los bancos de evaluacion son propios (52 items y slices de 128 items), por lo que no son directamente comparables con MMLU, HumanEval o GSM8K estandar. El modelo depende de un lenguaje joven (Vox), lo que limita su utilidad fuera de ese ecosistema.
- El estado de release "gate-passed" y las compuertas de calidad son mecanismos internos del autor; no se detalla su metodologia en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vox-foundation/vox-mens-qwen3.5-4b
- Playground: https://huggingface.co/spaces/vox-foundation/vox-mens-playground?model=vox-foundation/vox-mens-qwen3.5-4b
- Documentacion de modelos Mens: https://voxlang.org/reference/mens-models/
- Sitio de Vox: https://voxlang.org
- Dataset de evaluacion: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
