# nepalgetonline/ngo-nepali-llm-12b

## Resumen

`ngo-nepali-llm-12b` es un ajuste fino (fine-tune) del modelo base `google/gemma-4-12B-it` desarrollado por Nepal Get Online, orientado especificamente al negocio nepali. Resuelve un problema concreto: las consultas reales de clientes llegan por WhatsApp y Messenger en nepali romanizado desordenado y en mezcla nepali-ingles ("nenglish"), y requieren respuestas en devanagari con registro honorifico educado (`तपाईं`) y precios exactos en NPR extraidos de una tarifa (rate sheet) B2B.

El modelo parte de una arquitectura transformer de 12.000 millones de parametros (hereda la de Gemma 4) y se adapta mediante LoRA en bf16 fusionado. Se distribuye en cinco formatos ejecutables (safetensors bf16, GGUF Q8_0 y Q4_K_M, MLX 8-bit y 4-bit) mas el adaptador LoRA, todo bajo licencia Apache-2.0. Su relevancia actual radica en que cubre el hueco de nepali romanizado que su predecesor de 4B no cerraba, manteniendo un pipeline de datos estrictamente permisivo (Apache-2.0, CC-BY-4.0, CC0).

El modelo esta pensado para despliegues de atencion al cliente y cotizacion B2B en el mercado nepali, con un enfasis explicito en no inventar precios y en mantener pureza de escritura devanagari. La model card reporta mejoras sustanciales en chrF++ conversacional y precision honorifica frente al modelo base, junto con un pequeno retroceso en el benchmark de comprension lectora Belebele que el autor documenta de forma transparente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `google/gemma-4-12B-it`) |
| Parametros totales | 12B (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, GGUF Q8_0, GGUF Q4_K_M, MLX 8-bit, MLX 4-bit, LoRA |
| Idiomas soportados | nepali (devanagari y romanizado), ingles (`ne`, `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0, Q4_K_M), MLX (8-bit, 4-bit), LoRA |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del base `google/gemma-4-12B-it` mediante LoRA con rango 16, alpha 32 y dropout 0,05, entrenado en bf16 sobre una unica NVIDIA A100-SXM4-40GB durante 2,0 epocas (1.384 pasos), con LR coseno de 4e-5 y warmup del 5 %. El adaptador se fusiona en los pesos finales. El enmascarado de perdida se aplica solo a la respuesta mediante offsets exactos de caracteres, con `enable_thinking=False` (etiquetas think desactivadas durante el entrenamiento).

El conjunto de datos suma 11.688 filas (11.066 de entrenamiento y 622 de validacion), compuestas por cuatro fuentes: NGO Business de primera parte (4.819 filas, Apache-2.0), NGO B2B y Romanized 12B (2.577 filas, Apache-2.0), Aya `npi` con solo `original-annotations` (3.492 filas, Apache-2.0) y Aksharantar con submuestreo determinista por hash (800 filas, CC-BY-4.0/CC0). Se excluyeron explicitamente Samanantar (CC-BY-NC), espejos de Wikipedia, scrapes de YouTube, FineWeb-2 y FLORES-200. Los tres ficheros de benchmark se congelaron y hashearon con SHA-256 antes de generar el dataset, y la auditoria posterior confirmo cero fugas de benchmark, cero fugas de negocio retenido y cero solapamientos entre train y val. La perdida final de evaluacion fue 0,3958 y el pico de VRAM de 31,75 GiB.

## Capacidades

- Generacion de texto conversacional en nepali (devanagari y romanizado) e ingles.
- Normalizacion de nepali romanizado desordenado a devanagari correcto.
- Uso del registro honorifico educado (`तपाईं`) de forma consistente.
- Cotizacion B2B anclada a tarifas: extrae precios exactos en NPR y rechaza peticiones fuera de tarifa sin inventar cifras.
- Razonamiento de multiples pasos en el contexto de negocio (trampas de partidas listadas con tarifas no listadas).
- Comprension lectora en nepali (evaluado con Belebele).
- Capacidad multimodal heredada del base (`image-text-to-text` segun los tags), aunque no se documenta su uso en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no documentadas explicitamente; el modelo se evalua en tareas de cotizacion multi-paso.

## Casos de uso

- Atencion al cliente por WhatsApp y Messenger: el modelo recibe consultas en nepali romanizado ("dai 2 night deluxe room kati parcha?") y responde en devanagari honorifico, lo que encaja con el canal real de las pymes nepalesas.
- Cotizacion B2B automatizada: dado un rate sheet en NPR, genera presupuestos exactos y rechaza limpiamente peticiones con partidas o tarifas no listadas, evitando precios inventados (0/120 en la evaluacion).
- Normalizacion de mensajes entrantes: convierte texto romanizado ruidoso a devanagari estandar antes de pasarlo a otros sistemas internos (CRM, ERP).
- Generacion de respuestas comerciales multilingues: redacta correos y mensajes nepali-ingles para clientes corporativos manteniendo terminologia de glosario (80,73 % de acierto en glosario).
- Asistente interno para equipos de ventas: responde dudas sobre tarifas y condiciones a partir de documentacion B2B, con rechazo controlado ante informacion ausente.
- Despliegue local en estaciones de trabajo: gracias a los formatos GGUF Q4_K_M (6,87 GiB, 60,04 tok/s en Apple M5 Max) y MLX 4-bit (6,27 GiB, 45,48 tok/s), puede ejecutarse en portatiles Apple sin GPU dedicada.
- Prototipado rapido en entornos con recursos limitados: el adaptador LoRA y las versiones cuantizadas permiten iterar sin infraestructura de datacenter.

## Benchmarks y rendimiento

| Benchmark | ngo-nepali-llm-12b | Base gemma-4-12B-it | Modelo 4B (NGO) |
|---|---|---|---|
| Conversacional romanizado (chrF++, 250 consultas) | 82,25 | 54,98 (+27,27) | 55,67 (+26,58) |
| Precision honorifica (conversacional) | 99,20 % | 46,00 % | no disponible |
| Pureza de escritura (conversacional) | 99,20 % | 58,00 % | no disponible |
| B2B quotes exactos NPR (80 cotizaciones) | 100,00 % (80/80) | no disponible | no disponible |
| Rechazos limpios (40 casos) | 100,00 % (40/40) | no disponible | no disponible |
| Precios inventados | 0/120 | no disponible | no disponible |
| Business Nepali 250 (chrF++) | 64,84 | 59,95 (+4,89) | no disponible |
| Glosario Business 250 | 80,73 % | 64,22 % (+16,51 pp) | no disponible |
| Honorifico Business 250 | 99,06 % | 88,26 % (+10,80 pp) | no disponible |
| Pureza de escritura Business 250 | 99,57 % | 95,32 % (+4,25 pp) | no disponible |
| Romanized slice Business 250 (chrF++) | 70,15 | 66,00 (+4,15) | 66,37 (+3,78) |
| Belebele nepali MCQ (200 preguntas) | 80,00 % (160/200) | 81,50 % (163/200, −1,50 pp) | 76,00 % (+4,00 pp) |
| Business 250 Clean % | 98,80 % | 99,60 % (−0,80 pp) | no disponible |

## Requisitos de hardware

- VRAM estimada en bf16: pico de 31,75 GiB durante el entrenamiento LoRA en A100-40GB; para inferencia en bf16 se requiere aproximadamente esa franja (no confirmado por el autor).
- GGUF Q4_K_M: 6,87 GiB, ejecutable en GPU consumer con 8 GB o mas y en Apple Silicon.
- MLX 4-bit: 6,27 GiB, orientado a Apple Silicon (M5 Max reportado a 45,48 tok/s).
- GGUF Q8_0: tamano no especificado; presumiblemente en torno a 12-13 GiB, apto para GPU de 16 GB o mas.
- GPU recomendadas: A100-40GB para entrenamiento y despliegue en bf16; RTX 4090 (24 GB) cabe en bf16 con margen ajustado; GPUs de 8-12 GB para las versiones cuantizadas.
- Cabe en GPU consumer: si, en las variantes GGUF Q4_K_M y MLX 4-bit (6-7 GiB).
- Opciones de despliegue: transformers (safetensors), llama.cpp / Ollama (GGUF), MLX (Apple Silicon), vLLM y TGI no estan documentados en la informacion disponible.
- Throughput reportado: 60,04 tok/s en GGUF Q4_K_M y 45,48 tok/s en MLX 4-bit sobre Apple M5 Max. Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| `ngo-nepali-llm-12b` | 12B | no disponible | Apache-2.0 | ne, en | Fine-tune de Gemma 4 12B-it; 5 formatos; enfoque negocio nepali |
| `google/gemma-4-12B-it` | 12B | no disponible | Apache-2.0 | multilingue | Base sin ajuste; mejor Belebele (81,50 %) pero peor romanizado (54,98 chrF++) |
| NGO 4B (predecesor) | 4B | no disponible | Apache-2.0 (presumible) | ne, en | Romanizado 55,67 chrF++; Belebele 76,00 %; menor huella de VRAM |

No se dispone de datos de otros modelos nepali comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Retroceso medido en Belebele nepali: 80,00 % frente a 81,50 % del base (−1,50 pp, IC 95 % [−5,00, +2,00], incluye 0), por lo que la mejora conversacional tiene un coste en comprension lectora general.
- Retroceso en Business 250 Clean %: 98,80 % frente a 99,60 % del base (−0,80 pp, IC 95 % [−2,00, 0,00]).
- Convenciones de slots clinicos y puntuacion CER de primera palabra en Aksharantar documentadas como limitaciones por el autor; pueden afectar a evaluaciones externas.
- Riesgo de alucinacion: el modelo esta disenado para rechazar tarifas no listadas, pero no hay garantia fuera del dominio de entrenamiento; el 0/120 de precios inventados es solo sobre el conjunto evaluado.
- Cobertura limitada a nepali e ingles; no se documenta soporte de otros idiomas ni de codigo o matematicas generales.
- Longitud de contexto no declarada, lo que impide planificar cargas con documentos largos.
- El entrenamiento uso `enable_thinking=False`; no se documenta comportamiento en modo thinking.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Gemma 4 puede imponer terminos adicionales de Google que deben revisarse antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que la validacion por la comunidad es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/nepalgetonline/ngo-nepali-llm-12b
- Perfil del autor en Hugging Face: https://huggingface.co/nepalgetonline
- Benchmark y leaderboard en vivo: https://nepalgetonline.com/nepali-ai/
- Sitio de Nepal Get Online: https://nepalgetonline.com
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Aksharantar: https://huggingface.co/datasets/ai4bharat/Aksharantar
- Benchmark Belebele: https://huggingface.co/datasets/facebook/belebele
