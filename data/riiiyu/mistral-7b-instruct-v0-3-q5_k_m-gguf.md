# riiiyu/Mistral-7B-Instruct-v0.3-Q5_K_M-GGUF

## Resumen

`riiiyu/Mistral-7B-Instruct-v0.3-Q5_K_M-GGUF` es una conversion no oficial a formato GGUF del modelo `mistralai/Mistral-7B-Instruct-v0.3`, realizada por el usuario `riiiyu` mediante el espacio `gguf-my-repo` de ggml.ai y la herramienta llama.cpp. Se trata, por tanto, de una cuantizacion Q5_K_M (5 bits por peso con mezcla de cuantizacion K-quant) de un transformer decoder-only de 7.248.023.552 parametros (~7,25 mil millones), pensada para ejecucion local en CPU y GPU de consumo.

El modelo base es la version instruct de Mistral 7B v0.3, publicada por Mistral AI bajo licencia Apache 2.0, con una ventana de contexto de 32.768 tokens y soporte de tool calling y modo JSON en la version v0.3. La relevancia de esta ficha radica en que ofrece una via practica de despliegue en entornos con recursos limitados: el repositorio ocupa 5,1 GB en disco, lo que permite ejecutar el modelo en equipos con 8-16 GB de VRAM o incluso solo CPU.

Al ser una cuantizacion derivada, esta ficha describe tanto las caracteristicas heredadas del modelo base como las particularidades del artefacto GGUF. No hay informacion adicional en el repositorio sobre ajustes, fine-tuning o evaluaciones propias del autor de la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral 7B v0.3) |
| Parametros totales | 7.248.023.552 (~7,25 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base; no verificada en el artefacto GGUF) |
| Tipos de cuantizacion | Q5_K_M (unica incluida en el repositorio) |
| Idiomas soportados | no disponibles en la informacion del repositorio (el modelo base esta orientado a ingles y lenguas europeas, sin lista oficial en esta ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `mistral-7b-instruct-v0.3-q5_k_m.gguf`) |
| Tamano del repositorio | 5,1 GB |
| Libreria declarada | vllm (etiqueta del Hub; la ejecucion practica documentada es con llama.cpp) |
| Modelo base | mistralai/Mistral-7B-Instruct-v0.3 |
| Fecha de creacion | 2026-12-17 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral 7B v0.3: un transformer decoder-only con atencion por ventanas deslizantes (sliding window attention) y attention grouping/query grouping, disenado para equilibrar calidad y coste computacional. El modelo base fue entrenado por Mistral AI con un corpus no detallado publicamente en la informacion disponible, seguido de un proceso de instruccion y alineacion (SFT y optimizacion de preferencias) que da lugar a la variante Instruct. La version v0.3 incorpora mejoras en la tokenizacion (vocabulario ampliado con `mistral-common`) y soporte nativo de tool calling y salida en formato JSON.

Sobre esa base, el artefacto de `riiiyu` aplica una cuantizacion Q5_K_M mediante llama.cpp a traves del espacio `gguf-my-repo` de ggml.ai. La cuantizacion Q5_K_M mantiene los tensores criticos (embeddings, capas de atencion y algunas proyecciones) en precision superior mientras comprime el resto a 5 bits, con el objetivo de reducir el peso en disco y la memoria de inferencia con una perdida de calidad moderada frente al modelo en FP16. No se documentan en el repositorio datos de entrenamiento adicionales, calibracion especifica, ni evaluaciones de la perdida introducida por la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo instruct.
- Razonamiento y resolucion de tareas de conocimiento general y matematicas basicas, con el nivel propio de un modelo de 7 B.
- Generacion y explicacion de codigo en lenguajes habituales (Python, JavaScript, etc.), sin garantia de calidad de modelos mayores.
- Tool calling / function calling nativo en la version v0.3 del modelo base.
- Salida estructurada en formato JSON (modo JSON del modelo base).
- Soporte de agentes y razonamiento multi-paso limitado, condicionado por el tamano del modelo y la ventana de contexto.
- Capacidades multilingues basicas (principalmente ingles y lenguas europeas), no documentadas de forma oficial en este repositorio.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking) en el modelo base.

## Casos de uso

