# Suarify/laya-pdpa-onnx-v2

## Resumen

laya-pdpa-onnx-v2 es la exportación a ONNX de Suarify/laya-pdpa-my-v2, un clasificador de texto entrenado por Suarify para detectar incumplimientos de la PDPA (Personal Data Protection Act) de Malasia en transcripciones de llamadas telefónicas. El modelo no genera texto: responde preguntas tipadas (elección, puntuación o afirmación verdadero/falso) sobre un enunciado de conversación y devuelve logits por opción, lo que permite auditar automáticamente llamadas en busca de datos personales sensibles como MyKad, tarjetas bancarias u OTP. Está pensado para integrarse en pipelines de cumplimiento normativo en Node mediante `onnxruntime-node`.

El autor marca explícitamente esta versión como **obsoleta**: recomienda la variante v3-32k y advierte de que las métricas publicadas se midieron sobre un split con cero filas positivas para tres clases críticas, por lo que no son válidas para esas categorías. Solo se publicó el artefacto fp32 (1,29 GB de pesos, 2,9 GB de tamaño total del repositorio), lo que lo hace viable en servidor pero no en navegador.

Por su especialización, su licencia Apache 2.0 y su formato ONNX listo para inferencia en CPU, resulta relevante para equipos que necesitan un clasificador ligero de cumplimiento normativo en entornos sin GPU, aunque su estado de retirada y la naturaleza sintética del corpus exigen precaución antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (encoder mmBERT, exportado a ONNX; tokenizador con ids especiales de mmBERT) |
| Parámetros totales | no disponible (tamaño de pesos fp32: 1287,6 MB; tabla de embeddings de 256k filas que representa el 61% del modelo) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`max_len`), con `head_max_len` de 256 para instrucciones y opciones y 48 tokens por opción |
| Tipos de cuantización | solo fp32 (fp16 y q4f16 fallaron en la exportación); INT8 dinámico per-tensor descartado por pérdida de 11 puntos de exactitud |
| Idiomas soportados | ms (malayo), en (inglés), zh (chino), ta (tamil) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx` + `onnx/model.onnx_data`), tokenizer.json, configuraciones laya_pdpa_config.json y rl_agent_config.json |

## Arquitectura y entrenamiento

El modelo es un clasificador basado en encoder mmBERT, derivado del checkpoint original Suarify/laya-pdpa-my-v2 y exportado a ONNX siguiendo la convención `onnx-community`. La interfaz ONNX recibe `input_ids`, `attention_mask`, `marker_pos` (índices de los tokens [MASK] que marcan cada opción), `marker_mask` y `qtype` (0=elección, 1=puntuación, 2=afirmación verdadero/falso), y devuelve `logits` por opción y `act_probs`. Los logits de las opciones se leen en las posiciones indicadas por `marker_pos`. La paridad frente al checkpoint original es de max |diff| 1,32e-04 en lotes de 1, 3, 8 y 16.

El entrenamiento se realizó sobre datos **exclusivamente sintéticos**; según la model card, ninguna llamada real ha sido etiquetada. El autor indica que se aplicó un proceso de calibración de temperatura (choice=10,0, score=10,0, noul=6,748) ajustado mediante RL u optimización, y advierte de que los valores de choice y score saturan el clamp de 10,0, por lo que su confianza es poco fiable aunque su argmax no se vea afectado. Un dato técnico relevante es que el vocabulario tiene 256k filas, pero los cinco idiomas soportados usan solo 3.968 tokens distintos (1,6%), lo que abre la puerta a podar el vocabulario a 32k para reducir el modelo.

## Capacidades

- Clasificación de texto condicionada por pregunta: elección entre opciones, puntuación en niveles y afirmaciones verdadero/falso (tipo `noul`) sobre transcripciones de llamadas.
- Detección de categorías PDPA de Malasia: MyKad, tarjeta bancaria, credenciales/OTP, entre otras (set completo definido en `laya_pdpa_config.json`).
- Soporte multilingüe en ms, en, zh y ta.
- Procesamiento de transcripciones de hasta 1024 tokens (truncature por la derecha, perdiendo los turnos más recientes si se excede).
- No es un modelo generativo: no produce texto libre, no tiene tool calling ni modo de razonamiento.
- Salida de logits por opción apta para integrarse en lógica de decisión automática.

## Casos de uso

- **Cumplimiento normativo en centros de atención telefónica**: clasificar llamadas grabadas y transcritas contra criterios de la PDPA malasia para marcar casos de exposición de datos personales.
- **Detección de fugas de MyKad, tarjeta bancaria u OTP**: el modelo evalúa afirmaciones específicas sobre estos datos en la transcripción y permite disparar alertas de seguridad.
- **Auditoría de agentes conversacionales de voz**: revisar transcripciones sintéticas o de staging de bots de voz antes de producción en Malasia.
- **Integración en pipelines Node.js**: al exportarse a ONNX, se ejecuta con `onnxruntime-node` en servicios backend sin GPU, con coste lineal en preguntas y superlineal en longitud de transcripción.
- **Generación de etiquetado asistido**: usar las respuestas tipadas del modelo como preetiquetas para revisión humana en sistemas de compliance.
- **Investigación sobre clasificadores tipados multilingües**: como caso de estudio de exportación ONNX con paridad numérica y calibración de temperatura.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Exactitud (fp32, 360 decisiones) | 91,9% idéntica al checkpoint original del framework |
| Latencia 1 pregunta, 4 vCPU | ~1,7 s |
| Latencia 10 preguntas, 4 vCPU | ~15 s |
| Latencia 10 preguntas, GPU | ~150 ms (calculado, no medido) |
| Baseline de clase mayoritaria del split de test | 81,7% |

Advertencia importante: el split utilizado tenía cero filas positivas para `pdpa_mykad`, `pdpa_bank_card` y `pdpa_credential_otp`, de modo que las cifras de exactitud no dicen nada sobre esas tres clases. El autor califica los resultados como no válidos para esas categorías y recomienda la versión v3 tras rehacer el split.

## Requisitos de hardware

- **VRAM/ memoria**: pesos fp32 de 1287,6 MB, más grafo ONNX (2,4 MB) y tokenizador (34,4 MB); el repositorio completo ocupa 2,9 GB.
- **CPU**: viable en 4 vCPU con latencias de ~1,7 s por pregunta; computacionalmente limitado cerca del pico de CPU.
- **GPU**: no se indican modelos concretos; los 150 ms para 10 preguntas son un cálculo, no una medición. Con 1,3 GB de pesos fp32 cabe holgadamente en GPUs consumer (p. ej., RTX 4090), aunque el autor no lo verifica.
- **Navegador**: no viable en su estado actual (el autor indica que el tamaño es demasiado grande para navegador).
- **Despliegue**: `onnxruntime-node` en Node; como la interfaz ONNX es estándar, también es compatible con otros runtimes ONNX. No se documenta vLLM, llama.cpp ni Ollama (no aplica a clasificación ONNX de este tipo).
- **Rendimiento**: `maxQuestionsPerBatch` es 1, por lo que cada pregunta cuesta un forward pass y diez preguntas implican diez codificaciones de la misma transcripción.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada; el autor menciona que existen dos builds web comparables que usan cuantización por bloques, pero sin nombrarlas.

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Suarify/laya-pdpa-onnx-v2 | no disponible (1,29 GB fp32) | 1024 | Apache 2.0 | Obsoleto |
| Suarify/laya-pdpa-onnx-v3-32k | no disponible | no disponible | no disponible | Recomendado por el autor |

## Limitaciones y advertencias

- **Versión retirada**: el autor recomienda explícitamente no usar esta build y recurrir a la v3.
- **Métricas no válidas**: el split de test no contenía positivos para tres clases críticas; cualquier exactitud citada para ellas equivale a responder "no" a todo.
- **Datos sintéticos**: el modelo nunca ha visto llamadas reales etiquetadas; la prevalencia de exposición en el corpus supera ampliamente la de producción, por lo que la precisión estimada es optimista en alrededor de un orden de magnitud.
- **Clase problemática**: `pdpa_actor` obtiene un 50% de exactitud y no debería usarse como criterio de decisión.
- **Calibración**: las temperaturas de choice y score están en el límite de 10,0, por lo que las probabilidades de confianza de esas dos modalidades no son fiables (el argmax sí).
- **Truncado por la derecha**: las transcripciones de más de 1024 tokens pierden los turnos más recientes, lo que puede ocasionar falsos negativos.
- **Riesgo de formato**: un error de uno en `marker_pos` produce resultados plausibles pero erróneos sin lanzar excepción.
- **Exportación incompleta**: no hay variantes fp16 ni q4f16; la INT8 dinámica per-tensor costa 11 puntos de exactitud.
- **Sin garantía**: el autor declara el modelo "AS IS" sin ninguna garantía ni responsabilidad sobre su uso.
- **Uso comercial**: permitido por Apache 2.0, pero las limitaciones anteriores desaconsejan su uso directo en producción sin validación adicional con datos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/laya-pdpa-onnx-v2
- Modelo base: https://huggingface.co/Suarify/laya-pdpa-my-v2
- Variante recomendada: https://huggingface.co/Suarify/laya-pdpa-onnx-v3-32k
