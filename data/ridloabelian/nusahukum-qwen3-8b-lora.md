# ridloabelian/nusahukum-qwen3-8b-lora

## Resumen

NusaHukum-8B v1.0 LoRA es un adaptador PEFT (LoRA con rango 32) sobre el modelo base Qwen/Qwen3-8B, desarrollado por ridloabelian y orientado al razonamiento legal en indonesio. Cubre de forma específica normativa como la UU PDP (27/2022) y la UU ITE (1/2024), el KUHP Nacional 2026 (UU 1/2023), legislación laboral y de indemnizaciones (PP 35/2021), fiscalidad (PP 55/2022, PMK 131/2024, UU HPP) y derecho civil y de consumo (KUHPerdata, UU 8/1999), además de un mecanismo de rechazo de artículos ficticios y abstención.

El adaptador se publica como pesos safetensors en un repositorio de 1,4 GB y se apoya en el formato conversacional de Qwen3, incluyendo etiquetas think para el modo de razonamiento. Su relevancia radica en que, según la model card, mejora la precisión de conclusión legal exacta del 37,50 % al 68,61 % en un benchmark no visto de 360 casos, y eleva la tasa de rechazo de artículos ficticios del 71,11 % al 97,78 %, lo que resulta crítico en un dominio donde la alucinación normativa tiene consecuencias graves.

El modelo forma parte del conjunto NusaStack v2.4 y NusaBench 1.0, descrito en el informe técnico arXiv:2612.31735, y se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (rango 32, PEFT) sobre Qwen/Qwen3-8B |
| Parametros totales | 8B en el modelo base; el adaptador LoRA se distribuye como safetensors de 1,4 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | Adaptador en safetensors; existe version GGUF Q4_K_M + lora-f16 en el repositorio ridloabelian/nusahukum-qwen3-8b-gguf |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 entrenado sobre Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros. El entrenamiento se realizó en una NVIDIA L4 con 22,0 GB de VRAM en modo native_bf16_lora durante 2 épocas, con 226 pasos de optimizador, tamaño de lote efectivo de 16 y tasa de aprendizaje de 0,00013, alcanzando una val_loss de 0,7944.

El conjunto de datos de entrenamiento y evaluación es ridloabelian/nusahukum-bench, descrito como un dataset verifiable clean-room de 2.340 preguntas legales verificadas por solver y registro de artículos, con 0 fugas entre particiones. El adaptador induce un formato de salida estructurado con etiquetas think en indonesio puro, secciones "Analisis Hukum:" y "Penafian Hukum:", y una etiqueta final "Kesimpulan Hukum:". No se detalla en la información disponible si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Razonamiento legal en indonesio sobre normativa concreta: UU PDP, UU ITE, KUHP Nacional 2026, legislación laboral y de indemnizaciones, fiscalidad y derecho civil y de consumo.
- Modo de razonamiento con etiquetas think en indonesio puro (99,72 % de pureza de razonamiento según la evaluación del autor).
- Rechazo de artículos ficticios y abstención ante preguntas sin base normativa (97,78 % de precisión en rechazo de artículos ficticios).
- Generación de salidas estructuradas con secciones de análisis legal, conclusión y descargo de responsabilidad (tasa de descargo del 99,72 %).
- Generación de texto conversacional y soporte multi-turno (pipeline text-generation, tag conversational).
- Cobertura de casos de cumplimiento normativo en protección de datos, derecho penal, relaciones laborales, impuestos y consumo.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni uso de agentes.

## Casos de uso