- **Asistente conversacional local en estacion de trabajo**: ejecutado con `llama-server` o `llama-cli`, el modelo puede atender conversaciones multi-turno en un portatil con 8-16 GB de RAM/VRAM, sin depender de servicios en la nube. Es adecuado por su tamano reducido y su formato GGUF optimizado para CPU.
- **Generacion de codigo en editores y pipelines ligeros**: integrado mediante llama.cpp o bindings (por ejemplo, extensiones de VS Code o scripts de CI), puede autocompletar funciones, generar tests o explicar fragmentos de codigo. La cuantizacion Q5_K_M conserva calidad suficiente para tareas de codigo de complejidad media.
- **Extraccion de informacion estructurada**: gracias al modo JSON y al tool calling del modelo base, puede convertir texto libre en objetos JSON validos para alimentar bases de datos o APIs internas en entornos donde no se puede enviar datos a terceros.
- **Prototipado de agentes con tool calling**: el soporte nativo de function calling permite construir agentes sencillos que consulten APIs o herramientas locales (busqueda, calculadora, acceso a ficheros) en flujos de pocos pasos.
- **Clasificacion y resumen de documentos**: con la ventana de contexto de 32.768 tokens heredada, puede resumir articulos, actas o hilos de correo de longitud media en una sola pasada, util en entornos con requisitos de privacidad.
- **Educacion y experimentacion**: sirve como modelo de referencia para aprender a desplegar LLM con llama.cpp, comparar cuantizaciones (Q4_K_M, Q5_K_M, Q8_0) y medir throughput en hardware de consumo.
- **Chatbot de atencion interna**: para preguntas frecuentes sobre documentacion corporativa, con la salvedad de que su conocimiento es estatico y requiere RAG para datos actualizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones propias del artefacto cuantizado ni comparaciones con el modelo base en FP16. Cualquier cifra de MMLU, HumanEval o GSM8K deberia consultarse en la model card oficial de `mistralai/Mistral-7B-Instruct-v0.3`, no en este repositorio.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 5,5-6,5 GB con Q5_K_M, incluyendo overhead de contexto y buffers de llama.cpp; con contexto de 32.768 tokens la memoria puede crecer varios GB adicionales.
- **GPU recomendadas**: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, A10, L4, A100 y H100. Cabe holgadamente en cualquier GPU consumer con 8 GB o mas si se reduce el contexto.
- **Cabe en consumer GPU**: si, en GPUs con 8 GB o mas (con contexto moderado) y en 12-16 GB sin problemas.
- **Ejecucion solo en CPU**: viable con llama.cpp en equipos con 8-16 GB de RAM; el rendimiento dependera del numero de nucleos y del ancho de banda de memoria.
- **Opciones de despliegue**: llama.cpp (CLI y servidor, documentado en la model card), Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. La etiqueta `vllm` aparece en el Hub, pero vLLM no ejecuta GGUF de forma nativa generalizada; para vLLM se recomienda usar el modelo base en safetensors.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada; dependen fuertemente del hardware y del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| riiiyu/Mistral-7B-Instruct-v0.3-Q5_K_M-GGUF (este) | ~7,25 B | 32.768 (heredado) | Apache 2.0 | GGUF Q5_K_M | Conversion no oficial, 5,1 GB |
| mistralai/Mistral-7B-Instruct-v0.3 (original) | ~7,25 B | 32.768 | Apache 2.0 | safetensors (FP16/BF16) | Modelo base oficial, mayor precision, ~14,5 GB |
| Mistral-7B-Instruct-v0.2 (GGUF Q5_K_M) | ~7,25 B | 32.768 | Apache 2.0 | GGUF | Version anterior, sin tool calling nativo ni modo JSON |
| Llama 3.1 8B Instruct (GGUF Q5_K_M) | ~8 B | 128.000 | Llama 3.1 Community License | GGUF | Contexto mayor, licencia con restricciones comerciales |
| Qwen2.5 7B Instruct (GGUF Q5_K_M) | ~7,6 B | 32.768-128.000 | Apache 2.0 (segun variante) | GGUF | Alternativa Apache 2.0 con buen rendimiento en codigo y multilingue |

La ventaja principal de este artefacto frente al modelo base es el menor consumo de memoria y disco (5,1 GB frente a ~14,5 GB en FP16), a cambio de una perdida de precision no cuantificada en el repositorio. Frente a Llama 3.1 8B, la licencia Apache 2.0 de Mistral es mas permisiva para uso comercial, aunque el contexto es menor.

## Limitaciones y advertencias

- **Conversion no oficial**: el artefacto lo genera un usuario externo mediante `gguf-my-repo`; no hay garantia de que la cuantizacion se haya validado exhaustivamente ni de que el comportamiento coincida con el modelo base.
- **Perdida de calidad por cuantizacion**: Q5_K_M introduce degradacion moderada frente a FP16, especialmente en tareas de razonamiento largo, matematicas y generacion de codigo complejo. No se han publicado mediciones de esta perdida.
- **Riesgo de alucinacion**: como todo LLM de 7 B, puede inventar hechos, citas o APIs; no debe usarse sin verificacion en dominios sensibles (legal, medico, financiero).
- **Sesgos**: el modelo base hereda sesgos de sus datos de entrenamiento; no se documenta ningun analisis de sesgo en este repositorio.
- **Idiomas**: no hay lista oficial de idiomas en el repositorio; el rendimiento fuera de ingles y lenguas europeas principales es limitado.
- **Contexto**: aunque el modelo base soporta 32.768 tokens, el ejemplo de la model card usa `-c 2048`; con contextos muy largos el consumo de memoria crece y la calidad puede degradarse.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base oficial de Mistral AI y la politica de privacidad enlazada en la model card.
- **Etiquetas del Hub**: la etiqueta `vllm` puede inducir a error, ya que el artefacto es GGUF y esta pensado para llama.cpp; para vLLM debe usarse el modelo base en safetensors.
- **Repositorio sin traccion**: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que haya validado el artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/riiiyu/Mistral-7B-Instruct-v0.3-Q5_K_M-GGUF
- Modelo base oficial: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Espacio GGUF-my-repo de ggml.ai: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Politica de privacidad de Mistral AI: https://mistral.ai/terms/
