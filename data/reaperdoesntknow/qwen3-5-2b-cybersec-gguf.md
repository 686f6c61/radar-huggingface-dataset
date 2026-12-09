# reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF

## Resumen

Qwen3.5-2B-CyberSec-GGUF es una exportación en formato GGUF del checkpoint afinado reaperdoesntknow/Qwen3.5-2B-CyberSec, un modelo de 1.942.653.248 parámetros (aproximadamente 2B) derivado de la familia Qwen3.5 y especializado mediante instrucciones en ciberseguridad. Lo publica el usuario reaperdoesntknow bajo licencia Apache-2.0 y su propósito es permitir inferencia local en entornos compatibles con llama.cpp, incluyendo Ollama, sin necesidad de infraestructura de GPU dedicada.

La relevancia de esta ficha reside en que el modelo base subyacente (unsloth/Qwen3.5-2B) es pequeño y cabe en hardware de consumo, mientras que el ajuste fino se apoya en el Trendyol Cybersecurity Instruction Tuning Dataset. El repositorio GGUF ofrece tres cuantizaciones (BF16, Q8_0 y Q4_K_M) que permiten equilibrar fidelidad y huella de memoria, además de un proyector multimodal BF16-mmproj cuyo soporte real no está documentado ni validado por el autor.

Conviene subrayar que el autor no publica resultados de benchmarks, evaluaciones de seguridad ni pruebas de regresión para esta release. La ficha, por tanto, describe la arquitectura y el linaje declarados, pero no puede avalar cifras de rendimiento que no existen en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5); detalles internos no disponibles |
| Parámetros totales | 1.942.653.248 (≈2B) |
| Parámetros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (3,90 GB), Q8_0 (2,08 GB), Q4_K_M (1,31 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el checkpoint fuente se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5, con 1.942.653.248 parámetros totales según los safetensors del checkpoint fuente. Sobre esa base (unsloth/Qwen3.5-2B) se aplicó un ajuste fino supervisado con el Trendyol Cybersecurity Instruction Tuning Dataset, orientado a conversación y asistencia en tareas de seguridad. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF o DPO.

La release GGUF no introduce cambios arquitectónicos: es una conversión de pesos a formatos de llama.cpp. Incluye un artefacto BF16-mmproj que sugiere la presencia de componentes de visión en la configuración del modelo fuente, pero el autor advierte explícitamente que no hay recibo de prueba multimodal y que debe verificarse el proyector, el formato de prompt, la versión del runtime y la ruta de imagen antes de afirmar soporte multimodal.

## Capacidades

- Generación de texto conversacional multi-turno, con especialización declarada en ciberseguridad.
- Asistencia en tareas de seguridad: explicación de conceptos, análisis de configuraciones y orientación sobre prácticas defensivas, según el dataset de ajuste.
- Razonamiento y respuesta a instrucciones en formato chat, ejecutable con `--jinja` en llama.cpp.
- Inferencia local en CPU o GPU de consumo mediante llama.cpp y Ollama.
- Comparación cualitativa entre cuantizaciones (BF16, Q8_0, Q4_K_M) sobre el mismo checkpoint.
- Soporte multimodal: no confirmado; existe un proyector en el repositorio, pero sin validación documentada.
- Tool calling, function calling, modo thinking y capacidades de agente: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación cualitativa local del checkpoint: cargar Q4_K_M con `llama-cli` para comparar respuestas frente a BF16 y Q8_0 y decidir qué cuantización conserva mejor la calidad en tareas de seguridad.
- Laboratorio de formación en ciberseguridad: usar el modelo como asistente offline para explicar conceptos de redes, hardening o análisis de logs, sin enviar datos a servicios externos.
- Revisión de configuraciones en entornos aislados: generar borradores de comprobaciones y recomendaciones sobre ficheros de configuración, siempre con revisión humana antes de aplicar cambios.
- Prototipado de asistentes conversacionales especializados: integrar el GGUF en una aplicación de chat local mediante Ollama para validar el formato de prompt y el flujo conversacional antes de invertir en modelos mayores.
- Experimentación en hardware de consumo: desplegar la variante Q4_K_M (1,31 GB) en equipos sin GPU dedicada para probar latencia y viabilidad de un asistente de seguridad embebido.
- Comparación de pipelines de cuantización: usar las tres variantes para medir la degradación introducida por Q4_K_M frente a Q8_0 y BF16 en un conjunto propio de preguntas de ciberseguridad.
- Docencia e investigación sobre ajuste fino: estudiar cómo un dataset de instrucciones de dominio (Trendyol) modifica el comportamiento de una base Qwen3.5 de 2B en un entorno reproducible y de código abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica expresamente que la release GGUF no incluye informe de benchmark, regresión ni evaluación de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB para Q4_K_M, 2,5 GB para Q8_0 y 4,5 GB para BF16, incluyendo overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M (GTX 1650, RTX 3050, RTX 4060); 6-8 GB para Q8_0; 8 GB o más para BF16.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones; Q4_K_M funciona incluso en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/...`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-2B-CyberSec-GGUF | ≈2B | no disponible | Ciberseguridad (Trendyol) | Apache-2.0 | GGUF |
| unsloth/Qwen3.5-2B (base) | ≈2B | no disponible | Generalista | no disponible | safetensors |
| reaperdoesntknow/Qwen3.5-2B-CyberSec (fuente) | ≈2B | no disponible | Ciberseguridad (Trendyol) | Apache-2.0 | safetensors |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos de ciberseguridad de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- La cuantización puede alterar la calidad y el comportamiento respecto al checkpoint fuente; Q4_K_M es la variante con mayor riesgo de degradación.
- No hay benchmarks, informes de regresión ni evaluaciones de seguridad publicadas para esta release.
- Las instrucciones de seguridad generadas pueden ser erróneas, inseguras o de doble uso; no deben ejecutarse comandos sin revisión y aislamiento.
- El modelo no debe usarse como control de seguridad autoritativo ni como tomador de decisiones en producción.
- El soporte multimodal no está confirmado: el proyector presente no cuenta con prueba documentada.
- Idiomas soportados y longitud de contexto no están declarados en la información disponible.
- Sesgos conocidos: no disponibles; al derivar de un ajuste fino sobre un dataset concreto, puede heredar sesgos de ese corpus.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluaciones de seguridad traslada al integrador la responsabilidad de validar el comportamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Checkpoint fuente: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec
- Modelo base upstream: https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset de ajuste: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Colección CIx: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
