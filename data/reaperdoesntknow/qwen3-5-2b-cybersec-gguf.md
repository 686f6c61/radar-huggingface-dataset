# reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF

## Resumen

Qwen3.5-2B-CyberSec-GGUF es la exportación en formato GGUF de un ajuste fino por instrucciones especializado en ciberseguridad, derivado del checkpoint base Qwen3.5-2B de la familia Qwen y entrenado sobre el dataset Trendyol Cybersecurity Instruction Tuning Dataset. El repositorio lo publica el usuario reaperdoesntknow dentro de su colección CIx de modelos de ciberseguridad y ofrece cuatro artefactos: BF16 (3,90 GB), Q8_0 (2,08 GB), Q4_K_M (1,31 GB) y un proyector multimodal BF16 en BF16-mmproj.gguf.

El modelo cuenta con 1.942.653.248 parámetros totales según los metadatos del Hub, lo que lo sitúa en la categoría de 2B y permite inferencia local en CPU o en GPU de consumo. Su relevancia reside en el tamaño reducido y la cuantización agresiva (Q4_K_M cabe en menos de 1,4 GB de disco) combinados con una especialización declarada en asistencia de seguridad, lo que facilita experimentación local con llama.cpp, Ollama o cualquier runtime compatible con GGUF.

No obstante, el autor no publica resultados de benchmarks ni informes de evaluación de seguridad; la ficha recoge por tanto únicamente los datos disponibles en la model card y en los metadatos del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles en la información proporcionada) |
| Parámetros totales | 1.942.653.248 (≈1,94B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16, Q8_0, Q4_K_M (también proyector multimodal BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El checkpoint subyacente es Qwen3.5-2B, un transformer de aproximadamente 1,94 mil millones de parámetros de la familia Qwen. El linaje documentado indica que reaperdoesntknow realizó un ajuste fino por instrucciones sobre el dataset Trendyol Cybersecurity Instruction Tuning Dataset, partiendo —según la model card— del checkpoint unsloth/Qwen3.5-2B como base registrada. El autor etiqueta el modelo con "unsloth", lo que sugiere que el ajuste fino se llevó a cabo con las herramientas de esa librería.

La model card indica además que la configuración del modelo fuente incluye componentes de visión, y el repositorio contiene un proyector BF16, pero no se documenta ninguna prueba funcional multimodal ni el formato de prompt empleado, por lo que la funcionalidad multimodal en este GGUF debe considerarse no verificada. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset más allá del nombre del conjunto, o si se aplicaron técnicas de RLHF, DPO o decodificación especulativa.

## Capacidades

- Generación de texto conversacional, con etiqueta "conversational" en el repositorio.
- Asistencia especializada en ciberseguridad (instrucciones, explicaciones, análisis según el dataset de ajuste), sin garantías de corrección.
- Compatible con tool calling / function calling según la etiqueta "endpoints_compatible", aunque no se documentan pruebas específicas.
- Soporte de agentes y razonamiento multietapa: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento tipo thinking: no disponible (no se menciona en la model card).
- Multimodal: el repositorio incluye un proyector BF16 y la configuración fuente declara visión, pero el autor explícitamente advierte que no hay prueba de humo documentada.

## Casos de uso

- Evaluación local cualitativa de un modelo especializado en seguridad: el autor propone explícitamente este uso, comparando las salidas de BF16, Q8_0 y Q4_K_M para observar el efecto de la cuantización sobre la calidad.
- Asistencia en laboratorios didácticos de ciberseguridad: un modelo de 1,94B parámetros en Q4_K_M (1,31 GB) se ejecuta en portátiles modestos para generar explicaciones de conceptos, análisis de configuraciones o borradores de consultas.
- Experimentación en CPU y GPU de consumo: permite probar pipelines de agentes o asistentes en entornos sin GPU de datacenter, integrándose en scripts de automatización con llama-cli u Ollama.
- Redacción asistida de reglas y documentación de seguridad: el despliegue puede usarse como apoyo para generar borradores de políticas, informes o checklists que un analista revisa antes de ejecutar.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece tres pesos alternativos del mismo modelo, útil para medir tasas de error inducidos por Q4_K_M frente a BF16 en tareas específicas del dominio.
- Prototipado de asistentes conversacionales en entornos de pruebas: la etiqueta "endpoints_compatible" facilita exponerlo detrás de una API compatible con OpenAI en pruebas internas, siempre controlando el riesgo de generar instrucciones peligrosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no acompaña al repositorio ningún informe de benchmark, regresión o seguridad.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 4 GB para BF16 (3,90 GB de pesos), 2,2-2,5 GB para Q8_0 y 1,5-2 GB para Q4_K_M añadiendo el contexto KV cache.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM es suficiente para cuantizaciones Q4_K_M u Q8_0; no requiere A100/H100, pero puede ejecutarse en ellas si se desea paralelismo.
- Consumer GPU: sí; encaja holgadamente en RTX 3060 12 GB, RTX 4060, RTX 4090, y en GPUs integradas de 8-16 GB compartidos con RAM.
- Opciones de despliegue: llama.cpp (llama-cli, ejemplo documentado por el autor), Ollama (`ollama run hf.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF:Q4_K_M`), y runtimes compatibles con endpoints (el repo lleva la etiqueta endpoints_compatible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-CyberSec-GGUF | ≈1,94B | No disponible | Sin benchmarks publicados | Apache-2.0 | GGUF (BF16, Q8_0, Q4_K_M) |
| reaperdoesntknow/Qwen3.5-2B-CyberSec (modelo base) | ≈1,94B | No disponible | Sin benchmarks publicados en la información disponible | Apache-2.0 | Safetensors (repositorio base) |
| unsloth/Qwen3.5-2B (base upstream) | ≈1,94B | No disponible | No disponible en la información proporcionada | Apache-2.0 | Safetensors (repositorio upstream) |

La comparativa queda limitada a los modelos citados en la información; no se dispone de datos para modelos alternativos de la misma categoría (por ejemplo, otras especializaciones de ciberseguridad de ~2B). Cualquier afirmación sobre rendimiento relativo requeriría evaluaciones propias.

## Limitaciones y advertencias

- La cuantización (especialmente Q4_K_M) puede degradar la calidad y alterar el comportamiento respecto al checkpoint original.
- No se publican informes de benchmark, regresión ni evaluación de seguridad; no hay evidencia verificada de la calidad del ajuste fino.
- Las instrucciones de seguridad generadas pueden ser incorrectas, inseguras o de doble uso; no deben ejecutarse sin revisión y aislamiento.
- El modelo no debe usarse como control de seguridad autoritativo ni como sistema de decisión en producción sin validación humana.
- La funcionalidad multimodal (proyector BF16 y configuración con visión) no está verificada; el autor pide validar el proyector, el formato de prompt, la versión del runtime y el flujo de imagen antes de reclamar soporte multimodal.
- Idiomas soportados y longitud de contexto no disponibles en los metadatos, lo que limita evaluar la idoneidad para casos concretos.
- Licencia Apache-2.0: permite uso comercial, pero al tratarse de un ajuste fino sobre un modelo base de terceros, conviene revisar las condiciones del checkpoint Qwen3.5-2B original y del dataset Trendyol antes de reutilizarlo.
- Repositorio con muy bajo engagement (2 likes, aunque 29.640 descargas); no se documenta mantenimiento ni soporte del autor.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Modelo fuente (checkpoint ajustado): https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec
- Base upstream (Qwen3.5-2B por Unsloth): https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset de ajuste: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Colección CIx de modelos de ciberseguridad: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
