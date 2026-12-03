# s-ds-hiro/qwen35-08b-matsuoken2-sft-v4v5-blend

## Resumen

`qwen35-08b-matsuoken2-sft-v4v5-blend` es un modelo derivado de `Qwen/Qwen3.5-0.8B` (revision `2fc06364715b967f1860aea9cf38778875588b17`, licencia apache-2.0) publicado por el usuario `s-ds-hiro`. Se trata de una fusión de pesos (weight merge) de dos derivados propios obtenidos mediante LoRA SFT sobre el modelo base: `sft_v4_s42_e1` (Model A) y `sft_v5_s42_e1` (Model B). La fusión se realizó con TIES-Merging (density = 0.50, scale = 1.00) sin alterar arquitectura, vocabulario ni plantilla de chat.

El modelo está orientado a tareas de question answering en japonés sobre contexto recuperado (RAG): los datos de entrenamiento se construyen a partir de conjuntos como `cl-nagoya/auto-wiki-qa`, JEMHopQA, JSQuAD/JGLUE, NIILC QA y JaQuAD, transformados mecánicamente a un formato en el que se proporciona un contexto de chunks recuperados y se espera una respuesta con `chunk_id` asociado. El pipeline declarado en Hugging Face es `image-text-to-text`, lo que sugiere que hereda la torre visual del modelo base multimodal Qwen3.5-0.8B, aunque la model card no documenta ajuste específico en visión.

Con 852.985.920 parámetros reales (según safetensors) y un repositorio de 3,4 GB, es un modelo pequeño pensado para ejecución en hardware modesto. Su relevancia es acotada: se trata de un experimento académico (松尾研 LLM講座2 2026, trabajo final) con 46 descargas y 0 likes, no un modelo de producción de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-0.8B (no se detalla la variante interna; pipeline declarado image-text-to-text) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en F16/safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible en la model card; los datos de entrenamiento son en japonés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión TIES-Merging de dos LoRA SFT sobre el mismo base. Para cada tensor se calculó la diferencia respecto al base `Qwen/Qwen3.5-0.8B`, se retuvo el 50 % de mayor valor absoluto (density = 0.50), se resolvió el signo por voto mayoritario y se promediaron las diferencias coincidentes con scale = 1.00, sumándolas al base. Los cálculos se hicieron en float32 y se devolvieron al tipo original (F16). No se modificaron arquitectura, vocabulario ni chat template.

Los datos de entrenamiento de los modelos fuente son conjuntos de QA en japonés (auto-wiki-qa, JEMHopQA, JSQuAD/JGLUE, NIILC QA y JaQuAD), convertidos mecánicamente a un formato de respuesta con contexto de chunks recuperados y `chunk_id`. La model card indica explícitamente que la selección de preguntas y la construcción del contexto fueron procesos mecánicos, sin intervención humana ni de modelos externos. No se detallan hiperparámetros de SFT (epochs, learning rate, rango LoRA) ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto y respuesta a preguntas extractivas y de múltiples saltos sobre contexto recuperado en japonés.
- Producción de respuestas estructuradas en JSON con `chunk_id` (el modelo reporta una tasa de lectura JSON del 100,0 % en el conjunto de validación descrito).
- Manejo de preguntas multi-artículo (dos artículos concatenados por reglas de cadena) y de preguntas de un solo artículo.
- Capacidad multimodal heredada del base (pipeline image-text-to-text), aunque no se documenta entrenamiento específico en visión.
- Soporte de tool calling / function calling: no disponible.
- Modo de razonamiento extendido (thinking): no disponible.
- Capacidades multilingües: no documentadas; el entrenamiento se centró en japonés.

## Casos de uso

