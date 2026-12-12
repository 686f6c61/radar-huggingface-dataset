# wiltodelta/raiw-text-rewriter-4b-mlx-4bit

## Resumen

RAIW Factual Text Rewriter 4B es un modelo de reescritura de texto derivado de Qwen3.5-4B, publicado por el usuario wiltodelta bajo licencia Apache-2.0. Su propósito específico es reescribir textos preservando los hechos y eliminando las marcas de agua estadísticas que los generadores de texto de IA dejan en su salida, de ahí el nombre RAIW (remove AI watermarks). La variante documentada aquí es una cuantización de 4 bits en formato MLX, pensada para ejecutarse en Apple Silicon mediante la librería mlx-lm.

El modelo cuenta con 4.205.751.296 parámetros y ocupa 2,4 GB en el repositorio, con un peso cuantizado de aproximadamente 2,22 GiB según la model card. Está etiquetado como multilíngüe con soporte declarado para inglés, ruso, alemán, francés, español, portugués, chino, japonés y coreano, y se distribuye como un modelo conversacional de generación de texto con pipeline text-generation.

Su relevancia actual radica en el auge de los detectores de contenido generado por IA y en la necesidad de herramientas que permitan reescribir borradores manteniendo la fidelidad factual. La model card lo presenta integrado en el paquete remove-ai-watermarks, que expone un comando de línea de comandos para procesar documentos Markdown con backend MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), tag qwen3_5 |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (q_bits=4, q_group_size=64), ~2,22 GiB |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es Qwen3.5-4B, un transformer de 4.000 millones de parámetros, y que la variante publicada aquí es una cuantización de 4 bits realizada con mlx-lm para Apple Silicon. El identificador interno `qwen35-4b-v6-dpo` sugiere que el modelo base fue sometido a una fase de ajuste con DPO (Direct Preference Optimization), aunque la model card no detalla la composición del dataset ni el número de tokens de entrenamiento.

No se especifican innovaciones técnicas adicionales como decodificación especulativa, atención lineal o arquitecturas híbridas. La cuantización emplea grupos de 64 con 4 bits por peso, lo que reduce el tamaño a aproximadamente 2,22 GiB y permite su ejecución en hardware de Apple Silicon con memoria unificada.

## Capacidades

- Generación de texto conversacional y reescritura de documentos preservando el contenido factual.
- Eliminación de marcas de agua estadísticas introducidas por generadores de texto de IA (remove-ai-watermarks).
- Soporte multilingüe declarado para nueve idiomas: inglés, ruso, alemán, francés, español, portugués, chino, japonés y coreano.
- Integración con el paquete remove-ai-watermarks mediante el backend MLX y el comando `remove-ai-watermarks text invisible`.
- Procesamiento de documentos Markdown en flujos de línea de comandos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Limpieza de borradores generados por IA: el modelo reescribe el texto eliminando marcas de agua estadísticas antes de publicarlo, usando el comando `remove-ai-watermarks text invisible draft.md -o clean.md`.
- Preparación de documentación técnica: reescribe manuales y README manteniendo la precisión factual y un tono neutro, en local sobre un Mac con Apple Silicon.
- Adaptación de contenido multilingüe: al cubrir nueve idiomas, permite reescribir textos en español, francés o japonés sin cambiar de modelo en un pipeline editorial.
- Flujos editoriales con privacidad: al ejecutarse en local con MLX, el texto no sale del dispositivo, lo que resulta adecuado para borradores confidenciales.
- Normalización de estilo en corpus: reescritura por lotes de textos para homogeneizar registro y eliminar patrones repetitivos típicos de generación automática.
- Investigación sobre detección de IA: útil como herramienta de estudio para analizar cómo varían las señales estadísticas tras una reescritura controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 2,22 GiB para los pesos en 4 bits, más overhead de ejecución.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante mlx-lm.
- No está pensado para GPU NVIDIA; para esas plataformas habría que recurrir al modelo base en otro formato.
- Despliegue: librería mlx y paquete remove-ai-watermarks con extra `[text-mlx]`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| raiw-text-rewriter-4b-mlx-4bit | 4.205.751.296 | no disponible | apache-2.0 | safetensors MLX 4-bit | Especializado en reescritura y eliminación de marcas de agua |
| Qwen3.5-4B (modelo base) | ~4B | no disponible | apache-2.0 | safetensors | Modelo generalista sin ajuste específico de reescritura |
| wiltodelta/raiw-text-rewriter-4b | ~4B | no disponible | apache-2.0 | safetensors | Versión sin cuantizar del mismo modelo |

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria del rendimiento real.
- No se documentan sesgos conocidos ni evaluaciones de alucinación; al ser un reescritor, el riesgo principal es alterar matices del texto original.
- La longitud de contexto no está especificada, lo que impide planificar documentos largos con garantías.
- El soporte multilingüe está declarado en la model card, pero no se aportan métricas por idioma.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B.
- La cuantización de 4 bits puede degradar la fidelidad en tareas sensibles; para producción crítica se recomienda evaluar la versión sin cuantizar.
- El uso orientado a eliminar marcas de agua de IA puede tener implicaciones éticas y legales según la jurisdicción y el contexto de aplicación.

## Enlaces

- Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Modelo base (sin cuantizar): https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Paquete remove-ai-watermarks: no disponible (enlace no incluido en la información)
