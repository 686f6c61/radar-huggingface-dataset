# OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF

## Resumen

OpenInline Go FIM 1.5B es un modelo especializado en autocompletado de código Go mediante relleno de huecos (fill-in-the-middle, FIM). Se construye a partir de Qwen2.5-Coder-1.5B Base, congelado en BF16, sobre el que se entrena un adaptador LoRA para la tarea concreta de completar expresiones y sentencias Go a partir del texto que rodea al cursor. El autor, OpenInline, publica esta versión GGUF para su uso en llama.cpp, junto con variantes LoRA, BF16 y MLX de 8 y 4 bits.

El modelo resuelve un problema acotado y bien definido: la completación de código en editores Go con baja latencia. Con 1.543.714.304 parámetros totales y cuantizaciones de 986 MB (Q4_K_M) y 1.646,6 MB (Q8_0), está pensado para ejecutarse localmente en hardware de consumo. La versión es experimental (v0.1.0) y el propio autor advierte de que puede duplicar rutas o delimitadores, inventar APIs y generar código incorrecto que compile.

La relevancia actual reside en su enfoque de evaluación: el autor publica métricas de reconstrucción exacta sobre conjuntos frescos y de regresión, pruebas de comportamiento con umbrales de latencia y resultados en HumanEval-X Go, comparando base, LoRA, BF16, MLX y GGUF. Es un caso poco habitual de ficha técnica con mediciones reproducibles para un modelo pequeño de autocompletado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B Base) con adaptador LoRA fusionado |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q4_K_M (GGUF); BF16 y MLX 8-bit / 4-bit en otros repositorios |
| Idiomas soportados | no disponibles; especializado en codigo Go |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B Base, un transformer decoder-only congelado en BF16. Sobre él se entrena un LoRA en FP32 aplicado a las proyecciones Q, K, V y de salida de las capas 16 a 27, con rango 16, alpha 32 y una sola pasada. El paso 320 se selecciona por menor pérdida sobre 453 ejemplos de validación. Posteriormente se fusiona el adaptador en BF16 y se convierte a un GGUF intermedio en BF16, del que se derivan de forma independiente las cuantizaciones Q8_0 y Q4_K_M con llama.cpp v1.1.1 (commit 1579b025). Tokenizer y configuración del modelo van embebidos.

Los datos de entrenamiento provienen del dataset Go Fix SFT: 20.000 huecos extraídos de 16.024 ficheros de 1.213 proyectos. Se excluyeron 73 ficheros marcados y sus grupos duplicados, se reemplazaron 100 ejemplos y se entrenó desde el modelo base original. Las licencias registradas de los repositorios son Apache-2.0, MIT, ISC y BSD 2 y 3 cláusulas. El modelo usa los tokens de fill-in-the-middle de Qwen (prefijo, sufijo y medio) y se recomienda decodificación greedy sin plantilla de chat.

## Capacidades

- Completación de código Go mediante fill-in-the-middle: recibe texto antes y después del cursor y genera el fragmento intermedio.
- Completado de expresiones y sentencias cortas, orientado a integración en editores.
- Ejecución local en llama.cpp mediante `llama-completion` con decodificación greedy.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en Hugging Face).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidades multilingües no documentadas; el entrenamiento y la evaluación se centran en Go.
- No se menciona modo de razonamiento ni etiquetas think en la información disponible.

## Casos de uso

- Autocompletado en editores Go: el modelo recibe el prefijo y el sufijo alrededor del cursor y devuelve el fragmento intermedio, con latencias medianas de 114-126 ms en las pruebas del autor sobre un Mac Studio. Es adecuado por su tamaño reducido y su entrenamiento específico en FIM.
- Asistente de completado en IDE con restricción de latencia: los recuentos de inserciones dentro de 250 ms (50-54 sobre 107 casos de comportamiento) lo hacen viable para sugerencias en línea, siempre con revisión humana.
- Relleno de huecos en refactorizaciones guiadas: dado un esqueleto de función con una línea enmascarada, el modelo propone la sentencia faltante; útil en herramientas de migración o corrección automática de código Go.
- Generación de tests unitarios a partir de firmas y cuerpos parciales: el modelo puede completar el cuerpo de una función de test cuando se le proporciona el contexto circundante, aunque requiere ejecución de tests para validar.
- Integración en pipelines de CI/CD como sugeridor, no como corrector automático: dado que el autor advierte de código incorrecto que compila, el modelo encaja en un paso de propuesta que luego pasa por `go test` y revisión.
- Prototipado local sin GPU dedicada: las cuantizaciones Q4_K_M (986 MB) y Q8_0 (1.646,6 MB) permiten ejecución en portátiles y estaciones de trabajo modestas mediante llama.cpp.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas por variante (Q8_0, Q4_K_M, MLX 8-bit, MLX 4-bit, BF16) que permiten elegir el equilibrio precisión/memoria para un despliegue concreto.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (Mac Studio, llama.cpp v1.1.1 para GGUF, oMLX para el resto):

