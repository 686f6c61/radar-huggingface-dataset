# Xylolabs/gemma-4-E4B-MLX-3bit

## Resumen

`Xylolabs/gemma-4-E4B-MLX-3bit` es una cuantizacion de 3 bits en formato MLX del modelo `google/gemma-4-E4B`, un modelo multimodal de Google DeepMind publicado bajo licencia Apache 2.0. El repositorio ha sido generado por Xylolabs mediante tecnicas OBS/GPTQ y esta orientado a ejecucion local en hardware Apple Silicon a traves de la libreria `mlx-lm`.

El modelo base E4B (variante pequena de la familia Gemma 4) razona, genera codigo y procesa entradas de texto, imagen y audio, con una ventana de contexto de 128K tokens segun la model card original de Google. La cuantizacion a 3 bits reduce el peso del repositorio a 3,7 GB, con una perdida medida de calidad de aproximadamente 15 puntos porcentuales de acuerdo top-1 frente a la referencia BF16 en WikiText-2.

Es relevante porque permite desplegar un modelo multimodal de la familia Gemma 4 en equipos con memoria muy limitada (portatiles Apple Silicon de 8-16 GB) usando la pipeline nativa `mlx-lm`, a costa de una degradacion no trivial en calidad respecto a cuantizaciones de 4, 6 u 8 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Gemma 4 E4B; la model card original menciona variantes densas y MoE en la familia, sin especificar la de E4B) |
| Parametros totales | No disponible (el recuento de parametros de la repo es sin verificar; no se debe inferir tamano) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K tokens (segun la model card del modelo base Gemma 4 citada en el README; no verificado en esta cuantizacion) |
| Tipos de cuantizacion | 3-bit affine con precision mixta: embed_tokens y lm_head a 6-bit (grupo 128), embed_tokens_per_layer a 3-bit (grupo 128), proyecciones per-layer a 8-bit (grupo 64), QKV y O a 6-bit (grupo 64), down_proj a 4-bit (grupo 128), gate/up_proj a 3-bit (grupo 128), RMSNorm y layer_scalar en BF16 |
| Idiomas soportados | No disponibles en la informacion de la repo; la model card del modelo base menciona mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para `mlx` (libreria `mlx-lm`) |

## Arquitectura y entrenamiento

Esta ficha describe una cuantizacion, no un entrenamiento nuevo. El proceso seguido por Xylolabs es una cuantizacion de punto medio OBS/GPTQ con asignacion de precision por grupo de capas (ver "Precision map" en la model card): un mapa mixto que mantiene las proyecciones de atencion y las embeddings en 6-8 bits mientras comprime a 3 bits las proyecciones `gate`/`up` del MLP y las embeddings por capa. Se aplica clipping L2-MSE y ALS para minimizar el error de cuantizacion en las capas afectadas, lo que segun el autor reduce el MSE un 29,6% en `embed_tokens_per_layer`.

La model card no documenta datos de entrenamiento, corpus, tecnicas de alineacion (RLHF, DPO ni similares) ni detalles arquitectonicos mas alla del mapa de precision. Respecto al modelo base `google/gemma-4-E4B`, la model card original de la familia Gemma 4 (incluida como extracto en el README) menciona razonamiento con modos de pensamiento configurables, multimodalidad nativa de texto, imagen, video y audio en los tamanos E2B/E4B/12B, soporte nativo del rol `system` y function calling nativo, sin ofrecer cifras de tokens de entrenamiento.

## Capacidades

- Generacion de texto, razonamiento y codigo (heredadas del modelo base E4B).
- Multimodalidad de entrada: texto, imagen (con relacion de aspecto y resolucion variables), video y audio (segun la model card del modelo base).
- Salida solo en texto.
- Modos de pensamiento configurables (razonamiento multi-paso, con etiquetas think segun la familia Gemma 4).
- Soporte nativo de system prompt y del rol `system`.
- Function calling y tool calling nativo.
- Capacidades agenticas de multiples pasos.
- Soporte multilingue declarado en el modelo base: mas de 140 idiomas.
- Despliegue local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistente de codigo en local para macOS: ejecutar `mlx_lm.generate` con el modelo para autocompletar funciones, generar tests o traducir fragmentos entre lenguajes en portatiles Apple Silicon con 8-16 GB de memoria unificada.
- Atencion al cliente y chat multi-turno: el modelo hereda la ventana de contexto de 128K del modelo base, lo que permite dialogos largos con historial extenso aunque la ventana efectiva puede degradarse por la cuantizacion.
- Pipelines de agentes con tool calling: usar function calling nativo para encadenar llamadas a herramientas en prototipos de autonomia en local, sin depender de APIs de terceros.
- Analisis multimodal de imagenes en el dispositivo: procesar capturas o fotos con relacion de aspecto variable antes de pasar a un texto resumen.
- Prototipado academico: evaluar la familia Gemma 4 en entornos sin GPU dedicada y con limite de espacio en disco gracias al tamano de 3,7 GB.
- Generacion de codigo en un flujo de integracion continua: ejecutar el modelo en un runner Mac mini o Mac Studio para revisar diffs o proponer parches sin salida a la nube.
- Transcripcion y resumen de audio en local: el modelo base soporta audio, util para notas de voz o reuniones de baja sensibilidad en equipos de desarrollo.

