# trackbench/sys1-9b-v6w

## Resumen

sys1-9b-v6w es un ajuste fino (fine-tune) de texto puro en BF16 del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario trackbench y publicado bajo licencia Apache 2.0. Se trata de un modelo derivado de la familia Qwen3.5 con la torre de visión eliminada, lo que deja un total de 8.953.803.264 parámetros (aproximadamente 8,95 mil millones) y una arquitectura de tipo transformer causal (`Qwen3_5ForCausalLM`, etiqueta `qwen3_5_text`).

El modelo está especializado en extracción estructurada de documentos a JSON, cubriendo casos como correos electrónicos, facturas, extractos bancarios, llamadas y transcripciones de reuniones. Su propósito es convertir texto no estructurado en salidas JSON fiables, un caso de uso muy demandado en pipelines de automatización documental y procesamiento de datos.

Es relevante ahora porque combina un tamaño contenido (9B) con una ventana de contexto que el autor configura hasta 65.536 tokens en el ejemplo de despliegue, lo que permite procesar documentos largos en una sola pasada. El autor indica que se entrenó sin datos de tipo SOB (probablemente "statement of benefits" u otro conjunto específico), y el modelo está pensado para servirse con vLLM 0.34 con el parser de razonamiento `qwen3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`Qwen3_5ForCausalLM`, `qwen3_5_text`), torre de visión eliminada |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens (configurado en el ejemplo de vLLM); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; cuantizaciones de terceros no confirmadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de la familia Qwen3.5, concretamente la variante `qwen3_5_text` con la torre de visión eliminada, lo que lo convierte en un modelo estrictamente de texto. Parte de Qwen/Qwen3.5-9B y se ha ajustado en precisión BF16. El número total de parámetros registrado en los safetensors es de 8.953.803.264.

Según la model card, el ajuste fino se orientó a la extracción estructurada documento-a-JSON en dominios como correos, facturas, extractos bancarios, llamadas y transcripciones de reuniones, y se entrenó sin datos de tipo SOB. La plantilla de chat habilita por defecto bloques concisos de trabajo aritmético dentro de etiquetas think, y el archivo `generation_config.json` fija un `repetition_penalty` de 1.03. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno.
- Extracción estructurada de documentos a JSON (correos, facturas, extractos bancarios, llamadas, transcripciones de reuniones).
- Razonamiento aritmético conciso dentro de bloques de etiquetas think, habilitado por defecto en la plantilla de chat.
- Salida en formato JSON para integración en pipelines de datos.
- Compatibilidad con el parser de razonamiento `qwen3` en vLLM.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente; el modo de razonamiento think sugiere capacidad de trabajo intermedio.
- Capacidades de visión o audio: no, la torre de visión fue eliminada.

## Casos de uso

- Extracción de datos de facturas: el modelo convierte el texto de una factura en un JSON con campos como emisor, fecha, importes e impuestos, aprovechando su especialización en document-to-JSON y su contexto largo para procesar documentos completos.
- Procesamiento de extractos bancarios: transforma listados de movimientos en estructuras JSON normalizadas para su carga en sistemas de contabilidad, gracias al ajuste específico sobre este tipo de documentos.
- Análisis de correos electrónicos: extrae remitente, asunto, entidades y peticiones de un correo para enrutarlo automáticamente en un sistema de ticketing o CRM.
- Transcripción de reuniones a acta estructurada: dado el texto de una reunión, genera JSON con asistentes, decisiones y tareas, apoyándose en la ventana de hasta 65.536 tokens para transcripciones largas.
- Procesamiento de llamadas de atención al cliente: convierte la transcripción de una llamada en JSON con motivo, resolución y sentimiento declarado, integrándose en pipelines de calidad.
- Automatización de ingesta documental: usado como paso de normalización en un ETL que recibe documentos heterogéneos y produce registros JSON consistentes antes de cargarlos en una base de datos.
- Servicio de extracción vía API: desplegado con vLLM 0.34 y el parser `qwen3`, expone un endpoint compatible con OpenAI para que otras aplicaciones soliciten extracciones estructuradas bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos (8,95B × 2 bytes), más overhead de KV cache y activaciones; se recomienda al menos 24 GB para contextos moderados.
- Con contexto de 65.536 tokens, el KV cache crece de forma significativa; se recomienda GPU con 40-80 GB para esa longitud.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para producción con contexto largo; RTX 4090 (24 GB) puede servir en BF16 con contextos cortos o mediante cuantización.
- Cabe en GPU de consumo (RTX 4090, 3090) si se reduce la longitud de contexto o se aplica cuantización (no confirmada por el autor).
- Opciones de despliegue: vLLM 0.34 (recomendado por el autor, con `--dtype bfloat16 --max-model-len 65536 --reasoning-parser qwen3`); otras opciones como llama.cpp, Ollama o TGI no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trackbench/sys1-9b-v6w | ~8,95B | hasta 65.536 (config. vLLM) | Extraccion documento-a-JSON | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Proposito general (texto + vision) | no disponible | Hugging Face |
| Alternativas de extraccion estructurada de ~7-9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de texto puro: la torre de visión fue eliminada, por lo que no procesa imágenes ni documentos escaneados directamente; requiere OCR previo.
- Especialización estrecha: su ajuste fino está orientado a extracción documento-a-JSON; su rendimiento en tareas generales puede diferir del modelo base.
- Riesgo de alucinación en la extracción: como todo modelo generativo, puede inventar campos o valores ausentes en el documento; conviene validar el JSON de salida contra un esquema.
- Idiomas soportados no documentados: no hay confirmación oficial de cobertura multilingüe.
- El autor indica entrenamiento sin datos de tipo SOB, lo que puede limitar su comportamiento en ese dominio concreto.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-9B del que deriva.
- Sin descargas ni likes en el momento de la consulta (0/0), lo que indica ausencia de validación por parte de la comunidad.
- No hay benchmarks publicados que respalden el rendimiento; realizar evaluación propia antes de producción.
- El `repetition_penalty` de 1.03 viene fijado en `generation_config.json`; modificarlo puede alterar el comportamiento esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trackbench/sys1-9b-v6w
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Documentación de vLLM: https://docs.vllm.ai
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
