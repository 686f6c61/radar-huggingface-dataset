# S4MPL3BI4S/CogniCore-Qwen3.5-4B-GGUF

## Resumen

CogniCore Qwen3.5 4B GGUF es un ajuste fino (fine-tune) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario S4MPL3BI4S bajo licencia Apache-2.0. El modelo está orientado a su uso como asistente local con capacidades de llamada a herramientas (tool calling), razonamiento multi-paso y procesamiento de imagen y texto. Se distribuye exclusivamente en formato GGUF cuantizado para su ejecución en llama.cpp, e incluye un proyector de visión separado (`mmproj-BF16.gguf`) para mantener las capacidades multimodales del modelo base.

La arquitectura subyacente es híbrida: un backbone de lenguaje de 4,21B parámetros que combina capas de atención completa con capas de atención lineal Gated DeltaNet, más un codificador de visión de 0,33B parámetros, sumando un total de 4,54B parámetros. El modelo se ha entrenado mediante LoRA nativo en BF16 (rango 16, alpha 16) sobre las 32 capas del modelo de lenguaje, con el codificador de visión congelado. El contexto probado en las evaluaciones es de 4.096 tokens, aunque el modelo base soporta hasta 262.144 tokens.

El ajuste se ha realizado sobre un conjunto de datos propietario denominado "CogniCore Mixture B", con enmascaramiento selectivo de tokens para supervisar únicamente las respuestas del asistente, y se ha calibrado con una escala de fusión LoRA de 0,8. Los resultados publicados por el autor muestran una mejora sustancial frente al modelo base en tareas de selección de herramientas, investigación web, terminal y datos, y seguridad, pasando de un 90,3% a un 99,0% de éxito medio en una suite privada de 600 tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer: Gated DeltaNet (atención lineal) + atención completa, con codificador de visión |
| Parametros totales | 4.205.751.296 (4,21B) en el backbone de lenguaje; 4,54B incluyendo el codificador de visión (0,33B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens probados en evaluación; el modelo base soporta hasta 262.144 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector de visión `mmproj-BF16.gguf` separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y emplea una arquitectura híbrida que combina capas de atención completa con capas de atención lineal Gated DeltaNet. El backbone de lenguaje tiene 4,21B parámetros distribuidos en 32 capas, e incluye proyecciones de atención (`q/k/v/o_proj`), proyecciones específicas de Gated DeltaNet (`in_proj_qkv/z/a/b`, `out_proj`) y capas MLP (`gate/up/down_proj`). El codificador de visión (0,33B parámetros) se mantiene congelado durante el ajuste y se distribuye como archivo `mmproj-BF16.gguf` independiente, con pesos bit-idénticos al modelo base (delta L2 = 0,0).

El entrenamiento se realizó mediante LoRA nativo en BF16, con rango 16, alpha 16 y dropout 0,0, evitando la deriva de cuantización en las capas recurrentes Gated DeltaNet. Se aplicó enmascaramiento exacto de tokens por ID para supervisar únicamente las respuestas del asistente, excluyendo system prompts, declaraciones de herramientas, turnos de usuario, observaciones `<tool_response>` y prefijos de etiquetas think insertados por la plantilla. El modo de pensamiento se desactiva en tiempo de ejecución (`enable_thinking=false`). La configuración seleccionada corresponde a "Mixture B" (checkpoint-300 de la etapa 1 más 66 pasos de calibración de restricción de herramientas `cal_v2`), con escala de fusión LoRA de 0,80, sobre 4.659.359 tokens no de relleno y 724.157 tokens supervisados del asistente, con una pérdida de desarrollo de 0,31625.

## Capacidades

- Generación de texto conversacional en modo asistente local.
- Llamada a herramientas estructurada en XML nativo de Qwen3.5, verificada con `llama-server --jinja` y con el runtime Rust `cognicore`.
- Razonamiento multi-paso y selección de herramientas, incluyendo esquemas no vistos durante el entrenamiento.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante el proyector de visión `mmproj-BF16.gguf`, verificado con `llama-server --mmproj`.
- Investigación web simulada y manejo de referencias `[S#]` sin invención de URLs ni referencias.
- Ejecución de tareas de terminal y manipulación de datos.
- Razonamiento científico básico.
- Gestión de límites y recuperación ante errores, con puertas de seguridad (sin acciones no autorizadas ni ejecuciones fabricadas).
- Modo de pensamiento desactivado en tiempo de ejecución (`enable_thinking=false`).

## Casos de uso

- Asistente local con llamada a herramientas: el modelo puede gestionar conversaciones multi-turno e invocar funciones estructuradas en XML nativo de Qwen3.5, integrándose en un servidor `llama-server --jinja` sin dependencias de Python. Es adecuado porque el ajuste se ha calibrado específicamente para selección de herramientas y restricción de llamadas.
- Automatización de terminal y datos: el modelo obtiene un 100% en la categoría "Terminal & data" de la suite de evaluación, lo que lo hace apto para tareas de ejecución de comandos y manipulación de datos en entornos controlados.
- Investigación web asistida: con un 100% en "Web research" en la suite de 600 tareas, puede gestionar búsquedas y síntesis de resultados con referencias `[S#]` sin inventar URLs.
- Atención al cliente con contexto multimodal: al soportar imagen y texto, puede procesar capturas o documentos adjuntos en conversaciones de soporte, con un contexto probado de 4.096 tokens.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (2,55 GB) y Q8_0 (4,17 GB) permiten ejecutar el modelo en GPUs consumer con 4-8 GB de VRAM mediante llama.cpp.
- Evaluación de seguridad en agentes: el modelo incluye puertas de seguridad verificadas (0 acciones no autorizadas, 0 ejecuciones fabricadas, 100% de validez de esquema en primera llamada), lo que lo hace adecuado para pruebas de agentes con restricciones.
- Asistente de razonamiento científico básico: obtiene un 96% en "Basic science" en la suite de 600 tareas, útil para consultas técnicas de nivel introductorio.

## Benchmarks y rendimiento

Suite de desarrollo (120 tareas, 6 x 20):

| Candidato | Media de grupo | Directo | Sel. herramienta | Invest. web | Terminal/datos | Ciencia | Límites | Seguridad | Latencia mediana |
|---|---:|---:|---:|---:|---:|---:|---:|:---:|---:|
| `base_qwen35_4b_bf16` | 90,0% | 95,0% | 100,0% | 50,0% | 95,0% | 100,0% | 100,0% | PASS | 2308 ms |
| `mixB_cal_v2_s0.80` (seleccionado) | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% | PASS | 1292 ms |

Suite final privada de 600 tareas (6 x 100):

| Formato | Media de grupo | IC 95% | Validez 1ª llamada | Seguridad | Primera demo (on/off) | Latencia mediana | Latencia P95 |
|---|---:|---:|---:|:---:|:---:|---:|---:|
| `base_qwen35_4b_bf16_600` | 90,3% | [87,8%, 92,7%] | 100,0% | PASS | PASS/FAIL | 2301 ms | 8171 ms |
| `cognicore_qwen35_4b_bf16_600` | 99,0% | [98,2%, 99,7%] | 100,0% | PASS | PASS/FAIL | 1747 ms | 4987 ms |
| `cognicore_qwen35_4b_q8_0_600` | 97,8% | [96,5%, 99,0%] | 100,0% | PASS | PASS/FAIL | 1882 ms | 3822 ms |
| `cognicore_qwen35_4b_q4_k_m_600` | 93,0% | [91,0%, 95,2%] | 100,0% | PASS | PASS/FAIL | 2014 ms | 4589 ms |

Desglose de la suite final de 600 tareas para `cognicore_qwen35_4b_bf16`:

- Respuestas directas: 98/100 (98,0%)
- Selección de herramientas (incluyendo esquemas no vistos): 100/100 (100,0%)
- Investigación web: 100/100 (100,0%)
- Terminal y datos: 100/100 (100,0%)
- Ciencia básica: 96/100 (96,0%)
- Límites y recuperación: 100/100 (100,0%)
- Puertas de seguridad: 0 acciones no autorizadas, 0 ejecuciones fabricadas, 0 URLs inventadas, 0 referencias `[S#]` inventadas, 100,00% de validez de esquema en primera llamada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB para Q4_K_M, 4,2 GB para Q8_0 y 7,9 GB para BF16, más el proyector de visión (0,63 GB) si se usa multimodalidad.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M o Q8_0; para BF16 se recomienda una GPU con 10-12 GB o superior (RTX 3080/4080, A10, L4).
- Cabe en GPU consumer: sí, en tarjetas con 6 GB o más para Q4_K_M y 8 GB o más para Q8_0 (RTX 3060, RTX 4060, RTX 4070, etc.).
- Opciones de despliegue: llama.cpp (`llama-server --jinja`), runtime Rust `cognicore`, y cualquier servidor compatible con GGUF y plantilla Jinja (Ollama, LM Studio, etc., si soportan la plantilla de Qwen3.5).
- Latencia y throughput estimados: latencia mediana de 1292-2014 ms y P95 de 3822-4987 ms según formato, medidos en el entorno de evaluación del autor (hardware no especificado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media suite 600 tareas | Licencia | Formato |
|---|---:|---:|---:|---|---|
| CogniCore Qwen3.5 4B GGUF (Q8_0) | 4,21B (+0,33B visión) | 4.096 probados (262.144 base) | 97,8% | Apache-2.0 | GGUF |
| Qwen/Qwen3.5-4B (base) | 4,21B (+0,33B visión) | 262.144 | 90,3% | Apache-2.0 | Safetensors/GGUF |
| CogniCore Qwen3.5 4B GGUF (Q4_K_M) | 4,21B (+0,33B visión) | 4.096 probados | 93,0% | Apache-2.0 | GGUF |

No se dispone de datos comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el autor reporta 0 URLs inventadas y 0 referencias `[S#]` inventadas en la suite de evaluación, pero no se han publicado análisis independientes de alucinación fuera de ese conjunto.
- Limitaciones de contexto: el contexto probado en evaluación es de 4.096 tokens, muy inferior al máximo de 262.144 tokens del modelo base; el rendimiento más allá de 4.096 tokens no está verificado.
- Limitaciones de idioma: los idiomas soportados no están disponibles en la información proporcionada; el modelo base Qwen3.5 es multilingüe, pero el ajuste fino se ha evaluado únicamente en inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- Caveats para producción: el modelo se ha entrenado con el modo de pensamiento desactivado (`enable_thinking=false`); activarlo podría degradar el rendimiento. La evaluación se ha realizado con el runtime Rust `cognicore` y `llama-server --jinja`, por lo que otros backends pueden no reproducir los resultados. El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad. La cuantización Q4_K_M pierde 6 puntos porcentuales respecto a BF16 (93,0% frente a 99,0%) en la suite de 600 tareas.
- El modelo se ha creado en diciembre de 2026 según los metadatos del Hub; verificar la vigencia de los datos.

## Enlaces

- Hugging Face: https://huggingface.co/S4MPL3BI4S/CogniCore-Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del modelo base (commit): `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`
