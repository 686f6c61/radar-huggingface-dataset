# onemunanoyo/Inkling-2-Mini-Abliterated-Aggressive-GGUF

## Resumen

Inkling-2-Mini-Abliterated-Aggressive-GGUF es una redistribución cuantizada en formato GGUF del modelo thinkingmachines/Inkling-2-Mini, un modelo multimodal de tipo image-text-to-text con arquitectura MoE (mezcla de expertos) y creación comunitaria por el usuario onemunanoyo. La particularidad de esta variante es que aplica una edición de pesos de tipo "abliterated" con un perfil descrito como agresivo, que elimina direcciones de rechazo en las capas de atención y expertos, además de modificar la puerta de atención y el router a partir de la capa 6. No implica entrenamiento, fine-tuning ni destilación: solo se editan tensores concretos sobre las cuantizaciones dinámicas UD de Unsloth.

El modelo base cuenta con 26.070.390.272 parámetros totales según los metadatos del Hub, con soporte para inglés y japonés, y ofrece entrada de imagen mediante un proyector de visión mmproj. La relevancia práctica de esta ficha está en que permite ejecutar localmente un modelo MoE multimodal de gran tamaño mediante llama.cpp (soporte `inkling2_loop` desde la versión b12611), con variantes desde 9,14 GB hasta 22,87 GB, para escenarios donde se necesita un asistente conversacional sin filtros de rechazo excesivos.

La licencia declarada es Apache-2.0, lo que facilita el uso comercial, aunque conviene revisar los términos del modelo base y las implicaciones de la modificación abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con bucle de capas (`inkling2_loop`); transformer multimodal image-text-to-text |
| Parametros totales | 26.070.390.272 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD (Unsloth Dynamic): UD-Q8_K_XL, UD-Q4_K_XL, UD-Q4_K_M, UD-Q3_K_XL, UD-IQ3_XXS, UD-Q2_K_XL; tipos internos Q2_0, Q4_K, Q5_K, Q6_K, Q8_0, IQ4_NL, MXFP4, NVFP4, BF16 |
| Idiomas soportados | ingles (en), japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision mmproj-BF16.gguf |

## Arquitectura y entrenamiento

La arquitectura subyacente de Inkling-2-Mini es un modelo MoE con un mecanismo de bucle (`inkling2_loop`) y 48 vistas en bucle, según los tensores editados por el autor de la cuantización. Dispone de proyector de visión BF16 para entrada de imagen, lo que lo sitúa en la categoría image-text-to-text. Los tensores modificados se concentran en `attn_output.weight`, `ffn_down_exps.weight`, `attn_gate.weight`, `ffn_gate_inp.weight` y `output.weight`, y se aplican a las 48 visitas del bucle, a la puerta de atención y al router desde la capa 6. Los factores de edición indicados son 1.89 / 0.72 para el núcleo y 2.16 / 2.07 para la coda, con 0.05 para `output.weight`.

El proceso de esta variante no incluye entrenamiento adicional, fine-tuning ni destilación. Se reutilizan las cuantizaciones dinámicas UD de `unsloth/Inkling-2-Mini-GGUF` y se editan únicamente los tensores señalados, manteniendo la asignación de cuantización y las escalas de calibración originales. En `UD-Q2_K_XL`, los tensores `Q2_0` permanecen sin tocar. El proyector de visión `mmproj-BF16.gguf` tampoco se modifica.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla Jinja (`--jinja` obligatorio en llama.cpp).
- Entrada de imagen cuando se carga `--mmproj mmproj-BF16.gguf`; sin ese archivo el modelo funciona solo en texto.
- Razonamiento configurable mediante `reasoning_effort` (valor por defecto `"high"`, 0.9, ajustable con `chat_template_kwargs`).
- Soporte de inglés y japonés.
- Edición de pesos destinada a suprimir comportamientos de rechazo (perfil "abliterated aggressive").
- Modo conversacional y de razonamiento según las etiquetas del Hub (`conversational`, `endpoints_compatible`).
- Capacidad de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente multilingüe inglés-japonés en local: el modelo cubre ambos idiomas declarados y puede desplegarse en llama.cpp con las variantes GGUF, lo que lo hace adecuado para atención bilingüe en entornos sobre hardware propio.
- Procesamiento de documentos con imágenes: gracias al proyector de visión `mmproj-BF16`, se pueden enviar capturas o escaneos junto al prompt de texto para tareas de extracción y resumen.
- Chat conversacional sin filtros restrictivos en investigación de seguridad: la edición abliterated permite estudiar comportamientos en ausencia de las capas de rechazo, útil para análisis de alineamiento.
- Experimentación de razonamiento con `reasoning_effort` ajustable: se puede variar el esfuerzo (por ejemplo, reducir de 0.9 a valores menores) para comparar coste computacional frente a calidad de respuesta.
- Evaluación de despliegue de modelos MoE en llama.cpp: la variante es útil como banco de pruebas para medir rendimiento de `inkling2_loop` y cuantizaciones UD en distintas configuraciones de hardware.
- Generación de respuestas en japonés para productos o soporte técnico en local, evitando depender de servicios en la nube y cumpliendo requisitos de residencia de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a archivos completos (`EVALUATION.md`) externos a la información proporcionada, pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares en el texto facilitado.

