# onicai/Julia-1-GGUF

## Resumen

Julia-1-GGUF es la conversión a formato GGUF de Julia-1, un modelo de decisión multilingüe de 144 millones de parámetros desarrollado por Supersonic Labs y convertido por onicai. No es un modelo generativo: su función es clasificar texto corto devolviendo una probabilidad por cada opción propuesta, lo que lo convierte en una herramienta especializada para enrutamiento, clasificación de temas y detección de intenciones.

El modelo está construido sobre una arquitectura ModernBERT (encoder transformer) y se distribuye en tres cuantizaciones (f32, f16 y Q8_0) con tamaños que van de 592 MB a 168 MB. Su relevancia radica en que ofrece una alternativa compacta y ejecutable en CPU para tareas de decisión estructurada, con soporte para múltiples idiomas y una API específica (`/v1/systemone`) en llama.cpp que permite formular preguntas con opciones y obtener distribuciones de probabilidad.

Al estar bajo licencia Apache 2.0 y ser compatible con llama.cpp y llama_cpp_canister (Internet Computer), es adecuado para despliegues ligeros en entornos con recursos limitados donde no se necesita generación de texto sino toma de decisiones determinista y reproducible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 144.192.769 (aproximadamente 144M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de llama-server); `head_max_len` de 512 para la cabeza de decisión |
| Tipos de cuantización | f32, f16, Q8_0 |
| Idiomas soportados | multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Julia-1 emplea una arquitectura ModernBERT, un encoder transformer optimizado para eficiencia y contexto extendido. El modelo produce salidas de clasificación probabilística en lugar de texto generado: recibe un estado (texto de entrada), una pregunta y entre 2 y 20 opciones, y devuelve una probabilidad para cada opción. La cabeza de decisión opera con una longitud máxima de 512 tokens (`head_max_len`), según la política de inferencia del modelo original.

Los detalles sobre el dataset de entrenamiento, el número de tokens y si se aplicaron técnicas de RLHF o DPO no están disponibles en la información proporcionada. La conversión a GGUF se realizó con `convert_hf_to_gguf.py` de llama.cpp (build b13298), añadiendo previamente dos valores a `julia_config.json`: `head_max_len` de 512 y `temperature` de 1.0 para cada tipo de pregunta, extraídos de los pesos y de `inference-policy.json`.

## Capacidades

- Clasificación de texto corto con devolución de probabilidades por opción (entre 2 y 20 opciones).
- Enrutamiento de consultas y asignación a equipos o categorías.
- Detección de intenciones y clasificación de temas.
- Soporte multilingüe.
- Tipos de pregunta específicos: `noul` (sí/no) y `choice` (selección entre criterios).
- No genera texto: su salida es exclusivamente probabilística.
- Compatible con la API `/v1/systemone` de llama.cpp.
- Soporte del tipo de decisión `laya` en llama_cpp_canister (Internet Computer), aunque los archivos no fueron probados en ese entorno.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un mensaje de cliente y un conjunto de equipos (facturación, técnico, ventas), el modelo devuelve la probabilidad de cada opción para asignar el ticket automáticamente. Su naturaleza probabilística permite fijar umbrales de confianza y escalar a revisión humana cuando la decisión es ambigua.
- Clasificación de intenciones en chatbots: con un estado conversacional y opciones de intención, el modelo determina la acción siguiente sin generar texto, lo que reduce el coste computacional frente a modelos generativos en pipelines de diálogo.
- Moderación de contenido por categorías: clasificar mensajes cortos en categorías predefinidas (spam, ofensivo, legítimo) con probabilidades calibradas para aplicar políticas de moderación.
- Detección de duplicados o consultas repetidas: comparar el estado actual con opciones predefinidas para identificar si una consulta ya fue atendida o pertenece a un caso conocido.
- Filtrado previo en pipelines de RAG: decidir si una consulta del usuario requiere recuperación de documentos o puede responderse directamente, usando preguntas de tipo `noul` (sí/no).
- Clasificación multilingüe en entornos sin GPU: al ejecutarse en CPU con llama.cpp y ocupar entre 168 MB y 592 MB, es viable en servidores modestos o en el Internet Computer para tareas de decisión en producción.
- Enrutamiento en agentes multi-herramienta: seleccionar qué herramienta o función invocar a partir de una consulta y un conjunto de opciones, sirviendo como capa de decisión ligera antes de invocar modelos generativos más costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card proporciona únicamente una comparación de fidelidad entre cuantizaciones frente al runtime PyTorch original, evaluada sobre 105 preguntas con `llama-server` en CPU y `head_length=512`:

