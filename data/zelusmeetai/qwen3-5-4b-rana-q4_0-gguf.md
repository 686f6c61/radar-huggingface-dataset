# zelusmeetai/Qwen3.5-4B-RANA-Q4_0-GGUF

## Resumen

`zelusmeetai/Qwen3.5-4B-RANA-Q4_0-GGUF` es una cuantización en formato GGUF del modelo base `abliterant/Qwen3.5-4B-RANA-abliterated`, un modelo de la familia Qwen 3.5 de 4B de parámetros con una variante "abliterated" (eliminación de la dirección de rechazo en los pesos). El autor de esta ficha es el usuario de Hugging Face `zelusmeetai`, que ha generado un único archivo GGUF en cuantización pura Q4_0.

La justificación técnica del artefacto es concreta: el backend de Qualcomm Hexagon (NPU) de llama.cpp y los auto-tests en GPU requieren pesos en bloques Q4_0, mientras que los GGUF publicados del modelo original mezclan otros tipos de cuantización. Esta ficha mantiene los bloques cuantizables en Q4_0 para compatibilidad con esos entornos.

El repositorio ocupa 2,4 GB y contiene un solo archivo pesado de ~2,38 GB, orientado a inferencia local en dispositivos con llama.cpp. No hay métricas de descargas ni de likes (0/0), ni datos de evaluación publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5; detalles específicos no disponibles) |
| Parametros totales | 4.205.751.296 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 pura (bloques cuantizables en Q4_0) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `Qwen3.5-4B-RANA-Q4_0.gguf`, 2.380.016.864 B) |
| Librería | gguf |
| Modelo base | abliterant/Qwen3.5-4B-RANA-abliterated |
| Relación con el base | quantized |
| Etiquetas | gguf, q4_0, llama.cpp, on-device, imatrix, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

No se dispone de datos sobre la arquitectura interna del modelo base en la información proporcionada (ni número de capas, ni configuración de attention, ni dimensiones de heads). El nombre indica que pertenece a la familia Qwen 3.5 con aproximadamente 4.200 millones de parámetros, y la variante "RANA-abliterated" sugiere que deriva de un proceso de abliteration aplicado sobre los pesos, una técnica que proyecta fuera la dirección que provoca los rechazos en modelos ajustados con RLHF. No se detalla el proceso de abliteration en la model card.

El único procedimiento de entrenamiento documentado es el de cuantización: se parte de `Qwen3.5-4B-RANA-Q8_0.gguf` (del repo `abliterant/Qwen3.5-4B-RANA-abliterated-GGUF`, revisión `531f155fc675b67f4b21a447e6f3f7605aff43af`, SHA-256 `8d7d036a977907513f2ad74f86ab6aa60b26ffc6d0b8cc33983f57ec6ae04523`) y se ejecuta `llama-quantize` de llama.cpp release b13368 con el comando `llama-quantize --allow-requantize --pure Qwen3.5-4B-RANA-Q8_0.gguf Qwen3.5-4B-RANA-Q4_0.gguf Q4_0`. El resultado tiene SHA-256 `62c6a96c6fa88ea74fada0f578f8083f7ae4995c9e34d08a66532640dea700e2`. No se proporcionan datos de tokens de entrenamiento, composición del dataset ni técnicas de alineación del modelo base.

## Capacidades

- Generación de texto conversacional (etiqueta "conversational" en el Hub).
- Inferencia on-device con llama.cpp.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Uso con cuantización pura Q4_0 en backends que la exigen (Qualcomm Hexagon NPU, self-test en GPU).
- El modelo base incorpora el comportamiento típico de la familia Qwen 3.5 (razonamiento, código, multilingüe), pero la información disponible no detalla capacidades concretas.
- No se documentan: tool calling, function calling, capacidades de agente, visión, audio ni modo thinking.

## Casos de uso

