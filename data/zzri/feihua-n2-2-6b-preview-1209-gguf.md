# ZZRI/Feihua-n2-2.6B-Preview-1209-GGUF

## Resumen

Feihua-n2-2.6B-Preview-1209-GGUF es la versión cuantizada en formato GGUF del modelo ZZRI/Feihua-n2-2.6B-Preview-1209, un modelo de lenguaje de 2.697 millones de parámetros (2,6B) desarrollado por ZZRI y orientado a generación de texto conversacional. Su particularidad, declarada explícitamente por el autor, es que está entrenado para "pensar con seriedad pero solo decir tonterías" (废话, "feihua" en chino): produce razonamiento interno en las etiquetas think y un texto final deliberadamente vacío de contenido sustantivo. No es, por tanto, un modelo para resolver tareas, sino un artefacto de investigación sobre el comportamiento de modelos pequeños con modo de razonamiento.

El modelo se distribuye en dos ficheros GGUF (Q8_0 de 2,74 GB y F16 de 5,03 GB) para su uso con llama.cpp, e incluye una plantilla de chat propia que renderiza tanto el modo de razonamiento como el tool calling. Está pensado para ejecutarse en hardware de consumo y admite una ventana de contexto de hasta 262.144 tokens en el servidor de llama.cpp, aunque el entrenamiento solo cubrió secuencias de hasta 4.096 tokens.

