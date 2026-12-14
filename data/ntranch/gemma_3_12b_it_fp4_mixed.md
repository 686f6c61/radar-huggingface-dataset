# NTRanch/gemma_3_12B_it_fp4_mixed

## Resumen

`NTRanch/gemma_3_12B_it_fp4_mixed` es un espejo (mirror) sin modificaciones del codificador de texto Gemma 3 12B instruction-tuned de Google, reempaquetado por Comfy-Org en formato fp4-mixed para su uso en ComfyUI. No se trata de un modelo nuevo ni de un fine-tune: el autor del repositorio (NTRanch) declara explícitamente que el fichero es byte-idéntico al publicado en `Comfy-Org/ltx-2` (ruta `split_files/text_encoders/gemma_3_12B_it_fp4_mixed.safetensors`), verificado por hash sha256 contra el LFS del repositorio upstream. Su función es puramente archivística: permitir la re-descarga del artefacto si el original deja de estar disponible.

El modelo subyacente es Gemma 3 12B IT, un transformer decoder-only denso de Google con 12 mil millones de parámetros, entrenado para instrucciones y conversación. En este repositorio se distribuye únicamente como fichero `.safetensors` en cuantización fp4-mixed, un formato pensado para reducir el peso en disco y la VRAM necesaria en flujos de generación de imagen/vídeo dentro de ComfyUI, donde Gemma 3 actúa como codificador de texto (text encoder) de modelos como LTX-2.

La relevancia de esta ficha es acotada: no aporta mejoras de rendimiento ni cambios de comportamiento respecto al original, sino un artefacto de despliegue concreto (9,4 GB en el repositorio) bajo los Términos de Uso de Gemma. Cualquier evaluación de capacidades debe remitirse al modelo base `google/gemma-3-12b-it`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Gemma 3) |
| Parámetros totales | 12 000 millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (atribuible al modelo base Gemma 3 12B IT) |
| Tipos de cuantización | fp4-mixed (formato ComfyUI); otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | no disponibles |
| Licencia | Gemma Terms of Use (`license: other`, `license_name: gemma`) |
| Formato de pesos | safetensors (fichero único fp4-mixed) |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente al modelo base `google/gemma-3-12b-it`: un transformer decoder-only denso de 12B parámetros entrenado por Google para seguimiento de instrucciones. Este repositorio no documenta detalles de entrenamiento (número de tokens, composición del dataset, fases de RLHF/DPO) y, al ser un espejo sin modificaciones, no introduce ningún cambio en pesos ni en el proceso de entrenamiento. Cualquier innovación técnica (atención, tokenizador, post-entrenamiento) es la del Gemma 3 original y no está descrita en la model card de este mirror.

La única particularidad técnica de este artefacto es el reempaquetado en fp4-mixed realizado por Comfy-Org: una cuantización de 4 bits con mezcla de precisiones por capa, orientada a minimizar el consumo de VRAM cuando Gemma 3 12B se usa como text encoder en pipelines de ComfyUI (por ejemplo, LTX-2). El autor verifica que el fichero es byte-idéntico al upstream mediante hash sha256, por lo que no hay re-cuantización adicional por su parte.

## Capacidades

- Las capacidades son las del modelo base `google/gemma-3-12b-it`; este repositorio no las modifica ni las documenta por separado.
- Generación de texto y seguimiento de instrucciones (variante IT).
- Uso previsto en este artefacto: codificador de texto para modelos de generación de imagen/vídeo en ComfyUI.
- Soporte de tool calling, agentes, modo thinking, visión o audio: no disponible en la información proporcionada para este repositorio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Codificación de texto en pipelines de ComfyUI: cargar el `.safetensors` fp4-mixed como text encoder de LTX-2 u otros modelos compatibles, reduciendo la VRAM frente al peso en precisión completa.
- Archivística y re-descarga: mantener una copia verificada por sha256 del artefacto de Comfy-Org para reproducibilidad de flujos de trabajo que dependan de esa ruta exacta.
- Reproducción de entornos ComfyUI: desplegar el mismo fichero en máquinas sin acceso al repositorio upstream, garantizando byte-identidad con el original.
- Evaluación del modelo base: usar el artefacto como punto de partida para probar Gemma 3 12B IT en tareas de instrucción, teniendo en cuenta la cuantización fp4 y sus posibles pérdidas de calidad.
- Integración en pipelines de generación condicionada por texto: emplear el encoder para convertir prompts en embeddings consumidos por el modelo generativo, dentro del ecosistema ComfyUI.
- Distribución conforme a licencia: redistribuir el artefacto a terceros adjuntando los Gemma Terms of Use y sus restricciones de uso, tal como exige la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del mirror no incluye métricas y, al ser byte-idéntico al upstream en fp4-mixed, cualquier cifra de calidad debería obtenerse del modelo base `google/gemma-3-12b-it`, no de este repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 9,4 GB, lo que da una cota inferior aproximada para cargar el fichero fp4-mixed, más overhead de activaciones y contexto.
- GPU recomendadas: no disponibles en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del artefacto (9,4 GB) sugiere que podría caber en GPUs con 12-16 GB de VRAM o más, pero no hay dato oficial.
- Opciones de despliegue: el formato fp4-mixed está orientado a ComfyUI; compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NTRanch/gemma_3_12B_it_fp4_mixed (este repo) | 12B | no disponible | safetensors fp4-mixed | Gemma Terms of Use | Hugging Face (mirror) |
| google/gemma-3-12b-it | 12B | no disponible | safetensors (precisión original) | Gemma Terms of Use | Hugging Face (oficial) |
| Comfy-Org/ltx-2 (artefacto upstream) | 12B (text encoder) | no disponible | safetensors fp4-mixed | Gemma Terms of Use | Hugging Face (upstream) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: es un mirror sin modificaciones; no debe citarse como un fine-tune ni como una variante mejorada.
- La cuantización fp4-mixed puede degradar la calidad respecto al modelo en precisión completa; no hay evaluación publicada de esa pérdida en este repositorio.
- Sesgos, alucinaciones y limitaciones idiomáticas: no documentados aquí; aplican los del modelo base Gemma 3 12B IT.
- Licencia: Gemma Terms of Use, con restricciones de uso que deben transmitirse a los receptores; el uso comercial está sujeto a dichos términos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en producción.
- Compatibilidad de despliegue fuera de ComfyUI no verificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NTRanch/gemma_3_12B_it_fp4_mixed
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Repositorio upstream del artefacto: https://huggingface.co/Comfy-Org/ltx-2
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
