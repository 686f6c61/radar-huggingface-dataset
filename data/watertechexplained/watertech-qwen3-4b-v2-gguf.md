# WaterTechExplained/WaterTech-Qwen3-4B-v2-GGUF

## Resumen

WaterTech-Qwen3-4B-v2 es un ajuste fino (LoRA en BF16 nativo) del modelo Qwen3-4B de Alibaba, desarrollado por WaterTechExplained. Está especializado en ingeniería de aguas residuales, tratamiento de agua, hidráulica, reutilización con membranas y resolución de problemas normativos sobre el terreno. Su objetivo principal no es sustituir a un manual, sino actuar como motor de razonamiento técnico anclado a contexto RAG, con énfasis en la fidelidad numérica y la negativa controlada ante preguntas fuera de contexto.

El modelo se distribuye como un GGUF monolítico en cuantización Q4_K_M (2,38 GiB) y está pensado para ejecutarse offline, incluso en dispositivos Android sin conectividad. Soporta seis idiomas: inglés, vietnamita, español, japonés, chino simplificado y árabe. Su relevancia actual radica en que los LLM pequeños generalistas tienden a inventar normas, dosis químicas y códigos regulatorios cuando el contexto falta o no coincide; este ajuste busca mitigar ese fallo de forma específica y medible.

No es un modelo de propósito general: su alcance está deliberadamente restringido al dominio del agua y a una interacción de campo rápida, con modo de pensamiento desactivado mediante etiquetas think vacías en el Modelfile incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 (base: Qwen/Qwen3-4B), ajuste fino con LoRA en BF16 nativo |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF monolítico, 2,38 GiB / 2.497.288.000 bytes) |
| Idiomas soportados | en, vi, es, ja, zh, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantización Q4_K_M); base en safetensors no publicada en este repo |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer de 4B parámetros, y se adapta mediante LoRA entrenado en BF16 sobre el modelo base. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos figuran como no disponibles. Sí se indica que el ajuste se orientó a vocabulario técnico exacto del dominio (MLSS, SVI, 7,14 mg CaCO₃/mg NH₄⁺-N, VSR de Van Kleeck, ΔH de Joukowsky, RO CF = 1/(1-R), SBR de 5 fases, o la derogación de Kq/Kf en QCVN 14/40:2025) y a comportamientos de negativa ante contexto ausente o no coincidente.

La evaluación descrita se realizó con decodificación greedy en BF16, `do_sample=False`, prompts idénticos y verificadores automáticos de regex y valores numéricos. El conjunto de prueba consta de 180 casos estratificados retenidos (30 por idioma × 6 idiomas: 15 respondibles, 9 negativos duros fuera de contexto y 6 trampas de dominio no coincidente, semilla 42) más 12 pruebas de humo multilingües. El repositorio incluye el Modelfile para forzar el modo de campo rápido sin pensamiento mediante etiquetas think vacías y grounding numérico estricto.

## Capacidades

- Generación de texto técnico en seis idiomas (en, vi, es, ja, zh, ar) con terminología precisa de ingeniería del agua.
- Razonamiento técnico anclado a contexto RAG: fidelidad numérica del 100 % en el conjunto de evaluación de 90 respuestas respondibles.
- Negativa controlada ante preguntas fuera de contexto o desajustadas (100 % en 90 casos de negativos duros y trampas de dominio no coincidente según la model card).
- Modo de campo rápido sin pensamiento (etiquetas think vacías) mediante Modelfile personalizado.
- Uso desacoplado de la red: apto para despliegue offline y ejecución en dispositivo.
- Cobertura normativa localizada, incluida QCVN 14/40:2025 en vietnamita.
- Soporte conversacional multi-turno según la etiqueta `conversational`.
- Integración con Ollama mediante un único comando.

## Casos de uso