## Requisitos de hardware

- VRAM estimada: inferencia con todos los tensores en GPU según variante; los tamaños de archivo publicados son referencia, no requisitos de memoria. Variantes: 22,87 GB (UD-Q8_K_XL), 17,63 GB (UD-Q4_K_XL), 16,61 GB (UD-Q4_K_M), 13,63 GB (UD-Q3_K_XL), 11,66 GB (UD-IQ3_XXS) y 9,14 GB (UD-Q2_K_XL), más 0,64 GB del proyector de visión.
- GPU recomendadas: no hay recomendaciones explícitas en la información disponible; el tamaño de los cuantizados sugiere GPUs con 16-24 GB de VRAM para variantes Q4/Q8 y GPUs de nivel profesional (A100, H100) para la máxima calidad.
- Cabe en GPU de consumo: las variantes Q2 y Q3 caben en GPUs de 12-16 GB, y la Q4 en GPUs de 24 GB; la Q8 requiere al menos 24 GB y puede quedar justa con la KV cache de contexto largo.
- Opciones de despliegue: llama.cpp mainline b12611 o superior con soporte `inkling2_loop`; se requiere `--jinja` y `--mmproj mmproj-BF16.gguf` para entrada de imagen. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Abliterated-Aggressive-GGUF | 26,07 B totales (MoE) | no disponible | no disponible | Apache-2.0 | GGUF en Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | 26,07 B totales | no disponible | no disponible | Apache-2.0 | Hugging Face |
| unsloth/Inkling-2-Mini-GGUF | 26,07 B totales | no disponible | no disponible | Apache-2.0 | GGUF en Hugging Face |

No se dispone de datos de rendimiento del modelo ni de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: no hay evaluación publicada en la información disponible; estos modelos suelen requerir validación humana en producción.
- Sesgos: la edición abliterated agresiva altera capas de atención y expertos, lo que puede degradar la coherencia y aumentar salidas inadecuadas.
- Idiomas: cobertura declarada limitada a inglés y japonés; el castellano no está soportado.
- Restricciones de licencia: Apache-2.0 en la variante, pero conviene verificar los términos del modelo base y la compatibilidad de la modificación.
- Compatibilidad de runtime: requiere llama.cpp b12611 o superior con soporte `inkling2_loop`; las versiones antiguas de Unsloth Studio necesitan los archivos en `old/` (renombrar eliminando `.old`).
- Entrada de imagen: sin `--mmproj mmproj-BF16.gguf` el modelo opera solo como texto, lo que puede producir resultados inesperados si se esperaba multimodalidad.
- Contexto: no se especifica la longitud de contexto en la información disponible, lo que impide garantizar escenarios de contexto largo.
- Tamaño de archivo: los GB indicados son tamaño en disco, no VRAM/RAM; el despliegue real necesita memoria adicional para KV cache y overhead.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-Aggressive-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones UD de origen: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Directorio de builds antiguos: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-Aggressive-GGUF/tree/main/old
