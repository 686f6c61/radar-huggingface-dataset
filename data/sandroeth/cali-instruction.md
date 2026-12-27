# Sandroeth/cali-instruction

## Resumen

CALI-Instruction es un modelo de lenguaje causal de 114 millones de parametros, afinado para instrucciones en ingles, derivado del modelo base `Sandroeth/cali-0.1B`. Lo desarrolla el usuario Sandroeth y se publica en Hugging Face bajo licencia Apache 2.0. Su proposito es ofrecer un modelo pequeno con arquitectura transformer propia (custom architecture) capaz de seguir instrucciones conversacionales sencillas con un coste de inferencia muy bajo.

La arquitectura tiene 12 capas, dimension oculta de 768, 12 cabezas de atencion y 4 cabezas KV (GQA), con una dimension de FFN de 2048 mediante SwiGLU. El contexto maximo es de 1024 tokens y el vocabulario emplea un tokenizador BPE de tipo GPT-2 con 50.304 entradas. Los pesos estan en safetensors, con embeddings atados, y el repositorio ocupa aproximadamente 0,2 GB.

Es relevante ahora por su perfil de bajo coste: puede ejecutarse en CPU o en GPU de consumo modestas, y sirve como base experimental para pruebas de fine-tuning de instrucciones o despliegues en entornos con restricciones de memoria. No obstante, su ventana de contexto corta, el entrenamiento solo en ingles y el uso obligatorio de `use_cache=False` durante la generacion limitan su aplicacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (custom architecture, autoria propia) |
| Parametros totales | 114.157.222 (114,16 M, embeddings atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en el repo; se podria cuantizar manualmente a 8/4 bits, pero no hay versiones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal con 12 capas, tamano oculto de 768, 12 cabezas de atencion y 4 cabezas KV, lo que indica atencion con consultas agrupadas (GQA). La capa feed-forward usa SwiGLU con dimension intermedia de 2048 y emplea embeddings atados (embedding de entrada y capa de salida comparten pesos). El tokenizador es un BPE de tipo GPT-2 con 50.304 entradas y la ventana de contexto es de 1024 tokens. Se trata de una arquitectura calificada como "custom-architecture" con codigo propio, por lo que requiere `trust_remote_code=True` al cargar con transformers.

El afinado para instrucciones se realizo a partir del modelo base `Sandroeth/cali-0.1B` sobre 21.924 pares de instruccion-respuesta en ingles extraidos de cuatro datasets: `no_robots`, `smoltalk`, `alpaca-cleaned` y `databricks-dolly-15k`. La model card no especifica el numero total de tokens de entrenamiento, la composicion exacta por dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. Tampoco detalla innovaciones adicionales en atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles con estilo conversacional (prompt con formato `User:` / `Assistant:`).
- Seguimiento de instrucciones simples: explicaciones, resumenes y respuestas breves.
- Razonamiento basico y respuesta a preguntas de conocimiento general en ingles.
- Generacion de codigo muy limitada, solo en tareas sencillas y sin garantia de sintaxis correcta.
- Aritmetica basica (no hay datos que respalden un rendimiento matematico solido).
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de comportamiento agentico ni multi-step reasoning.
- Sin capacidades multimodales (ni vision, ni audio).
- Sin modo de razonamiento explicito ni etiquetas think.
- Multilingue: no, unicamente ingles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo cabe en CPU y permite iterar sobre prompts sin GPU dedicada, con una ventana de 1024 tokens adecuada para conversaciones cortas de un solo turno.
- Base para experimentos de fine-tuning de instrucciones: al ser pequeno (114 M) y Apache 2.0, sirve como punto de partida para investigacion academica o pruebas de tecnicas de alineacion sobre datasets propios.
- Clasificacion y etiquetado de texto ligero en ingles: se puede reformular la tarea como instruccion (por ejemplo, "Classify the following review as positive or negative") y generar la etiqueta.
- Generacion de resumenes cortos: con entradas de hasta aproximadamente 700 tokens y salidas breves, es util en tareas de consolidacion de parrafos cortos.
- Educacion y demos didacticas sobre transformers personalizados: permite explicar el flujo completo de carga con `trust_remote_code=True`, atencion GQA y SwiGLU en un modelo de tamano manejable.
- Entornos con recursos muy restringidos (contenedores CPU, dispositivos embebidos): su huella de memoria reducida (alrededor de 0,2 GB en safetensors) facilita despliegues donde no cabe un modelo de 1 B o superior.
- Evaluacion comparativa de cuantizacion: al quedar bajo, se puede cuantizar a 8 o 4 bits y medir el impacto en calidad con fines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,23 GB en fp32, unos 0,12 GB en fp16; con cuantizacion a 8 bits ronda los 0,06 GB (no hay versiones cuantizadas oficiales).
- GPU recomendadas: no hay recomendaciones oficiales. Cualquier GPU con mas de 1 GB de VRAM funciona. Se puede ejecutar en CPU.
- Cabe en cualquier GPU de consumo (RTX 3050, RTX 4060, GTX 1060, etc.) e incluso en conjuntos integrados con soporte CUDA.
- Opciones de despliegue: transformers (con `trust_remote_code=True`, siendo necesario pasar `use_cache=False` durante la generacion segun la model card). No hay versiones GGUF publicadas en la informacion disponible, por lo que llama.cpp, Ollama y LM Studio requeririan conversion manual. vLLM y TGI no tienen soporte documentado para esta arquitectura personalizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al usar `use_cache=False`, la generacion es mas lenta que en modelos con cache KV activada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Sandroeth/cali-instruction | 114 M | 1024 | Ingles | Apache 2.0 | Base experimental, 0 descargas y 0 likes en el momento de la ficha |
| GPT-2 Small | 124 M | 1024 | Ingles | MIT | Modelo generico, no afinado a instrucciones |
| SmolLM2-135M-Instruct | 135 M | 8192 | Ingles (principalmente) | Apache 2.0 | Instruct, contexto mucho mayor, mayor difusion |
| Qwen2.5-0.5B-Instruct | 0,49 B | 32768 | Multilingue | Apache 2.0 | Casi 5 veces mas grande, contexto 32 veces mayor |

La comparativa de rendimiento queda como no disponible, ya que no hay benchmarks publicados para cali-instruction.

## Limitaciones y advertencias

- Entrenado unicamente en ingles; cualquier prompt en otro idioma dara resultados pobres o inutiles.
- Ventana de contexto de 1024 tokens: problemas con documentos largos o conversaciones multi-turno extensas.
- Requiere `use_cache=False` durante la generacion, lo que penaliza la velocidad de inferencia.
- Arquitectura personalizada con `trust_remote_code=True`: el codigo remoto del repositorio se ejecuta al cargar, lo que introduce un riesgo de seguridad que debe evaluarse antes de usar en produccion.
- Riesgo elevado de alucinacion, especialmente por el tamano reducido del modelo y el conjunto de datos de ajuste pequeño (21.924 pares).
- Dataset de ajuste compuesto por `no_robots`, `smoltalk`, `alpaca-cleaned` y `databricks-dolly-15k`: hereda sesgos y artefactos de dichos conjuntos.
- No hay evidencia de mitigaciones de seguridad ni de filtros de contenido.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero conlleva obligacion de incluir aviso de licencia y atribucion.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay comunidad de usuarios ni soporte activo documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Sandroeth/cali-instruction
- Modelo base: `Sandroeth/cali-0.1B` (referenciado en la model card; la URL completa seria https://huggingface.co/Sandroeth/cali-0.1B)
