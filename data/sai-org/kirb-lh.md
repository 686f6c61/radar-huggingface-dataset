# sai-org/Kirb-LH

## Resumen

Kirb-LH es un modelo de lenguaje causal de tipo Llama publicado por sai-org (mantenido por Kabilan M, SAI) como checkpoint de investigación dentro de la familia Kirb. Está orientado a tareas de matemáticas, razonamiento y generación de texto de horizonte largo, y se distribuye como un modelo compacto pensado para entornos con recursos limitados y como punto de comparación frente a otras versiones de la familia.

El modelo emplea una arquitectura transformer decoder-only con 30 capas, dimensión oculta de 576 y 9 cabezas de atención con GQA (3 cabezas KV), un vocabulario de 49.152 tokens y una ventana de contexto de 8192 tokens. Los pesos publicados suman 162.826.560 parámetros reales según safetensors, aunque la model card declara ~134M, una discrepancia que conviene tener en cuenta al planificar el despliegue.

Su relevancia actual es acotada: se trata de un checkpoint pequeño, solo en inglés y con licencia sin especificar, útil para experimentación reproducible en razonamiento de baja escala, pero no para producción con requisitos de fiabilidad factual o cumplimiento legal. El repositorio incluye un informe de sonda de identidad (`evals/v9_identity_probe.json`) que documenta sensibilidad al formato de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama) con GQA |
| Parametros totales | 162.826.560 (safetensors); la model card declara ~134M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | other (sin archivo de licencia en el repositorio; confirmar antes de uso comercial) |
| Formato de pesos | safetensors (float32) |

Otros datos tecnicos: 30 capas, hidden size 576, 9 cabezas de atencion con 3 cabezas KV, vocabulario de 49.152 tokens, version v9-final (main), tamano del repositorio 23,4 GB.

## Arquitectura y entrenamiento

Kirb-LH es un transformer causal decoder-only con la arquitectura Llama, que combina atención con grouped-query attention (9 cabezas de consulta y 3 de clave/valor) para reducir el coste de memoria del KV cache en contextos de 8192 tokens. La dimensión oculta es de 576 y el vocabulario de 49.152 entradas, con pesos almacenados en float32.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO o ajuste supervisado. La model card no documenta innovaciones técnicas adicionales (decodificación especulativa, atención lineal, modos de razonamiento explícitos) más allá de la arquitectura base. El único artefacto de evaluación incluido es un informe de sonda de identidad que distingue comprobaciones de solapamiento/memorización de mediciones en conjuntos reservados, lo que sugiere cierta preocupación del autor por la trazabilidad de la evaluación, pero no aporta detalles sobre el preentrenamiento.

## Capacidades

- Generación de texto causal en inglés con plantilla de chat (`apply_chat_template`).
- Razonamiento aritmético y matemático de baja complejidad, según la orientación declarada del checkpoint.
- Tareas de razonamiento de horizonte largo dentro de la ventana de 8192 tokens.
- Generación determinista con `do_sample=False` para pruebas reproducibles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso con herramientas.
- No se documenta capacidad de visión, audio ni modo de pensamiento explícito.
- Multilingüismo limitado al inglés según el campo `language` de la model card.

## Casos de uso

- Investigación en modelos pequeños de razonamiento: servir como baseline reproducible para comparar técnicas de ajuste o prompts en tareas matemáticas elementales, dado su tamaño manejable y su contexto de 8192 tokens.
- Evaluación de sensibilidad a prompts: el informe de sonda de identidad incluido permite estudiar cómo varía el comportamiento del modelo según el formato de la plantilla de chat, un fenómeno documentado en la línea Kirb.
- Generación de texto de relleno en pipelines de prueba: usar el modelo como sustituto ligero en tests de integración de sistemas de generación antes de escalar a modelos mayores.
- Educación y demostraciones: ejecutar ejemplos de aritmética simple y resolución de ecuaciones lineales en entornos con GPU de gama baja o CPU.
- Experimentación con GQA y KV cache: analizar el impacto de 3 cabezas KV en el rendimiento y la memoria con secuencias de hasta 8192 tokens.
- Prototipado de asistentes conversacionales en inglés con requisitos de latencia muy bajos, aceptando la limitación de capacidad y la necesidad de revisión humana.
- Comparación dentro de la familia Kirb: emplear este checkpoint como referencia frente a otras versiones (v9-final) para estudiar la evolución del comportamiento del linaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo incluye `evals/v9_identity_probe.json`, un informe de sonda de identidad que no constituye una evaluación de rendimiento en tareas estándar (MMLU, GSM8K, HumanEval, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,65 GB solo para pesos (162,8 M parámetros × 4 bytes), más overhead de activaciones y KV cache; en la práctica, entre 1,5 y 3 GB según longitud de secuencia y batch.
- En cuantización de 8 bits o 4 bits (si se generan variantes, no publicadas): menos de 0,5 GB para pesos, apto para GPU integradas y CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobredimensionada para los pesos; el cuello de botella es el contexto de 8192 tokens y el batch.
- Cabe holgadamente en GPU consumer e incluso en CPU con llama.cpp u Ollama si se convierte a GGUF (no se distribuye ese formato de forma oficial).
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (`endpoints_compatible`); vLLM y llama.cpp requerirían conversión o verificación de compatibilidad no documentada.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kirb-LH (sai-org) | 162,8 M (safetensors) | 8192 | other, sin archivo | Hugging Face | Solo inglés, checkpoint de investigación |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | Hugging Face | Mayor capacidad, licencia clara |
| Qwen2.5-0.5B | 0,49 B | 32768 | Apache 2.0 | Hugging Face | Multilingüe, contexto mucho mayor |
| SmolLM2-135M | 135 M | 8192 | Apache 2.0 | Hugging Face | Tamaño casi idéntico, licencia permisiva |

La comparación con SmolLM2-135M es la más directa por tamaño; la diferencia clave es la licencia (Apache 2.0 frente a "other" sin archivo) y la ausencia de benchmarks publicados en Kirb-LH. No se dispone de datos de rendimiento comparativo para Kirb-LH.

## Limitaciones y advertencias

- Capacidad reducida: con ~135-163 M parámetros, se esperan errores en razonamiento complejo, anclaje en contexto largo y recuperación factual.
- Sensibilidad al prompt: la model card advierte de sensibilidad al formato de identidad y prompt observada en evaluaciones de la línea Kirb; hay que evaluar el formato exacto que se vaya a usar.
- Solo inglés: no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinación: elevado en tareas factuales por el tamaño del modelo; requiere filtrado a nivel de aplicación y revisión humana.
- Sesgos: no documentados explícitamente, pero probables por el corpus de entrenamiento no especificado.
- Licencia: sin archivo de licencia en el repositorio; la model card indica "other" y recomienda confirmar con el editor antes de uso comercial o redistribución.
- Discrepancia de parámetros: 162,8 M reales frente a ~134M declarados; verificar el `config.json` antes de dimensionar infraestructura.
- Uso fuera de alcance: no apto para decisiones legales, médicas, financieras o de seguridad, ni para despliegues no supervisados con alto impacto de errores.
- Sin benchmarks estándar publicados: no se puede afirmar rendimiento de leaderboard sin reproducir el protocolo exacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sai-org/Kirb-LH
- Informe de sonda de identidad: https://huggingface.co/sai-org/Kirb-LH/blob/main/evals/v9_identity_probe.json
- Configuración del modelo: https://huggingface.co/sai-org/Kirb-LH/blob/main/config.json
- Pesos: https://huggingface.co/sai-org/Kirb-LH/blob/main/model.safetensors
- Contacto del autor: sai.org.india@gmail.com