| Archivo | Tamaño | Respuestas idénticas | Diferencia máxima | sha256 |
|---|---|---|---|---|
| `Julia-1-f32.gguf` | 592 MB | 105 de 105 | 0.005 | `935e54377f4b2e1db24ba6be0c5c60ee00b84ab97deca295d2de755ec661c5f5` |
| `Julia-1-f16.gguf` | 303 MB | 105 de 105 | 0.016 | `38df782548a7b4c76059cfba23fa8ada864c682572366ba34bf08704f210c203` |
| `Julia-1-Q8_0.gguf` | 168 MB | 100 de 105 | 0.48 | `fce642b3d225f6141ecca00fbff1404637c4b12d8a4d6a9d0b96fae687aa64a1` |

Las versiones f32 y f16 coinciden con el original; Q8_0 altera decisiones cercanas en 5 de 105 preguntas, por lo que se recomienda validarla con datos propios antes de usarla en producción.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 168 MB (Q8_0) y 592 MB (f32) para los pesos; el consumo adicional depende del contexto configurado (hasta 8192 tokens en el ejemplo).
- GPU recomendadas: no se especifican; el modelo está pensado para ejecutarse en CPU mediante llama.cpp. Cualquier GPU con al menos 1 GB de VRAM puede alojarlo, incluidas RTX 3060, RTX 4090, A100 o H100, aunque no se aprovecha su capacidad.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-server` con la API `/v1/systemone`), llama_cpp_canister (Internet Computer, tipo de decisión `laya`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La comparación de fidelidad se realizó en CPU con `llama-server`, pero no se publican cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El autor menciona como sucesor a Julia-1.5 (onicai/Julia-1.5-GGUF), recomendado para reglas escritas y negaciones, pero no se ofrecen datos comparativos de parámetros, contexto o rendimiento.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Julia-1-GGUF | 144M | 8192 (head 512) | Apache 2.0 | GGUF en Hugging Face |
| Julia-1.5-GGUF | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, solo probabilidades por opción. No debe usarse para tareas de generación, resumen o diálogo abierto.
- La cuantización Q8_0 modifica decisiones cercanas (5 de 105 preguntas en la evaluación del autor); requiere validación con datos propios antes de producción.
- Para reglas escritas y negaciones, el autor recomienda usar Julia-1.5 en lugar de Julia-1.
- La cabeza de decisión tiene una longitud máxima de 512 tokens (`head_max_len`), lo que limita el tamaño del estado y las opciones procesadas en la decisión.
- Los archivos no fueron probados en llama_cpp_canister (Internet Computer), aunque el tipo de decisión `laya` está soportado.
- No es una release oficial de Supersonic Labs; es una conversión de onicai. Para benchmarks y límites del modelo original debe consultarse la model card de SupersonicLabs/Julia-1.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento en idiomas específicos más allá de la etiqueta "multilingual".
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base por si hubiera condiciones adicionales no reflejadas en la información disponible.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/onicai/Julia-1-GGUF
- Modelo base: https://huggingface.co/SupersonicLabs/Julia-1
- Sucesor Julia-1.5-GGUF: https://huggingface.co/onicai/Julia-1.5-GGUF
- llama_cpp_canister: https://github.com/onicai/llama_cpp_canister