## Benchmarks y rendimiento

Resultados publicados por Xylolabs en `mlx-lm` frente a la referencia BF16 (`bos=2`) sobre WikiText-2 (80x512) y prosa reservada (40x512), decodificacion greedy:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 WikiText-2 | Held-out KL | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 3,715 | 0,126246 | 84,71% | 0,106294 | 85,57% |
| Xylolabs MLX 4-bit | 5,282 | 0,029642 | 92,34% | 0,023972 | 93,23% |
| Xylolabs MLX 6-bit | 6,400 | 0,008834 | 95,50% | 0,007882 | 95,87% |
| Xylolabs MLX 8-bit | 7,930 | 0,007998 | 95,64% | 0,007503 | 95,92% |

Conclusion: la variante 3-bit pierde entre 7,6 y 10,3 puntos de acuerdo top-1 frente a la de 8 bits, y multiplica por 15,8 la KL en WikiText-2 respecto a la de 8 bits. Es la opcion mas agresiva de la serie.

## Requisitos de hardware

- VRAM/memoria unificada estimada: por el tamano del repositorio (3,7 GB), aproximadamente 4-6 GB de memoria libre para los pesos y el contexto segun longitud de secuencia y batch. Cifras exactas de VRAM no disponibles.
- Hardware objetivo: Apple Silicon (M1, M2, M3 o M4) con memoria unificada; el soporte `mlx` esta pensado para chips M. No hay indicacion de soporte en GPU NVIDIA o AMD con esta variante.
- Cabe en GPU de consumo: si, en placas Apple Silicon con 8 GB de memoria unificada o superior. No aplica en el formato MLX a RTX 4090, A100 ni H100 sin reconvertir los pesos a otro formato.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate` o la API de Python). No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI; el formato MLX no es compatible directamente con esas herramientas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Calidad (top-1 WikiText-2) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Xylolabs MLX 3-bit (este) | 3,715 GB | 128K (heredada) | 84,71% | Apache 2.0 | HF, `mlx-lm` |
| Xylolabs MLX 4-bit | 5,282 GB | 128K (heredada) | 92,34% | Apache 2.0 | HF, `mlx-lm` |
| Xylolabs MLX 6-bit | 6,400 GB | 128K (heredada) | 95,50% | Apache 2.0 | HF, `mlx-lm` |
| Xylolabs MLX 8-bit | 7,930 GB | 128K (heredada) | 95,64% | Apache 2.0 | HF, `mlx-lm` |
| `google/gemma-4-E4B` (BF16) | No disponible | 128K | Referencia (100% top-1 frente a si mismo) | Apache 2.0 | HF |

No se dispone de comparativas con modelos de otros autores (por ejemplo, Llama, Mistral o Qwen del mismo segmento) en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad significativa frente a BF16 (aproximadamente 15 puntos de top-1 en WikiText-2) y puede producir alucinaciones o errores en tareas razonadoras y de codigo.
- No hay benchmarks especificos de codigo, razonamiento, matemematicas ni multimodalidad para esta cuantizacion; la evaluacion publicada solo cubre perplejidad y acuerdo top-1 en dos corpus de prosa.
- El recuento de parametros del repositorio esta sin verificar, y la repo no declara idiomas soportados explicitamente.
- El despliegue depende exclusivamente de `mlx-lm` y Apple Silicon; no hay soporte oficial en el repositorio para vLLM, llama.cpp, Ollama u otras herramientas.
- El modelo base es multimodal (texto, imagen, audio, video), pero la cuantizacion solo documenta el mapa de precision del codigo `language_model`; la calidad de los encoders multimodales tras la cuantizacion no esta verificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo original Gemma de Google dispone de una politica de uso adicional; revisar `https://ai.google.dev/gemma/docs/gemma_4_license` antes de uso en produccion.
- No se documenta alineacion (RLHF/DPO) ni filtros de seguridad aplicados a esta cuantizacion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Variantes del autor: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit, https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-6bit, https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-e4b-mlx-3bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license y https://www.apache.org/licenses/LICENSE-2.0
