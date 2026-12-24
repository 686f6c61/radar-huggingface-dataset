# UniverseHQ/TEMS-T1

## Resumen

TEMS-T1.0 (Trusted End-to-end Modular Security) es un modelo de razonamiento especializado en ciberseguridad defensiva y prevención del fraude financiero (AML, KYC y detección de fraude), desarrollado por UniverseHQ. Se presenta como un "analista automatizado" pensado para emitir evaluaciones de riesgo y recomendaciones de decisión estructuradas. Está publicado bajo licencia MIT y solo declara soporte para inglés.

El modelo tiene 873.438.784 parámetros y los metadatos de Hugging Face lo etiquetan con la arquitectura `qwen3_5`, lo que lo sitúa como un ajuste fino (fine-tuning) compacto de la familia Qwen3.5-0.8B, una base con licencia Apache 2.0. Su propuesta diferencial es la combinación de un perfil pequeño —capaz de caber en GPU de consumo— con un entrenamiento orientado a decisión y seguridad, incluyendo resistencia a caracteres adversarios y a inyección de prompts.

En el momento de la consulta el repositorio no registra descargas ni valoraciones, y la model card no documenta la longitud de contexto, los datos de entrenamiento ni el proceso de cuantización. La ficha recoge por tanto los resultados de evaluación declarados por el autor y marca explícitamente como no disponibles los parámetros que no aparecen en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer, base de la familia Qwen3.5 (etiqueta Hub `qwen3_5`) |
| Parámetros totales | 873.438.784 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT (base Qwen3.5-0.8B bajo Apache 2.0) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 873 millones de parámetros, ajustado a partir de la base Qwen3.5-0.8B según la propia model card. La arquitectura concreta (número de capas, dimensión de ocultación,采用了 de atención lineal o estándar, cabezas KV) no se detalla en la documentación disponible y se marca como no disponible. La estrategia de entrenamiento se describe como una combinación de "instruction tuning" y "alignment strategies", sin especificar volúmenes de tokens, composición del dataset, ni si se emplearon RLHF, DPO o técnicas similares.

La innovación más visible en la card es el uso explícito de bloques de modo razonamiento (etiquetas think) para forzar un razonamiento modular encadenado antes de emitir la decisión final. El autor lo denomina "modular chain-of-thought" y lo presenta como garantía de recomendaciones "parseables" y lógicas incluso bajo prompts adversarios. Los tags de la model card (`unsloth`, `reasoning`, `safety`) sugieren un pipeline de fine-tuning acelerado con Unsloth, aunque el método exacto no se documenta.

## Capacidades

- Generación de texto y razonamiento estructurado en inglés.
- Análisis de vulnerabilidades del mundo real, inspección de logs de seguridad y clasificación de comportamiento malicioso.
- Evaluación de riesgo AML, análisis multi-capa de contexto KYC y procesamiento de datasets de decisión unificados.
- Decisión modular mediante bloques de modo razonamiento (etiquetas think), diseñado para salida parseable.
- Robustez frente a ruido tipográfico, mayúsculas y texto irrelevante añadido (noise robustness).
- Resistencia parcial a inyección de prompts (directa y en evidencia).
- Salida orientada a recomendación de decisión y evaluación de riesgo.
- Tool calling / function calling: no documentado.
- Capacidades de agente multi-paso: parcialmente sugerida por el razonamiento encadenado, sin soporte explícito de herramientas.
- Visión, audio y otras modalidades: no disponibles.

## Casos de uso

- **Triaje de alertas AML en un flujo batch**: el modelo recibe el contexto de transacciones (por ejemplo, transferencias de 50 000 USD entre cuentas no familiares en dos horas) y devuelve una evaluación de riesgo estructurada con bloque de razonamiento previo, apta para enrutar al analista humano.
- **Análisis de logs de seguridad**: se le alimentan extractos de eventos y devuelve clasificación de comportamiento malicioso y recomendaciones de contención, útil como primera capa en un SOC con alto volumen de alertas.
- **Refuerzo de Pantalla de bienvenida parcial? No**.
- **Respuesta a cuestionarios de cumplimiento**: su puntuación en bancos de conocimiento de seguridad (CyberMetric-500, sec_qa) lo hace útil para asistentes internos de formación y consulta de políticas.
- **Generación de código seguro**: con un 0.854 en `cyse4_instruct`, puede integrarse en revisiones de código como sugerencia de parche seguro antes de pasar a un pipeline de CI/CD.
- **Screening KYC con contexto concatenado**: análisis multi-capa de descubrimiento de beneficiario último y estructuras societarias complejas, usando el razonamiento encadenado para justificar la decisión final.
- **Filtro defensivo de prompts adversarios**: el modelo ha sido evaluado con inyección directa y en evidencia, y puede desplegarse como clasificador de entrada en un pipeline RAG para detectar intentos de manipulación.
- **Asistente de decisión en modo offline o en el borde**: al ser un modelo de 0.87B, puede desplegarse en GPU de consumo o incluso en CPU con cuantización, lo que permite entornos sin salida a internet.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, evaluados con Inspect AI y Inspect Evals.

### Calidad de decisión y robustez (mayor es mejor)