- **Inferencia local en dispositivos con NPU Qualcomm Hexagon**: el archivo está pensado precisamente para el backend Hexagon de llama.cpp, que requiere bloques Q4_0 puros. Permite ejecutar el modelo en SoCs Snapdragon con aceleración NPU sin mezclar tipos de cuantización.
- **Auto-tests y validación en GPU con llama.cpp**: el autor menciona que su GPU self-test necesita pesos Q4_0 en bloques; este archivo sirve como referencia reproducible (SHA-256 incluido) para verificar el pipeline de cuantización.
- **Despliegue en consumer GPU con VRAM limitada**: con ~2,4 GB de pesos, cabe en GPUs de 8 GB o menos y se puede ejecutar con `llama.cpp` o `ollama` para prototipos conversacionales de baja latencia.
- **Chat conversacional local orientado a privacidad**: al ejecutarse en el dispositivo, se evita enviar datos a la nube; adecuado para prototipos de asistente personal sin conexión.
- **Evaluación de efectos de la abliteration**: útil para investigadores que quieran medir cómo afecta la eliminación de la dirección de rechazo al comportamiento del modelo en producción, comparando con la versión original de Qwen 3.5-4B.
- **Microservicio embebido con API compatible con OpenAI**: la etiqueta `endpoints_compatible` permite cablear el GGUF detrás de servidores como `llama-server`, dirigido a tareas ligeras de generación y resumen en entornos con recursos escasos.
- **Resumen y extracción en pipelines de texto corto**: con 4B de parámetros y Q4_0, puede procesar documentos moderados localmente cuando no se requiere un contexto muy largo (el contexto no está documentado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: pesos de ~2,38 GB en Q4_0; con overhead de KV cache y buffers de llama.cpp, el consumo en inferencia rondaría 3-4 GB para contextos moderados (estimación orientativa; no documentada).
- **GPU recomendadas**: GPUs consumer con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) pueden ejecutarlo con holgura; para contextos muy largos, GPUs de 16-24 GB son preferibles.
- **Consumer GPU**: sí, cabe en la mayoría de GPUs consumer actuales con 6 GB o más de VRAM.
- **NPU Qualcomm Hexagon**: soportado a través del backend de llama.cpp, que exige Q4_0 puro.
- **Opciones de despliegue**: llama.cpp (`llama-server`, `llama-cli`), Ollama (con importación del GGUF), y cualquier runtime basado en llama.cpp; vLLM no es el destino natural de un GGUF Q4_0.
- **Latencia y throughput**: no disponibles.
- **Disco**: ~2,4 GB para el archivo GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zelusmeetai/Qwen3.5-4B-RANA-Q4_0-GGUF | ~4.205M | no disponible | Q4_0 pura | Apache-2.0 | HF (este repo) |
| abliterant/Qwen3.5-4B-RANA-abliterated-GGUF | ~4.205M | no disponible | Q8_0 y otras (mezcla) | Apache-2.0 | HF |
| Qwen3.5-4B (oficial, no listado aquí) | ~4B | no disponible | safetensors y GGUF | Apache-2.0 | no disponible en la información |

La diferencia clave frente al GGUF de `abliterant` es que este archivo fuerza todos los bloques cuantizables a Q4_0, lo que reduce el tamaño (frente a Q8_0) y garantiza compatibilidad con backends que rechazan tipos mixtos. No hay datos de rendimiento comparado publicados.

## Limitaciones y advertencias

- **Abliteration**: la variante "abliterated" elimina la dirección de rechazo en los pesos; puede producir respuestas menos alineadas con políticas de seguridad que la versión oficial de Qwen 3.5-4B. Requiere filtros adicionales en producción.
- **Alucinación**: al ser un modelo de 4B, el riesgo de alucinación es mayor que en modelos de mayor tamaño; no hay benchmarks que cuantifiquen este aspecto.
- **Sin datos de contexto ni idiomas**: no se documenta la ventana de contexto efectiva ni los idiomas soportados; en producción conviene validar con casos reales antes de asumir multilingüismo.
- **Cuantización Q4_0**: es una cuantización de baja precisión, con mayor degradación de calidad que Q5_K_M o Q8_0 en tareas de razonamiento y código.
- **Sin benchmarks**: no hay resultados publicados que permitan estimar la degradación introducida por la cuantización Q4_0 respecto a Q8_0.
- **Licencia Apache-2.0**: permite uso comercial y modificación, pero el modelo base declara su propia licencia; conviene revisar la del base `abliterant/Qwen3.5-4B-RANA-abliterated` antes de uso comercial.
- **Repo sin tracción**: 0 descargas y 0 likes; sin mantenimiento ni soporte documentado.
- **Tool calling y agentes**: no se documentan; no asumir soporte sin verificación.
- **Reproducibilidad**: la build de llama.cpp (b13368) y el SHA-256 del archivo están documentados, pero la procedencia del modelo base solo se referencia por revisión del repo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zelusmeetai/Qwen3.5-4B-RANA-Q4_0-GGUF
- Modelo base: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated
- GGUF del modelo base: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
