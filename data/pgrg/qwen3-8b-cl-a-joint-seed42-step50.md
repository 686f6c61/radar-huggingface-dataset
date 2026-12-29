# PGRG/Qwen3-8B-CL-A-Joint-seed42-step50

## Resumen

Qwen3-8B-CL-A-Joint-seed42-step50 es un checkpoint de investigación publicado por el usuario PGRG en Hugging Face. Se trata de un ajuste fino del modelo Qwen3-8B de Alibaba (8.190.735.360 parámetros) obtenido mediante aprendizaje por refuerzo con GRPO sobre el conjunto FinQA, tras un entrenamiento previo en DeepMath y Knights & Knaves. El modelo base declarado es PGRG/Qwen3-8B-DeepMathJoint100-KK-Joint-step50.

El checkpoint corresponde al paso 50 de un entrenamiento con semilla 42 y una etapa final de tipo "Joint" (gradiente completo), en contraposición a la variante "Gp" (gradientes en las posiciones del prompt). No es un modelo pensado para producción general, sino una instantánea experimental que documenta el efecto del entrenamiento por refuerzo en tareas financieras y de razonamiento matemático. El repo pesa 16,4 GB y la exportación es en BF16 para inferencia.

Su relevancia es limitada fuera del contexto de investigación: tiene cero descargas, cero likes, licencia no especificada y una model card mínima centrada en hiperparámetros de entrenamiento. Resulta útil como referencia reproducible de una metodología de RL (GRPO con gradientes conjuntos) sobre Qwen3-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, según etiqueta `qwen3`) |
| Parametros totales | 8.190.735.360 (~8,19 B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (el entrenamiento usó límite de prompt de 4096 tokens y de respuesta de 1024) |
| Tipos de cuantizacion | No disponibles de forma explícita en el repo; exportación publicada en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (carpeta de modelo de transformers; repo de 16,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer de 8,19 mil millones de parámetros en decodificador. El ajuste se realiza en tres fases encadenadas: primero DeepMath, después Knights & Knaves y finalmente FinQA con GRPO durante 50 pasos de optimización. La etapa final emplea la variante "Joint", que actualiza con el gradiente completo, frente a "Gp", que restringe la señal a las posiciones del prompt.

Los hiperparámetros documentados son: 32 preguntas por paso, 8 muestras por pregunta, temperatura 1, top-p 1, límite de prompt de 4096 tokens y límite de respuesta de 1024 tokens. El optimizador es AdamW con parámetros y momentos en FP32, tasa de aprendizaje 1e-6, weight decay de 0,01 y recorte de norma de gradiente a 1. La semilla empleada es 42 y la exportación publicada es el paso 50 final en BF16.

## Capacidades

- Generación de texto y conversación (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento matemático y aritmético, reforzado por el entrenamiento previo en DeepMath.
- Razonamiento lógico tipo "Knights & Knaves" (acertijos de caballeros y escuderos) por la fase intermedia.
- Preguntas y respuestas sobre informes financieros (FinQA) gracias a la fase final con GRPO.
- Compatible con text-generation-inference y con endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reproducción de experimentos de RL: sirve como referencia para comparar la variante "Joint" frente a "Gp" en un mismo entrenamiento con GRPO sobre FinQA, usando la misma semilla y número de pasos.
- Evaluación de olvidamiento catastrófico: permite medir cómo un ajuste RL corto en FinQA afecta a las capacidades matemáticas y lógicas adquiridas en fases previas.
- Investigación sobre preguntas y respuestas financieras: útil para estudiar el comportamiento del modelo en preguntas extraídas de informes financieros a partir de tablas y texto.
- Análisis de gradientes en RL: al usar gradiente completo en vez de solo posiciones del prompt, es un caso práctico para comparar estabilidad de entrenamiento y convergencia en entornos de investigación.
- Estudios de reproducibilidad de checkpoints: con semilla y receta explícitas, se puede resumir el entrenamiento desde el paso anterior y verificar resultados.
- Prototipado de razonamiento paso a paso: el entrenamiento matemático previo puede aprovecharse para experimentos de cadena de razonamiento, siempre con validación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB por los pesos (8,19 B x 2 bytes) más overhead de activaciones y KV cache, del orden de 18-22 GB según longitud de contexto.
- Cuantización a 8 bits: aproximadamente 8-9 GB de pesos, entorno a 10-12 GB totales.
- Cuantización a 4 bits: aproximadamente 4-5 GB de pesos, entorno a 5-7 GB totales, dependiendo de la implementación.
- GPU recomendadas: A100 40 GB o H100 80 GB para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 ajustado o cuantizado; RTX 3090, 4080 o 4060 Ti 16 GB en cuantizaciones 4-8 bits.
- Caben en GPU de consumidor: sí, en 4 bits en tarjetas de 8 GB o más; en BF16, en tarjetas de 24 GB con margen limitado.
- Opciones de despliegue: vLLM, TGI y transformers (por las etiquetas del repo); llama.cpp u Ollama solo si se convierten los pesos a GGUF, no disponible en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| PGRG/Qwen3-8B-CL-A-Joint-seed42-step50 | 8,19 B | No disponible (entrenamiento con prompt de 4096) | No disponible | Checkpoint de investigación de GRPO sobre FinQA |
| PGRG/Qwen3-8B-DeepMathJoint100-KK-Joint-step50 | 8,19 B | No disponible | No disponible | Modelo base del anterior; sin la fase FinQA |
| Qwen3-8B (Alibaba) | 8,19 B | No disponible en esta ficha | Licencia Qwen3 (según el modelo original; no verificada en la información disponible) | Modelo original de referencia |

La comparativa con el modelo original Qwen3-8B es la más relevante porque este checkpoint es un ajuste suyo; no obstante, los datos de licencia y contexto del modelo original no están proporcionados en esta ficha y deben consultarse en el repositorio oficial.

## Limitaciones y advertencias

- Licencia no especificada: no se declara licencia, por lo que el uso comercial no está autorizado explícitamente y requeriría consulta con el autor.
- Modelo experimental: es un checkpoint de investigación con 50 pasos de GRPO, sin alineación adicional documentada tipo RLHF/DPO para seguridad o instrucciones generales.
- Alto riesgo de alucinación: el entrenamiento se centra en tareas financieras y matemáticas concretas, no en conversación general ni en precisión factual.
- Idiomas no declarados: no se especifica el soporte multilingüe.
- Contexto de entrenamiento de 4096 tokens de prompt y 1024 de respuesta: el modelo puede degradarse fuera de ese rango; el contexto máximo real no está documentado.
- Sin datos de benchmarks: no hay evidencia cuantitativa de mejora sobre el modelo base.
- Metadatos incompletos: sin descargas, sin likes y sin documentación de cuantizaciones disponibles.
- Riesgo de sobreajuste a FinQA: el ajuste final con GRPO sobre un único conjunto puede sesgar las respuestas hacia ese estilo de datos.
- No apto como base de producción sin evaluación: requiere validación propia antes de integrarlo en pipelines reales.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-CL-A-Joint-seed42-step50
- Modelo base declared: PGRG/Qwen3-8B-DeepMathJoint100-KK-Joint-step50 (revision 13749e44ba7e477d2c610dac6edb5fbb0cd2012c) — enlace no proporcionado en la información disponible.
- Papers, blogs, repositorios o demos adicionales: no disponibles.
