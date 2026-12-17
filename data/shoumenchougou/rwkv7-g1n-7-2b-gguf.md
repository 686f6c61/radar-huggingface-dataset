# shoumenchougou/RWKV7-G1n-7.2B-GGUF

## Resumen

RWKV7-G1n-7.2B-GGUF es la version cuantizada en formato GGUF del modelo base RWKV-7 G1n de 7.2 mil millones de parametros, publicado por el usuario shoumenchougou a partir del checkpoint original de BlinkDL. RWKV-7, conocido como "Goose", es un modelo de lenguaje causal sin atencion (attention-free) basado en una arquitectura recurrente que mantiene un estado de tamano constante en lugar de una cache KV que crece con la secuencia. Esto le permite un coste de inferencia por token constante y un uso de memoria predecible independientemente de la longitud del contexto.

El modelo esta disenado para inferencia local mediante Ollama y llama.cpp, con cuantizaciones que van desde Q4_K_M (4,20 GiB) hasta FP16 (13,48 GiB), lo que lo hace desplegable en GPUs de consumo. Soporta 12 idiomas (entre ellos espanol, ingles, chino, frances, aleman, portugues, ruso, italiano, japones, coreano, vietnamita y arabe) y se distribuye bajo licencia Apache 2.0. Es relevante porque ofrece una alternativa a los transformers clasicos con menor huella de memoria en contextos largos (hasta 65.536 tokens segun la configuracion de Ollama incluida).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente, sin atencion, causal LM) |
| Parametros totales | 7.200.194.560 (7,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (configuracion incluida en Modelfile.ollama) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, FP16 |
| Idiomas soportados | en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

RWKV-7 ("Goose") es un modelo de lenguaje causal recurrente que prescinde del mecanismo de atencion tradicional. En lugar de mantener una cache KV cuyo tamano crece linealmente con la longitud de la secuencia, utiliza un estado recurrente de tamano constante. Esto implica que el coste computacional por token generado es constante y que la memoria dedicada al estado de secuencia no aumenta con el contexto, aunque el consumo total de memoria sigue dependiendo de los pesos, el runtime, la configuracion de contexto, el batch y el backend hardware.

El checkpoint G1n corresponde a una revision concreta del modelo base de BlinkDL (el archivo original es un .pth de 14.400.007.869 bytes con contexto de 65.536 tokens). Las cuantizaciones actualizadas Q4_K_M emplean calibracion activation-aware de RWKV-7 con 33 secuencias y 24.576 posiciones, con embeddings de tokens en Q6_K y la cabeza de salida a la misma precision que el cuerpo. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en 12 idiomas, incluido espanol.
- Modelo base (no alineado para instrucciones): puede no seguir instrucciones de forma consistente.
- Interfaz conversacional mediante plantilla "Go Bot" incluida en el Modelfile de Ollama.
- Inferencia con estado recurrente de tamano constante, adecuada para secuencias largas.
- Compatible con llama.cpp y Ollama (version 0.33.2 o superior con soporte RWKV-7).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de texto local en equipos de consumo: el modelo cabe en GPUs con 6-8 GB de VRAM en cuantizacion Q4_K_M (4,20 GiB), lo que permite ejecutar un LM de 7,2B en portatiles o estaciones sin GPU dedicada de gama alta.
- Procesamiento de documentos largos: con 65.536 tokens de contexto y estado recurrente constante, es adecuado para resumir o continuar textos extensos sin el crecimiento de memoria de una cache KV tradicional.
- Prototipado de asistentes conversacionales multilingues: la plantilla "Go Bot" y el soporte de 12 idiomas permiten montar un chatbot basico via Ollama para pruebas internas, asumiendo que es un modelo base y requiere ajuste para seguir instrucciones.
- Investigacion sobre arquitecturas recurrentes: util para comparar el rendimiento de RWKV-7 frente a transformers de tamano similar en tareas de generacion y para estudiar el comportamiento del estado recurrente en secuencias largas.
- Generacion de texto en entornos con memoria limitada: el estado de tamano fijo simplifica el dimensionamiento de recursos frente a modelos con cache KV creciente.
- Despliegue en pipelines de texto por lotes: la integracion con llama.cpp permite ejecutar generacion offline en servidores sin necesidad de frameworks de inferencia complejos.
- Evaluacion de cuantizaciones: el repositorio ofrece cinco niveles (Q4_K_M a FP16) con hashes SHA-256, util para medir el impacto de la precision en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q4_K_M ~4,20 GiB; Q5_K_M ~5,02 GiB; Q6_K ~5,81 GiB; Q8_0 ~7,39 GiB; FP16 ~13,48 GiB. El consumo total de RAM/VRAM depende ademas del runtime, la configuracion de contexto, el batch y el backend.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano de pesos, Q4_K_M es viable en GPUs de consumo con 6-8 GB de VRAM; Q8_0 y FP16 requieren GPUs de 8-16 GB o superiores.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M a Q6_K en GPUs con 6-8 GB o mas de VRAM.
- Opciones de despliegue: Ollama (0.33.2 o superior con soporte RWKV-7) y llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables para establecer una comparativa cuantitativa. Como referencia estructural, RWKV7-G1n-7.2B se diferencia de transformers de ~7B (como las familias Llama o Mistral) por su arquitectura recurrente sin cache KV, con estado de secuencia constante a cambio de un mecanismo de atencion; la comparacion de calidad no puede realizarse sin benchmarks publicados.

## Limitaciones y advertencias

- Es un modelo base, no un asistente alineado para instrucciones: puede no seguir instrucciones de forma consistente aunque se use la plantilla conversacional.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan medidas de mitigacion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La propiedad de estado constante describe el estado de secuencia; el uso total de memoria sigue dependiendo de pesos, runtime, contexto, batch y hardware.
- El tamano de archivo no garantiza el uso total de RAM o VRAM.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de la licencia (atribucion y aviso de cambios).
- Requiere Ollama 0.33.2 o superior para el soporte de RWKV-7; versiones anteriores no son compatibles.
- La importacion y generacion deben verificarse en los artefactos G1n reales antes de su uso en produccion, segun indica la propia model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shoumenchougou/RWKV7-G1n-7.2B-GGUF
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoint original (G1n 7.2B, contexto 65.536): https://huggingface.co/BlinkDL/rwkv7-g1/blob/e2703625592aac50693ba6fa95d07f03f6ae067d/rwkv7-g1n-7.2b-20261212-ctx65536.pth
- Web de RWKV: https://www.rwkv.com/
- Repositorio GitHub RWKV-LM: https://github.com/BlinkDL/RWKV-LM
- Paper RWKV-7: https://arxiv.org/abs/2503.14456v2
- Documentacion de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