| Modelo | Fresh exact /200 | Regression exact /582 | Behavioral passes /107 | Passes within 250 ms /107 | HumanEval-X Go /146 | Mediana / p95 ms |
|---|---:|---:|---:|---:|---:|---:|
| Base Q8 | 100 | 221 | 48 | 45 | 129 | 157 / 462 |
| Base Q8 + LoRA | 118 | 280 | 53 | 53 | 129 | 85 / 185 |
| Fused BF16 | 114 | 275 | 53 | 53 | 129 | 95 / 229 |
| MLX 8-bit | 117 | 279 | 54 | 54 | 130 | 83 / 180 |
| MLX 4-bit | 101 | 252 | 49 | 49 | 126 | 78 / 160 |
| GGUF Q8_0 | 116 | 294 | 54 | 54 | 129 | 126 / 237 |
| GGUF Q4_K_M | 113 | 289 | 50 | 50 | 131 | 114 / 227 |

El adaptador recuperó 118 de 200 huecos frescos frente a 100 del base Q8, con diferencia pareada de +9 puntos porcentuales e intervalo del 95 % de +4,5 a +14 puntos (10.000 remuestreos bootstrap por repositorio). MLX 4-bit recuperó 101, con diferencia de +0,5 puntos e intervalo de −5 a +6. Las latencias medianas y p95 se midieron sobre 512 casos de editor Go. En el conjunto de regresión, 18 de los 20 casos correctos solo para Q8_0 frente a MLX 8-bit diferían únicamente en espacios en blanco circundantes.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 986 MB en disco y Q8_0 1.646,6 MB; la VRAM necesaria para inferencia es del orden de esos tamaños más el contexto y el estado de ejecución, aunque el autor no publica una cifra exacta.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y en Apple Silicon (las mediciones se hicieron en un Mac Studio).
- Cabe en GPU de consumo: sí, con Q4_K_M y Q8_0; MLX 4-bit y 8-bit están pensados para Apple Silicon.
- Opciones de despliegue: llama.cpp (probado con `llama-completion` y `--no-conversation`, `--no-display-prompt`, `--temp 0`); el repositorio GGUF es compatible con endpoints. No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: medianas de 114-126 ms y p95 de 227-237 ms para las variantes GGUF en las pruebas del autor; 50-54 inserciones dentro de 250 ms sobre 107 casos de comportamiento. El autor advierte de que el rendimiento depende del hardware y debe probarse en el propio equipo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 1.5B (GGUF) | 1.543.714.304 | no disponible | FIM especializado en Go | Apache-2.0 | Hugging Face, GGUF, BF16, MLX, LoRA |
| Qwen2.5-Coder-1.5B Base | 1.500 millones (aprox.) | no disponible en la informacion | Generacion de codigo general | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | no disponible en la informacion | no disponible en la informacion | Instrucciones y codigo general | Apache-2.0 | Hugging Face |

La comparación cuantitativa disponible es interna al propio repositorio (base frente a LoRA, BF16, MLX y GGUF). No se aportan comparaciones con otros modelos de FIM en Go, por lo que no hay datos de rendimiento frente a alternativas externas.

## Limitaciones y advertencias

- El modelo puede duplicar rutas o delimitadores, inventar APIs y generar código incorrecto que compila; el autor recomienda inspeccionar las inserciones y ejecutar tests.
- En una comprobación separada del adaptador BF16, 57 de 1.818 salidas coincidieron con una ventana de entrenamiento de al menos 50 tokens consecutivos o 40 unidades léxicas, tras excluir las totalmente visibles; existe riesgo de reproducción de datos de entrenamiento.
- El conjunto fresco de evaluación usa huecos cortos y seleccionados, que pueden ser más fáciles que tareas reales de edición.
- El conjunto de regresión de 582 huecos se usó repetidamente durante el desarrollo, por lo que puede estar sobreajustado a las decisiones de diseño.
- La reconstrucción exacta mide acuerdo con el texto original; otras completaciones correctas son posibles, y los pases confirmados en HumanEval-X son cotas inferiores.
- Hay casos sin resolver: 4 en la suite de comportamiento y 1 en HumanEval-X para GGUF Q8_0; 1 y 1 para GGUF Q4_K_M.
- No hay medición de campo sobre aceptación por parte de desarrolladores.
- El LoRA solo debe aplicarse al modelo base 1.5B sin adaptar; aplicarlo a un checkpoint fusionado duplica la especialización, y los checkpoints Instruct y 7B son incompatibles.
- La detección automática de licencias en el dataset puede pasar por alto términos a nivel de fichero o de terceros; se enlazan las licencias y avisos de origen.
- El modelo es experimental (v0.1.0) y no se documentan idiomas soportados ni longitud de contexto.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA
- BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16
- MLX 8-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit
- MLX 4-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline
- Modelo base Qwen2.5-Coder-1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Dataset Go Fix SFT: https://huggingface.co/datasets/sumpterc/go-fix-sft/tree/2437eac046ed6318d9b42d332b54ca516bdb5959
- Licencias y avisos de terceros del dataset: https://huggingface.co/datasets/sumpterc/go-fix-sft/blob/2437eac046ed6318d9b42d332b54ca516bdb5959/third_party/THIRD_PARTY_LICENSES.txt
- Sumas SHA256 de los ficheros: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF/blob/main/SHA256SUMS
