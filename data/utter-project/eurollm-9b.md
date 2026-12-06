# utter-project/EuroLLM-9B

## Resumen

EuroLLM-9B es un modelo de lenguaje de gran escala desarrollado por el proyecto Utter (consorcio europeo de investigación en IA open source), diseñado específicamente para cubrir las necesidades lingüísticas del continente europeo. Resuelve un problema concreto: la mayoría de los LLM open source de referencia están optimizados para inglés y un puñado de idiomas mayoritarios, dejando desatendidas lenguas oficiales de la UE como el esloveno, el maltés, el gaélico o el estonio. EuroLLM-9B cubre 35 idiomas, incluyendo las 24 lenguas oficiales de la Unión Europea.

El modelo tiene 9.152.319.488 parámetros (aproximadamente 9,15 mil millones) y se distribuye en formato safetensors compatible con la arquitectura Llama, lo que facilita su integración en el ecosistema transformers y en motores de inferencia estándar. Se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, aunque el acceso al repositorio de Hugging Face está restringido y requiere aceptar las condiciones de uso.

Su relevancia actual radica en que ofrece una alternativa europea, con licencia permisiva y cobertura multilingüe amplia, en un momento en que la soberanía tecnológica y el cumplimiento del reglamento europeo de IA son prioridades estratégicas para empresas y administraciones públicas del continente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama) |
| Parametros totales | 9.152.319.488 (≈9,15 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (compatible con cuantizacion estandar via transformers/safetensors) |
| Idiomas soportados | 35 idiomas: en, de, es, fr, it, pt, pl, nl, tr, sv, cs, el, hu, ro, fi, uk, sl, sk, da, lt, lv, et, bg, no, ca, hr, ga, mt, gl, zh, ru, ko, ja, ar, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con PyTorch/transformers) |

## Arquitectura y entrenamiento

EuroLLM-9B emplea una arquitectura transformer decoder-only de tipo Llama, con 9.152.319.488 parámetros densos. El tag `llama` en el repositorio confirma la compatibilidad con la familia de arquitecturas Llama, lo que implica atención multi-cabeza con RoPE y las convenciones habituales de tokenización y generación de esta familia. No se dispone en la información proporcionada de detalles sobre el número de capas, dimensión oculta, número de cabezas de atención ni sobre la composición exacta del dataset de entrenamiento (número de tokens, proporción por idioma, uso de RLHF o DPO).

El modelo forma parte de la iniciativa Utter, un consorcio europeo que agrupa a instituciones de investigación y empresas con el objetivo de desarrollar modelos de lenguaje abiertos y multilingües para Europa. La referencia a los papers arXiv:2202.03799 y arXiv:2402.17733 en los tags sugiere que el entrenamiento se apoya en metodologías documentadas en esos trabajos, aunque la información proporcionada no detalla qué innovaciones técnicas concretas incorpora (por ejemplo, decodificación especulativa, atención lineal o estrategias de mezcla de datos). No se han publicado en la información disponible detalles sobre el proceso de alineación (RLHF, DPO o similares).

## Capacidades

- Generación de texto en 35 idiomas, con especial énfasis en las lenguas oficiales de la Unión Europea (esloveno, maltés, gaélico, estonio, letón, lituano, croata, etc.).
- Razonamiento general y respuesta a preguntas en contexto multilingüe.
- Generación de código y matemáticas (capacidad esperable en un modelo de 9B, aunque no se detallan benchmarks específicos en la información disponible).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información proporcionada.
- Capacidades multilingües amplias: 35 idiomas declarados, incluyendo lenguas de bajos recursos dentro del contexto europeo.
- Capacidad especial de "thinking mode", visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multilingüe en la UE: el modelo puede gestionar conversaciones en las 24 lenguas oficiales de la Unión, lo que permite desplegar un único modelo para soporte en mercados como Polonia, Portugal, Grecia o Malta sin necesidad de modelos específicos por idioma.
- Traducción automática entre lenguas europeas: con 35 idiomas soportados, es adecuado para pipelines de traducción interna en administraciones públicas y empresas con presencia en múltiples países europeos, especialmente para pares de lenguas minoritarias que otros modelos cubren deficientemente.
- Generación de documentación técnica y legal en idiomas locales: útil para redactar borradores de contratos, políticas internas o documentación de producto en esloveno, croata, estonio o maltés, donde los modelos generalistas suelen producir texto de baja calidad.
- Procesamiento de contenido para medios europeos: resumen y clasificación de noticias y contenidos editoriales en múltiples lenguas, aprovechando la cobertura amplia para reducir la dependencia de APIs propietarias.
- Asistentes conversacionales para administraciones públicas: al ser Apache 2.0 y desplegable on-premise, cumple requisitos de soberanía de datos y puede alojarse en infraestructura propia sin enviar información a terceros.
- Investigación en lingüística computacional: sirve como modelo base para fine-tuning en lenguas europeas de bajos recursos (gaélico, maltés, esloveno), donde la disponibilidad de modelos abiertos es escasa.
- Generación de código en equipos europeos: con licencia permisiva y despliegue local, puede integrarse en entornos de desarrollo con requisitos de confidencialidad, aunque su rendimiento en código no está documentado en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18-19 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica para un modelo denso de 9B).
- VRAM estimada en cuantización de 8 bits: aproximadamente 10-11 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 6-7 GB.
- GPU recomendadas para FP16: NVIDIA A100 (40/80 GB), H100, L40S, o GPUs consumer de gama alta con 24 GB (RTX 3090, RTX 4090) para contextos moderados.
- Cabe en GPU consumer: sí, en RTX 3090/4090 con cuantización de 8 o 4 bits, y en FP16 con contexto limitado en GPUs de 24 GB.
- Opciones de despliegue: transformers (nativo), text-generation-inference (TGI, indicado en los tags), vLLM, llama.cpp y Ollama (previa conversión a GGUF), así como endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| EuroLLM-9B | 9,15 B | No disponible | 35 (foco UE) | Apache 2.0 | Gated en HF |
| Llama 3.1 8B | 8 B | 128 K | ~8 principales | Llama 3.1 Community | Abierto con aceptacion |
| Mistral 7B | 7,3 B | 32 K | Principalmente EN/FR | Apache 2.0 | Abierto |
| Gemma 2 9B | 9 B | 8 K | Multilingue limitado | Gemma Terms | Abierto con aceptacion |

La comparativa se basa en características publicas conocidas de cada modelo; los datos de rendimiento de EuroLLM-9B no están disponibles en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de benchmarks.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Sesgos conocidos: no documentados en la información proporcionada; como todo LLM entrenado con datos web, es previsible que presente sesgos de género, culturales y geográficos.
- Riesgo de alucinación: inherente a los modelos de 9B; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- Cobertura desigual entre idiomas: aunque se declaran 35 idiomas, el rendimiento en lenguas de bajos recursos (gaélico, maltés) será previsiblemente inferior al de inglés, alemán o francés.
- Longitud de contexto no especificada: se desconoce la ventana máxima, lo que dificulta planificar despliegues con documentos largos.
- Sin datos de benchmarks: no hay evidencia publicada en la información disponible sobre MMLU, HumanEval, GSM8K u otras evaluaciones estándar, lo que limita la comparación objetiva con alternativas.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar las condiciones de acceso del repositorio gated.
- Para producción: al no haber datos de alineación (RLHF/DPO) ni de evaluación de seguridad, se recomienda validación adicional antes de desplegar en aplicaciones sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/utter-project/EuroLLM-9B
- Paper de referencia 1: https://arxiv.org/abs/2202.03799
- Paper de referencia 2: https://arxiv.org/abs/2402.17733
