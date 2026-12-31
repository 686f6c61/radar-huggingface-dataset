# v1sHal8329/nyayabrief-qwen2.5-7b-lora

## Resumen

NyayaBrief es un adaptador LoRA (cabeza de QLoRA en 4 bits) que especializa `Qwen/Qwen2.5-7B-Instruct` como resumidor de sentencias del Tribunal Supremo de la India. Lo publica el usuario `v1sHal8329` en Hugging Face como un repositorio PEFT de unos 0,2 GB, lo que significa que no contiene los pesos completos del modelo base, sino solo las matrices del adaptador que deben fusionarse o cargarse sobre Qwen2.5-7B-Instruct.

El problema que aborda es concreto: los resúmenes de jurisprudencia india (contexto IN-Abs) requieren un dominio legal muy específico, con citas normativas y terminología propia del ordenamiento indio. El autor informa de un ajuste sobre 1.080 sentencias y presenta una evaluación de 100 casos en la que el adaptador supera al modelo base en ROUGE y BERTScore.

Es relevante ahora porque muestra un caso real de especialización vertical de bajo coste (un adaptador de 0,2 GB sobre un transformer denso de 7.000 millones de parámetros), reproducible con recursos de consumo y útil como referencia para pipelines de resumen documental legal. No obstante, se trata de un artefacto de investigación con 0 descargas y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) más adaptador LoRA entrenado con QLoRA en 4 bits |
| Parametros totales | 7.000 millones en el modelo base; el adaptador LoRA no declara su número de parámetros (no disponible) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la del Qwen2.5-7B-Instruct base según el autor, no se indica en la ficha) |
| Tipos de cuantizacion | Entrenamiento QLoRA en 4 bits; los pesos del adaptador se distribuyen en safetensors sin cuantizar; no se documentan GGUF/GPTQ/AWQ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), librería `peft`; tamaño del repo 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre el transformer denso `Qwen/Qwen2.5-7B-Instruct`. El entrenamiento se realizó mediante QLoRA en 4 bits, un esquema en el que la base se congela cuantizada y solo se actualizan las matrices de bajo rango. El conjunto de datos son 1.080 sentencias del Tribunal Supremo de la India pertenecientes al *corpus* IN-Abs (referencia `Law-AI/summarization`, Zenodo `7152317`), orientado a resumen extractivo/abstractivo de documentos legales.

La model card no detalla hiperparámetros de entrenamiento (rango de LoRA, alpha, tasa de aprendizaje, épocas), ni la composición exacta del conjunto, ni si hubo etapas de alineación adicional como RLHF o DPO. Tampoco se documentan innovaciones técnicas más allá del propio esquema QLoRA. La tarea declarada en el pipeline es *summarization*.

## Capacidades

- Generación de resúmenes de documentos legales en el dominio de la jurisprudencia india (contexto IN-Abs).
- Conservación de referencias y citas legales dentro del resumen: el autor reporta un 95,08 % de "Citation Grounded" en la prueba de 100 casos.
- Condicionamiento por instrucciones heredado del modelo base Qwen2.5-7B-Instruct.
- Capacidad multilingüe: no disponible (la ficha no lista idiomas; se desconoce si el ajuste degrada las capacidades multilingües del base).
- Razonamiento general, código o matemáticas: no evaluados en la información proporcionada.
- Soporte de *tool calling* y agentes: no mencionado en la ficha; depende de las capacidades del modelo base y no está verificado tras el ajuste.

## Casos de uso

- Resumen de sentencias para equipos jurídicos: el adaptador convierte resoluciones largas del Tribunal Supremo en resúmenes con citas preservadas, lo que reduce el tiempo de lectura previa de abogados y analistas.
- Indexación y etiquetado de jurisprudencia: el resumen generado sirve como entrada para motores de búsqueda semántica o sistemas de recuperación sobre *corpus* judiciales.
- Informes judiciales internos: un tribunal o despacho puede generar sinopsis preliminares de expedientes antes de la revisión humana.
- Investigación académica en PLN jurídico: línea base reproducible para comparar técnicas de ajuste (LoRA frente a ajuste completo) sobre IN-Abs.
- Sistemas de alerta legislativa: resúmenes automáticos de nuevas sentencias que alimentan boletines periódicos para despachos.
- Preparación de material docente: sinopsis de fallos para asignaturas de derecho con revisión posterior obligatoria.
- Prototipos de asistencia al ciudadano: resúmenes explicativos de decisiones judiciales, siempre con advertencia de que no constituyen asesoramiento legal.

