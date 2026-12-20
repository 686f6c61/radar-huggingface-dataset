# Xylolabs/Qwen3-8B-tt-model

## Resumen

Qwen3-8B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Qwen/Qwen3-8B sobre un único chip Tenstorrent Blackhole (P150, plataforma QuietBox 2). No se trata de un modelo entrenado desde cero, sino de una adaptación del Qwen3-8B original con pesos cuantizados en formato bfp8 (bloque de punto flotante de 8 bits) empaquetados para el acelerador Tensix de Tenstorrent, junto con el código de lanzamiento que expone el modelo a través de una API compatible con OpenAI Chat Completions.

El interés de esta ficha radica en que demuestra la viabilidad de servir un LLM de 8.000 millones de parámetros en hardware de inferencia no GPU (ASIC de Tenstorrent) usando cuantización bfp8 y la pila de software TT-NN. El modelo base Qwen3-8B es un transformer denso de la familia Qwen3, con capacidad de razonamiento (etiquetas think), generación de código y soporte multilingüe, y se distribuye bajo licencia Apache-2.0.

La relevancia actual es doble: por un lado, ofrece una alternativa de despliegue en hardware especializado de bajo consumo frente a GPUs NVIDIA; por otro, el repositorio incluye herramientas de gestión (tt-model-manager, tt-model-cache, tt-model-catalog) que simplifican la descarga, el servicio y la verificación del modelo en Linux x86-64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B), adaptado a Tensix con cuantizacion bfp8 |
| Parametros totales | 8.000 millones (heredados de Qwen/Qwen3-8B; no se detalla en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B, no confirmada aqui) |
| Tipos de cuantizacion | bfp8 (bloque de punto flotante de 8 bits, formato bfp8-packed) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | bfp8-packed (formato propietario para Tenstorrent), no safetensors ni GGUF |
| Modelo base | Qwen/Qwen3-8B |
| Hardware objetivo | Tenstorrent Blackhole P150 (QuietBox 2), un solo chip |
| Pila de software | TT-NN 0.83.0, SFPI 7.96.0, tensix-runner, tensix-kernels |
| Interfaz de servicio | API compatible con OpenAI Chat Completions (puerto 20000 por defecto) |
| Sistema operativo | Linux x86-64 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer denso de 8.000 millones de parámetros desarrollado por el equipo Qwen (Alibaba). La model card de este repositorio no detalla el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF o DPO), por lo que esos datos deben consultarse en la ficha original de Qwen/Qwen3-8B.

La aportación específica de Xylolabs es la adaptación de inferencia: los pesos se convierten a bfp8-packed y se compilan kernels Tensix (tensix-kernels) para ejecutar las operaciones del transformer sobre el chip Blackhole. El lanzador (tensix-runner) gestiona la carga de pesos, la ejecución de la decodificación y la exposición del modelo mediante un servidor HTTP compatible con OpenAI. La configuración por defecto procesa una generación cada vez (sin batching concurrente documentado). No se mencionan innovaciones como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto autoregresiva en inglés y otros idiomas (idiomas exactos no documentados en esta ficha).
- Razonamiento paso a paso mediante etiquetas think heredadas de Qwen3-8B.
- Generación de código y resolución de problemas matemáticos (capacidades del modelo base Qwen3-8B).
- Servicio mediante API compatible con OpenAI Chat Completions, lo que facilita la integración con clientes existentes.
- Verificación rápida con `tt-model check` (incluye opción `--no-tools` para desactivar herramientas).
- Soporte de tool calling: la model card menciona la bandera `--no-tools`, lo que implica que el lanzador puede habilitar o deshabilitar herramientas, aunque no se detalla el mecanismo.
- Ejecución en un único chip Blackhole, sin necesidad de GPU.
- No se documentan capacidades de visión, audio ni agentes multi-paso en la información proporcionada.

## Casos de uso

