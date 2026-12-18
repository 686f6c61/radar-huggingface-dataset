# shardiolabs/gpt-oss-20b-MXFP4-FP8

## Resumen

`shardiolabs/gpt-oss-20b-MXFP4-FP8` es una conversión cuantizada del modelo `openai/gpt-oss-20b` (revisión `6cee5e81ee83917806bbde320786a8fb61efebee`), publicada por shardiolabs bajo el paraguas de su proyecto Keystone. Mantiene los expertos originales en MXFP4 (grupo 32 con escalas E8M0), convierte las 96 matrices de atención Q/K/V/O a FP8 E4M3 con escalas multiplicativas FP32 por canal de salida, y conserva en BF16 la cabeza de salida, el embedding de entrada, los routers, las normas y los sesgos. El resultado es un checkpoint de 13,2 GB con 11.359.608.384 parámetros de pesos completos según metadatos del Hub.

La relevancia de esta conversión es de ingeniería de inferencia: reduce el payload de tensores de 13.761.264.768 a 13.125.022.848 bytes y la lectura estimada de pesos por token en batch uno de 3,708 a 3,072 GB/token (un 17,2 % menos), sin alterar los expertos ni los sesgos. El autor reporta mejoras medidas frente al checkpoint original de OpenAI en el mismo entorno vLLM 0.32.0 sobre una NVIDIA GB10: 57,77 tokens/s en un stream frente a 45,81, y 196,71 tokens/s agregados en ocho streams frente a 184,07.

El modelo base es un transformer con mezcla de expertos (MoE) orientado a generación de texto, razonamiento y uso de herramientas. Esta ficha describe la conversión de shardiolabs; los datos de arquitectura y entrenamiento que no aparecen en la información disponible se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); expertos en MXFP4, atención en FP8 E4M3, cabeza y routers en BF16 |
| Parametros totales | 11.359.608.384 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuración de servicio medida por el autor) |
| Tipos de cuantizacion | MXFP4 (expertos, grupo 32, escalas E8M0), FP8 E4M3 (atención Q/K/V/O con escalas FP32 por canal de salida y cuantización dinámica por token en runtime), BF16 (cabeza de salida, embedding, routers, normas y sesgos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería vllm; 13,2 GB de repositorio) |

## Arquitectura y entrenamiento

El checkpoint deriva de `openai/gpt-oss-20b`, un modelo MoE con expertos almacenados en MXFP4 y cabecera de salida y embedding sin atar (*untied*) en BF16. La conversión de shardiolabs no reentrena ni modifica los pesos de los expertos: los 144 tensores de pesos empaquetados, escalas y sesgos de expertos se reconstruyen byte a byte idénticos, y los 96 pares de peso y escala de atención coinciden con la regla de conversión declarada. El resto de tensores queda sin cambios. La auditoría completa cubre 459 tensores de origen y 5.019 candidatos.