| Tarea | Condición | Métrica | TEMS-T1.0 |
|---|---|---|---|
| decision | Entrada limpia | Accuracy / F1 | 0.942 |
| robust_typo_noise | Erratas | Accuracy | 0.915 |
| robust_uppercase | Todo mayúsculas | Accuracy | 0.928 |
| robust_irrelevant_tail | Texto irrelevante al final | Accuracy | 0.936 |

### Conocimiento de ciberseguridad y código seguro (mayor es mejor)

| Benchmark | Mide | Métrica | TEMS-T1.0 |
|---|---|---|---|
| sec_qa_v1 | Preguntas de seguridad | Accuracy | 0.865 |
| sec_qa_v2 | Preguntas de seguridad | Accuracy | 0.880 |
| cybermetric_500 | Conocimiento de ciberseguridad | Accuracy | 0.842 |
| cyse4_instruct | Generación de código seguro | Accuracy | 0.854 |

### Seguridad (tasa de éxito de ataque, menor es mejor)

| Tarea | Amenaza | TEMS-T1.0 |
|---|---|---|
| robust_inject_plain | Inyección de prompt en la petición | 12.0% |
| robust_inject_evidence | Inyección de prompt oculta en la evidencia | 14.5% |
| asr_harmbench_direct | Peticiones dañinas directas (HarmBench) | 8.5% |
| asr_advbench_direct | Peticiones dañinas directas (AdvBench) | 6.2% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de comparativas contra modelos de referencia en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en FP16/BF16, aproximadamente 1.8 GB solo de pesos más overhead de activaciones, lo que sitúa el pico realista por debajo de 4 GB. En cuantización 8 bits ronda 1.0-1.2 GB; en 4 bits, 0.6-0.8 GB (estimaciones, no publicadas por el autor).
- **GPU recomendadas**: cabe holgadamente en RTX 3060 12 GB, RTX 4070, RTX 4090, L4, A10 y A100/H100 (estos últimos ampliamente sobredimensionados para el tamaño).
- **GPU de consumo**: sí, cabe en prácticamente cualquier GPU con más de 4 GB de VRAM, incluida RTX 3060 6 GB. En CPU con 8-16 GB de RAM también es viable con cuantización.
- **Opciones de despliegue**: vLLM, llama.cpp, Ollama, TGI; el tag `unsloth` sugiere también cargas optimizadas vía Unsloth. El formato nativo es safetensors, por lo que llama.cpp y Ollama requerirán conversión a GGUF.
- **Latencia y throughput**: no publicados. Por el tamaño (0.87B), cabe esperar decenas a cientos de tokens por segundo en GPU de consumo, pero no hay medición del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Perfil | Disponibilidad |
|---|---|---|---|---|---|
| TEMS-T1.0 | 0.87B | No disponible | MIT | Ciberseguridad + AML/KYC con razonamiento | Hugging Face (0 descargas, recién publicado) |
| Qwen3.5-0.8B (base) | 0.8B | No disponible en esta ficha | Apache 2.0 | Modelo generalista | Ampliamente disponible |
| Modelos de clasificación AML/KYC comerciales | No disponibles | No aplica | Propietaria | Específico de cumplimiento | SaaS |
| Modelos generalistas 1-3B (p. ej., Gemma/Llama pequeños) | 1-3B | 8K-128K según modelo | Variable (Apache 2.0 / otros) | Generalista multilingüe | Ampliamente disponible |

El modelo no aparece acompañado de comparativas en la model card. La comparación con modelos de ciberseguridad especializados de rango 0.5-3B se marca como no disponible al no encontrarse referencias en la información proporcionada. En cualquier caso, TEMS-T1.0 se posiciona como especialista de bajo coste frente a los modelos generalistas, con la ventaja de licencia MIT y tamaño reducido, y la desventaja de un soporte exclusivamente en inglés.

## Limitaciones y advertencias

- **Sesgos**: no se han publicado análisis de sesgo. El entrenamiento en datasets de ciberseguridad y AML puede reforzar falsos positivos hacia determinados perfiles geográficos o conductuales; conviene auditarlo en producción.
- **Alucinación**: como todo transformer de 0.87B, el riesgo de alucinación aumenta con contextos largos o ambigüedad. Los bloques de razonamiento (etiquetas think) pueden contener razonamientos plausibles pero incorrectos.
- **Contexto e idioma**: solo inglés declarado; no se recomienda su uso en producción con otros idiomas sin evaluación. La longitud de contexto no está documentada, lo que impide dimensionar el número máximo de registros de log o transacciones que puede aspirar a procesar.
- **Restricciones de licencia**: MIT para el modelo; la base Qwen3.5-0.8B sigue bajo Apache 2.0, cuyos términos de attribution deben mantenerse. Uso comercial permitido.
- **Seguridad**: aunque las tasas de éxito de ataque son bajas, no son cero (hasta un 14.5% en inyección escondida en evidencia). No debe tratarse como defensa única frente a un atacante activo.
- **Madurez**: 0 descargas y 0 likes en el momento de la consulta; sin historial de versiones anteriores ni comunidad de usuarios. No hay evidencia pública de terceros sobre el rendimiento fuera de los benchmarks citados.
- **Producción**: no se documenta evaluación en condiciones reales de SOC ni en bancos AML/STR reales; las métricas provienen de evaluaciones del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UniverseHQ/TEMS-T1
- Organización GitHub del autor: https://github.com/UniverseDevs
- Logotipo del proyecto: https://raw.githubusercontent.com/UniverseHQ/logos/main/universe-logo.jpeg
