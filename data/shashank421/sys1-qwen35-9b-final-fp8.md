# shashank421/sys1-qwen35-9b-final-fp8

## Resumen

`shashank421/sys1-qwen35-9b-final-fp8` es una cuantización en FP8 de bloques del modelo `shashank421/sys1-qwen35-9b-final`, un modelo de lenguaje de tipo `Qwen3_5ForCausalLM` con aproximadamente 8.950 millones de parámetros. El autor, shashank421, lo publica bajo licencia Apache 2.0 y lo orienta a generación de texto con salida estructurada, extracción de JSON y razonamiento de "sistema 1" (respuesta directa, sin cadena de pensamiento explícita). La model card indica que el modelo base tiene una ventana de contexto nativa de 262.144 tokens y que su plantilla de chat está configurada para no emitir etiquetas think.

La relevancia de esta variante reside en la cuantización: se aplica FP8 con bloques de `[128, 128]` en formato E4M3 y esquema de activación dinámico, cuantizando las 200 GEMMs pesadas divisibles por 128 (atención, MLP y las proyecciones de la atención lineal), mientras se preservan en BF16 o FP32 las capas sensibles (`lm_head`, embeddings, RMSNorms, `conv1d` de GatedDeltaNet, `in_proj_a`, `in_proj_b`, `A_log` y `dt_bias`). El resultado es un checkpoint de 11 GB en safetensors que, según el autor, puede servirse con vLLM sin flags adicionales.

El modelo está pensado para despliegues de inferencia donde prima la extracción fiable de estructuras (JSON) y la baja latencia, más que el razonamiento extendido. Su ámbito declarado es el inglés y su disponibilidad es muy reciente, sin descargas ni valoraciones registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `Qwen3_5ForCausalLM` con atención lineal GatedDeltaNet (híbrida atención/linear attention) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262.144 tokens nativos; el ejemplo de servicio usa `--max-model-len 131072` |
| Tipos de cuantizacion | FP8 E4M3 con bloques `[128, 128]` y activación dinámica; capas sensibles en BF16/FP32 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 11 GB) |

## Arquitectura y entrenamiento

El modelo base es un `Qwen3_5ForCausalLM`, es decir, un transformer autorregresivo de la familia Qwen 3.5 con atención lineal GatedDeltaNet. La model card de esta variante cuantizada identifica explícitamente los submódulos de esa atención lineal (`linear_attn.in_proj_qkv`, `in_proj_z`, `out_proj`, `conv1d`, `in_proj_a`, `in_proj_b`, `A_log`, `dt_bias`), lo que confirma una arquitectura híbrida que combina atención clásica con capas de estado recurrente lineal. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación técnica documentada es la cuantización "DeltaNet-safe": se cuantizan solo las 200 GEMMs pesadas divisibles por 128, dejando intactos en BF16 o FP32 los parámetros críticos para la estabilidad numérica de GatedDeltaNet (los 3.840 escalares FP32 de `A_log` y `dt_bias`, entre otros). Además, la plantilla de chat está configurada para no emitir etiquetas think, lo que alinea el comportamiento con un paradigma de "sistema 1": respuestas directas sin razonamiento explícito previo.

## Capacidades

- Generación de texto conversacional en inglés.
- Salida estructurada y extracción de JSON, según las etiquetas declaradas (`structured-output`, `json-extraction`).
- Razonamiento de "sistema 1": respuestas directas sin cadena de pensamiento, gracias a la plantilla de chat sin etiquetas think.
- Ventana de contexto muy amplia (262.144 tokens nativos) apta para documentos largos.
- Compatibilidad con vLLM para servicio de alto rendimiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Extracción de JSON a partir de documentos: el modelo está etiquetado específicamente para `json-extraction` y salida estructurada, por lo que encaja en pipelines que convierten texto libre (facturas, correos, formularios) en objetos JSON validables.
- Enriquecimiento de datos en lote: con FP8 y vLLM, se pueden procesar grandes volúmenes de registros para poblar campos estructurados a un coste de VRAM menor que el checkpoint en BF16.
- Servicio de chat de baja latencia: la ausencia de etiquetas think reduce los tokens generados por respuesta, lo que baja la latencia percibida en asistentes conversacionales en inglés.
- Procesamiento de documentos largos: la ventana nativa de 262.144 tokens permite analizar contratos o informes completos sin troceado agresivo (con el límite práctico de `--max-model-len` configurado en el servidor).
- Backend de APIs de clasificación y etiquetado: la salida estructurada facilita devolver categorías y campos tipados directamente consumibles por servicios downstream.
- Despliegue en infraestructura con VRAM ajustada: al ocupar 11 GB en safetensors FP8, puede servirse en GPUs de gama alta de consumo o en instancias cloud más económicas que las necesarias para el modelo en BF16.
- Prototipado de agentes con llamadas a herramientas: no hay confirmación explícita de soporte de tool calling, por lo que este uso requeriría validación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 11 GB en FP8; para inferencia con contexto largo hay que sumar la caché KV, que crece con la ventana configurada. Con `--max-model-len 131072` la caché KV puede ser el factor dominante de memoria.
- GPU recomendadas: para el contexto completo de 262.144 tokens se necesitan GPUs de centro de datos (A100 80 GB, H100 80 GB o superiores). Para contextos moderados, una RTX 4090 (24 GB) o una L40S (48 GB) pueden ser suficientes para los pesos más una caché KV reducida.
- Cabe en GPU de consumo: sí, en términos de pesos (11 GB), en tarjetas con 16 GB o más, siempre que se limite la longitud de contexto.
- Opciones de despliegue: vLLM es la vía documentada (`vllm serve shashank421/sys1-qwen35-9b-final-fp8 --max-model-len 131072`). No se confirma soporte de llama.cpp, Ollama ni TGI para este checkpoint FP8.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| `shashank421/sys1-qwen35-9b-final-fp8` | ~8,95 B | 262.144 | FP8 E4M3 por bloques | Apache 2.0 | Variante cuantizada, orientada a JSON y sistema 1 |
| `shashank421/sys1-qwen35-9b-final` (base) | ~8,95 B | 262.144 | BF16 (presumiblemente) | Apache 2.0 | Checkpoint original sin cuantizar |
| Alternativas de ~9 B de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento, throughput o calidad frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano no está garantizado.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Alucinación: no hay datos publicados sobre tasas de alucinación; al ser un modelo de "sistema 1" sin razonamiento explícito, conviene validar las salidas estructuradas con un esquema JSON y comprobaciones posteriores.
- Contexto: aunque la ventana nativa es de 262.144 tokens, el ejemplo de servicio limita `--max-model-len` a 131.072; la calidad en ventanas muy largas no está verificada.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución correspondiente.
- Cuantización: el proceso FP8 preserva capas sensibles, pero puede introducir degradación numérica frente al checkpoint BF16; no se han publicado métricas comparativas de calidad.
- Madurez: el repositorio no registra descargas ni valoraciones, y su fecha de creación es muy reciente; no hay evidencia de uso en producción.
- Tool calling y agentes: no confirmados en la model card; no asumir su disponibilidad sin pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shashank421/sys1-qwen35-9b-final-fp8
- Modelo base: https://huggingface.co/shashank421/sys1-qwen35-9b-final
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
