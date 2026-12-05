# Saathimed/AxonMed-7B

## Resumen

AxonMed-7B es un modelo de lenguaje especializado en dominio médico, desarrollado por SaathiMed Private Limited (India) a partir de Qwen2.5-7B-Instruct mediante ajuste fino supervisado. Está disenado para razonamiento clínico, respuesta a preguntas biomédicas y resolución de preguntas de examen médico tipo test (USMLE, AIIMS, NEET-PG), con soporte para inglés e hindi. Su propuesta de valor es ofrecer un modelo abierto de 7B parámetros con licencia Apache 2.0 que compita con alternativas médicas de mayor tamano en benchmarks estandarizados.

El modelo se entrena mediante un currículo multi-etapa sobre más de 249.000 viñetas clínicas, incluyendo MedMCQA, MedQA (USMLE), PubMedQA y trayectorias de razonamiento médico tipo o1. Segun el autor, alcanza resultados state-of-the-art en la clase 7B-8B de modelos médicos abiertos, superando a OpenBioLLM-8B, BioMistral-7B, Meditron-7B y GPT-3.5 Turbo en los benchmarks declarados.

Es relevante por su enfoque en "IA soberana" para el contexto sanitario indio, su licencia permisiva y su compatibilidad con el ecosistema transformers y text-generation-inference. No obstante, la validación de los resultados es limitada: las métricas declaradas no están verificadas de forma independiente y el modelo cuenta con muy poca tracción en Hugging Face (199 descargas, 1 like en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-7B-Instruct; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16/safetensors; compatible con cuantizacion estandar del ecosistema transformers) |
| Idiomas soportados | en, hi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

AxonMed-7B parte de Qwen2.5-7B-Instruct como modelo base. El ajuste fino se realizó con LoRA de rango r=32 y alpha=32 sobre las siete capas lineales del transformer (q, k, v, o, gate, up, down), con la base cuantizada en 4-bit NF4 y adaptadores en bfloat16. El entrenamiento sigue un currículo multi-etapa documentado por el autor: una etapa inicial de alineamiento con AIIMS (400 pasos), una segunda etapa "dual-track" (500 pasos), una tercera con USMLE y AIIMS (600 pasos), una cuarta de maestría sobre el currículo completo de 194.000 ejemplos (2.500 pasos) y una quinta etapa de razonamiento médico tipo o1 (600 pasos).

Los datos de entrenamiento incluyen MedMCQA (182.822 viñetas clínicas de 21 especialidades indias), MedQA (USMLE), PubMedQA y trayectorias de razonamiento de FreedomIntelligence/medical-o1-reasoning-SFT, además de medalpaca/medical_meadow_usmle_self_assessment. No se documenta en la información disponible el uso de RLHF o DPO, ni el número total de tokens de entrenamiento. La model card menciona una "evolución progresiva" del rendimiento en MedMCQA desde el 53,55% del modelo base hasta el 61,25% de la etapa final, aunque estas cifras no están verificadas de forma independiente.

## Capacidades

- Generación de texto y razonamiento clínico en inglés e hindi.
- Respuesta a preguntas de examen médico tipo test (USMLE, AIIMS, NEET-PG).
- Razonamiento biomédico y respuesta a preguntas sobre literatura científica (PubMedQA).
- Razonamiento multi-paso de tipo cadena de pensamiento médico (etapa 5 del currículo, inspirada en trayectorias o1).
- Conversación multi-turno mediante plantilla de chat de Qwen2.5.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Preparación de exámenes médicos: el modelo puede resolver preguntas de tipo test de USMLE, AIIMS y NEET-PG con razonamiento clínico, útil para plataformas de formación médica en India y contextos anglófonos.
- Triage clínico asistido: dado un caso con signos y síntomas, el modelo puede generar un análisis diferencial y sugerir prioridades diagnósticas, como en el ejemplo de la model card sobre disección aórtica.
- Soporte a la documentación clínica: generación de resúmenes de casos y notas clínicas a partir de viñetas estructuradas, aprovechando su entrenamiento en formato de viñeta.
- Búsqueda biomédica asistida: respuesta a preguntas sobre literatura científica y abstractos PubMed, con capacidad de razonamiento sobre evidencia.
- Educación sanitaria multilingüe: atención a usuarios en inglés e hindi, relevante para el mercado indio y diáspora.
- Investigación en IA médica: modelo abierto con licencia Apache 2.0 para experimentación académica y reproducción de benchmarks con lm-evaluation-harness.
- Integración en pipelines de evaluación clínica: al ser compatible con transformers y TGI, puede desplegarse en entornos de investigación para comparativas controladas.

## Benchmarks y rendimiento

Resultados declarados por el autor (0-shot, lm-evaluation-harness v0.4.13, no verificados de forma independiente):

