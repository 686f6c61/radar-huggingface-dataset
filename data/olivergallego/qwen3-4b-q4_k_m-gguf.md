# olivergallego/Qwen3-4B-Q4_K_M-GGUF

## Resumen

Esta ficha describe `olivergallego/Qwen3-4B-Q4_K_M-GGUF`, una cuantizacion en formato GGUF del modelo base Qwen/Qwen3-4B, publicada por el usuario olivergallego. No se trata de un modelo entrenado desde cero, sino de una conversion del checkpoint original de Qwen a cuantizacion Q4_K_M mediante llama.cpp a traves del espacio GGUF-my-repo de ggml.ai. El modelo base Qwen3-4B es un transformer denso de 4.022.468.096 parametros desarrollado por el equipo Qwen de Alibaba, con licencia Apache 2.0.

La relevancia de esta publicacion es practica: ofrece un artefacto listo para ejecutarse en llama.cpp y Ollama con un consumo de memoria de aproximadamente 3,2 GB, lo que permite desplegar un modelo de 4B en hardware de consumo modesto. El autor documenta pruebas en una CPU AMD Ryzen 5 3600 con 16 GB de RAM y una GPU GTX 1660 SUPER de 6 GB, obteniendo 72,62 tokens/s con Q4_K_M frente a 25,94 tokens/s con Q8_0.

El repositorio tiene 313 descargas y 0 likes en el momento de la consulta, con un tamano de 2,5 GB. La informacion disponible sobre el modelo base es limitada en esta ficha: no se detallan la longitud de contexto, los idiomas soportados ni los resultados de benchmarks en la model card consultada, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (este repositorio); el autor compara tambien con Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `qwen3-4b-q4_k_m.gguf`) |
| Tamano del repositorio | 2,5 GB |
| Modelo base | Qwen/Qwen3-4B |
| Libreria declarada | transformers |
| Compatibilidad | llama.cpp, llama-cpp, Ollama, endpoints compatibles |
| Etiquetas | text-generation, conversational, gguf-my-repo |

## Arquitectura y entrenamiento

El artefacto de este repositorio no incorpora entrenamiento propio: es una conversion de pesos del checkpoint Qwen/Qwen3-4B al formato GGUF con cuantizacion Q4_K_M, realizada con llama.cpp mediante el espacio GGUF-my-repo de ggml.ai. Por tanto, la arquitectura, los datos de entrenamiento y las tecnicas de alineacion corresponden integramente al modelo base Qwen3-4B, un transformer denso de aproximadamente 4.000 millones de parametros.

La informacion proporcionada no incluye detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del modelo base. Cualquier afirmacion sobre estos puntos requeriria consultar la model card original de Qwen/Qwen3-4B, que no forma parte de los datos disponibles en esta ficha. La unica innovacion atribuible a este repositorio es la propia cuantizacion Q4_K_M, que reduce el peso del modelo a unos 2,5 GB en disco y a unos 3,2 GB de memoria en uso segun las pruebas del autor.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y la etiqueta conversational indica uso previsto para dialogos multi-turno.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3-4B; no se detallan en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no se especifican en la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion local en CPU y GPU de consumo: confirmada por las pruebas del autor con Ollama y llama.cpp.

## Casos de uso

- Asistente conversacional local en equipos de sobremesa: con 3,2 GB de memoria en uso en Q4_K_M, el modelo puede ejecutarse en un PC con 16 GB de RAM y una GPU de 6 GB, ofreciendo respuestas a 72,62 tokens/s en el hardware de prueba del autor, adecuado para chat interactivo sin conexion.
- Prototipado rapido de aplicaciones de texto: la integracion con llama-server y llama-cli permite levantar un endpoint HTTP local con un solo comando, util para validar prompts y flujos antes de migrar a infraestructura mayor.
- Despliegue en portatiles y estaciones de trabajo sin GPU dedicada: al ser un GGUF de 2,5 GB, cabe en equipos con recursos limitados y permite inferencia en CPU, lo que facilita demos y entornos de desarrollo offline.
- Educacion e investigacion: el bajo coste de ejecucion permite experimentar con tecnicas de prompting y evaluacion de modelos de 4B sin presupuesto de GPU en la nube.
- Generacion de texto en aplicaciones de escritorio: puede embeberse en herramientas locales mediante la API de llama.cpp u Ollama, por ejemplo para redaccion asistida o resumen de documentos, siempre que el contexto requerido quepa en la ventana del modelo.
- Comparacion de cuantizaciones: el repositorio incluye datos de Q4_K_M frente a Q8_0 (3,2 GB y 72,62 tokens/s frente a 5,4 GB y 25,94 tokens/s), lo que lo convierte en un caso practico para estudiar el compromiso entre calidad, memoria y velocidad en hardware de consumo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). El autor incluye una comparacion de rendimiento de inferencia entre dos cuantizaciones, medida con `ollama ps` y `eval rate` en su equipo de prueba:

| Cuantizacion | Memoria en uso | Velocidad (eval rate) | Puntuacion bateria Anexo B |
|---|---|---|---|
| Q4_K_M | 3,2 GB | 72,62 tokens/s | 9/10 |
| Q8_0 | 5,4 GB | 25,94 tokens/s | 9/10 |

Equipo de prueba: CPU AMD Ryzen 5 3600 (6 nucleos), 16 GB de RAM, GPU NVIDIA GeForce GTX 1660 SUPER (6 GB de VRAM), Windows 11 con Ollama. La "bateria Anexo B" es una evaluacion propia del autor cuyo contenido no se detalla en la informacion proporcionada. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,2 GB de memoria en uso con Q4_K_M (dato medido por el autor con Ollama); 5,4 GB con Q8_0.
- GPU recomendadas: el autor valida el funcionamiento con una GTX 1660 SUPER de 6 GB. GPUs con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090, A100, H100) pueden ejecutar el modelo con holgura, aunque no se aportan mediciones en esas tarjetas.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6 GB de VRAM; tambien puede ejecutarse en CPU con 16 GB de RAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF. La libreria declarada es transformers, aunque el formato principal es GGUF.
- Latencia y throughput estimados: 72,62 tokens/s con Q4_K_M y 25,94 tokens/s con Q8_0 en el equipo de prueba indicado. No se dispone de mediciones en otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| olivergallego/Qwen3-4B-Q4_K_M-GGUF | 4.022.468.096 | No disponible | GGUF Q4_K_M | Apache 2.0 | Cuantizacion del Qwen3-4B; 3,2 GB en uso, 72,62 tokens/s en GTX 1660 SUPER |
| Qwen/Qwen3-4B (original) | 4.022.468.096 | No disponible | Safetensors | Apache 2.0 | Checkpoint base sin cuantizar; requiere mas memoria |
| Qwen3-4B Q8_0 (misma familia) | 4.022.468.096 | No disponible | GGUF Q8_0 | Apache 2.0 | 5,4 GB en uso, 25,94 tokens/s en el mismo equipo |

No se dispone de datos de benchmarks ni de contexto para comparar con modelos de otras familias (Llama, Gemma, Phi, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; dependen del modelo base Qwen3-4B y de sus datos de entrenamiento.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no se aportan evaluaciones especificas de fidelidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se especifican en la model card consultada, por lo que no pueden garantizarse para casos de produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original enlazada por el autor.
- Cuantizacion Q4_K_M: implica perdida de precision frente al checkpoint original; el autor reporta la misma puntuacion (9/10) que Q8_0 en su bateria propia, pero no se aportan resultados de benchmarks estandar que lo confirmen.
- Artefacto de terceros: el repositorio lo publica un usuario individual (olivergallego), no el equipo oficial de Qwen; para produccion conviene validar la integridad de los pesos y considerar los repositorios oficiales.
- Sin mantenimiento declarado: 0 likes y 313 descargas en la fecha de consulta; no hay garantia de actualizaciones ni soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/olivergallego/Qwen3-4B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