## Benchmarks y rendimiento

El autor publica una evaluación sobre 100 casos del conjunto IN-Abs, comparando el adaptador con Qwen2.5-7B-Instruct sin ajustar:

| Metrica | Qwen2.5-7B base | NyayaBrief (adaptador) | Diferencia |
|---|---|---|---|
| ROUGE-1 | 37,85 | 42,39 | +4,54 |
| ROUGE-2 | 15,86 | 20,26 | +4,40 |
| ROUGE-L | 20,24 | 24,27 | +4,03 |
| BERTScore F1 | 95,27 | 95,64 | +0,37 |
| Citation Grounded % | 97,17 % | 95,08 % | -2,09 puntos |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia del modelo completo: el adaptador puede fusionarse con Qwen2.5-7B-Instruct o cargarse con PEFT sobre la base. En FP16/BF16 se estima una VRAM de aproximadamente 14-16 GB (pesos más activaciones cortas), cifra deducida del tamaño de la base y no publicada por el autor.
- Cuantizaciones del modelo fusionado (4 bits tipo GGUF Q4_K_M) reducirían el requisito a unos 5-6 GB de VRAM, permitiendo ejecución en GPU de consumo como RTX 3060 12 GB o RTX 4070.
- GPU recomendadas para FP16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para lotes moderados.
- Despliegue: el repositorio usa `peft`; el modelo base admite vLLM, TGI y llama.cpp tras fusionar y convertir (no documentado por el autor para este adaptador concreto). Ollama no publica una versión específica de este adaptador.
- Latencia y throughput no disponibles: no se han publicado mediciones.
- El espacio de disco del adaptador (0,2 GB) más la base (unos 15 GB en FP16) determina la huella total del despliegue.

## Comparativa con modelos similares

No se han publicado comparativas con modelos legales específicos en la información disponible. La única referencia de comparación es el propio modelo base sin ajustar:

| Modelo | Parametros | Contexto | ROUGE-L en IN-Abs (100 casos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen2.5-7B-Instruct (base) | 7.000 M | no indicado en la ficha | 20,24 | apache-2.0 | Hugging Face |
| NyayaBrief (este adaptador) | 7.000 M + LoRA | no indicado en la ficha | 24,27 | apache-2.0 | Hugging Face (0 descargas) |

Alternativas legales open source del mismo tamaño (por ejemplo, ajustes sobre Llama o Mistral para resumen jurídico) no han sido evaluadas en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que es una ayuda de resumen con fines de investigación y educativos, y no constituye asesoramiento legal.
- Sobreajuste al dominio: el ajuste se hizo con solo 1.080 sentencias de un único *corpus* (IN-Abs), por lo que la generalización a otros tribunales, jurisdicciones o tipos de documento es incierta.
- La métrica de fidelidad de citas empeora tras el ajuste (95,08 % frente a 97,17 %), lo que indica mayor riesgo de referencias imprecisas en el resumen generado.
- Riesgo de alucinación: como cualquier modelo generativo, puede inventar nombres de partes, fechas o artículos; en dominio legal esto exige revisión humana sistemática.
- Idiomas soportados no documentados; se desconoce el rendimiento en resúmenes jurídicos en inglés o en castellano.
- No hay benchmarks generales publicados: se desconoce si el ajuste LoRA degrada el razonamiento, el código o las matemáticas del modelo base.
- Repositorio prácticamente sin uso (0 descargas, 1 like) y sin hiperparámetros de entrenamiento documentados, lo que dificulta reproducir el ajuste.
- Licencia apache-2.0: permite uso comercial, pero la responsabilidad sobre errores legales derivados del resumen recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/v1sHal8329/nyayabrief-qwen2.5-7b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- *Corpus* IN-Abs de referencia (referencia citada por el autor): Law-AI/summarization, Zenodo `7152317` (no se proporcionó URL directa en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios) en la búsqueda web.