- QA sobre corpus documental japonés con recuperación de chunks: el modelo recibe un contexto de fragmentos y devuelve respuesta más `chunk_id`, encajando en pipelines RAG de documentación interna o wikis corporativas.
- Evaluación de sistemas de recuperación: al emitir `chunk_id`, permite medir de forma automática si el fragmento recuperado era el correcto, útil como componente de evaluación en experimentos de retrieval.
- Preguntas de múltiples saltos sobre dos artículos: adecuado para escenarios donde la respuesta requiere combinar información de dos fuentes, dado el entrenamiento con preguntas de dos artículos.
- Extracción de respuestas en dominios científicos o técnicos en japonés: JaQuAD aporta preguntas sobre artículos científicos, por lo que puede emplearse para prototipos de asistencia a lectura de papers.
- Prototipado académico y docencia: su tamaño (≈0,85 B parámetros) permite experimentar con técnicas de fusión de modelos (TIES) y SFT LoRA en hardware de consumo.
- Despliegue en entornos con recursos limitados: al ser un modelo sub-1B, puede ejecutarse en una sola GPU consumer o incluso en CPU para pruebas de integración, sirviendo como baseline en comparaciones de QA japonés.
- Filtrado y enrutamiento de consultas: puede clasificar si una pregunta puede responderse con los chunks disponibles (respuesta JSON con identificador) antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

La model card reporta una única métrica de validación interna sobre el conjunto `sftdata5_20261125_210359/k6_s2_qctx_focus_none_B` (237 preguntas), midiendo coincidencia conjunta de respuesta y `chunk_id`:

| Modelo | Coincidencia respuesta + chunk_id | Lectura JSON |
|---|---|---|
| sft_v4v5_blend (este modelo) | 64,1 % | 100,0 % |
| Model A (`sft_v4_s42_e1`) | 62,0 % | no disponible |
| Model B (`sft_v5_s42_e1`) | 61,2 % | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, JGLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 852.985.920 parámetros en F16, los pesos ocupan aproximadamente 1,7 GB; en FP32, unos 3,4 GB (tamaño del repo). En cuantización de 8 bits bajaría a ~0,9 GB y en 4 bits a ~0,5 GB, aunque no se publican versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para F16 con overhead de activaciones; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Cabe en GPU consumer sin problema.
- Despliegue: transformers (librería declarada); compatible con endpoints de Hugging Face (tag `endpoints_compatible`). No se documenta soporte oficial de vLLM, llama.cpp, Ollama o TGI, aunque al ser safetensors estándar debería poder convertirse a GGUF con herramientas habituales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-08b-matsuoken2-sft-v4v5-blend | 852.985.920 | no disponible | apache-2.0 | QA japonés sobre contexto (RAG) | Hugging Face, 46 descargas |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | apache-2.0 | Modelo multimodal generalista | Hugging Face |
| s-ds-hiro/qwen35-08b-matsuoken2-sft-v4 | ~0,8 B | no disponible | apache-2.0 | QA japonés (Model A) | Hugging Face |
| s-ds-hiro/qwen35-08b-matsuoken2-sft-v5 | ~0,8 B | no disponible | apache-2.0 | QA japonés (Model B) | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la categoría (QA japonés sub-1B), por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo experimental de un trabajo académico, con 0 likes y 46 descargas; no hay validación externa ni uso en producción documentado.
- Entrenado exclusivamente con datos en japonés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación: aunque el entrenamiento fuerza respuestas con `chunk_id`, no se documentan mecanismos de abstención cuando el contexto no contiene la respuesta.
- La métrica reportada (64,1 % de coincidencia exacta respuesta + `chunk_id`) es modesta y procede de un conjunto de validación propio de 237 preguntas, no de un benchmark público.
- No se documentan sesgos, filtros de seguridad ni evaluación de toxicidad.
- La licencia apache-2.0 permite uso comercial, pero los datos de entrenamiento incluyen conjuntos con licencias CC BY-SA 3.0/4.0 (por ejemplo JaQuAD y auto-wiki-qa), lo que puede imponer obligaciones de atribución o share-alike sobre derivados según interpretación.
- El pipeline declarado es image-text-to-text, pero no hay evidencia de que las capacidades visuales hayan sido ajustadas; usarlo en tareas de visión no está respaldado por la documentación.
- No se especifican longitud de contexto, hiperparámetros de entrenamiento ni composición exacta del dataset final, lo que dificulta reproducir o auditar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v4v5-blend
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Model A (sft_v4): https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v4
- Model B (sft_v5): https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v5
- Dataset de chunks: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JGLUE (JSQuAD): https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
