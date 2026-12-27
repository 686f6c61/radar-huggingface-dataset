# sudhanshu42844/medsparse-oncotrace-dpo-v2

## Resumen
MedSparse OncoTrace DPO v2 es un modelo de lenguaje de 40,6 millones de parámetros desarrollado por Sudhanshu Shukla (Sudhanshu Shukla's AI Lab) dentro del proyecto MedSparse OncoTrace. Se trata de un Mixture-of-Experts disperso de arquitectura propia inspirada en Mixtral (no son pesos oficiales de Mistral ni Mixtral), entrenado desde cero para preguntas y respuestas sobre literatura oncológica y de vacunas contra el cáncer. Deriva de un modelo base SFT (`medsparse-healthcare-miriad-sft`) mediante preentrenamiento continuado con PubMed y un ajuste final con DPO sobre un currículo de cáncer y vacunas de MIRIAD.

El modelo ocupa la franja de modelos muy pequeños orientados a investigación: 4 capas, dimensión oculta 384, atención híbrida con ventana deslizante de 512 tokens y atención global con attention sinks, GQA con 6 cabezas de consulta y 2 de clave/valor, 16 expertos enrutados (top-8) más un experto compartido por capa, vocabulario BPE de 30.001 tokens y contexto de 4.096 tokens. Su relevancia es metodológica más que práctica: documenta un pipeline completo de SFT, preentrenamiento continuado y DPO con evaluación pública de resultados, incluidos datos desfavorables como unas puntuaciones a nivel de azar en benchmarks de exámenes médicos.

Se publica con licencia Apache-2.0, formato PyTorch nativo (`model.safetensors`, no compatible con `AutoModel` de Transformers) y código propio en `medsparse/`. El autor lo etiqueta explícitamente como solo para investigación y no apto para asesoramiento médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts disperso propio (`MixtralLM`), 4 capas, GQA 6 query / 2 KV heads, atención híbrida sliding-window (512) / global con attention sinks, 16 expertos enrutados (top-8) + 1 experto compartido por capa |
| Parametros totales | 40.566.936 (40,57 M), todos entrenados sin LoRA |
| Parametros activos | No disponible (top-8 de 16 expertos enrutados más el compartido; el desglose exacto por token no se publica) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (repositorio solo en safetensors en precisión nativa) |
| Idiomas soportados | Inglés únicamente |
| Licencia | Apache-2.0 (pesos y código) |
| Formato de pesos | `model.safetensors` en PyTorch nativo, no compatible con `AutoModel` de Transformers; requiere el código del paquete `medsparse/` |

## Arquitectura y entrenamiento
La arquitectura es un MoE disperso de 4 capas y dimensión oculta 384, con normalización por grupo en la atención (GQA con 6 cabezas de consulta y 2 de clave/valor para reducir memoria de caché KV), atención híbrida que combina ventana deslizante de 512 tokens con capas de atención global equipadas con attention sinks, y 16 expertos enrutados con selección top-8 más un experto compartido en cada capa. El vocabulario es BPE de 30.001 tokens y el contexto máximo es de 4.096 tokens. La conversión desde la v1 SFT fue preservadora de función, es decir, se transformó el modelo sin perder lo aprendido antes de continuar el entrenamiento.

El entrenamiento se organizó en tres etapas. Primero, SFT sobre MIRIAD (versión 1 de 38,8 M parámetros, publicada como `medsparse-healthcare-miriad-sft`). Segundo, preentrenamiento continuado sobre MedRAG/PubMed (23,9 millones de abstracts) durante 142.513 pasos y 2.100 millones de tokens, con sobremuestreo de los estratos oncológicos e intercalado de replay de preguntas y respuestas de MIRIAD cada 5 pasos; la entropía cruzada en PubMed reservado bajó de 6,57 a 2,80. Tercero, DPO de parámetros completos durante 1 época sobre el currículo de cáncer y vacunas de MIRIAD: los pares emparejan la respuesta de referencia de MIRIAD como "chosen" con una muestra propia del modelo como "rejected", descartando las rechazadas con F1 de palabra superior a 0,5 y las truncadas por longitud, y sin penalizar el token de fin de secuencia en las rechazadas. La pérdida combina DPO con β 0,3, NLL con peso 1,0 sobre la respuesta elegida y las pérdidas de balanceo de carga del MoE, con tasa de aprendizaje 1e-6 durante 1.840 pasos. La selección de checkpoint se hizo por calidad de respuesta (F1 en 200 preguntas reservadas, terminación de respuestas y repetición de 4-gramas) y no por la pérdida DPO, eligiendo el paso 1.000. Todo el entrenamiento se hizo en una sola GPU en la nube, con el mismo split de validación por papers (semilla 42, 2 %) en todas las etapas.

## Capacidades
- Generación de texto en inglés orientada a preguntas y respuestas sobre literatura oncológica, vacunas contra el cáncer y biomedicina general.
- Respuestas en formato de conversación con prompt estructurado `### System / ### User / ### Assistant`, construido automáticamente por `MedicalQAEngine`.
- Ajuste por preferencias (DPO) para reducir repetición de frases: la repetición de 4-gramas bajó de 0,226 a 0,194 respecto al inicio del DPO (en torno a un 14 %).
- Capacidad limitada de razonamiento biomédico: la evaluación en exámenes médicos (MedMCQA, PubMedQA, MMLU médico) arroja resultados a nivel de azar, por lo que no hay evidencia de competencia en razonamiento clínico.
- No dispone de tool calling, function calling, modo de razonamiento explícito, capacidad multimodal ni soporte multilingüe.
- No se documentan capacidades de agente ni de razonamiento multi-paso.

## Casos de uso
- Exploración de metodología de entrenamiento de MoE dispersos: el repositorio documenta un pipeline completo (SFT, conversión preservadora de función, preentrenamiento continuado y DPO con selección de checkpoint por calidad) replicable en proyectos de investigación con recursos limitados.
- Experimentos académicos de preentrenamiento continuado con PubMed: el modelo sirve como caso base pequeño para estudiar el efecto de sobremuestrear dominios oncológicos y de intercalar replay de instrucciones.
- Estudio de DPO a pequeña escala: los datos de evaluación muestran un caso concreto donde DPO reduce repetición sin mejorar la exactitud, y donde un intento anterior sin salvaguardas empeoró el F1 hasta 0,272, lo que lo hace útil como referencia metodológica.
- Laboratorio de evaluación de modelos médicos pequeños: las métricas publicadas (F1 0,353, ROUGE-L 0,275, perplejidad 9,28, terminación 91,5 %) permiten contrastar con nuevas variantes del mismo tamaño en condiciones comparables.
- Generación de borradores divulgativos supervisados: el modelo puede redactar texto fluido en inglés sobre conceptos oncológicos como punto de partida, siempre con verificación humana contra la literatura citada.
- Análisis de arquitecturas híbridas de atención: el uso combinado de ventana deslizante de 512 tokens, atención global con attention sinks y GQA 6/2 permite experimentos didácticos sobre memoria de caché KV y eficiencia en secuencias de hasta 4.096 tokens.
- Integración como componente de prueba en pipelines de Q&A biomédico con RAG: aunque el modelo por sí solo carece de conocimiento fiable, puede usarse como generador ligero de respuestas a partir de contexto recuperado en entornos de desarrollo.

## Benchmarks y rendimiento
Evaluación zero-shot con decodificación codiciosa. Preguntas reservadas de MIRIAD (perplejidad sobre unas 1.000 preguntas, generación sobre 200):

| Modelo | Perplejidad respuesta ref. ↓ | Token F1 ↑ | ROUGE-L ↑ | Termina la respuesta ↑ | 4-gramas repetidos ↓ |
|---|---|---|---|---|---|
| v1 MIRIAD SFT (38,8 M) | 11,53 | 0,350 | 0,274 | 100 % | 0,132 |
| Preentrenamiento continuado PubMed (inicio DPO) | 9,10 | 0,354 | 0,279 | 93 % | 0,226 |
| Este modelo (DPO v2) | 9,28 | 0,353 | 0,275 | 91,5 % | 0,194 |

Benchmarks de exámenes médicos (puntuación por verosimilitud de opciones):

| Benchmark | Este modelo | Inicio DPO | v1 | Punto de referencia |
|---|---|---|---|---|
| MedMCQA validación (4.160) | 28,1 % | 28,0 % | 27,6 % | 25 % (azar) |
| MedMCQA subconjunto oncología (208) | 27,4 % | 29,8 % | 23,6 % | 25 % (azar) |
| PubMedQA etiquetado (1.000) | 33,8 % | 33,7 % | 39,5 % | 55,2 % (siempre "yes") |
| MMLU médico, 6 asignaturas (1.089) | 26,7 % | 26,8 % | 26,6 % | 25 % (azar) |

El propio autor indica que estas puntuaciones están a nivel de azar y que en PubMedQA el modelo queda por debajo del baseline trivial de responder siempre "yes".

## Requisitos de hardware
- VRAM estimada para inferencia: 40,57 M de parámetros en precisión nativa (FP32) ocupan unos 162 MB de pesos; en BF16/FP16, unos 81 MB. El repositorio pesa 0,2 GB. La caché KV con contexto de 4.096 tokens y GQA 6/2 es pequeña, del orden de decenas de megabytes.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no se requieren A100, H100 ni RTX 4090.
- Cabe en CPU y en GPU de consumo básica (GTX 1650, RTX 3050, RTX 4060, incluso iGPU con suficiente memoria compartida).
- Opciones de despliegue: no se publican conversiones a GGUF, vLLM, TGI ni Ollama. El uso previsto es el script `load_model.py` o la clase `MedicalQAEngine` del paquete `medsparse/`, ejecutados desde la carpeta del repositorio con `device="auto"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedSparse OncoTrace DPO v2 | 40,6 M (MoE disperso) | 4.096 | F1 0,353 en MIRIAD reservado; exámenes médicos a nivel de azar | Apache-2.0 | Hugging Face, formato PyTorch nativo |
| MedSparse v1 MIRIAD SFT | 38,8 M | No disponible | F1 0,354 en MIRIAD reservado; MedMCQA oncología 23,6 % | No disponible | Hugging Face |
| MedSparse inicio de DPO (PubMed CPT) | 40,6 M | 4.096 | F1 0,354; perplejidad 9,10; 93 % de terminación | Apache-2.0 | No publicado como modelo independiente |
| Alternativas externas de similar tamaño | No disponible | No disponible | No disponible | No disponible | No disponible |

No se proporcionan en la información disponible modelos comparables de otros autores de la misma categoría (Q&A biomédico con menos de 100 M de parámetros).

## Limitaciones y advertencias
- Errores factuales en texto fluido: el autor señala que, preguntado por cómo funcionan las vacunas de neoantígenos, describe que atacan "antígenos asociados a tumores" cuando los neoantígenos son productos tumor-específicos de mutaciones somáticas.
- Riesgo documentado de invertir hallazgos: versiones anteriores de MedSparse afirmaron que un tratamiento reduce un tipo celular cuando el paper describe un aumento.
- Puntuaciones de exámenes médicos a nivel de azar; en PubMedQA está por debajo del baseline trivial. No debe citarse para preguntas tipo examen.
- Solo inglés; entrenado con abstracts de investigación y Q&A de MIRIAD, no con guías clínicas ni historiales de pacientes.
- Respuestas a veces genéricas y repetitivas, propio del tamaño del modelo.
- El modelo no es compatible con `AutoModel` de Transformers; requiere el código propietario del paquete `medsparse/`.
- El modelo se declara "solo para investigación"; no debe emplearse para diagnóstico, tratamiento, triaje, dosificación ni ninguna decisión clínica.
- Licencia Apache-2.0: permite uso comercial según la licencia, pero la propia model card desaconseja cualquier uso clínico.
- La calibración del selector de checkpoint en el DPO se basó en 200 preguntas reservadas, por lo que la diferencia de F1 entre el inicio del DPO y la versión final (0,354 frente a 0,353) está dentro del ruido.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sudhanshu42844/medsparse-oncotrace-dpo-v2
- Modelo base SFT: https://huggingface.co/sudhanshu42844/medsparse-healthcare-miriad-sft
- Dataset MIRIAD: https://huggingface.co/datasets/miriad/miriad-5.8M
- Dataset MedRAG/PubMed: https://huggingface.co/datasets/MedRAG/pubmed
- Laboratorio del autor: https://su394611-del.github.io
