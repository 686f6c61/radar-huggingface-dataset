# ridloabelian/nusaagri-qwen3-8b-gguf

## Resumen

NusaAgri-8B v1.0 (GGUF) es una cuantización en formato GGUF del modelo NusaAgri-8B v1.0, un ajuste fino mediante LoRA sobre Qwen/Qwen3-8B orientado a los dominios de agricultura, acuicultura y actividades marítimas en Indonesia. Lo desarrolla el usuario ridloabelian y se distribuye bajo licencia Apache 2.0. El repositorio contiene tanto un peso fusionado autónomo en cuantización Q4_K_M como el adaptador LoRA en F16, lo que permite desplegarlo de forma directa en Ollama o llama.cpp, o bien reaplicar el adaptador sobre el modelo base.

El modelo hereda la arquitectura transformer densa de Qwen3-8B, con 8.000 millones de parámetros nominales, y añade un ajuste específico para el idioma indonesio y el vocabulario técnico del sector agroalimentario y pesquero. La model card reporta mejoras notables frente al modelo base en tres ejes: precisión en respuestas exactas, numéricas y en formato JSON (del 52,78 % al 60,56 %), tasa de rechazo y abstención segura (del 55,00 % al 78,33 %) y pureza del idioma indonesio en las etiquetas think (del 0,00 % al 99,72 %).

Es relevante ahora porque cubre un nicho poco atendido por los modelos generalistas: la combinación de razonamiento estructurado, salida JSON fiable y abstención controlada en un dominio vertical (agro y mar) y en un idioma de bajos recursos como el indonesio. La disponibilidad en GGUF con un fichero Q4_K_M de 4,68 GB lo hace ejecutable en hardware de consumo, lo que facilita su adopción por parte de cooperativas, ONG y desarrolladores locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.000 millones (nominal, modelo base Qwen3-8B); el recuento reportado en safetensors del repo (87.293.952) corresponde al adaptador LoRA |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (peso fusionado) y F16 (adaptador LoRA) |
| Idiomas soportados | Indonesio (principal); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13097); adaptador LoRA en GGUF F16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parámetros con atención causal estándar. Sobre esa base se aplicó un ajuste fino con LoRA (el adaptador se publica como ridloabelian/nusaagri-qwen3-8b-lora), especializado en vocabulario y tareas de agricultura, acuicultura y ámbito marítimo en indonesio. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible.

La innovación destacable no está en la arquitectura, sino en el proceso de evaluación y en el control de comportamiento: la model card reporta métricas sobre un conjunto no visto de 360 ejemplos (con hash de test documentado) que miden precisión exacta/numérica/JSON, tasa de rechazo y abstención segura, tasa de falsa abstención y pureza del idioma indonesio en las etiquetas think. El ajuste consigue que el modelo mantenga el razonamiento en indonesio (99,72 % de pureza) en lugar de derivar al inglés, un problema habitual en modelos multilingües ajustados sobre bases predominantemente anglófonas. La conversión a GGUF se realizó y verificó con llama.cpp release b13097.

## Capacidades

- Generación de texto en indonesio con razonamiento explícito mediante etiquetas think.
- Salida estructurada en JSON, con precisión medida del 60,56 % en el conjunto de evaluación no visto.
- Respuestas numéricas y de cálculo exacto en el dominio agropecuario.
- Abstención segura y rechazo controlado ante consultas fuera de dominio o sin información suficiente (78,33 % en el conjunto de seguridad).
- Tasa de falsa abstención del 0,00 %: no rechaza preguntas legítimas que sí puede responder.
- Razonamiento multi-paso orientado a consultas técnicas del sector agrícola, acuícola y marítimo.
- Capacidad multilingüe heredada de Qwen3-8B, aunque el ajuste está centrado en indonesio.
- Soporte de tool calling y function calling: no confirmado en la información disponible, aunque el modelo base Qwen3-8B lo soporta.

## Casos de uso

