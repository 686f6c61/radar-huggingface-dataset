# SicariusSicariiStuff/Impish_Nemo_12B

## Resumen

Impish_Nemo_12B es un ajuste fino (fine-tune) del modelo Mistral-Nemo-Instruct-2407 de Mistral AI, desarrollado por el usuario independiente SicariusSicariiStuff y publicado en agosto de 2025. Está orientado específicamente a roleplay, aventuras interactivas y narrativa conversacional, un nicho dentro del ecosistema de modelos abiertos. El autor lo presenta como su mejor trabajo hasta la fecha en esta categoría, con un énfasis explícito en creatividad, personalidad de personaje y capacidad de mantener "presencia" en escenas multi-turno.

El modelo parte de la arquitectura transformer de Mistral Nemo (12B parámetros, licencia Apache 2.0, ventana de contexto de 128k tokens en el modelo base) y se entrena sobre un dataset propietario denominado UBW_Tapestries, descrito por el autor como masivo y con dominios nuevos (fandom de Morrowind, combate, etc.). El resultado es un modelo que el autor sitúa a la altura de modelos mucho mayores en tareas de rol y aventura, aunque reconoce que no está pensado para tareas de asistente general.

Su relevancia actual reside en que demuestra que un modelo de 12B con licencia permisiva y ajuste cuidadoso puede competir en nichos creativos con modelos de 70B, y que sigue habiendo espacio para fine-tunes de autor individual sobre bases "antiguas" pero bien equilibradas. El repo incluye tres character cards (dos de rol y una de aventura) y cuantizaciones listas para usar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral Nemo) |
| Parámetros totales | 12B (aproximado; el campo safetensors del repo indica 414.720, dato inconsistente con el nombre y el tamaño del repo de 24,5 GB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Mistral-Nemo-Instruct-2407) |
| Tipos de cuantización | el autor ofrece cuantizaciones en el repo (sección "quantizations"); formatos concretos no disponibles en la información proporcionada |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también cuantizaciones derivadas, formatos no especificados) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo del Mistral-Nemo-Instruct-2407, un transformer decoder-only de 12B parámetros con atención por ventanas deslizantes y RoPE, diseñado por Mistral AI y NVIDIA. Impish_Nemo_12B conserva la arquitectura y el tokenizador del base, por lo que hereda su ventana de contexto de 128k tokens y su tokenizador multilingüe (aunque el ajuste se ha realizado solo en inglés).

El entrenamiento se realizó sobre el dataset UBW_Tapestries, descrito por el autor como "absolutamente masivo", con una mezcla equilibrada de tipos de datos y dominios nuevos (fandom de Morrowind, combate, narrativa de rol). No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. El autor menciona que el ajuste busca reforzar el "common sense" y la creatividad, y que el modelo resultante tiene muy poco sesgo de longitud de respuesta: ajusta la longitud de sus réplicas según uno a tres ejemplos de diálogo proporcionados. También señala que funciona bien con temperaturas altas (1 o superior), algo poco habitual en modelos ajustados.

## Capacidades

