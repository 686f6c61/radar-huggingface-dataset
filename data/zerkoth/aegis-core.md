# Zerkoth/Aegis-Core

## Resumen

Aegis-Core es un proyecto de desarrollo de modelos de lenguaje de código abierto liderado por el autor Zerkoth, cuyo objetivo es construir, entrenar y evaluar modelos experimentales de forma transparente. El primer modelo publicado bajo este paraguas es Aegis-Nano, un transformer decoder-only de apenas 17 millones de parámetros, diseñado como banco de pruebas para documentar decisiones de arquitectura, experimentos de entrenamiento y resultados de evaluación de manera pública.

El modelo emplea una arquitectura transformer decoder-only convencional con 6 capas, 6 cabezas de atención, dimensión de embedding de 384 y un vocabulario de 16.384 tokens. Su ventana de contexto es de solo 256 tokens, lo que lo sitúa en la categoría de modelos de juguete o de investigación más que en la de asistentes de propósito general. El corpus de entrenamiento combina texto en inglés e indonesio.

La relevancia de Aegis-Core no reside en su rendimiento —los propios autores reconocen incoherencia textual y repetición— sino en su valor como ejemplo de desarrollo abierto: publica metodología de entrenamiento, resultados de perplejidad en dos conjuntos de evaluación y una lista explícita de limitaciones. Es un artefacto útil para quienes quieran estudiar el ciclo completo de entrenamiento de un LM pequeño, no para desplegar en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 17.011.584 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles e indonesio |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio ocupa 0,4 GB; no se especifica el formato) |

## Arquitectura y entrenamiento

Aegis-Nano es un transformer decoder-only estándar con 6 capas, 6 cabezas de atención, dimensión de embedding de 384 y vocabulario de 16.384 tokens. No se documentan innovaciones arquitectónicas como atención lineal, mezcla de expertos o decodificación especulativa; se trata de una configuración clásica de escala reducida.

El experimento de entrenamiento v2 se ejecutó durante 10.000 pasos con el optimizador AdamW, un schedule de learning rate coseno y semilla aleatoria 1337. El corpus contiene texto en inglés e indonesio, aunque no se especifica el número total de tokens ni la composición exacta del dataset. No se menciona el uso de RLHF, DPO ni técnicas de alineación posteriores al preentrenamiento. La model card indica que los pesos se publicarán tras las comprobaciones de release y verificación, lo que sugiere que el repositorio puede no contener aún los pesos finales.

## Capacidades

- Generación de texto autoregresiva básica en inglés e indonesio.
- Modelado de lenguaje a nivel de token con vocabulario de 16.384 entradas.
- Capacidad limitada de continuación de texto dentro de ventanas de 256 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión, audio ni otras capacidades especiales.
- El multilingüismo se limita a inglés e indonesio según la model card.

## Casos de uso

- Docencia y formación en entrenamiento de LMs: el modelo sirve como ejemplo reproducible de un pipeline completo (tokenizador, corpus bilingüe, AdamW, schedule coseno) para cursos de introducción al entrenamiento de transformers.
- Investigación sobre perplejidad y contaminación de datasets: la model card documenta evaluaciones con stride 1 y stride 4 en conjuntos "Old" e "Independent", lo que permite estudiar cómo varía la métrica según la metodología de evaluación.
- Reproducción de experimentos de ablación: al fijar semilla 1337 y publicar la configuración, otros investigadores pueden replicar el entrenamiento v2 y comparar curvas de pérdida.
- Pruebas de infraestructura de entrenamiento: con 17 M de parámetros y contexto de 256 tokens, el modelo entrena en una sola GPU consumer, lo que lo hace útil para validar scripts de entrenamiento antes de escalar.
- Generación de texto controlada en entornos de pruebas: para validar pipelines de inferencia (tokenización, decodificación, streaming) sin coste computacional significativo.
- Estudio de sesgos y coherencia en modelos pequeños bilingües inglés-indonesio: la limitación documentada de repetición e incoherencia permite analizar modos de fallo típicos en modelos de baja escala.
- Benchmark de referencia para comparar futuras iteraciones del propio proyecto Aegis-Core (v1 frente a v2 ya está documentado).

## Benchmarks y rendimiento

Los únicos datos publicados son pérdida y perplejidad en dos conjuntos de evaluación:

| Checkpoint | Conjunto | Loss | Perplejidad |
|---|---|---:|---:|
| v1 — paso 2.000 | Old (stride 1) | 6,3760 | 587,6 |
| v1 — paso 2.000 | Independent (stride 4) | 6,3612 | 578,9 |
| v2 — paso 10.000 | Old (stride 1) | 5,3670 | 214,2 |
| v2 — paso 10.000 | Independent (stride 4) | 5,3799 | 217,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los propios autores advierten que la perplejidad no debe interpretarse como medida aislada de calidad y que la independencia del dataset no garantiza ausencia de solapamiento semántico o contaminación.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (17 M de parámetros ≈ 68 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer y también en CPU; la inferencia en CPU es viable para este tamaño.
- Opciones de despliegue: llama.cpp, Ollama, Transformers de Hugging Face o vLLM, siempre que los pesos estén publicados en un formato compatible (no se especifica el formato en la información disponible).
- Latencia y throughput estimados: no disponibles; con 256 tokens de contexto y 17 M de parámetros se espera una latencia de milisegundos en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Aegis-Nano (Aegis-Core) | 17,0 M | 256 | Apache 2.0 | Pesos pendientes de publicación según model card |
| GPT-2 small | 124 M | 1.024 | MIT | Público en Hugging Face |
| TinyLlama 1.1B | 1.100 M | 2.048 | Apache 2.0 | Público en Hugging Face |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Público en Hugging Face |

La comparación es orientativa: Aegis-Nano es un orden de magnitud menor que GPT-2 small y dos órdenes menor que TinyLlama. No se dispone de benchmarks comunes que permitan comparar rendimiento de forma directa.

## Limitaciones y advertencias

- Coherencia textual inconsistente, reconocida explícitamente por los autores.
- Repetición durante la generación, documentada como limitación observada.
- Ventana de contexto muy reducida (256 tokens), insuficiente para la mayoría de aplicaciones conversacionales o de análisis de documentos.
- Sin benchmark de generalización amplia verificado.
- Riesgo elevado de alucinación y de texto incoherente, dado el tamaño y la escala de entrenamiento.
- Idiomas limitados a inglés e indonesio; no se documenta soporte de castellano.
- Los pesos pueden no estar publicados todavía: la model card indica que se publicarán tras las comprobaciones de release y verificación.
- Licencia Apache 2.0 permite uso comercial, pero los términos del dataset y componentes de terceros quedan sujetos a sus propias licencias.
- No apto para producción: el propio proyecto se declara experimental y en desarrollo activo.
- No se documentan sesgos específicos más allá de las limitaciones generales de coherencia y repetición.

## Enlaces

- Hugging Face: https://huggingface.co/Zerkoth/Aegis-Core
- GitHub del proyecto: https://github.com/Zer-security/Aegis-Core