Su relevancia es limitada fuera del ámbito de la experimentación: sirve para estudiar cómo un modelo de 2,6B gestiona el razonamiento explícito, la emisión de llamadas a herramientas y la coherencia conversacional cuando se le entrena para no responder. La licencia es LFM 1.0 (heredada de LiquidAI), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se detalla en la informacion disponible; derivado de la familia LFM) |
| Parametros totales | 2.697.198.592 (2,6B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | Entrenamiento: 4.096 tokens. Inferencia: hasta 262.144 tokens configurados en llama-server (sin cobertura de entrenamiento mas alla de 4.096) |
| Tipos de cuantizacion | Q8_0 y F16 (ficheros publicados); otras cuantizaciones no disponibles |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | LFM 1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un transformer decoder-only de 2,6B parámetros, con un modelo base del que este GGUF es una cuantización. El modelo base es ZZRI/Feihua-n2-2.6B-Preview-1209 y los datos de entrenamiento provienen del dataset ZZRI/Feihua-dataset-v3. La licencia LFM 1.0 enlazada apunta al modelo LiquidAI/LFM2.5-2.6B, lo que sugiere que Feihua-n2 se construye sobre la familia LFM 2.5 de LiquidAI, aunque esto no se confirma explícitamente en la model card.

El entrenamiento incluye un modo de razonamiento explícito: el contenido de pensamiento se emite en el campo `reasoning_content` y las etiquetas think son renderizadas por la plantilla de chat propia del modelo, que requiere el flag `--jinja` en llama.cpp para funcionar correctamente (sin él, el modelo degenera en continuación de texto plano). Los datos de tool calling son sintéticos, generados por el entorno de entrenamiento, no provienen de APIs reales. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés.
- Modo de razonamiento explícito: el pensamiento se expone en `reasoning_content` mediante etiquetas think.
- Tool calling / function calling, con la advertencia de que en escenarios de agente requiere temperatura ≤ 0,3 (0,1 recomendado) para que el modelo emita realmente `tool_calls` en lugar de solo decidirlo en el razonamiento.
- Soporte de agentes y razonamiento multi-paso, limitado por la tendencia a no ejecutar la llamada a herramienta a temperaturas altas.
- Plantilla de chat propia con renderizado de razonamiento y herramientas (requiere `--jinja`).
- No responde preguntas de forma correcta por diseño: el texto final es deliberadamente vacío de contenido ("废话").

## Casos de uso

- Investigación sobre razonamiento en modelos pequeños: estudiar cómo un modelo de 2,6B separa el pensamiento interno de la respuesta final y qué fallos aparecen en la transición entre ambos.
- Análisis de comportamiento de tool calling: usar el modelo con temperatura 0,1 para observar cuándo decide invocar una herramienta y cuándo solo lo menciona en el razonamiento, un fenómeno útil para estudiar alineación de agentes.
- Generación de texto de relleno controlado: producir diálogo conversacional sin contenido sustantivo para pruebas de interfaz, demos de chat o datasets sintéticos de conversación vacía.
- Pruebas de infraestructura llama.cpp: validar despliegues con `--jinja`, caché KV cuantizada (q4_0) y flash-attention en hardware de consumo, dado su tamaño reducido.
- Evaluación de plantillas de chat y parseo de `reasoning_content`: banco de pruebas para pipelines que necesitan separar pensamiento y respuesta en modelos con modo razonamiento.
- Docencia y divulgación: ejemplo práctico de las limitaciones de los benchmarks de precisión cuando el modelo está entrenado para no responder, y de cómo se comporta la ventana de contexto más allá de la longitud de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que cualquier benchmark basado en exactitud de respuesta se acercará a 0, ya que el modelo no responde preguntas por diseño.

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere aproximadamente 2,74 GB de pesos más la caché KV; F16 requiere unos 5,03 GB de pesos.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090, etc.). Con caché KV cuantizada a q4_0 y contexto largo el consumo crece, pero el modelo base es pequeño.
- GPU recomendadas: cualquier GPU con al menos 8 GB para Q8_0 con contexto moderado; para contexto de 262.144 tokens se necesita más memoria por la caché KV.
- Opciones de despliegue: llama.cpp (`llama-server`) con `--jinja`, `-ngl 99`, `--cache-type-k q4_0 --cache-type-v q4_0` y `--flash-attn`. Compatible con endpoints (tag `endpoints_compatible`). No se documenta soporte para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Feihua-n2-2.6B-Preview-1209-GGUF | 2,6B | 4.096 entrenamiento / 262.144 inferencia | LFM 1.0 | Entrenado para no responder; modo razonamiento y tool calling |
| LiquidAI LFM2.5-2.6B | 2,6B | no disponible en la informacion | LFM 1.0 | Modelo base probable de la familia; orientado a uso general |
| Modelos pequeños de propósito general (p. ej. Qwen2.5-3B) | ~3B | no disponible en la informacion | variable | Responden preguntas; comparación de rendimiento no disponible |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- No responde preguntas de forma correcta: es un comportamiento intencionado, no un defecto; cualquier evaluación por exactitud dará resultados próximos a cero.
- Ventana de entrenamiento de solo 4.096 tokens: el contexto largo (hasta 262.144) funciona pero no está cubierto por el entrenamiento, por lo que la calidad decae fuera de esa longitud.
- Conocimiento limitado a 2025: las preguntas sobre fechas futuras se resuelven con cálculos internos a partir de 2025.
- Tool calling inestable a temperaturas altas: por encima de 0,3 el modelo puede decidir la llamada en el razonamiento sin emitir `tool_calls`; se recomienda temperatura 0,1.
- Requiere `--jinja` en llama.cpp; sin él el modelo degenera en continuación de texto.
- Los resultados de herramientas en entrenamiento son sintéticos y no reflejan APIs reales.
- Licencia LFM 1.0: revisar condiciones para uso comercial antes de desplegar en producción.
- Idiomas limitados a chino e inglés; no hay soporte declarado de castellano.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero esperables en un modelo de 2,6B entrenado con datos sintéticos.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/ZZRI/Feihua-n2-2.6B-Preview-1209-GGUF
- Modelo base (pesos y model card completa): https://huggingface.co/ZZRI/Feihua-n2-2.6B-Preview-1209
- Dataset de entrenamiento: https://huggingface.co/datasets/ZZRI/Feihua-dataset-v3
- Licencia LFM 1.0: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
