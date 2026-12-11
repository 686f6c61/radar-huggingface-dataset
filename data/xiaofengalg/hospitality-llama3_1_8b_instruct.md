# XiaofengAlg/Hospitality-llama3_1_8B_instruct

## Resumen

Hospitality-llama3_1_8B_instruct es un ajuste fino (fine-tuning) supervisado del modelo meta-llama/Meta-Llama-3.1-8B-Instruct, desarrollado por el usuario XiaofengAlg. Está especializado en el dominio de hostelería, restauración y hotelería (tags "hospitality", "catering", "hotel", "住宿_餐饮_酒店"), y se ha entrenado sobre los datasets BAAI/IndustryInstruction y BAAI/IndustryInstruction_Hospitality-Catering. El objetivo es ofrecer respuestas más alineadas con el vocabulario, los procesos y las casuísticas del sector hostelero, tanto en chino como en inglés.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.1 8B, con 8.030.261.248 parámetros totales (8B densos, sin mezcla de expertos) y una ventana de contexto de 128.000 tokens heredada del modelo base. El ajuste se realizó presumiblemente con Llama-Factory, según los tags del repositorio, y mantiene el formato de pesos safetensors y la licencia Llama 3.1.

Su relevancia es acotada: se trata de un modelo de nicho, con muy poca tracción (2 descargas y 0 likes en el momento de la consulta) y acceso restringido en Hugging Face (gated). Resulta útil como ejemplo de especialización vertical de un modelo generalista mediante instrucciones de dominio, pero no dispone de benchmarks publicados ni de documentación técnica detallada más allá de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), densa |
| Parametros totales | 8.030.261.248 (8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (al ser safetensors, admite cuantizacion posterior a GGUF/AWQ/GPTQ, pero no se documenta) |
| Idiomas soportados | Chino (zh) e ingles (en), segun tags; el resto de idiomas de Llama 3.1 no se documenta explicitamente |
| Licencia | Llama 3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3.1-8B-Instruct, un transformer decoder-only denso con atención por grupos (GQA), RoPE y una ventana de contexto nativa de 128.000 tokens. No se introduce ninguna modificación arquitectónica: el trabajo consiste en un ajuste fino de instrucciones (instruction tuning) sobre el checkpoint instruct original.

El entrenamiento se realizó sobre los datasets BAAI/IndustryInstruction y BAAI/IndustryInstruction_Hospitality-Catering, orientados a instrucciones del sector industrial y, en particular, del subsector de hostelería y restauración. El tag "llama-factory" sugiere el uso del framework Llama-Factory para el fine-tuning supervisado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas propias (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional en chino e inglés, con especialización en el dominio de hostelería, restauración y hotelería.
- Respuesta a instrucciones del sector: políticas de atención al huésped, menús, reservas, protocolos de servicio y preguntas frecuentes.
- Razonamiento general y conocimiento del mundo heredados de Llama 3.1 8B Instruct.
- Generación de código y matemáticas básicas, como capacidad residual del modelo base (no reforzada por el ajuste).
- Soporte de tool calling y function calling heredado del modelo base (no verificado específicamente tras el fine-tuning).
- Capacidades de agente y razonamiento multi-paso limitadas al comportamiento del modelo base.
- Modo bilingüe chino-inglés documentado mediante tags; otros idiomas no están garantizados.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Atención al cliente hotelera: el modelo puede gestionar conversaciones multi-turno sobre reservas, check-in, check-out y políticas de cancelación, aprovechando la ventana de 128.000 tokens para mantener contexto de interacciones largas.
- Asistente para recepción y conserjería: respuestas sobre servicios del hotel, recomendaciones locales y protocolos internos, con vocabulario específico del sector aprendido en el fine-tuning.
- Generación de menús y descripciones gastronómicas: redacción de cartas, fichas de alérgenos y descripciones de platos en chino e inglés para restaurantes.
- Formación de personal: simulación de escenarios de servicio, objeciones de clientes y guiones de atención, útil como herramienta de onboarding en cadenas hoteleras.
- Traducción y localización de contenido hostelero: adaptación de textos promocionales, políticas y señalética entre chino e inglés con terminología del sector.
- Clasificación y enrutado de consultas: integrado en un pipeline de soporte, puede etiquetar y derivar consultas de clientes según su temática (reservas, quejas, facturación) gracias a su comprensión del dominio.
- Generación de respuestas FAQ para webs y chatbots de cadenas hoteleras, con menor riesgo de respuestas genéricas que un modelo generalista sin ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, se recomiendan 24 GB o más.
- Cuantización a 8 bits: alrededor de 8-9 GB de pesos, viable en GPUs de 12-16 GB.
- Cuantización a 4 bits (GGUF Q4): alrededor de 5-6 GB, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070.
- GPUs recomendadas para producción: A100 40/80 GB, H100, L40S; para desarrollo, RTX 4090 (24 GB) en FP16.
- Despliegue: compatible con transformers, text-generation-inference (tag "text-generation-inference"), vLLM, llama.cpp y Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un 8B denso, el throughput esperado es el típico de Llama 3.1 8B en el hardware correspondiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hospitality-llama3_1_8B_instruct | 8B | 128k | Hosteleria y restauracion (zh/en) | Llama 3.1 | Gated en Hugging Face |
| meta-llama/Meta-Llama-3.1-8B-Instruct | 8B | 128k | Generalista | Llama 3.1 | Abierto (gated) |
| Qwen2.5-7B-Instruct | 7B | 128k | Generalista, fuerte en chino | Apache 2.0 | Abierto |
| Mistral-7B-Instruct-v0.3 | 7B | 32k | Generalista | Apache 2.0 | Abierto |

Frente al modelo base, Hospitality-llama3_1_8B_instruct sacrifica generalidad a cambio de terminología y estilo del sector hostelero; no hay datos que permitan cuantificar la mejora. Frente a Qwen2.5-7B-Instruct, este último ofrece licencia Apache 2.0 (más permisiva) y mejor soporte nativo del chino, aunque sin especialización en hostelería. Mistral-7B-Instruct-v0.3 tiene una ventana de contexto menor (32k) y licencia Apache 2.0.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos.
- Tracción mínima: 2 descargas y 0 likes indican ausencia de validación por parte de la comunidad; no hay informes independientes de calidad.
- Sin benchmarks publicados: no es posible verificar la mejora frente al modelo base ni comparar con alternativas.
- Riesgo de alucinación heredado de Llama 3.1 8B, potencialmente agravado por el ajuste a un dominio estrecho si se usa fuera de él.
- Sesgos del modelo base (Llama 3.1) no mitigados específicamente; el dataset de ajuste puede introducir sesgos propios del sector hostelero y de la composición de BAAI/IndustryInstruction.
- Idiomas: solo chino e inglés documentados; el rendimiento en castellano no está garantizado.
- Licencia Llama 3.1: permite uso comercial con condiciones (atribución, políticas de uso aceptable, umbral de 700 millones de usuarios mensuales para licencia adicional); conviene revisar los términos antes de producción.
- El ajuste supervisado puede degradar capacidades generales (código, matemáticas) respecto al modelo base; no se documenta ninguna evaluación al respecto.
- No se documentan salvaguardas adicionales ni filtros de contenido específicos.

## Enlaces

- Hugging Face: https://huggingface.co/XiaofengAlg/Hospitality-llama3_1_8B_instruct
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Dataset de instrucciones: https://huggingface.co/datasets/BAAI/IndustryInstruction
- Dataset de hostelería y restauración: https://huggingface.co/datasets/BAAI/IndustryInstruction_Hospitality-Catering
- Framework de ajuste (tag): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
