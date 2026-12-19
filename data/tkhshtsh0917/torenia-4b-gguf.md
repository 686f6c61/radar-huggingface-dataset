# tkhshtsh0917/torenia-4B-GGUF

## Resumen

torenia-4B-GGUF es la distribucion en formato GGUF de torenia-4B, un modelo de decision en japones disenado para agentes de busqueda: recibe una pregunta y la evidencia recuperada hasta el momento, y devuelve la probabilidad de que esa evidencia ya sea suficiente para responder, permitiendo al agente detener la busqueda. Lo desarrolla tkhshtsh0917 y se publica bajo licencia Apache-2.0, lo que habilita su uso comercial.

El modelo se sirve mediante una build de llama.cpp que expone el endpoint de decision `/v1/systemone`, y su proposito es ahorrar rondas de busqueda en pipelines de retrieval agentico en japones. Su base es Qwen3.5-4B y sigue el diseno de tarea de SearchJev (arXiv:2610.05107), sin la calibracion de temperatura de este ultimo.

La relevancia actual radica en que ofrece una senal de parada calibrada y ligera (4,84 mil millones de parametros) para agentes de busqueda en un idioma con poca cobertura en este tipo de modelos, con umbrales de decision publicados y verificados sobre 660 preguntas de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B; tarea de decision binaria tipo noul) |
| Parametros totales | 4.841.450.496 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens en el ejemplo de servicio (`-c 8192`) |
| Tipos de cuantizacion | Q8_0 (recomendado) y BF16 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se proporciona en la informacion disponible la arquitectura interna del modelo, ni el numero de tokens de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO. Se sabe que el modelo base es Qwen3.5-4B y que la tarea sigue el diseno de SearchJev (arXiv:2610.05107), un trabajo sobre decisiones de parada en agentes de busqueda, aunque sin la calibracion de temperatura de SearchJev.

El modelo se presenta como un "decision model" que emite una puntuacion de tipo noul (probabilidad de que la evidencia ya responde a la pregunta). Los umbrales de parada se fijaron sobre 660 preguntas de desarrollo, cada una buscada en la web en vivo durante tres rondas, en el punto donde el numero medio de busquedas es 1,6 con temperatura 1 y sin recalibracion de la escala propia del modelo. El archivo Q8_0 se calculo con la aritmetica de `llama-quantize` de llama.cpp a partir de los pesos BF16 promediados. Los GGUF incorporan la plantilla de chat de saihai para el endpoint de decision, sin cambios, y la forma de introducir los metadatos de decision esta adaptada de saihai (Apache-2.0).

## Capacidades

- Decision de parada en agentes de busqueda: dado un estado (pregunta y evidencia numerada desde 1), devuelve una puntuacion de suficiencia (`noul`) para decidir si seguir buscando o responder.
- Clasificacion booleana guiada por instrucciones y criterios en japones: el endpoint acepta `instructions` y `criteria` con valores `false`/`true`.
- Integracion con llama.cpp mediante el endpoint `/v1/systemone`.
- Soporte de plantilla de chat de saihai para el formato de decision.
- No se documentan capacidades de generacion de texto abierta, codigo, matematicas, vision, audio, tool calling general ni razonamiento multi-paso mas alla de la decision binaria descrita.
- Capacidad multilingue limitada al japones segun los metadatos (`language: [ja]`).

## Casos de uso

