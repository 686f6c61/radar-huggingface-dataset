# SaadAbs/Toubkal-1

## Resumen

Toubkal-1 (v0.2-Rushd) es un modelo de lenguaje conversacional de 7.615 millones de parametros desarrollado por SaadAbs, un ajuste fino del conocido Qwen2.5-7B-Instruct. Su proposito es cubrir un hueco poco atendido en el ecosistema open source: la generacion de texto natural en dariya marroqui (codigo ISO `ary`), el dialecto arabe oral de Marruecos, junto con capacidades de code-switching trilingue entre dariya, frances, ingles y arabe estandar moderno.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) y se ha entrenado mediante QLoRA con enmascaramiento de perdida solo en el turno del asistente, fusionando despues los pesos en BF16. Esta disenado tanto para conversacion directa como para servir de base a ajustes posteriores en aplicaciones locales marroquies: atencion al cliente, tutoria educativa, orientacion administrativa o backends de asistentes de voz.

Su relevancia actual radica en que la mayoria de modelos multilingues tratan el arabe como un bloque unico y rinden mal en dialectos. Toubkal-1 preserva las capacidades de razonamiento y matematicas del modelo base mientras anade fluidez dialectal, aunque con un alcance limitado por su volumen de datos de ajuste (unas 30.000 muestras) y por la variacion regional interna del propio dialecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct, no confirmada) |
| Tipos de cuantizacion | no publicados en el repo; la model card menciona GGUF, AWQ y EXL2 como opciones de cuantizacion posteriores |
| Idiomas soportados | Dariya marroqui (`ary`), arabe (`ar`), frances (`fr`), ingles (`en`) |
| Licencia | Apache 2.0 (heredada de Qwen2.5-7B-Instruct) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal de la familia Qwen2, con 7.615 millones de parametros en precision BF16. No emplea mezcla de expertos ni arquitecturas hibridas: es un modelo denso convencional. El ajuste se realizo con QLoRA sobre el modelo base Qwen2.5-7B-Instruct, aplicando enmascaramiento de perdida solo sobre los turnos del asistente (assistant-only loss masking), y posteriormente se fusionaron los adaptadores en los pesos completos en BF16.

