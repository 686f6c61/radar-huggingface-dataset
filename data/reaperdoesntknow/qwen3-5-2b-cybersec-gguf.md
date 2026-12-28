# reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF

## Resumen

Qwen3.5-2B-CyberSec-GGUF es la exportación en formato GGUF del ajuste fino Qwen3.5-2B-CyberSec, un modelo de 1.942.653.248 parámetros (aproximadamente 2B) derivado de unsloth/Qwen3.5-2B y especializado en ciberseguridad mediante ajuste por instrucciones sobre el dataset Trendyol Cybersecurity Instruction Tuning Dataset. Lo publica el usuario reaperdoesntknow dentro de su colección CIx de modelos de ciberseguridad, con licencia Apache-2.0.

El modelo resuelve el problema de disponer de un asistente conversacional de temática de seguridad ejecutable en local sobre CPU o GPU de consumo, sin depender de APIs externas. Su relevancia actual radica en que ofrece tres niveles de cuantización (BF16, Q8_0 y Q4_K_M) compatibles con llama.cpp y Ollama, lo que permite desde pruebas de alta fidelidad hasta despliegues ligeros de 1,31 GB en hardware modesto.

La ficha se basa únicamente en los metadatos del Hub y la model card; no se han publicado resultados de benchmarks ni evaluaciones de seguridad asociadas a esta release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles de capas y atención no disponibles) |
| Parametros totales | 1.942.653.248 (aprox. 2B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (3,90 GB), Q8_0 (2,08 GB), Q4_K_M (1,31 GB); incluye proyector multimodal BF16 |
| Idiomas soportados | No disponible (no declarados en los metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp; también safetensors en el checkpoint base) |

## Arquitectura y entrenamiento

El modelo es un transformer de aproximadamente 2B parámetros de la familia Qwen3.5, según los tags del repositorio (qwen3_5). El checkpoint fuente (reaperdoesntknow/Qwen3.5-2B-CyberSec) se obtiene a partir de unsloth/Qwen3.5-2B y se ajusta por instrucciones con el dataset Trendyol Cybersecurity Instruction Tuning Dataset. La model card menciona que la configuración del modelo fuente incluye componentes de visión, y el repositorio incluye un fichero proyector BF16 (Qwen3.5-2B.BF16-mmproj.gguf), aunque no se documenta ninguna prueba de humo multimodal.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO. La exportación a GGUF generada para llama.cpp es la única etapa de procesamiento documentada en esta release.

## Capacidades

- Generación de texto conversacional en el dominio de ciberseguridad (ajuste por instrucciones sobre el dataset Trendyol).
- Razonamiento y respuesta a preguntas técnicas de seguridad, presumiblemente orientadas a explicaciones, procedimientos y análisis (sin evaluaciones publicadas).
- Soporte de plantilla Jinja para chat (se indica el flag --jinja en el comando de llama-cli).
- Compatibilidad con runtimes llama.cpp y Ollama.
- Posible capacidad multimodal (proyector BF16 incluido), pero sin verificación documentada; la model card advierte de que no debe asumirse soporte de imagen hasta validar proyector, formato de prompt y versión del runtime.
- No se documentan tool calling, function calling, modo agente, modo pensamiento ni capacidades de audio.

## Casos de uso

- Evaluación cualitativa local del checkpoint: útil para comparar la calidad de salida entre BF16, Q8_0 y Q4_K_M en un mismo entorno de pruebas antes de elegir una cuantización para producción.
- Asistente de estudio de ciberseguridad en estación de trabajo: el modelo puede generar explicaciones de conceptos, procedimientos y guías de configuración en un equipo de consumo con 1,31 GB en Q4_K_M, sin conexión a Internet.
- Generación de borradores de documentación de seguridad: redacción de políticas, checklists y notas de hardening que después revisa un analista humano.
- Soporte en laboratorios de formación: respuestas a preguntas de instructores o alumnos sobre conceptos de seguridad en entornos aislados, aprovechando la licencia Apache-2.0.
- Integración en pipelines de análisis asistido: uso como componente de generación de explicaciones sobre hallazgos de escáneres, siempre con revisión humana y sin ejecución automática de comandos.
- Experimentación en CPU: despliegue con llama.cpp u Ollama en portátiles sin GPU para validar el comportamiento del modelo antes de escalar a un servidor.
- Comparación de cuantizaciones: banco de pruebas para medir la degradación de calidad entre BF16 y Q4_K_M en tareas de seguridad concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que esta release GGUF no incluye informes de benchmark, regresión ni evaluación de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en BF16 (3,90 GB de pesos), 2,3 GB en Q8_0 (2,08 GB) y 1,5 GB en Q4_K_M (1,31 GB), sin contar overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes con margen amplio.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más de VRAM para BF16 y en GPUs de 2-4 GB para Q4_K_M; también es viable en CPU.
- Opciones de despliegue: llama.cpp (llama-cli con --jinja), Ollama (ollama run hf.co/...), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-CyberSec-GGUF | 1,94B | No disponible | Apache-2.0 | GGUF | Ajuste en ciberseguridad, cuantizaciones BF16/Q8_0/Q4_K_M |
| Qwen3.5-2B (unsloth) | ~2B | No disponible | No disponible en la info | safetensors | Modelo base upstream sin ajuste de dominio |
| Qwen3.5-2B-CyberSec | ~2B | No disponible | Apache-2.0 | safetensors | Checkpoint fuente antes de la exportación GGUF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización puede alterar la calidad y el comportamiento respecto al checkpoint fuente; la model card no cuantifica esa degradación.
- No hay benchmarks, informes de regresión ni evaluación de seguridad publicados para esta release.
- Las instrucciones de seguridad generadas pueden ser incorrectas, inseguras o de doble uso; no deben ejecutarse comandos sin revisión y aislamiento.
- No debe usarse el modelo como control de seguridad autoritativo ni como tomador de decisiones.
- El soporte multimodal no está verificado: el proyector BF16 está presente, pero no se documenta prueba de humo ni formato de prompt validado.
- No se declaran idiomas soportados en los metadatos; el comportamiento multilingüe no está garantizado.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con conversaciones largas.
- Licencia Apache-2.0 permite uso comercial, pero el usuario debe evaluar el riesgo de doble uso en aplicaciones de ciberseguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Checkpoint fuente: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec
- Modelo base upstream: https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset de ajuste: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Colección CIx: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