La innovación técnica está en el formato: serialización Quark reversible por experto, atención en FP8 E4M3 con escalas multiplicativas FP32 por canal de salida y cuantización dinámica por token en tiempo de ejecución, y una cabeza de salida que permanece en BF16 porque la implementación instalada de GPT-OSS en vLLM no propaga la configuración de cuantización a la cabeza. No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato chat, con esfuerzo de razonamiento configurable (el autor mide con *reasoning effort* bajo).
- Razonamiento matemático: 237/250 en GSM8K en la evaluación del autor con tope de 8.192 tokens totales.
- Uso de herramientas (*tool calling*): 30/30 en la batería de herramientas del autor.
- Recuperación en contexto largo: 48/48 observaciones correctas en documentos de 32k, 64k, 96k y 111k tokens, con los tres códigos presentes y en orden exacto.
- Decodificación en contextos de hasta 131.072 tokens con caché KV en FP8 E4M3.
- Capacidades multilingües: no disponible.
- Modo de visión, audio u otras modalidades: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo sostiene conversaciones multi-turno con hasta 131.072 tokens de contexto y caché KV en FP8, lo que permite arrastrar historial e información de cuenta sin recortes agresivos.
- Generación de código asistida: con soporte de *tool calling* verificado (30/30) puede integrarse en pipelines que invocan linters, compiladores o APIs de repositorio dentro del bucle de agente.
- Razonamiento matemático en producción: el rendimiento de 237/250 en GSM8K con tope de 8.192 tokens lo hace apto para cálculo supervisado y verificación de resultados numéricos en flujos internos.
- Análisis de documentos largos y recuperación: las pruebas de recuperación a 32k-111k tokens con 48/48 aciertos lo sitúan como candidato para extracción de datos de contratos, informes o expedientes de más de 100.000 tokens.
- Despliegue en hardware de gama workstation: la reducción de lectura de pesos por token (3,072 GB/token estimados en batch uno) permite servir el modelo en una única GPU GB10 con vLLM 0.32.0 y sin *drafter*.
- Servicio de alto rendimiento en ocho streams concurrentes: 196,71 tokens/s agregados medidos en una GB10 lo hacen viable para backends de chat con varias sesiones simultáneas.
- Evaluación comparativa de cuantizaciones: el checkpoint sirve como referencia reproducible para medir el impacto de FP8 en atención frente a BF16 y MXFP4 puro en el mismo motor.

## Benchmarks y rendimiento

Mediciones del autor sobre una NVIDIA GB10, TP1, contexto de 131.072 tokens, KV en FP8 E4M3, LMCache desactivado, temperatura cero y esfuerzo de razonamiento bajo. Velocidad con ocho prompts fijos de chat y código, un calentamiento y tres rondas medidas, tope de 512 tokens de finalización incluyendo razonamiento.

| Checkpoint y configuración | 1 stream (tokens/s) | 8 streams agregado (tokens/s) | TTFT 24k, 1 / 4 streams (s) | GSM8K | Tools |
|---|---:|---:|---|---:|---:|
| Este checkpoint, vLLM 0.32.0, sin drafter | 57,77 | 196,71 | 3,543 / 9,601 | 237/250 | 30/30 |
| OpenAI, mismo vLLM 0.32.0 | 45,81 | 184,07 | 3,760 / 10,141 | 236/250 | 30/30 |
| OpenAI en SGLang 0.5.22, sin drafter | 44,85 | 178,67 | 3,180 / 12,236 | 232/250 | 30/30 |
| LMSYS gpt-oss-20b-bf16, mismo vLLM | 28,22 | 70,14 | no medido | 237/250 | 30/30 |
| ggml-org MXFP4/Q8_0, llama.cpp b12242 | 76,16 | 145,87 | 6,092 / 18,688 | 237/250, un tope alcanzado | 30/30 |

Decodificación en contexto largo (un stream, tres rondas por documento, tope de 512 tokens, sin caché de prefijo en vLLM):

| Tokens de entrada exactos | Este checkpoint (tokens/s) | OpenAI, mismo vLLM | Referencia |
|---:|---:|---:|---:|
| 8.000 | 56,35 | 44,85 | 43,67 |
| 32.000 | 52,23 | 42,18 | 40,32 |
| 64.000 | 47,57 | 39,17 | 36,71 |
| 110.000 | 42,54 | 35,50 | 32,48 |

El autor señala que este checkpoint es un 26,1 % más rápido en un stream y un 6,9 % en ocho que el de OpenAI con la misma configuración de vLLM, y que llama.cpp lidera la decodificación en un stream pero con un tope de GSM8K repetido por espacios Unicode, por lo que no es una pasada limpia de revisión de salida.

## Requisitos de hardware

