# shoumenchougou/RWKV7-G1n-13.3B-GGUF

## Resumen

RWKV7-G1n-13.3B-GGUF es un checkpoint cuantizado en formato GGUF del modelo base RWKV-7 "Goose" (revision G1n) de 13.300 millones de parametros, desarrollado por el proyecto RWKV (BlinkDL) y empaquetado por el usuario shoumenchougou para inferencia local con Ollama y llama.cpp. RWKV-7 es un modelo de lenguaje causal sin atencion (attention-free), de tipo recurrente, que sustituye la cache KV de crecimiento lineal por un estado recurrente de tamano constante, con coste de inferencia constante por token generado y entrenamiento paralelizable.

El modelo base esta disenado para generacion de texto y conversacion multilingue (12 idiomas declarados: en, zh, fr, es, de, pt, ru, it, ja, ko, vi y ar) y se publica bajo licencia Apache 2.0. La revision G1n admite una longitud de contexto de 65.536 tokens segun la nomenclatura del fichero fuente (`ctx65536`). Es relevante ahora porque permite ejecutar un modelo de 13.3B en hardware de consumo con un consumo de memoria que no crece con la longitud de la conversacion, algo especialmente util para agentes y chats de contexto largo en local.

Conviene subrayar que se trata de un modelo base, no de un asistente alineado por instrucciones: el repositorio incluye una plantilla conversacional ("Go Bot") y un `Modelfile.ollama`, pero el autor advierte de que el modelo puede no seguir instrucciones de forma consistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 "Goose": transformer recurrente sin atencion (causal LM recurrente) |
| Parametros totales | 13.270.822.912 (13,3B) |
| Parametros activos | no disponible (no es MoE; todos los parametros participan en cada token) |
| Longitud de contexto | 65.536 tokens (segun el checkpoint fuente `ctx65536`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 y FP16 (fichero `ctx65536-FP16`) |
| Idiomas soportados | en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama); el checkpoint original es `.pth` |

Tamano de los ficheros GGUF disponibles:

| Fichero | Tamano |
|---|---|
| `rwkv7-g1n-13.3b-Q4_K_M.gguf` | 7,81 GiB |
| `rwkv7-g1n-13.3b-Q5_K_M.gguf` | 9,31 GiB |
| `rwkv7-g1n-13.3b-Q6_K.gguf` | 10,83 GiB |
| `rwkv7-g1n-13.3b-Q8_0.gguf` | 13,72 GiB |
| `rwkv7-g1n-13.3b-20261212-ctx65536-FP16.gguf` | 24,91 GiB |

El repositorio ocupa 79,9 GB en total. Los ficheros Q4_K_M actualizados emplean calibracion activation-aware de RWKV-7 (33 secuencias, 24.576 posiciones) con embeddings de tokens en Q6_K, y la cabeza de salida coincide en precision con el cuerpo. Se publican hashes SHA-256 para verificacion de integridad de cada fichero.

## Arquitectura y entrenamiento

RWKV-7 (denominado "Goose") es una arquitectura de lenguaje causal recurrente sin mecanismo de atencion. En lugar de mantener una cache KV cuyo tamano crece con la secuencia, el modelo mantiene un estado recurrente de tamano fijo, lo que implica un coste de computo constante por token generado y un uso de memoria de estado independiente de la longitud del contexto, mientras que el entrenamiento sigue siendo paralelizable. La propiedad de estado fijo se refiere unicamente al estado de secuencia de la arquitectura: el consumo total de memoria depende ademas de los pesos seleccionados, el runtime, la configuracion de contexto, el tamano de batch y el backend de hardware.

El checkpoint G1n corresponde a la revision `rwkv7-g1n-13.3b-20261212-ctx65536.pth` del modelo base `BlinkDL/rwkv7-g1` (26.540.868.485 bytes, SHA-256 `aab1ad19be89e53f8a68d2ebfa7bdb3e579372b0f4f48b5ceb346bda18b565ed`). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo se distribuye como modelo base y no como modelo alineado por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en modo causal LM.
- Conversacion multilingue mediante la plantilla "Go Bot" incluida en el `Modelfile.ollama`, con soporte declarado para 12 idiomas.
- Contexto de hasta 65.536 tokens con estado recurrente de tamano constante, lo que permite conversaciones y documentos largos sin crecimiento de la cache KV.
- Inferencia local en Ollama (version 0.33.2 o superior, con soporte RWKV-7) y llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Modos de razonamiento ("thinking modes") mencionados en la model card, aunque la propia card indica que deben verificarse en los artefactos G1n reales antes de su publicacion.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni codigo especializado en la informacion disponible.