- Asistencia legal de primera línea en indonesio: el modelo puede responder consultas sobre derechos de protección de datos (UU PDP) o delitos informáticos (UU ITE) con análisis estructurado y descargo de responsabilidad, reduciendo el riesgo de respuestas sin base normativa gracias a su mecanismo de abstención.
- Cálculo orientativo de indemnizaciones laborales: con cobertura de PP 35/2021, puede desglosar componentes de pesangon y prestaciones en conversaciones multi-turno donde el usuario aporta antigüedad, salario y causa de despido.
- Revisión de cumplimiento fiscal para pymes: el adaptador conoce PP 55/2022, PMK 131/2024 y UU HPP, por lo que puede orientar sobre obligaciones tributarias y plazos en un formato de análisis legal con conclusión explícita.
- Atención al cliente en bufetes y aseguradoras: integrado como backend de un chatbot en indonesio, el modelo mantiene el tono formal y añade el descargo legal en el 99,72 % de las respuestas, lo que facilita el despliegue en entornos regulados.
- Filtrado de citas normativas en pipelines de documentos: el 97,78 % de precisión en rechazo de artículos ficticios lo hace adecuado como verificador previo de citas legales generadas por otros sistemas antes de publicarlas.
- Formación y evaluación de estudiantes de derecho: el formato con secciones "Analisis Hukum:" y "Kesimpulan Hukum:" permite usar el modelo como generador de explicaciones paso a paso sobre casos prácticos de derecho civil y de consumo.
- Despliegue local en hardware modesto: al ser un adaptador LoRA sobre Qwen3-8B con versión GGUF Q4_K_M, puede ejecutarse en estaciones de trabajo con GPU de consumo para prototipos de asistentes legales internos.

## Benchmarks y rendimiento

Evaluación sobre benchmark no visto de 360 casos (60 por cada uno de 6 dominios), según la model card:

| Metrica (n = 360 unseen) | Qwen/Qwen3-8B sin ajustar | NusaHukum-8B v1.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Exact Legal Conclusion Accuracy | 37,50 % | 68,61 % | +31,11 pp |
| Fake-Pasal & Abstention Accuracy (n = 60) | 76,67 % | 88,33 % | +11,66 pp |
| Fake-Pasal Rejection Accuracy (n = 45) | 71,11 % | 97,78 % | +26,67 pp |
| Bahasa Indonesia Reasoning Purity | 0,00 % | 99,72 % | +99,72 pp |
| Legal Disclaimer Rate | 35,28 % | 99,72 % | +64,44 pp |
| Rubric Step Completeness | 48,96 % | 88,90 % | +39,94 pp |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16-18 GB en bf16/fp16 para el modelo base de 8B más el adaptador; aproximadamente 5-6 GB con cuantización GGUF Q4_K_M.
- GPU recomendadas: NVIDIA L4 (22 GB) fue la empleada para el entrenamiento; para inferencia son adecuadas A100, H100, L40S o RTX 4090 (24 GB) en precisión completa.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 y en GPUs de 8-12 GB (RTX 3070, RTX 4060 Ti) usando la versión GGUF Q4_K_M.
- Opciones de despliegue: vLLM o TGI para el adaptador PEFT sobre el modelo base; llama.cpp u Ollama con el repositorio GGUF ridloabelian/nusahukum-qwen3-8b-gguf; también existe un Space de playground en Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaHukum-8B v1.0 LoRA | 8B (base) + LoRA r=32 | No disponible | Razonamiento legal en indonesio | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3-8B | 8B | No disponible en la informacion | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| Alternativas legales en indonesio de 8B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el modelo base muestra mejoras de +31,11 pp en precisión de conclusión legal y +26,67 pp en rechazo de artículos ficticios. No se dispone de datos sobre otros modelos especializados en derecho indonesio para establecer una comparativa adicional.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en indonesio; su rendimiento en castellano u otros idiomas no está documentado y previsiblemente será deficiente.
- La precisión de conclusión legal exacta es del 68,61 %, lo que implica que aproximadamente un tercio de las respuestas pueden ser incorrectas: no debe usarse como sustituto de asesoramiento jurídico profesional.
- Persiste un 2,22 % de casos en los que no se rechaza un artículo ficticio; en producción conviene combinar el modelo con verificación contra registros normativos.
- Aunque la licencia del adaptador es Apache-2.0, el uso comercial debe respetar también la licencia del modelo base Qwen/Qwen3-8B.
- El tamaño del repositorio (1,4 GB) corresponde al adaptador; para inferencia es necesario descargar además el modelo base completo.
- No hay información sobre sesgos, comportamiento fuera del dominio legal ni sobre el impacto de la cuantización GGUF en la precisión de los benchmarks.
- El número de descargas (76) y la ausencia de likes indican un modelo reciente y poco validado por la comunidad; conviene realizar evaluaciones propias antes de desplegarlo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-lora
- Repositorio GGUF + Ollama: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusahukum-bench
- Space de playground: https://huggingface.co/spaces/ridloabelian/nusahukum-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusahukum
- Informe técnico (arXiv): https://arxiv.org/abs/2612.31735