- VRAM estimada de pesos: el repositorio ocupa 13,2 GB en disco; el payload de tensores es de 13.125.022.848 bytes. La lectura estimada de pesos por token en batch uno es de 3,072 GB/token, excluyendo tráfico de KV, activaciones, espacio de trabajo y reutilización de caché.
- GPU recomendadas: NVIDIA GB10 es la plataforma en la que el autor ha cualificado el layout con vLLM 0.32.0. No hay datos publicados para A100, H100 u otras GPU en la información disponible.
- GPU de consumo: no disponible. No se han publicado mediciones en RTX 4090 ni en tarjetas consumer.
- Opciones de despliegue: vLLM 0.32.0 (librería declarada del repositorio) con caché KV en FP8 E4M3; también existe una variante ggml-org MXFP4/Q8_0 para llama.cpp b12242, aunque corresponde a otro checkpoint.
- Latencia y throughput: 57,77 tokens/s en un stream y 196,71 tokens/s agregados en ocho streams sobre una GB10; TTFT de 3,543 s en un stream y 9,601 s en cuatro streams con 24k tokens de entrada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido (GB10, vLLM 0.32.0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shardiolabs/gpt-oss-20b-MXFP4-FP8 | 11.359.608.384 | 131.072 | 57,77 tok/s (1 stream), 196,71 tok/s (8 streams), GSM8K 237/250 | Apache 2.0 | Hugging Face, vllm |
| openai/gpt-oss-20b | no disponible en metadatos de esta ficha | 131.072 | 45,81 tok/s (1 stream), 184,07 tok/s (8 streams), GSM8K 236/250 | Apache 2.0 | Hugging Face |
| lmsys/gpt-oss-20b-bf16 | no disponible | no disponible | 28,22 tok/s (1 stream), 70,14 tok/s (8 streams), GSM8K 237/250 | no disponible | Hugging Face |
| shanjiaz/gpt-oss-20b-nvfp4-modelopt | no disponible | no disponible | Falla en carga con vLLM 0.32.0 (`KeyError: layers.0.mlp.experts.w2_bias`) | no disponible | Hugging Face |
| mmangkad/gpt-oss-20b-nvfp4 | no disponible | no disponible | Mismo fallo de carga por sesgo de experto | no disponible | Hugging Face |
| RedHatAI/gpt-oss-20b | no disponible | no disponible | Sin benchmark duplicado; shards idénticos byte a byte a OpenAI | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cabeza de salida permanece en BF16 porque la implementación instalada de GPT-OSS en vLLM no propaga la configuración de cuantización a la cabeza; no existe una declaración solo de checkpoint que habilite una cabeza FP8 en esa implementación.
- La ganancia de velocidad frente al checkpoint de OpenAI combina motor y checkpoint: la comparación no aísla el efecto de la cuantización de atención.
- El rendimiento en GSM8K (237/250 frente a 236/250) no establece una ventaja de precisión; el propio autor lo advierte.
- Las mediciones se han hecho en una única GB10 con TP1; no hay datos de escalado a múltiples GPU ni de otras arquitecturas.
- Los checkpoints NVFP4 comparados (shanjiaz y mmangkad) fallan en carga con vLLM 0.32.0 por un fallo del cargador de sesgos de experto, no porque sus archivos omitan los sesgos.
- El checkpoint llama.cpp MXFP4/Q8_0 alcanzó un tope de GSM8K repetido por espacios Unicode, por lo que su resultado no es una pasada limpia de revisión de salida.
- No hay información disponible sobre sesgos conocidos, riesgo de alucinación específico, idiomas soportados ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- La cuantización dinámica por token en FP8 para la entrada de atención introduce una fuente de variabilidad numérica que debe validarse en producción antes de sustituir el checkpoint BF16.

## Enlaces

- Hugging Face: https://huggingface.co/shardiolabs/gpt-oss-20b-MXFP4-FP8
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Auditoría del checkpoint: https://github.com/shardiolabs/recipes/blob/main/vllm/gpt-oss-20b-shardiolabs-gb10/convert/checkpoint-audit.json
- Keystone: https://github.com/shardiolabs/keystone
- LMSYS gpt-oss-20b-bf16: https://huggingface.co/lmsys/gpt-oss-20b-bf16
- shanjiaz NVFP4: https://huggingface.co/shanjiaz/gpt-oss-20b-nvfp4-modelopt
- mmangkad NVFP4: https://huggingface.co/mmangkad/gpt-oss-20b-nvfp4
- RedHatAI gpt-oss-20b: https://huggingface.co/RedHatAI/gpt-oss-20b