## Casos de uso

- Chat local de contexto largo: el estado recurrente constante permite mantener conversaciones de hasta 65.536 tokens en un portatil con GPU de consumo, sin que el consumo de memoria crezca con el historial.
- Asistentes multilingues en produccion: con 12 idiomas declarados, puede atender consultas en espanol, frances, aleman, chino, japones o arabe desde una unica instancia desplegada con Ollama.
- Generacion de texto y redaccion asistida en local: util para entornos con requisitos de privacidad donde no se pueden enviar datos a APIs externas, gracias a la licencia Apache 2.0 y al despliegue con llama.cpp.
- Procesamiento de documentos largos: la ventana de 65.536 tokens y el coste constante por token facilitan resumir o analizar contratos, informes o articulos extensos sin troceado agresivo.
- Prototipado e investigacion en arquitecturas recurrentes: el modelo sirve como referencia reproducible para comparar RWKV-7 frente a transformers con atencion en tareas de perplejidad y generacion.
- Integracion en pipelines de inferencia con llama.cpp: al ser GGUF, se puede incrustar en servicios propios que ya usan el runtime de llama.cpp, con verificacion de integridad por SHA-256.
- Despliegue en entornos con memoria limitada: la cuantizacion Q4_K_M (7,81 GiB) permite ejecutar un 13.3B en GPUs de 8-12 GB de VRAM, algo dificil con modelos de atencion de tamano similar y contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar estado ni overhead del runtime): ~7,81 GiB en Q4_K_M, ~9,31 GiB en Q5_K_M, ~10,83 GiB en Q6_K, ~13,72 GiB en Q8_0 y ~24,91 GiB en FP16. El consumo total de RAM/VRAM depende ademas del backend, el contexto configurado y el batch.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de pesos, Q4_K_M cabe en GPUs de consumo de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080) y las cuantizaciones mayores requieren 12-16 GB o mas; FP16 requiere GPUs de 24 GB o superiores (RTX 3090/4090, A100, H100).
- Cabe en GPU de consumo: si, en Q4_K_M y Q5_K_M con GPUs de 8-12 GB; Q6_K y Q8_0 en GPUs de 12-16 GB.
- Opciones de despliegue: Ollama 0.33.2 o superior (con soporte RWKV-7, usando el `Modelfile.ollama` incluido) y llama.cpp. El modelo original `.pth` se distribuye para el runtime RWKV.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La arquitectura garantiza coste de computo constante por token generado, pero no se publican cifras concretas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de este checkpoint ni de modelos comparables de la misma categoria (recurrentes sin atencion de ~13B). La comparativa se limita a caracteristicas estructurales conocidas:

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Formato |
|---|---|---|---|---|---|
| RWKV7-G1n-13.3B-GGUF | 13,3B | 65.536 | Recurrente sin atencion (RWKV-7) | Apache 2.0 | GGUF |
| Modelos transformer de ~13B con atencion | ~13B | variable | Transformer con atencion | variable | safetensors/GGUF |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Es un modelo base, no un asistente alineado por instrucciones: la plantilla conversacional incluida no garantiza que siga instrucciones de forma consistente.
- No se han publicado benchmarks en la informacion disponible, por lo que el rendimiento real en tareas concretas (razonamiento, codigo, matematicas) es desconocido.
- Riesgo de alucinacion no cuantificado; al ser un modelo base, la probabilidad de generar contenido incorrecto o incoherente es mayor que en modelos ajustados.
- Los modos de razonamiento ("thinking modes") mencionados en la model card no estan verificados en los artefactos G1n segun la propia card.
- La propiedad de estado recurrente constante no implica que el uso total de memoria sea constante: depende de pesos, runtime, contexto, batch y backend.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base no incluye garantias de seguridad ni filtros de contenido.
- Los ficheros GGUF deben verificarse con SHA-256 antes de su uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shoumenchougou/RWKV7-G1n-13.3B-GGUF
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoint fuente: https://huggingface.co/BlinkDL/rwkv7-g1/blob/36d2dce8510621c13f104f08ac4cb4e881c63d03/rwkv7-g1n-13.3b-20261212-ctx65536.pth
- Paper RWKV-7: https://arxiv.org/abs/2503.14456v2
- Repositorio GitHub RWKV-LM: https://github.com/BlinkDL/RWKV-LM
- Sitio web RWKV: https://www.rwkv.com/
- Documentacion de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
