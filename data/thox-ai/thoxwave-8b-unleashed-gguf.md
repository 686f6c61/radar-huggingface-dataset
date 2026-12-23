# Thox-ai/ThoxWave-8B-Unleashed-GGUF

## Resumen

ThoxWave-8B-Unleashed-GGUF es una cuantización en formato GGUF (Q4_K_M, unos 4,58 GiB) del modelo ThoxWave-8B-Unleashed, un modelo de 8.030.277.632 parámetros derivado de un adaptador de la familia THOX "Wave Unleashed" y construido sobre la arquitectura Llama 3. Lo publica la organización Thox-ai en el Hugging Face Hub y está pensado para ejecución en el host (no en dispositivos), con evaluación interna dentro del stack THOX.

El modelo se caracteriza por una reducción deliberada del comportamiento de rechazo ("unleashed"), lo que el propio autor advierte explícitamente que no implica mayor veracidad factual. Su contexto máximo es de 8192 tokens (4096 por defecto en tiempo de ejecución), soporta únicamente inglés y se distribuye bajo la licencia Llama 3 Community License. Su relevancia práctica es limitada: es un artefacto de uso interno, con 90 descargas y sin resultados de benchmarks publicados, orientado a despliegue detrás de una capa de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 8.030.277.632 (~8,03 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens máximo; 4096 por defecto en runtime |
| Tipos de cuantizacion | GGUF Q4_K_M (~4,58 GiB) |
| Idiomas soportados | inglés (en) |
| Licencia | Llama 3 Community License |
| Formato de pesos | GGUF |

Detalles arquitectónicos adicionales: 32 capas, hidden size 4096, 32 cabezas de atención, 8 cabezas KV con GQA y FFN intermedio de 14336.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Llama con 32 capas, dimensión oculta de 4096, 32 cabezas de atención y 8 cabezas KV mediante Grouped-Query Attention (GQA), con una dimensión intermedia de FFN de 14336. El modelo se obtuvo fusionando el adaptador "Wave Unleashed" de THOX sobre una base de la familia Llama 3, y esta publicación es la versión cuantizada en GGUF Q4_K_M del resultado de esa fusión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La plantilla de chat es ChatML (`<|im_start|>system`, `<|im_start|>user`, `<|im_start|>assistant`). El modelo base declarado es Thox-ai/thox-wave-8b-unleashed.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla ChatML.
- Razonamiento y respuesta a instrucciones de propósito general, heredadas de la base Llama 3.
- Comportamiento con menos rechazos ("unleashed"), por diseño del adaptador.
- Uso interno en el stack THOX (evaluación host-side).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Evaluación interna de modelos en el stack THOX: el modelo está declarado como host-only para pruebas internas, por lo que su uso principal es comparar comportamiento del adaptador Unleashed dentro de pipelines de evaluación propios.
- Generación de texto en local con llama.cpp: al distribuirse en GGUF Q4_K_M, se puede ejecutar con `llama-cli` o `llama-server` en una máquina con GPU o CPU, útil para prototipado rápido sin infraestructura de servidor.
- Experimentación con ajustes de alineación: investigadores que estudian el efecto de reducir rechazos pueden usar este modelo como referencia frente a su base alineada, siempre en entornos controlados.
- Generación de datos sintéticos en inglés para tareas internas, con filtrado posterior obligatorio dado el menor comportamiento de rechazo.
- Backend conversacional tras una capa de seguridad: el autor indica explícitamente que solo debe desplegarse detrás de guardrails de THOX y una capa de seguridad, por lo que encaja en arquitecturas donde el filtrado se hace fuera del modelo.
- Pruebas de integración con endpoints compatibles: la etiqueta `endpoints_compatible` sugiere su uso en servidores compatibles con la API de inferencia de Hugging Face o similares para validar integraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay ningún resultado de THOX GATE49 publicado para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa ~4,58 GiB; con overhead de contexto (hasta 8192 tokens) se recomienda reservar entre 6 y 8 GB de VRAM.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); en entornos de servidor, A100 o H100 son sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM en cuantización Q4_K_M; también es viable en CPU con llama.cpp, a menor velocidad.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y otros runtimes compatibles con GGUF; vLLM y TGI no son la vía natural para este artefacto GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxWave-8B-Unleashed-GGUF | 8,03 B | 8192 (4096 por defecto) | Llama 3 Community License | GGUF en HF Hub | Menos rechazos; sin benchmarks publicados |
| Llama 3 8B Instruct | 8,03 B | 8192 | Llama 3 Community License | Pesos oficiales y GGUF de terceros | Base alineada de referencia; benchmarks públicos |
| Modelos de 7-8 B sin censura (p. ej. variantes community) | ~7-8 B | variable | variable | GGUF en HF Hub | Comparativa no disponible con datos verificados |

No se dispone de datos de rendimiento comparativos publicados para este modelo, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Comportamiento de rechazo reducido por diseño: las salidas requieren filtrado obligatorio para cualquier uso orientado a usuarios finales.
- "Unleashed" no implica mayor veracidad factual; el riesgo de alucinación no está mitigado por el adaptador.
- Solo inglés; no hay soporte multilingüe documentado.
- Contexto máximo de 8192 tokens, con valor por defecto de 4096 en runtime.
- La cuantización Q4_K_M sacrifica precisión a cambio de tamaño.
- Restricciones de licencia: Llama 3 Community License, "Built with Meta Llama 3"; revisar los términos completos antes de cualquier uso comercial.
- El autor declara el modelo como de uso interno y host-only, y advierte de que no debe desplegarse a usuarios finales sin guardrails de THOX y una capa de seguridad.
- No hay resultados de evaluación publicados (THOX GATE49 no disponible).
- La model card incluye una nota de visibilidad indicando que el repositorio es público en el Hub, aunque el texto original lo describía como interno.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxWave-8B-Unleashed-GGUF
- Modelo base: https://huggingface.co/Thox-ai/thox-wave-8b-unleashed
- Licencia Llama 3 Community License: no disponible en la información proporcionada (referenciada en la model card)
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada
