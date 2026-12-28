# ridloabelian/nusafin-qwen3-8b-mlx-4bit

## Resumen

NusaFin-8B v1.0 (MLX 4-bit) es una cuantización en formato MLX de 4 bits del modelo NusaFin-8B v1.0, una especialización de Qwen3-8B orientada a contabilidad UMKM indonesia (SAK EMKM), fiscalidad bajo la normativa PP 55/2022 y generación de Text-to-SQL. Lo publica el usuario ridloabelian dentro del ecosistema NusaStack, descrito en el informe técnico arXiv:2612.31735. El modelo se construye mediante el merge del adaptador PEFT LoRA ridloabelian/nusafin-qwen3-8b-lora sobre la base Qwen/Qwen3-8B y su posterior conversión con `mlx_lm.convert`.

El resultado está empaquetado específicamente para Apple Silicon con cuantización afín de 4 bits y tamaño de grupo de 64, lo que reduce el peso del repositorio a 4,6 GB y permite ejecución local en equipos con alrededor de 6 GB de memoria unificada. La relevancia actual radica en la combinación de un dominio muy concreto (fiscalidad y contabilidad de pequeñas empresas indonesias) con un formato de despliegue orientado a inferencia local sin GPU dedicada, lo que encaja con casos de uso de soberanía de datos y procesamiento en el borde.

