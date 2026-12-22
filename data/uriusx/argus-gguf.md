# uriusx/argus-gguf

## Resumen

Argus (GGUF) es un ajuste fino del modelo Qwen3-0.6B de Alibaba, publicado por el usuario uriusx, especializado en leer datos de mercado en vivo de pump.fun (plataforma de memecoins sobre Solana) y responder preguntas sobre ellos reproduciendo con exactitud nombres de monedas, rankings y cifras. El modelo se distribuye únicamente como archivo GGUF cuantizado en Q5_K_M (444 MB), pensado para ejecutarse en el navegador o en local mediante llama.cpp y Ollama.

Tecnicamente es un transformer decoder-only de 0,6 mil millones de parametros (596.049.920 parametros de pesos completos segun los metadatos del Hub) obtenido mediante un LoRA fine-tune (run r2) sobre Qwen3-0.6B, fusionado y cuantizado con llama.cpp b13572. Su relevancia radica en el enfoque: en lugar de un modelo generalista, es un modelo de nicho entrenado para una tarea de extraccion y copia fiel de datos estructurados, con una mejora declarada del 45% al 98% de acierto sobre 304 preguntas de validacion.

El modelo esta disenado para funcionar junto a la aplicacion Argus chat, que le suministra una "data card" con filas de mercado en vivo; no es un asistente general y su utilidad fuera de ese contexto es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa -c 4096) |
| Tipos de cuantizacion | Q5_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Argus parte de Qwen3-0.6B, un transformer decoder-only denso de la familia Qwen3. Sobre el se aplico un ajuste fino con LoRA (run r2), posteriormente fusionado con los pesos base y cuantizado a Q5_K_M mediante llama.cpp b13572. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El autor indica que el entrenamiento se realizo en una unica RTX 4090 en 6,6 minutos (la ejecucion completa duro 46 minutos y costo 0,69 dolares). La innovacion principal no es arquitectonica sino de proposito: el modelo esta entrenado para copiar literalmente nombres de monedas, rankings y cifras de una data card de mercado que le proporciona la aplicacion Argus, priorizando la fidelidad de copia sobre la generacion libre.

## Capacidades

- Generacion de texto conversacional en ingles orientada a preguntas sobre datos de mercado de pump.fun.
- Copia exacta de nombres de monedas, rankings y cifras numericas a partir de la data card suministrada.
- Ejecucion on-device: compatible con llama.cpp, Ollama y despliegue en navegador.
- Formato GGUF con metadatos de compatibilidad con endpoints.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Consulta de mercado en tiempo real en navegador: el modelo responde preguntas sobre monedas de pump.fun a partir de la data card que inyecta la web de Argus, sin necesidad de backend ni GPU dedicada.
- Asistente local de trading de memecoins: integrado via Ollama o llama.cpp, permite consultar rankings y metricas de tokens desde la terminal con latencia baja gracias a su tamano de 0,6B.
- Extraccion fiel de datos estructurados: util como componente de un pipeline que necesita transcribir filas de una tabla de mercado sin errores de cifras, tarea en la que el modelo alcanza un 98% de acierto en la validacion del autor.
- Demo educativa de fine-tuning eficiente: sirve como referencia de un LoRA de bajo coste (0,69 dolares, 46 minutos) sobre un modelo pequeno para una tarea de nicho.
- Prototipado de chatbots verticales: base para experimentar con asistentes especializados en datos financieros o cripto con despliegue en dispositivos sin GPU.
- Filtrado y resumen de listados de tokens: puede responder preguntas concretas ("que moneda ocupa el puesto X", "cual tiene mayor volumen") sobre un conjunto de filas proporcionado en el prompt.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 304 preguntas de validacion con formulaciones no vistas en entrenamiento:

| Modelo | Aciertos |
|---|---|
| Qwen3 0.6B base, Q4_K_M | 138 / 304 (45%) |
| Argus r2, Q5_K_M (este archivo) | 299 / 304 (98%) |
| Argus r2, precision completa | 301 / 304 (99%) |

El autor indica que las comprobaciones de moneda, ranking y numero pasaron en las 304 preguntas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5-1 GB para inferencia con el archivo Q5_K_M de 444 MB, incluyendo overhead de contexto.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer y en moviles/navegador mediante compilaciones de llama.cpp para WebAssembly.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y el propio sitio web de Argus en el navegador.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera inferencia en tiempo real incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Argus r2 (Q5_K_M) | 0,6B | no disponible | 299/304 (98%) | Apache-2.0 | GGUF en Hugging Face |
| Qwen3-0.6B base (Q4_K_M) | 0,6B | no disponible | 138/304 (45%) | Apache-2.0 | Hugging Face, GGUF |
| Qwen3-0.6B base (precision completa) | 0,6B | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de comparativas con otros modelos especializados en datos de mercado cripto en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: solo responde con fiabilidad cuando se le proporciona la data card de mercado de Argus; fuera de ese contexto su comportamiento no esta garantizado.
- Solo ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion en preguntas fuera del dominio de entrenamiento o cuando la data card no contiene la informacion solicitada.
- La validacion (304 preguntas) procede del propio autor; no hay evaluacion independiente.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo hereda las limitaciones y sesgos de Qwen3-0.6B.
- No es apto como asesor financiero: copia datos, no los interpreta ni verifica su exactitud.
- Solo se publica una cuantizacion (Q5_K_M); no hay versiones en otros formatos como safetensors en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/uriusx/argus-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Archivo GGUF: https://huggingface.co/uriusx/argus-gguf/resolve/main/argus-r2-Q5_K_M.gguf