El conjunto de entrenamiento es una mezcla hibrida en formato ChatML de aproximadamente 30.000 muestras, curada y deduplicada. Incluye datos de razonamiento encadenado en dariya de MBZUAI-Paris (Darija-SFT-Mixture), el corpus Lyte/Moroccan-Darija-Instruct-573K, prompts trilingues con code-switching de oumayma03 y ejemplos de matematicas de openai/gsm8k. La model card no detalla el numero total de tokens vistos ni si hubo fases de RLHF o DPO; el entrenamiento descrito es exclusivamente SFT. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en dariya marroqui, tanto en escritura arabe como en arabizi (dariya en caracteres latinos con numerales).
- Code-switching trilingue: responde y alterna entre dariya, frances, ingles y arabe estandar moderno dentro de una misma conversacion.
- Razonamiento paso a paso y matematicas basicas en contextos multilingues, reforzado con datos de GSM8K.
- Conocimiento de cultura, vida cotidiana, expresiones idiomaticas y contexto local marroqui.
- Formato de chat ChatML de Qwen (`<|im_start|>...<|im_end|>`), compatible con la plantilla de chat de transformers.
- Ajuste adicional posible mediante SFT, DPO o GRPO para dominios especificos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente para el mercado marroqui: el modelo puede gestionar conversaciones multi-turno en dariya y cambiar a frances o arabe cuando el cliente lo haga, lo que encaja con la realidad linguistica de las empresas marroquies.
- Tutoria educativa: explicaciones paso a paso de conceptos de matematicas y logica en dariya, apoyandose en los datos de GSM8K del entrenamiento, para estudiantes que aprenden en dialecto antes que en arabe estandar.
- Orientacion administrativa local: respuestas sobre tramites y vida cotidiana en Marruecos, siempre que se combine con RAG sobre fuentes oficiales para evitar errores factuales.
- Backend de asistentes de voz: al ser un modelo de 7.6B, puede cuantizarse a GGUF o AWQ y desplegarse en infraestructura local con latencia aceptable para pipelines de voz a texto y texto a voz.
- Base para ajuste fino de dominio: punto de partida para SFT o DPO en sectores como banca, seguros o telco en Marruecos, aprovechando que ya domina el registro dialectal.
- Generacion de contenido y traduccion dialectal: redaccion de mensajes de marketing o soporte en dariya y arabizi, o adaptacion de material en arabe estandar o frances al dialecto.
- Investigacion en PLN dialectal: modelo de referencia para experimentos de code-switching y evaluacion de dialectos arabes magrebies.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 16 GB solo para pesos, mas memoria para cache KV y activaciones; en la practica se recomiendan 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 9-10 GB de pesos; en 4 bits (GGUF Q4), alrededor de 5 GB de pesos.
- GPU recomendadas: A100 40/80 GB o H100 para servicio en BF16 con concurrencia; RTX 4090 (24 GB) para BF16 en una sola tarjeta; RTX 3090, 4080 o 4070 Ti para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: si, en cuantizacion de 4 u 8 bits cabe en tarjetas de 8-12 GB, con contexto reducido.
- Opciones de despliegue: transformers (con `device_map="auto"`), vLLM, llama.cpp y Ollama tras convertir a GGUF, y frameworks de cuantizacion AWQ o EXL2.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Toubkal-1 (v0.2-Rushd) | 7.615 M | no disponible | Dariya, arabe, frances, ingles | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7.615 M | no disponible en esta ficha | Multilingue amplio (sin dariya especifica) | Apache 2.0 | Hugging Face |
| Modelos dialectales arabes de 7B (p. ej. variantes de Jais o ajustes dariya de la comunidad) | ~7B | no disponible | Arabe y variantes dialectales | variable | Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible: no se han publicado benchmarks de Toubkal-1, por lo que la unica comparacion fiable es estructural (mismo tamano y licencia que el modelo base, con especializacion dialectal anadida).

## Limitaciones y advertencias

- Alucinaciones: como modelo de 7.6B, puede generar afirmaciones, fechas o detalles locales verosimiles pero falsos; la model card recomienda RAG y verificacion humana en usos criticos.
- Variacion regional: la dariya varia entre Casablanca/Rabat, Marrakech, Tanger/Tetuan, Fez/Meknes, el Oriental y el Souss, con influencias amaziges; el modelo tiende a reflejar el dialecto urbano central de los datos de entrenamiento.
- Asimetria de escritura: el arabizi se comprende, pero la dariya en escritura arabe produce gramatica y vocabulario mas consistentes.
- Sesgos heredados: pueden aparecer sesgos sociales, culturales o linguisticos del modelo base Qwen2.5-7B-Instruct y de los datasets open source utilizados.
- Uso fuera de alcance: no debe usarse como fuente autoritativa en decisiones medicas, legales o financieras, ni en sistemas automatizados criticos para la exactitud factual sin verificacion.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de ajuste y del modelo base por si imponen restricciones adicionales.
- Advertencia de produccion: la model card recomienda moderacion de contenido, divulgacion clara de que se trata de una IA y RAG cuando se requiera fundamento factual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SaadAbs/Toubkal-1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset MBZUAI-Paris/Darija-SFT-Mixture: https://huggingface.co/datasets/MBZUAI-Paris/Darija-SFT-Mixture
- Dataset Lyte/Moroccan-Darija-Instruct-573K: https://huggingface.co/datasets/Lyte/Moroccan-Darija-Instruct-573K
- Dataset oumayma03/adaption-moroccan-darija-prompts-trilingual-codeswitch-chat-augmented: https://huggingface.co/datasets/oumayma03/adaption-moroccan-darija-prompts-trilingual-codeswitch-chat-augmented
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Paper referenciado en los tags (arXiv:1910.09700): https://arxiv.org/abs/1910.09700