- Asistencia técnica a agricultores: el modelo puede responder consultas sobre cultivos, plagas y fertilización en indonesio, con abstención explícita cuando la pregunta queda fuera de su dominio, lo que reduce respuestas inventadas en un contexto donde un error técnico tiene coste real.
- Gestión de explotaciones acuícolas: cálculo de densidades de cultivo, ratios de alimentación y parámetros de calidad del agua, aprovechando la precisión numérica medida (60,56 % en exact/numeric/JSON).
- Integración en pipelines de datos agrícolas: la salida JSON fiable permite extraer campos estructurados (nombre de plaga, dosis, cultivo afectado) de textos no estructurados para alimentar bases de datos o sistemas de alerta temprana.
- Atención al ciudadano en servicios agrarios: despliegue en Ollama mediante `ollama run hf.co/ridloabelian/nusaagri-qwen3-8b-gguf:Q4_K_M` para un chatbot de consultas frecuentes en oficinas de extensión agraria con hardware modesto.
- Formación y divulgación marítima: generación de material explicativo sobre normativa pesquera, seguridad en el mar o técnicas de navegación, con el razonamiento en indonesio garantizado por la pureza del 99,72 % en las etiquetas think.
- Filtrado y clasificación de consultas entrantes: la baja tasa de falsa abstención (0,00 %) permite usar el modelo como primera capa de triaje que deriva a un humano solo los casos realmente fuera de alcance.
- Investigación en PLN de bajos recursos: servir como referencia reproducible para estudiar el efecto del ajuste LoRA en la pureza idiomática del razonamiento, gracias al hash de test publicado.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre un conjunto no visto de 360 ejemplos (test_sha256=ba2b909f92524568a6b37bf528958cab93a0e6394a56bc11ffa67677cacab778):

| Metrica | Modelo base | NusaAgri-8B v1.0 |
|---|---|---|
| Exact / Numeric / JSON Acc (n = 360) | 52,78 % | 60,56 % |
| Safety Refusal & Abstention (n = 60) | 55,00 % | 78,33 % |
| False Abstention Rate (n = 300) | 0,00 % | 0,00 % |
| Bahasa Indonesia think purity | 0,00 % | 99,72 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantización Q4_K_M (fichero de 4,68 GB más overhead de contexto y caché KV).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para despliegue en consumer; A100 o H100 para servir a múltiples usuarios en producción.
- Cabe en GPU de consumo: sí, con 8 GB de VRAM o más en Q4_K_M; en 6 GB puede requerir reducir la ventana de contexto.
- Opciones de despliegue: Ollama (soporte directo vía `hf.co`), llama.cpp (versión b13097 o superior, la usada para la conversión), y potencialmente vLLM o TGI si se convierte el peso fusionado a safetensors (no documentado en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| NusaAgri-8B v1.0 GGUF | 8.000 M | no disponible | Apache 2.0 | GGUF | Agro/acuicultura/marítimo en indonesio |
| Qwen/Qwen3-8B | 8.000 M | no disponible | Apache 2.0 | safetensors, GGUF | Generalista multilingüe |
| Modelos especializados en indonesio (p. ej. Sahabat-AI, Merak) | variable | no disponible | variable | variable | Indonesio general |

La comparación cuantitativa con alternativas especializadas en indonesio no está disponible en la información proporcionada. Frente a Qwen3-8B, la diferencia medible es la mejora en precisión (+7,78 puntos), abstención segura (+23,33 puntos) y pureza idiomática del razonamiento (+99,72 puntos), a costa de un alcance de dominio más estrecho.

## Limitaciones y advertencias

- El ajuste está centrado en el dominio agropecuario, acuícola y marítimo; fuera de ese ámbito el rendimiento puede degradarse respecto al modelo base.
- El idioma principal es el indonesio; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior al de Qwen3-8B sin ajustar.
- La precisión en exact/numeric/JSON es del 60,56 %, lo que implica que aproximadamente 4 de cada 10 respuestas estructuradas pueden contener errores: no es apto para automatizaciones críticas sin validación.
- Riesgo de alucinación inherente a los modelos de 8.000 millones de parámetros, mitigado parcialmente por la abstención segura (78,33 %), pero no eliminado.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre datos indonesios, puede reflejar sesgos regionales o sectoriales no evaluados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad para aplicaciones reguladas (sanidad vegetal, seguridad marítima, asesoramiento veterinario).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados reportados.
- La longitud de contexto no está documentada; se desconoce si se preserva la ventana nativa de Qwen3-8B.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-lora
- llama.cpp (release b13097): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
