# OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit

## Resumen

OpenInline Go FIM 7B MLX-4bit es una variante cuantizada a 4 bits del modelo Qwen2.5-Coder-7B, ajustada mediante LoRA para la tarea de *fill-in-the-middle* (FIM) en Go y empaquetada en formato MLX para Apple silicon. La desarrolla OpenInline, un proyecto que publica un modelo y una extensión de VS Code orientados a autocompletado en línea de código Go local, sin depender de servicios en la nube. La versión documentada es la v0.3.0, con 4,28 GB de pesos en un único `model.safetensors`.

El modelo predice una inserción corta de Go a partir del texto que rodea al cursor, usando las etiquetas especiales `fim_prefix`, `fim_suffix` y `fim_middle`. El adaptador LoRA ya está fusionado en los pesos, por lo que no requiere cargar un adaptador aparte. Su relevancia práctica está en ofrecer autocompletado local en Mac con memoria reducida, aunque la propia model card advierte de una pérdida de precisión frente a la versión de 8 bits y frente al modelo base sin adaptar en tareas de recuperación de hechos.

La información disponible no incluye detalles sobre el número exacto de parámetros activos ni sobre la longitud de contexto efectiva tras el ajuste; se indica como no disponible en la tabla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-Coder-7B), ajuste LoRA fusionado para FIM en Go |
| Parametros totales | no disponible (el recuento del Hub no está verificado; el repo pesa 12,9 GB y el fichero de pesos 4,28 GB en 4 bits) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); existen variantes BF16, MLX-8bit, GGUF y LoRA |
| Idiomas soportados | no disponible (orientado a código Go; el modelo base Qwen2.5-Coder es multilingüe en código) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 4 bits) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B, un transformer decoder-only de la familia Qwen2.5, y se ajusta con LoRA sobre dos conjuntos de datos: `OpenInline/OpenInline-FIM` y `sumpterc/go-fix-sft`. El adaptador se fusiona posteriormente en los pesos y se cuantiza a 4 bits con MLX para reducir el uso de memoria en Apple silicon. La tarea objetivo es FIM: dado un prefijo y un sufijo de código Go, generar el fragmento intermedio, invocando el modelo con las etiquetas `fim_prefix`, `fim_suffix` y `fim_middle`.

La model card documenta una evaluación con 600 prompts de desarrollo en MLX, decodificación greedy y límite de 128 tokens, comparando v0.2.0 y v0.3.0. En esa comparativa, la v0.3.0 mejora en identificadores (88/96 frente a 83/96) y ediciones (28/42 frente a 26/42), pero empeora en huecos naturales (92/200 frente a 95/200), hechos soportados (46/144 frente a 53/144) y ofertas no deseadas (3/21 frente a 0/21). Sobre 507 peticiones soportadas, la versión MLX-4bit recuperó 276 inserciones exactas, frente a 280 de v0.2.0 y 265 del base sin adaptar a 4 bits. En 144 peticiones de evidencia, el base sin adaptar obtuvo 63 frente a 46 de este build.

## Capacidades

- Generación de texto orientada a código Go en modo *fill-in-the-middle*: completa inserciones a partir del prefijo y el sufijo que rodean al cursor.
- Autocompletado en línea para editores: integración documentada con la extensión OpenInline para VS Code mediante un servidor local con endpoint `/v1` y plantilla `qwen`.
- Sugerencias de identificadores, ediciones y huecos naturales en código Go, según las métricas de la model card.
- Decodificación greedy y control de temperatura mediante `mlx-lm`; el ejemplo oficial usa `temp=0.0` y un máximo de 12 tokens.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada; el ajuste se centra en Go.

## Casos de uso

- Autocompletado local en VS Code para proyectos Go: el modelo se conecta a un servidor oMLX local y sugiere inserciones en el cursor; al ejecutarse en el equipo del desarrollador, el código no sale de la máquina.
- Completado de funciones cortas en Go: dado un prefijo como `return a +` y un sufijo `}`, el modelo predice la expresión restante; es adecuado para huecos pequeños con contexto inmediato.
- Relleno de identificadores y operandos: la métrica de identificadores (88/96 en v0.3.0) indica que el modelo acierta nombres y variables en contextos claros, útil en refactorizaciones locales.
- Edición asistida de expresiones: la métrica de ediciones (28/42) sugiere uso para modificar condiciones o argumentos existentes, siempre con revisión humana.
- Prototipado en Mac con recursos limitados: al ocupar 4,28 GB de pesos en 4 bits, permite probar autocompletado Go en Apple silicon sin GPU dedicada.
- Integración en pipelines de desarrollo internos: el modelo se puede servir con `mlx-lm` y consumir desde herramientas propias mediante el endpoint `/v1`, aunque la falta de datos de contexto y tool calling limita escenarios más complejos.
- Evaluación comparativa de cuantizaciones: sirve para medir la pérdida de precisión del 4 bits frente a 8 bits y BF16 en tareas FIM concretas antes de decidir el despliegue.