- Generación de texto narrativo y conversacional, con especial énfasis en roleplay y ficción interactiva.
- Interpretación de personajes (character cards): el autor afirma que sigue las tarjetas de personaje con alta fidelidad, incluyendo insinuación, manipulación y dinámicas de conflicto.
- Creatividad y "presencia" en escena: uso de subtexto, iniciativa narrativa y coherencia de personaje a lo largo de conversaciones multi-turno.
- Aventuras interactivas: el repo incluye una character card de aventura, y el modelo está entrenado con datos de ese dominio.
- Ajuste dinámico de longitud de respuesta según ejemplos de diálogo aportados en el contexto.
- Common sense reforzado para su tamaño, según el autor.
- Capacidad de operar con temperaturas altas (1+) sin degradación excesiva, según la model card.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Roleplay conversacional en aplicaciones tipo SillyTavern: el modelo está entrenado específicamente para seguir character cards y mantener personalidad consistente en sesiones largas, gracias a la ventana de 128k tokens heredada del base.
- Aventuras de texto interactivas: el repo incluye una character card de aventura y datos de entrenamiento de ese dominio, lo que permite construir motores de ficción interactiva con progresión narrativa y coherencia de mundo.
- Generación de diálogo para videojuegos narrativos: la capacidad de ajustar longitud y tono con pocos ejemplos permite generar réplicas de personajes con estilos diferenciados sin reentrenar.
- Prototipado de agentes con personalidad: para demos y pruebas de concepto de asistentes con carácter definido (no para asistencia general fiable).
- Escritura creativa asistida: generación de escenas, diálogos y desarrollo de personajes con un tono más libre y menos "seguro" que el de modelos alineados por defecto.
- Investigación en alineación y estilo: modelo útil para estudiar cómo el fine-tuning sobre datasets de rol altera el tono, la franqueza y los sesgos de seguridad respecto al base.
- Despliegue local en hardware de consumo: al ser un 12B con cuantizaciones disponibles y licencia Apache 2.0, permite experimentación en GPUs de gama alta de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas cuantitativas (MMLU, HumanEval, GSM8K u otras) en la model card; sus afirmaciones de rendimiento son cualitativas y comparan el modelo con "modelos de 70B" en tareas de rol y aventura, sin datos que las respalden.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 24 GB de pesos, más overhead de contexto; requiere GPUs de 24 GB o más (RTX 3090/4090, A100 40GB, H100).
- En cuantización de 8 bits: en torno a 12-13 GB, viable en RTX 4080/4090 y GPUs de 16 GB.
- En cuantización de 4 bits (GGUF Q4): en torno a 7-8 GB, cabe en GPUs de consumo de 8-12 GB (RTX 3060 12GB, RTX 4060 Ti 16GB) y en Apple Silicon con memoria unificada.
- El autor ofrece cuantizaciones en el repo, aunque los formatos concretos no están detallados en la información disponible.
- Opciones de despliegue habituales para modelos Mistral/Nemo: llama.cpp, Ollama, vLLM, TGI y text-generation-inference; la compatibilidad concreta con cada uno no está verificada en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Impish_Nemo_12B | 12B | 128k | Roleplay y aventura (fine-tune) | Apache 2.0 | Hugging Face |
| Mistral-Nemo-Instruct-2407 (base) | 12B | 128k | Asistente general e instruct | Apache 2.0 | Hugging Face |
| Mistral 7B Instruct | 7B | 32k | Asistente general | Apache 2.0 | Hugging Face |
| Modelos de rol de 70B (genéricos) | 70B | variable | Roleplay | variable | Hugging Face |

La comparación cuantitativa de rendimiento con alternativas no está disponible: no hay benchmarks publicados en la información proporcionada. Frente al base Mistral-Nemo-Instruct, Impish_Nemo_12B sacrifica presumiblemente utilidad como asistente general a cambio de creatividad y fidelidad de personaje; frente a modelos de rol de mayor tamaño, el autor afirma que puede reemplazarlos en aventura y rol, pero sin datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un fine-tune sobre Mistral Nemo, hereda los sesgos del base, y el entrenamiento en dominios de ficción y combate puede acentuar tonos agresivos o manipuladores en rol.
- Riesgo de alucinación: alto en tareas factuales; el modelo está optimizado para creatividad y narrativa, no para precisión.
- El autor advierte explícitamente de que el modelo tiene "unhingedness" y un tono más libre que el base; puede resultar demasiado para usos sensibles o para audiencias que esperan un asistente neutro.
- No recomendado para tareas de asistente general: el propio autor lo desaconseja para eso.
- Idioma: solo inglés; el rendimiento en castellano no está garantizado ni documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado y las character cards incluidas pueden tener sus propias restricciones; verificar antes de producción.
- El dato de parámetros del campo safetensors (414.720) es inconsistente con el nombre y el tamaño del repo; conviene verificar los pesos antes de desplegar.
- No hay información sobre tool calling, agentes o modo de razonamiento; no asumir estas capacidades en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SicariusSicariiStuff/Impish_Nemo_12B
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Dataset: https://huggingface.co/datasets/SicariusSicariiStuff/UBW_Tapestries
- Hilo de Reddit mencionado por el autor: https://www.reddit.com/r/SillyTavernAI/comments/1jb7ykd/comment/mhw9smq/
- Apoyo al autor (Ko-fi): https://ko-fi.com/sicarius