El modelo declara soporte para indonesio e inglés, licencia Apache-2.0 heredada de la base y una ficha de 58 descargas en el momento de redactar esta ficha, sin resultados de benchmarks publicados en la información disponible para esta variante cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-8B), cuantización MLX affine 4-bit con group-size 64 |
| Parametros totales | No disponible en la información proporcionada (el nombre del modelo indica 8B, dato no verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 4-bit MLX affine con `q-bits=4` y `q-group-size=64` (variante principal); existe una publicacion paralela GGUF `Q4_K_M` en otro repositorio del mismo autor |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (4-bit affine), librería `mlx` |

## Arquitectura y entrenamiento

La ficha identifica a NusaFin-8B v1.0 como el resultado de aplicar un adaptador PEFT LoRA (`ridloabelian/nusafin-qwen3-8b-lora`) sobre el modelo base Qwen/Qwen3-8B, seguido de un proceso de `merge_and_unload` para fusionar el adaptador en los pesos base y, posteriormente, una conversión con `mlx_lm.convert` con cuantización de 4 bits afín y tamaño de grupo 64. El resultado es un checkpoint en formato MLX safetensors listo para consumo con la librería `mlx-lm` en Apple Silicon.

El ajuste fino se orienta a dos dominios concretos según el título del modelo: contabilidad UMKM bajo el estándar SAK EMKM y régimen fiscal del PP 55/2022 (incluyendo el cálculo del PPh Final UMKM del 0,5% para facturación por debajo de Rp 500 millones), además de generación de Text-to-SQL. No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento del adaptador, la composición completa del dataset, ni la presencia de etapas de RLHF o DPO. La cuantización en sí no introduce cambios arquitectónicos sustanciales, aparte de la reducción de precisión de los pesos a 4 bits con agrupación de 64.

## Capacidades

- Generación de texto conversacional en indonesio e inglés, con orientación declarada a consultas contables y fiscales de pequeñas empresas indonesias.
- Resolución de cuestiones de dominio fiscal indonesio: cálculo del PPh Final UMKM del 0,5% conforme al PP 55/2022, con atención específica a regimenes para facturación inferior a Rp 500 millones.
- Soporte de contabilidad UMKM bajo el estándar SAK EMKM, tal como declara la descripción del modelo.
- Generación de Text-to-SQL como tarea declarada, es decir, convertir preguntas en lenguaje natural a consultas SQL.
- Capacidad de conversación multi-turno (pipeline `conversational` declarado en los tags). No se especifica de forma explícita la longitud de contexto soportada.
- Capacidades generales heredadas de Qwen3-8B en la medida en que la cuantización y el ajuste fino las preserven, pero la información disponible no detalla benchmarks por capacidad individual.
- No se declaran capacidades de visión, audio ni tool calling/function calling en la información disponible.

## Casos de uso

- Atención al contribuyente y soporte fiscal para UMKM indonesias: el modelo responde a preguntas frecuentes sobre el régimen del PPh Final UMKM de acuerdo con el PP 55/2022, pudiendo integrarse en un chatbot local sin enviar datos de facturación a terceros.
- Asistente contable para pequeñas empresas: ayuda a clasificar movimientos y a componer explicaciones según el estándar SAK EMKM a partir de plantillas y datos transaccionales de la empresa.
- Generación de consultas SQL para informes internos: a partir de una pregunta en lenguaje natural del gestor de la empresa ("¿cuánto he facturado este trimestre?"), el modelo produce la consulta SQL correspondiente sobre un esquema acordado.
- Educación financiera y formación fiscal: soporte a formadores o contadores que necesiten explicaciones divulgativas sobre el régimen fiscal y el cumplimiento contable en indonesio.
- Despliegue en el borde en oficinas con equipos Mac: al ejecutarse con MLX en Apple Silicon con memoria unificada (por encima de 6 GB para la cuantización, 16 GB recomendados para contexto largo), encaja en entornos sin GPU dedicada.
- Prototipado de herramientas internas de gestión (facturación, conciliaciones, informes) con inferencia local, aprovechando la cuantización 4-bit y la licencia Apache-2.0 para uso comercial.
- Evaluación comparativa de pipelines de cuantización: el repositorio incluye un `mlx_smoke_test.txt` y un fichero `checksums.sha256` que permiten reproducir pruebas de humo sobre Apple Silicon para comparar frente a la versión GGUF Q4_K_M del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor referencia el dataset `ridloabelian/nusafin-bench` y el informe arXiv:2612.31735 (NusaBench 1.0 Zero-Leakage Benchmarks), pero en esta ficha no se aportan resultados numéricos concretos de MMLU, HumanEval, GSM8K ni otros.

## Requisitos de hardware

- Memoria unificada mínima estimada: aproximadamente 6 GB según la propia ficha del modelo, lo que corresponde a la ejecución de la cuantización 4-bit en Apple Silicon.
- Memoria unificada recomendada: 16 GB o más en Mac para manejar contextos largos, como indica el autor.
- Hardware objetivo: equipos Apple Silicon (serie M) con soporte de MLX; no aplica directamente a GPU NVIDIA o AMD sin conversión a GGUF u otros formatos.
- Opciones de despliegue: librería `mlx-lm` en Apple Silicon (comandos `mlx_lm.generate` y `mlx_lm.chat`). Existe una publicación paralela en GGUF (ridloabelian/nusafin-qwen3-8b-gguf) orientada a `llama.cpp`/Ollama, no evaluada aquí.
- Latencia y throughput: no disponibles en la información proporcionada.
- El tamaño total del repositorio es de 4,6 GB, coherente con la cuantización 4-bit del modelo base.

## Comparativa con modelos similares

| Modelo | Paramétros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| NusaFin-8B v1.0 MLX 4-bit (este) | 8B declarados en el nombre, no verificados | No disponible | MLX safetensors (4-bit affine, group 64) | Apache-2.0 | Especializado en fiscalidad y contabilidad UMKM indonesia, Text-to-SQL; despliegue Apple Silicon |
| Qwen/Qwen3-8B | 8B (dato nominal, no verificado en esta ficha) | No disponible en esta ficha | safetensors (BF16/FP16 habituales) | Apache-2.0 | Modelo base original, sin ajuste de dominio indonesio |
| ridloabelian/nusafin-qwen3-8b-gguf (Q4_K_M) | 8B declarados, no verificados | No disponible | GGUF Q4_K_M | Apache-2.0 | Mismo ajuste de dominio, formato orientado a llama.cpp/Ollama |
| ridloabelian/nusafin-qwen3-8b-lora | Adaptador PEFT | No disponible | PEFT LoRA | Apache-2.0 | Adaptador original, requiere base Qwen/Qwen3-8B |

Las alternativas de referencia en el ámbito de contabilidad y fiscalidad indonesia no están documentadas en la información proporcionada; los modelos listados arriba corresponden al propio ecosistema del autor.

## Limitaciones y advertencias

- Sesgos no documentados en la información proporcionada; cabe alarmar del posible sesgo hacia casos de UMKM indonesias y desviación en inglés u otros idiomas.
- Riesgo de alucinación en materia fiscal y contable: las respuestas sobre tipos impositivos, plazos o normas deben verificarse contra la normativa oficial; la ficha no documenta evaluación de fiabilidad factual ni benchmarks que la respalden.
- Cobertura idiomática limitada declarada a indonesio e inglés; el uso en castellano u otros idiomas no está garantizado y no se documenta.
- Longitud de contexto no especificada en la información disponible, lo que afecta al diseño de pipelines multi-turno o de contexto extenso.
- Aviso del autor en la información de Hugging Face: el recuento de parámetros no está verificado, y no debe inferirse el tamaño de pesos ni el consumo de VRAM a partir de él.
- La licencia Apache-2.0 permite uso comercial, pero al ser un modelo ajustado sobre Qwen3-8B conviene indicar la atribución correspondiente a la base.
- Cuantización 4-bit: degradación esperada de precisión frente al modelo en semiprecisión, no cuantificada en la información disponible.
- Formato muy específico (MLX) para Apple Silicon; no se describe compatibilidad con ecosistemas NVIDIA/CUDA sin conversión adicional.
- La publicación tiene 58 descargas y 0 likes en el momento de redactar la ficha; el ecosistema es emergente y la información complementaria sobre entrenamiento y evaluación es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-mlx-4bit
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador PEFT LoRA: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-lora
- Versión GGUF + Ollama: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-gguf
- Dataset de benchmarks: https://huggingface.co/datasets/ridloabelian/nusafin-bench
- Space de demostración: https://huggingface.co/spaces/ridloabelian/nusafin-playground
- Colección NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Colección Local LLM & Edge Quantization: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization-6b122280f52a0da39242f84c
- Informe técnico arXiv: https://arxiv.org/abs/2612.31735
- Perfil del autor en Google Scholar: https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- Perfil del autor en ORCID: https://orcid.org/0009-0004-6302-5608