- Asistencia técnica en campo para operarios de depuradora: consultas sobre MLSS, SVI, relaciones C/N o ajustes de dosis respondidas en modo rápido y sin conexión, coherente con el escenario de "salas de bombeo sin señal" descrito por el autor.
- Resolución de incidencias de hidráulica en redes a presión: cálculo y comprobación de golpe de ariete con la fórmula de Joukowsky a partir de datos aportados en contexto, aprovechando la fidelidad numérica del ajuste.
- Dimensionamiento y diagnóstico de procesos biológicos: preguntas sobre SBR de 5 fases o VSR de Van Kleeck con verificación de la terminología y constantes exactas.
- Reutilización con membranas y ósmosis inversa: comprobación de factor de concentración (CF = 1/(1-R)) en el contexto de recuperación de agua.
- Asistencia normativa regulatoria localizada: consultas sobre QCVN 14/40:2025 y derogación de Kq/Kf para usuarios vietnamitas, sin invención de códigos normativos.
- Atención en seis idiomas para equipos internacionales: soporte de documentación y consultas técnicas en español, árabe, japonés y chino simplificado con un único modelo de 4B.
- Tool de negativa segura en flujos de cumplimiento: si el contexto de planta o la norma solicitada no está presente, el modelo rechaza en lugar de inventar, lo que reduce el riesgo en entornos regulatorios.
- Asistente en dispositivo Android para inspección offline, como plantea el autor con la app que ejecuta los modelos de 1,7B y 4B en el propio terminal.

## Benchmarks y rendimiento

La model card publica una comparativa directa entre el Qwen3 base y las variantes WaterTech sobre el conjunto de 192 pruebas (180 retenidas + 12 de humo). La evaluación se realizó en BF16 con decodificación greedy; los tamaños indicados en la primera columna corresponden a la cuantización Q4_K_M distribuida.

| Modelo | Tamaño Q4_K_M | Humo (12) | Fidelidad numérica (90) | Negativa falsa (↓) | Negativa duro fuera de contexto (54) | Negativa trampa de dominio (36) | Negativa total anti-alucinación (90) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3-1.7B (base) | ~1,06 GiB | 10/12 | 97,8 % | 0,0 % | 37,0 % | 11,1 % | 26,7 % |
| WaterTech-Qwen3-1.7B-v3.3 | 1,06 GiB | 12/12 | 100,0 % | 1,1 % | 98,2 % | 97,2 % | 97,8 % |
| Qwen/Qwen3-4B (base) | ~2,38 GiB | 11/12 | 98,9 % | 0,0 % | 63,0 % | 44,4 % | 55,6 % |
| **WaterTech-Qwen3-4B-v2 (este modelo)** | **2,38 GiB** | **12/12** | **100,0 %** | **0,0 %** | **100,0 %** | **100,0 %** | **100,0 %** |
| Qwen/Qwen3-8B (base) | ~4,68 GiB | 12/12 | 98,9 % | 1,1 % | 61,1 % | 38,9 % | 52,2 % |
| WaterTech-Qwen3-8B-v1 | 4,68 GiB | 12/12 | 100,0 % | 0,0 % | 98,2 % | 100,0 % | 98,9 % |

