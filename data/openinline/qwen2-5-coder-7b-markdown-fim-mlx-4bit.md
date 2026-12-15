# OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit

## Resumen

OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit es una version cuantizada a 4 bits en formato MLX de un ajuste fino del modelo Qwen2.5-Coder-7B Base, orientado a tareas de fill-in-the-middle (FIM) sobre documentos Markdown en ingles. Lo desarrolla OpenInline y esta disenado para integrarse en editores que completan huecos cortos en README, notas o informes usando el texto que rodea al cursor. La version actual es experimental (v0.1.0-rc1) y ocupa 4,30 GB en disco.

El modelo parte del checkpoint base Qwen2.5-Coder-7B, sobre el que se aplico un adaptador LoRA (rango 16, alpha 32, 40.370.176 parametros entrenables) fusionado en FP32 y redondeado a BF16 antes de convertirlo a pesos MLX de 4 bits con cuantizacion afin por grupos de 64. Su proposito es ofrecer una huella de memoria reducida en Apple Silicon para editores FIM, con la advertencia explicita de que las sugerencias deben revisarse siempre.

Es relevante porque ejemplifica un caso de uso muy especifico (autocompletado de documentacion tecnica) con un proceso de evaluacion detallado y transparente, aunque los resultados son exploratorios y no hay datos de aceptacion por parte de usuarios reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B Base), ajustado con LoRA y cuantizado a 4 bits en MLX |
| Parametros totales | No disponible de forma verificada (el recuento de parametros del repo no esta verificado; el adaptador LoRA tiene 40.370.176 parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit affine con group size 64 (formato MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (con licencia original de Qwen y avisos adicionales) |
| Formato de pesos | safetensors (MLX), tamano del repo 4,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-7B Base. Sobre ese checkpoint se entreno un adaptador LoRA de rango 16 y alpha 32 que afecta a siete proyecciones de atencion y feed-forward en cada una de las 28 capas, con 40.370.176 parametros entrenables. El adaptador final (R5, paso 78 de 104) se fusiono en FP32 con el base y se redondeo a BF16; despues se convirtio a pesos MLX de 4 bits con cuantizacion afin por grupos de 64.

El entrenamiento R5 uso semilla 702 y entropia cruzada sobre tokens de completado. Hasta la actualizacion 78, el optimizador vio 6.174 ejemplos y 43.555 tokens supervisados, que incluian 3.666 inserciones naturales, 2.166 respuestas autorales y 342 paradas inmediatas. Los datos provienen de los datasets OpenInline FIM y Markdown Decisions; R5 reviso 942 ejemplos autorales en el calendario completo y reordeno ejemplos de parada seleccionados. El modelo emplea los marcadores FIM nativos de Qwen (prefijo, sufijo y medio) y no usa formato de chat. Se selecciono el paso 78 tras comparar checkpoints sobre ejemplos de escritura, por lo que las metricas son exploratorias.

## Capacidades

- Completado fill-in-the-middle de huecos cortos en documentos Markdown en ingles, usando el contexto a izquierda y derecha del cursor.
- Generacion de texto orientada a documentacion tecnica: README, notas e informes.
- Soporte de marcadores FIM nativos de Qwen (prefijo, sufijo y medio) para integrarse en editores.
- Capacidad de devolver una respuesta vacia (silencio) cuando la informacion falta o es contradictoria, aunque en la practica lo hace de forma poco fiable.
- Decodificacion greedy recomendada con limite corto de tokens (por ejemplo, 24 tokens).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Autocompletado en editores de Markdown: el modelo rellena huecos cortos (rutas, comandos, nombres de fichero) en README y notas usando el contexto a ambos lados del cursor, integrándose en editores FIM como OpenInline.
- Generacion asistida de documentacion tecnica: un desarrollador deja un hueco en una seccion de un README y el modelo propone la insercion, que se revisa manualmente antes de aceptar.
- Redaccion de notas e informes en ingles: completar frases o fragmentos en documentos internos donde el contexto inmediato es claro.
- Integracion en flujos de edicion con revision humana: como sugerencia opcional con insercion automatica desactivada, para evitar errores factuales en datos, comandos, enlaces o fechas.
- Prototipado en Apple Silicon: por su cuantizacion MLX 4-bit y su huella de 4,3 GB, sirve para probar capacidades FIM en portatiles con memoria unificada limitada.
- Evaluacion comparativa de variantes: el repo ofrece versiones LoRA, BF16, MLX-8bit, MLX-4bit y GGUF, utiles para comparar calidad y consumo de memoria en distintos runtimes (MLX frente a llama.cpp).

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluacion exploratoria sobre 120 prompts publicos de desarrollo en Markdown, con un revisor de IA y nombres de modelo ocultos):

| Build | Useful /120 | Exact /120 | Factual errors /120 | Natural gaps /60 | Stopping and repetition /42 |
|---|---:|---:|---:|---:|---:|
| Base (MLX Q8) | 91 | 61 | 15 | 31 | 33 |
| MLX-4bit | 99 | 63 | 9 | 35 | 36 |

Prueba adicional sobre 18 briefs ficticios con informacion ausente o contradictoria (respuesta deseada: silencio):

- MLX-4bit ofrecio texto en 70/72 casos no resueltos y acerto 131/216 respuestas con soporte.

Nota: las puntuaciones se midieron solo sobre esos prompts, no hay datos de aceptacion de usuarios reales y la seleccion del paso 78 fue exploratoria.

## Requisitos de hardware

- Tamano del repositorio: 4,3 GB en disco (pesos MLX 4-bit).
- VRAM/memoria unificada estimada: no disponible de forma verificada en la informacion; el autor indica que esta version busca una huella de memoria menor en Apple silicon.
- GPU recomendadas: Apple silicon con MLX (runtime `mlx-lm`); no se documentan GPU NVIDIA en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple silicon con memoria unificada suficiente para 4,3 GB de pesos mas overhead de ejecucion (cifra exacta no disponible).
- Opciones de despliegue: `mlx-lm` en Apple silicon; existe una variante GGUF para llama.cpp en el mismo repositorio de autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit | No verificado (base 7B) | No disponible | MLX 4-bit | Apache 2.0 | Especializado en FIM Markdown en ingles |
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit | No verificado (base 7B) | No disponible | MLX 8-bit | Apache 2.0 | Misma familia, mayor precision |
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16 | No verificado (base 7B) | No disponible | BF16 | Apache 2.0 | Version sin cuantizar |
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF | No verificado (base 7B) | No disponible | GGUF | Apache 2.0 | Para llama.cpp |
| Qwen/Qwen2.5-Coder-7B | 7B (aprox.) | No disponible en la informacion | safetensors | Qwen license | Modelo base general de codigo |

No hay comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte que el modelo "adivina con frecuencia" cuando falta evidencia o esta es contradictoria; hay que revisar numeros, comandos, enlaces y fechas antes de aceptar.
- En la prueba de informacion no resuelta, ofrecio texto en 70 de 72 casos cuando lo deseado era silencio; no es fiable para entrada de datos desatendida, extraccion factual ni resolucion de conflictos.
- Puede entrar en bucles al generar digitos y repetir fragmentos; se recomienda limite corto de tokens y rechazar salidas repetidas o que dupliquen el sufijo.
- Solo soporta ingles.
- El modelo es experimental (v0.1.0-rc1) y las metricas son exploratorias, sin datos de aceptacion de usuarios.
- No usar el adaptador LoRA sobre el modelo fusionado: aplicaria la actualizacion dos veces.
- La licencia Apache 2.0 convive con la licencia original de Qwen y avisos adicionales; el material upstream conserva sus propios terminos y la salida generada puede requerir atribucion u otra revision.
- No se documenta longitud de contexto ni capacidades de tool calling o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF
- Dataset OpenInline FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset Markdown Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions
- Repositorio de entrenamiento: https://github.com/OpenInline/training
- Proyecto OpenInline: https://github.com/OpenInline/OpenInline
- Modelo base Qwen2.5-Coder-7B: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Contacto: models@openinline.dev