## Benchmarks y rendimiento

La model card incluye una comparativa de la versión MLX-8bit (2.096 casos Go evaluados) con la métrica OpenInline Quality Score (OQS) y OQS-250 (decisión correcta en menos de 250 ms). Solo se muestra la primera fila:

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 55.6 | 33.9 |

Para la versión MLX-4bit, los resultados disponibles son los de la evaluación de 600 prompts de desarrollo:

| Check | v0.2.0 | v0.3.0 | Cambio |
|---|---:|---:|---:|
| Huecos naturales | 95 / 200 | 92 / 200 | −3 |
| Identificadores | 83 / 96 | 88 / 96 | +5 |
| Ediciones | 26 / 42 | 28 / 42 | +2 |
| Hechos soportados | 53 / 144 | 46 / 144 | −7 |
| Ofertas no deseadas (menor es mejor) | 0 / 21 | 3 / 21 | +3 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM/memoria: 4,28 GB de pesos en 4 bits; el repo completo ocupa 12,9 GB. La memoria total de inferencia depende de la longitud de contexto y del runtime, dato no disponible.
- GPU recomendadas: Apple silicon (M1/M2/M3/M4) con MLX, que es el runtime documentado.
- GPU consumer: no hay datos para GPU NVIDIA o AMD en la información disponible; el formato MLX está orientado a Apple silicon.
- Opciones de despliegue: `mlx-lm` (ejemplo oficial con `load` y `stream_generate`), servidor oMLX con endpoint `/v1`, y la extensión OpenInline para VS Code. Existen variantes GGUF y MLX-8bit para otros flujos.
- Latencia y throughput: la métrica OQS-250 mide decisiones correctas en menos de 250 ms para la comparativa de 8 bits; no hay cifras de latencia específicas para la versión 4 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FIM Go | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 7B MLX-4bit (v0.3.0) | 7B (no verificado) | no disponible | 276/507 inserciones exactas en 4 bits; 46/144 hechos soportados | apache-2.0 | Hugging Face, MLX |
| OpenInline Go FIM 7B MLX-8bit (v0.3.0) | 7B (no verificado) | no disponible | OQS 55.6 en base; recomendado para trabajo sensible a corrección | apache-2.0 | Hugging Face, MLX |
| OpenInline Go FIM 7B BF16 (v0.3.0) | 7B (no verificado) | no disponible | no disponible en la información | apache-2.0 | Hugging Face |
| Qwen2.5-Coder Base (4-bit) | 7B (no verificado) | no disponible | 265/507 inserciones exactas; 63/144 hechos soportados | apache-2.0 | Hugging Face |

La model card recomienda preferir la versión de 8 bits para trabajo sensible a corrección y usar el modelo base sin adaptar para tareas de recuperación de hechos si funciona mejor en los ficheros del usuario.

## Limitaciones y advertencias

- Pérdida de precisión en 4 bits: la v0.3.0 recupera 46 de 144 hechos soportados, frente a 53 de v0.2.0; el base sin adaptar obtiene 63 en ese mismo conjunto.
- Ofertas no deseadas: la v0.3.0 hizo 3 ofertas en 21 cursores ya completos, frente a 0 de v0.2.0.
- Alucinación en información ausente: el adaptador Go v0.3.0 acertó en 0 de 72 prompts con información faltante; las sugerencias pueden cambiar el comportamiento aunque compilen.
- Errores de tokenización: la model card documenta que el stream MLX perdió un espacio inicial en una expresión `return`; conviene revisar los límites de tokens antes de insertar texto.
- Ejemplo de comportamiento incorrecto: la versión 4 bits extendió una comprobación de cadena vacía para tratar los literales `null` y `undefined` como vacíos.
- Contexto e idiomas: no hay datos publicados sobre longitud de contexto efectiva ni sobre cobertura multilingüe; el ajuste se centra en Go.
- Licencia: apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen2.5-Coder y de los conjuntos de datos de ajuste.
- Uso en producción: la model card recomienda verificar identificadores, operandos y condiciones contra el código circundante, y preferir 8 bits en escenarios sensibles a corrección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16/tree/v0.3.0
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit/tree/v0.3.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF/tree/v0.3.0
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-FIM-LoRA/tree/v0.3.0 (enlace citado en la model card; el identificador exacto mostrado es `OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA`)
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit/blob/main/SHA256SUMS
- Documentación: https://docs.openinline.dev/
- Guía de oMLX: https://docs.openinline.dev/providers/omlx/
- Inicio rápido: https://docs.openinline.dev/getting-started/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Documentación de evaluación OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extensión de VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Dataset FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset go-fix-sft: https://huggingface.co/datasets/sumpterc/go-fix-sft