Desglose por idioma de WaterTech-Qwen3-4B-v2: fidelidad numérica 100,0 %, negativa falsa 0,0 %, negativa duro fuera de contexto 100,0 %, negativa trampa de dominio 100,0 % y negativa total 100,0 % en vietnamita, inglés, español, japonés, chino y árabe.

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 2,38 GiB en disco; en CPU/GPU con esta cuantización el peso ronda los 2,4 GB de memoria, más overhead de contexto y KV cache no documentado.
- GPU recomendadas: al tratarse de un 4B en Q4_K_M, el modelo cabe cómodamente en cualquier GPU consumer reciente (RTX 4060/3060 12 GB o superior); también es viable en GPU de centros de datos como A100 o H100.
- Cabida en GPU consumer: sí, en tarjetas con 4 GB o más de VRAM para esta cuantización, aunque el autor no incluye una tabla de requisitos explícita.
- Opciones de despliegue: Ollama es el canal principal, con un comando (`ollama run hf.co/WaterTechExplained/WaterTech-Qwen3-4B-v2-GGUF:Q4_K_M`) o mediante el Modelfile incluido; el formato GGUF también permite ejecución con llama.cpp. La model card no documenta soporte verificado en vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Ejecución en dispositivo: el autor menciona una app Android offline que ejecuta los modelos 1,7B y 4B en el propio terminal sin conectividad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento anti-alucinación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaterTech-Qwen3-4B-v2 (este) | 4B | no disponible | 100,0 % negativa total (90) / 100,0 % fidelidad numérica | Apache-2.0 | GGUF Q4_K_M en Hugging Face y Ollama |
| Qwen/Qwen3-4B (base) | 4B | no disponible en la ficha | 55,6 % negativa total / 98,9 % fidelidad numérica | Apache-2.0 | Pesos y derivados en Hugging Face |
| WaterTech-Qwen3-1.7B-v3.3 | 1,7B | no disponible | 97,8 % negativa total / 100,0 % fidelidad numérica | Apache-2.0 | GGUF 1,06 GiB en el mismo autor |
| WaterTech-Qwen3-8B-v1 | 8B | no disponible | 98,9 % negativa total / 100,0 % fidelidad numérica | Apache-2.0 | GGUF 4,68 GiB en el mismo autor |
| Qwen/Qwen3-8B (base) | 8B | no disponible en la ficha | 52,2 % negativa total / 98,9 % fidelidad numérica | Apache-2.0 | Pesos y derivados en Hugging Face |

La ventaja de esta variante frente al Qwen3-4B base aparece exclusivamente en los ejes de negativa y fidelidad numérica; el resto de capacidades heredadas del modelo base no se evalúan en los informes del autor.

## Limitaciones y advertencias

- No es un sustituto memorizado de manual: el autor declara explícitamente que está diseñado para funcionar como motor de razonamiento anclado a contexto RAG (438 fichas verificadas de normas y procesos más Semantic Router v5 en la web lab y en la app Android).
- Los resultados del 100 % proceden de un conjunto de prueba de 192 casos con verificadores automáticos sobre el dominio del agua; no son un aval de rendimiento generalista ni de comportamientos fuera de ese dominio.
- La fidelidad numérica y la negativa anti-alucinación dependen de que el contexto de ingeniería se proporcione y se ajuste a la pregunta; en ausencia de una integración RAG los resultados podrían degradarse.
- Sesgos conocidos: no se documentan en la model card; hereda los sesgos del Qwen3-4B base no evaluados.
- Riesgo de alucinación: el autor muestra un fallo concreto del Qwen3-4B base (invención de un código normativo inexistente, QCVN 61:2014/BYT) que este ajuste busca evitar; no existe garantía fuera de la distribución de casos observada.
- Limitaciones de idioma: cobertura declarada de seis idiomas (en, vi, es, ja, zh, ar); no se documenta calidad en otros idiomas.
- Longitud de contexto: no disponible en la información proporcionada.
- Licencia Apache-2.0 heredada del Qwen3-4B base; compatible con uso comercial, sujeto a los términos completos de la licencia.
- Repositorio recién creado (28 de diciembre de 2026) con 0 descargas y 0 likes; no hay evidencia de uso externo en producción.
- La cuantización Q4_K_M introduce pérdida de precisión frente a BF16; las métricas del autor se publican, según indica, sobre decodificación BF16, por lo que en la variante Q4_K_M los números pueden variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaterTechExplained/WaterTech-Qwen3-4B-v2-GGUF
- Modelo en Hugging Face (1.7B): https://huggingface.co/WaterTechExplained/WaterTech-Qwen3-1.7B-v3.3-GGUF
- Modelo en Hugging Face (8B): https://huggingface.co/WaterTechExplained/WaterTech-Qwen3-8B-v1-GGUF
- Web lab interactivo y app offline: https://watertechexplained.tech/
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Informes de evaluación adjuntos en el repositorio: `base_qwen3_head_to_head.json` y `watertech-qwen3-4b-v2-6lang_eval_report.json` (no se incluye URL directa de estos archivos en la información proporcionada)
- Modelfile para Ollama: incluido en el propio repositorio del modelo