| Modelo | Parametros | MedQA (USMLE) | MedMCQA (AIIMS/NEET-PG) | PubMedQA |
|---|---|---|---|---|
| Meditron-7B | 7B | ~52,00% | 52,30% | 74,40% |
| BioMistral-7B | 7B | ~53,80% | 51,80% | 74,80% |
| Meta LLaMA-3-8B | 8B | ~54,20% | 54,10% | 72,00% |
| OpenBioLLM-8B | 8B | 58,99% | 56,91% | 74,12% |
| OpenAI GPT-3.5 Turbo | ~175B | 60,50% | 60,20% | 75,20% |
| AxonMed-7B (declarado) | 7B | 64,10% | 61,15% | 75,80% |

Evolución por etapas declarada por el autor en MedMCQA: base 53,55%, etapa 1 58,71%, etapa 2 60,22%, etapa 3 60,32%, etapa 4 61,06%, etapa 5 61,25%. En PubMedQA, la etapa 3 reporta 75,80% y la etapa 5 75,40%, lo que introduce una inconsistencia menor respecto a la tabla principal.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15-16 GB (7.615 millones de parámetros a 2 bytes por parámetro, más overhead de activaciones y KV cache).
- VRAM estimada en cuantización 8-bit: aproximadamente 8-9 GB; en 4-bit: aproximadamente 5-6 GB.
- GPU recomendadas para bfloat16: NVIDIA A100 40/80 GB, H100, L40S, RTX A6000; para 4-bit puede ejecutarse en RTX 4090 (24 GB), RTX 3090 (24 GB) e incluso GPUs de 8-12 GB con cuantización agresiva.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización 4-bit u 8-bit; en bfloat16 requiere al menos 16 GB, por lo que una RTX 4080 de 16 GB estaría al límite.
- Opciones de despliegue: transformers (documentado), vLLM (mencionado en la model card), text-generation-inference (tag), llama.cpp/Ollama (no documentado explícitamente, pero posible al ser un transformer Qwen2.5 estándar).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MedQA | MedMCQA | PubMedQA | Licencia |
|---|---|---|---|---|---|---|
| AxonMed-7B | 7B | no disponible | 64,10% | 61,15% | 75,80% | Apache 2.0 |
| OpenBioLLM-8B | 8B | no disponible | 58,99% | 56,91% | 74,12% | Llama 3 (uso comercial con restricciones) |
| BioMistral-7B | 7B | no disponible | ~53,80% | 51,80% | 74,80% | Apache 2.0 |
| Meditron-7B | 7B | no disponible | ~52,00% | 52,30% | 74,40% | Llama 2 (uso comercial con restricciones) |

AxonMed-7B declara ventaja en los tres benchmarks frente a las alternativas de su clase, con la salvedad de que sus resultados no han sido verificados de forma independiente y de que la model card no detalla la longitud de contexto efectiva ni la metodología exacta de evaluación más allá de la referencia a lm-evaluation-harness.

## Limitaciones y advertencias

- Resultados de benchmarks declarados por el autor y marcados como no verificados; no deben tomarse como evidencia independiente de rendimiento clínico.
- Modelo de 7B parámetros: riesgo de alucinación en contenido médico, especialmente en casos raros o fuera de la distribución de entrenamiento.
- Entrenado principalmente con datos de exámenes indios y USMLE; puede tener sesgos hacia el currículo médico indio y anglófono, con cobertura limitada de otras tradiciones clínicas.
- Idiomas soportados únicamente inglés e hindi; no se documenta soporte de castellano ni de otras lenguas.
- No es un dispositivo médico ni sustituye el juicio clínico profesional; no debe usarse para decisiones diagnósticas o terapéuticas sin supervisión humana.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tiene su propia licencia que debe verificarse para despliegues comerciales.
- Tracción muy baja en Hugging Face (199 descargas, 1 like) y autor con un único modelo publicado; madurez y mantenimiento inciertos.
- No se documentan mecanismos de tool calling, agentes ni contexto extendido más allá del heredado de Qwen2.5.
- La model card incluye inconsistencias menores entre la tabla principal y la evolución por etapas (PubMedQA 75,80% frente a 75,40%), lo que aconseja cautela en la interpretación de las cifras.

## Enlaces

- Hugging Face: https://huggingface.co/Saathimed/AxonMed-7B
- DOI Zenodo (informe técnico): https://doi.org/10.5281/zenodo.24143274
- ORCID del autor: https://orcid.org/0009-0006-7093-6762
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset MedMCQA: https://huggingface.co/datasets/medmcqa
- Dataset MedQA USMLE: https://huggingface.co/datasets/GBaker/MedQA-USMLE-4-options
- Dataset PubMedQA: https://huggingface.co/datasets/pubmed_qa
- Dataset medical-o1-reasoning-SFT: https://huggingface.co/datasets/FreedomIntelligence/medical-o1-reasoning-SFT
- Dataset medical_meadow_usmle_self_assessment: https://huggingface.co/datasets/medalpaca/medical_meadow_usmle_self_assessment
- Repositorio de evaluación citado (ruta relativa en la model card): eval_results/results_official_lm_eval.json