- Agentes de busqueda web en japones: el modelo se invoca tras cada ronda de recuperacion para decidir si la evidencia acumulada basta; con el umbral recomendado (0,0407 en Q8_0) el agente realiza de media 1,6 busquedas por pregunta, reduciendo coste y latencia frente a un bucle fijo de N rondas.
- Sistemas RAG con control de calidad de recuperacion: antes de generar la respuesta final, se consulta a torenia-4B si los fragmentos recuperados cubren todos los requisitos de la pregunta; si la probabilidad es inferior al umbral, se dispara una nueva consulta al indice.
- Orquestacion de pipelines de investigacion automatizada: como nodo de decision en un grafo de agente (por ejemplo, LangGraph o similar) que decide entre "responder" y "volver a buscar", con la evidencia numerada y trazable por fuente.
- Evaluacion de cobertura documental en corpus japoneses: dado un conjunto de documentos y una pregunta, el modelo estima si la evidencia disponible es suficiente, util para auditar la calidad de un indice o de un motor de busqueda interno.
- Moderacion de respuestas con evidencia: en flujos donde se exige que la respuesta este respaldada por fuentes, el modelo actua como filtro previo que bloquea respuestas sin soporte documental suficiente.
- Experimentacion academica en agentes de busqueda: al seguir el diseno de SearchJev y publicar umbrales y checksums, sirve como linea base reproducible para comparar estrategias de parada en japones.
- Servicio local en estaciones de trabajo: al distribuirse en GGUF y ejecutarse con llama.cpp, puede desplegarse en un Mac con Apple Silicon (verificado con Homebrew llama.cpp 1.2.0) para prototipos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de evaluacion mencionados son los umbrales de parada y el numero medio de busquedas (1,6) obtenidos sobre 660 preguntas de desarrollo con busqueda web en vivo durante tres rondas, sin tabla comparativa de metricas tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,84 mil millones de parametros, el archivo Q8_0 ocupa del orden de 5 GB y el BF16 del orden de 10 GB (el repo completo suma 14,9 GB).
- GPU recomendadas: no se especifican; por tamano, cabe en GPUs consumer con 8-12 GB de VRAM en Q8_0 y en GPUs de datacenter (A100, H100) sin problema, aunque no hay datos oficiales.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas en Q8_0; el autor verifico el servicio en un Mac con Apple Silicon.
- Opciones de despliegue: llama.cpp con `llama-server` y el endpoint `/v1/systemone`; ejemplo oficial: `llama-server -hf tkhshtsh0917/torenia-4B-GGUF:Q8_0 -c 8192 --parallel 1 --flash-attn on --no-context-shift --port 8099`. Tambien disponible via `brew install llama.cpp`.
- Latencia y throughput estimados: no disponibles.
- Compatibilidad verificada: commits `1014775` (2026-11-22) y `3f4c934` (2026-12-16) de llama.cpp, y Homebrew llama.cpp 1.2.0 en Apple Silicon, con decisiones identicas en datos de desarrollo (puntuaciones dentro de 0,005).

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| torenia-4B-GGUF | 4,84 B | 8192 (ejemplo de servicio) | Decision de parada en busqueda (japones) | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base) | no disponible | no disponible | LLM generativo general | no disponible | Hugging Face |
| SearchJev | no disponible | no disponible | Decision de parada en busqueda (con calibracion de temperatura) | no disponible | paper arXiv:2610.05107 |

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea de decision binaria en japones; no debe emplearse como LLM generativo general.
- Los umbrales publicados (0,0407 para Q8_0 y 0,0404 para BF16) se calibraron sobre 660 preguntas de desarrollo con busqueda web en vivo; el autor advierte explicitamente de que deben fijarse y comprobarse sobre la propia configuracion de busqueda.
- La evaluacion se realizo sin recalibracion de temperatura; cambiar la temperatura o el formato de las instrucciones puede alterar las decisiones.
- El modelo base es Qwen3.5-4B, por lo que puede heredar sesgos del mismo; no se documentan sesgos especificos.
- Riesgo de alucinacion en la senal de suficiencia: si la evidencia recuperada es erronea o contradictoria, el modelo puede emitir puntuaciones altas o bajas incorrectas; los criterios de las instrucciones intentan mitigar contradicciones, pero no hay garantia.
- Restriccion de idioma: solo japones; el uso en otros idiomas no esta soportado ni evaluado.
- Requiere una build de llama.cpp con el endpoint `/v1/systemone`; versiones sin ese endpoint no pueden servir el modelo para su tarea prevista.
- La licencia Apache-2.0 permite uso comercial, pero las dependencias (llama.cpp, plantilla de saihai) tienen sus propias condiciones que conviene revisar.
- No se han publicado benchmarks estandar, por lo que la calidad fuera del conjunto de desarrollo es desconocida.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/tkhshtsh0917/torenia-4B-GGUF
- Hugging Face (modelo base): https://huggingface.co/tkhshtsh0917/torenia-4B
- Repositorio GitHub: https://github.com/tkhshtsh0917/torenia
- Guia de servicio: https://github.com/tkhshtsh0917/torenia/blob/main/docs/guides/serve.md
- Paper SearchJev: https://arxiv.org/abs/2610.05107
- llama.cpp: https://github.com/ggml-org/llama.cpp
- saihai (plantilla de chat y metadatos): https://github.com/hotchpotch/saihai
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