- Inferencia local en hardware Tenstorrent: servir Qwen3-8B en un QuietBox 2 con un chip Blackhole P150 para entornos donde no se dispone de GPU NVIDIA y se busca bajo consumo energético. El lanzador expone el modelo en el puerto 20000 y se integra con clientes OpenAI.
- Prototipado de aplicaciones de chat: usar la API compatible con OpenAI para conectar el modelo a frameworks de orquestación (LangChain, LlamaIndex, etc.) sin modificar el código cliente, cambiando únicamente la URL base.
- Evaluación de cuantización bfp8: comparar la calidad de las respuestas del modelo cuantizado en bfp8 frente al Qwen3-8B original en FP16/BF16, útil para investigar el impacto de la cuantización en tareas de razonamiento y matemáticas.
- Asistente de código en entornos aislados: desplegar el modelo en una máquina Linux x86-64 con Blackhole para autocompletado y generación de código sin depender de servicios en la nube, aprovechando las capacidades de Qwen3-8B en programación.
- Investigación en aceleradores ASIC: emplear el bundle como referencia para estudiar el rendimiento de kernels Tensix y la pila TT-NN en cargas de trabajo de LLM, ya que el repositorio enlaza tensix-runner y tensix-kernels con commits concretos.
- Docencia y demostraciones: montar una demo reproducible con `tt-model pull` y `tt-model serve` para mostrar inferencia de un LLM de 8B en hardware no GPU, con verificación incluida mediante `tt-model check`.
- Servicio de preguntas y respuestas con contexto moderado: usar el modelo para tareas de QA y resumen en aplicaciones internas, siempre que la longitud de contexto requerida esté dentro de la ventana soportada por Qwen3-8B (no confirmada en esta ficha).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de latencia o throughput en el chip Blackhole.

## Requisitos de hardware

- Acelerador: un chip Tenstorrent Blackhole P150 (plataforma QuietBox 2). No se soporta ejecución en GPU en este bundle.
- CPU y sistema operativo: Linux x86-64.
- Memoria del sistema: no disponible en la información proporcionada.
- VRAM: no aplica (no se usa GPU); la memoria reside en el chip Blackhole y en la memoria del sistema, sin cifras documentadas.
- Pila de software: TT-NN 0.83.0 y SFPI 7.96.0, instalados por `install.sh`.
- Despliegue: `tt-model pull Xylolabs/Qwen3-8B-tt-model --with-weights` y `tt-model serve Xylolabs/Qwen3-8B-tt-model --port 20000`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Concurrencia: la configuración por defecto atiende una generación cada vez.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-tt-model | 8B (bfp8) | No disponible | Blackhole P150 (Tenstorrent) | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-8B | 8B | No disponible en esta ficha (consultar ficha original) | GPU (CUDA) | Apache-2.0 | Hugging Face, ampliamente utilizado |
| Xylolabs/Qwen3-8B-Tenstorrent-Tensix | 8B (bfp8-packed) | No disponible | Tensix (Tenstorrent) | Apache-2.0 | Hugging Face (repositorio de pesos fuente citado en la model card) |

La comparativa se limita a variantes del mismo modelo base porque la información proporcionada no incluye datos de rendimiento de alternativas de otros fabricantes en hardware Tenstorrent. No se dispone de cifras de benchmarks para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información proporcionada; al heredar el modelo base Qwen3-8B, arrastra los sesgos de su dataset de entrenamiento (no detallado aquí).
- Alucinación: como todo LLM generativo, puede producir información incorrecta; no se han publicado evaluaciones de fiabilidad en esta ficha.
- Contexto e idiomas: la longitud de contexto y la lista de idiomas no están documentadas en la model card de este bundle; deben verificarse en la ficha de Qwen/Qwen3-8B antes de usarlo en producción.
- Licencia: Apache-2.0 permite uso comercial, pero el código del bundle y los pesos están sujetos a dicha licencia; conviene revisar los términos completos.
- Hardware restringido: solo funciona en Blackhole P150 con Linux x86-64 y las versiones exactas de TT-NN 0.83.0 y SFPI 7.96.0; no hay soporte para GPU ni para otros chips Tenstorrent documentado.
- Concurrencia limitada: la configuración por defecto procesa una generación a la vez, lo que limita el throughput en cargas de producción con múltiples usuarios.
- Madurez del proyecto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card indica que es un proyecto comunitario independiente no afiliado a Tenstorrent Inc.; el soporte y la estabilidad no están garantizados.
- Formato de pesos propietario: bfp8-packed no es compatible con herramientas estándar (safetensors, GGUF), lo que impide reutilizar los pesos en otros entornos de inferencia.
- Fecha de creación: la metadata indica 2026-12-20, lo que puede reflejar una fecha futura o un error de registro; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Pesos fuente bfp8-packed: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix/tree/4eca84ad295dd9110861d335910935da0b76580b/bfp8-packed
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
