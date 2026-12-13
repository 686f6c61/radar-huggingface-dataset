# Remiscus/tachyon

## Resumen

Tachyon es un ajuste fino (post-entrenamiento) del modelo base Qwen/Qwen3.5-4B, desarrollado por Remiscus, especializado en extracción estructurada de documentos largos a JSON. El modelo convierte entradas como facturas, extractos bancarios y de tarjetas, hilos de correo electrónico y transcripciones de llamadas o reuniones en salidas JSON estructuradas, una tarea crítica en pipelines de automatización documental donde la fiabilidad del formato y el manejo de contexto extenso son determinantes.

Con 4.539.265.536 parámetros totales (aproximadamente 4,5 mil millones), el modelo hereda la arquitectura del Qwen3.5-4B y añade un entrenamiento específico sobre datos sintéticos cuyas etiquetas fueron calculadas por código, lo que reduce el ruido en las anotaciones. Se distribuye bajo licencia Apache 2.0 y en formato safetensors, con un tamaño de repositorio de 9,3 GB.

El modelo fue construido para el System One Extraction Challenge (Bengaluru, 13 de diciembre de 2026) y destaca por incluir un cabezal MTP (multi-token prediction) integrado que permite decodificación especulativa, acelerando la inferencia con vLLM manteniendo salidas greedy equivalentes dentro del ruido entre ejecuciones. La plantilla de chat usa por defecto el modo no-thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (configuración de servicio recomendada con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Tachyon parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,5 mil millones de parámetros. El ajuste se realizó mediante LoRA con rango 64, cuyos pesos fueron fusionados (merged) en los pesos finales, correspondientes a la versión v2 del modelo. El entrenamiento se centró en la tarea de extracción documento-a-JSON y se llevó a cabo exclusivamente sobre datos sintéticos cuyas etiquetas fueron calculadas por código, lo que garantiza consistencia en las anotaciones y evita depender de etiquetado humano propenso a errores. No se entrenó sobre el conjunto SOB.

Una innovación técnica destacable es la incorporación del cabezal MTP (multi-token prediction) heredado del modelo base, que permite configurar decodificación especulativa en vLLM mediante `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`. Según la model card, esta configuración produce las mismas salidas greedy que la inferencia estándar dentro del ruido entre ejecuciones, lo que la hace adecuada para acelerar el throughput sin sacrificar determinismo práctico. La plantilla de chat está configurada por defecto en modo no-thinking.

## Capacidades

- Extracción estructurada de documentos a JSON: facturas, extractos bancarios y de tarjetas, hilos de correo y transcripciones de llamadas o reuniones.
- Procesamiento de contexto largo: ventana de 32.768 tokens, adecuada para documentos extensos y conversaciones multi-turno.
- Generación de texto y razonamiento general heredados del modelo base Qwen3.5-4B.
- Salida en formato JSON estructurado, orientada a pipelines de datos.
- Decodificación especulativa mediante cabezal MTP integrado para acelerar la inferencia.
- Modo no-thinking por defecto en la plantilla de chat.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles en la información proporcionada.
- Cobertura multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Automatización de cuentas a pagar: el modelo extrae campos de facturas (importes, fechas, emisores, líneas de detalle) a JSON estructurado, integrándose en sistemas de gestión financiera sin intervención manual.
- Procesamiento de extractos bancarios: convierte extractos y movimientos de tarjetas en registros JSON normalizados, facilitando la conciliación contable y el análisis de gastos.
- Gestión de hilos de correo electrónico: extrae entidades, acciones y metadatos de conversaciones largas gracias a su contexto de 32.768 tokens, útil en sistemas de ticketing y CRM.
- Transcripción de reuniones y llamadas: transforma transcripciones en actas estructuradas con asistentes, decisiones y tareas asignadas en formato JSON.
- Pipelines de ingesta documental: sirve como etapa de normalización en arquitecturas ETL donde la salida JSON alimenta bases de datos o motores de búsqueda.
- Procesamiento por lotes de alta velocidad: la decodificación especulativa con el cabezal MTP permite aumentar el throughput en despliegues vLLM para volúmenes elevados de documentos.
- Extracción en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su incorporación en productos comerciales sin restricciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,54 mil millones de parámetros, en precisión completa (fp16/bf16) se requieren aproximadamente 9 GB solo para pesos, más memoria para caché KV según la longitud de contexto.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, GPUs de centro de datos como A100 o H100 son adecuadas para servir con contexto completo de 32.768 tokens.
- Cabe en GPU de consumo: probable en tarjetas con 16 GB o más de VRAM en cuantización fp16, aunque no se confirma en la información disponible.
- Opciones de despliegue: vLLM es el método recomendado por el autor (`vllm serve Remiscus/tachyon --max-model-len 32768`), con soporte opcional de decodificación especulativa MTP. Otras opciones (llama.cpp, Ollama, TGI) no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles; la model card indica que la configuración MTP acelera la inferencia, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Remiscus/tachyon | 4.539.265.536 | 32.768 tokens | Extracción documento-a-JSON | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4,5 mil millones | no disponible | Propósito general | no disponible | Hugging Face |
| Alternativas de extracción estructurada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo fue entrenado exclusivamente con datos sintéticos; su comportamiento sobre documentos reales con formatos atípicos o ruido puede degradarse respecto al dominio sintético.
- Riesgo de alucinación inherente a los modelos generativos: puede producir campos JSON inventados o valores incorrectos cuando la información no está presente o es ambigua en el documento.
- Idiomas soportados no declarados: se desconoce la cobertura multilingüe real y el rendimiento fuera del idioma o idiomas de entrenamiento.
- La longitud de contexto efectiva está limitada a 32.768 tokens; documentos más largos requieren truncado o segmentación.
- La plantilla de chat usa modo no-thinking por defecto; no se documenta el comportamiento en modo thinking.
- No se han publicado benchmarks que permitan validar el rendimiento frente a alternativas.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base Qwen3.5-4B del que deriva.
- El modelo está vinculado a un reto concreto (System One Extraction Challenge); no se documenta su robustez fuera de ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/Remiscus/tachyon
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
