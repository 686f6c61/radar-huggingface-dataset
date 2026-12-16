# tkhshtsh0917/torenia-4B-GGUF

## Resumen

torenia-4B-GGUF es la version cuantizada en formato GGUF de torenia-4B, un modelo de decision japones disenado especificamente para agentes de busqueda (search agents). A diferencia de un modelo generativo convencional, su tarea es devolver la probabilidad de que la evidencia recopilada hasta el momento ya responda a una pregunta dada, permitiendo al agente detener la busqueda y evitar consultas innecesarias.

El modelo base (torenia-4B) tiene 4.841.450.496 parametros y esta especializado en japones. Esta version GGUF, publicada por tkhshtsh0917 bajo licencia Apache-2.0, facilita su despliegue con llama.cpp mediante el endpoint de decision `/v1/systemone`, con umbrales de parada calibrados empiricamente sobre 660 preguntas de desarrollo.

Su relevancia actual radica en que aborda un cuello de botella concreto de los pipelines de retrieval-augmented generation: decidir cuando dejar de buscar. En lugar de un modelo generalista, ofrece una senal calibrada y utilizable para controlar el coste y la latencia de un agente de busqueda en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.841.450.496 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0 y BF16 (GGUF) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | tkhshtsh0917/torenia-4B |
| Tamano del repo | 14.9 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de transformer, atencion, etc.). Lo que si se documenta es su proposito y su proceso de calibracion: se trata de un modelo de decision que, dada una pregunta y la evidencia acumulada, devuelve la probabilidad de que esa evidencia ya sea suficiente para responder.

Los umbrales de parada se fijaron sobre 660 preguntas de desarrollo, cada una buscada en la web en vivo durante tres rondas, seleccionando el punto en el que el numero medio de busquedas es 1.6 (temperatura 1, escala propia del modelo sin recalibracion). Los umbrales publicados son 0.0407 (logit -3.159) para `torenia-4b-Q8_0.gguf` y 0.0404 (logit -3.166) para `torenia-4b-BF16.gguf`. El archivo Q8_0 se calculo con la aritmetica de `llama-quantize` de llama.cpp a partir de los pesos BF16 promediados.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Decision de parada en agentes de busqueda: devuelve la probabilidad de que la evidencia recopilada responda ya a la pregunta.
- Salida calibrada utilizable como umbral (probabilidad o logit) para controlar el bucle de busqueda.
- Integracion con llama.cpp mediante el endpoint de decision `/v1/systemone`.
- Soporte de conversacion (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad multilingue limitada al japones.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, tool calling general ni modo de razonamiento extendido.

## Casos de uso

- Control de bucles en agentes de busqueda web: el modelo se consulta tras cada ronda de recuperacion para decidir si detener la busqueda cuando la probabilidad supera el umbral calibrado, reduciendo consultas y latencia.
- Optimizacion de coste en pipelines RAG: al fijar un umbral que produce una media de 1.6 busquedas por pregunta, se limita el numero de llamadas a APIs de busqueda y de generacion.
- Sistemas de preguntas y respuestas en japones: como componente de decision dentro de un pipeline que recupera evidencia y decide cuando es suficiente antes de generar la respuesta final.
- Orquestacion de agentes multi-paso: actuar como arbitro entre rondas de recuperacion en flujos donde el agente debe saber cuando dejar de acumular contexto.
- Despliegue en local o en servidores modestos: al estar en GGUF y ejecutarse con llama.cpp, puede correr en CPU o GPU consumer sin infraestructura de gran escala.
- Evaluacion y ajuste de politicas de busqueda: usar el modelo para comparar estrategias de recuperacion midiendo cuantas busquedas necesita cada una para alcanzar el umbral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 4.841.450.496 parametros, Q8_0 ocupa aproximadamente 5 GB en pesos y BF16 aproximadamente 9.7 GB, mas overhead de contexto y KV cache.
- GPU recomendadas: no especificadas; por tamano, cabe en GPUs consumer con 8-16 GB de VRAM en Q8_0 (por ejemplo RTX 4070, 4080, 4090) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU consumer: si, en Q8_0 con 8 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`), con el endpoint de decision `/v1/systemone`. El ejemplo del autor usa `-c 8192 --parallel 1 --flash-attn on --no-context-shift`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (modelos de decision para agentes de busqueda) en la informacion proporcionada. Como referencia de tamano, un modelo denso de ~4.8 B parametros en GGUF Q8_0 (~5 GB) es comparable en requisitos de despliegue a otros modelos de ~4-5 B en llama.cpp, pero no se dispone de datos de rendimiento para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| torenia-4B-GGUF | 4.841.450.496 | no disponible | Apache-2.0 | GGUF (Q8_0, BF16) | Modelo de decision para busqueda en japones |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especializado exclusivamente en japones; no se documenta soporte para otros idiomas.
- Es un modelo de decision, no un generador generalista: no debe esperarse generacion de texto libre ni capacidades de codigo o matematicas.
- Los umbrales de parada (0.0407 y 0.0404) se calibraron sobre 660 preguntas de desarrollo con busqueda web en vivo; el autor advierte de que deben fijarse y comprobarse en la propia busqueda del usuario.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un modelo de decision, el riesgo se traslada a decisiones de parada erroneas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base.
- La model card del modelo base contiene la evaluacion, los datos de entrenamiento y las limitaciones completas; esta ficha no dispone de esos detalles.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/tkhshtsh0917/torenia-4B-GGUF
- Modelo base: https://huggingface.co/tkhshtsh0917/torenia-4B
- Codigo, build de llama.cpp y peticion de ejemplo: https://github.com/tkhshtsh0917/torenia
