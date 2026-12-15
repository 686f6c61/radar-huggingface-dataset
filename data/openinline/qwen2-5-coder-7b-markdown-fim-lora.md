# OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA

## Resumen

OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA es un adaptador LoRA experimental (v0.1.0-rc1) desarrollado por OpenInline sobre el modelo base Qwen/Qwen2.5-Coder-7B. Su proposito es la completacion de huecos en documentos Markdown en ingles (fill-in-the-middle, FIM): dado un texto con un cursor situado entre un prefijo y un sufijo, el modelo genera unicamente la insercion que falta. El paquete descargable contiene solo el adaptador (168,7 MB, 40.370.176 parametros entrenables), no los pesos completos del modelo.

El adaptador emplea LoRA con rango 16 y alpha 32 aplicado a siete proyecciones de atencion y feed-forward en cada una de las 28 capas del transformer subyacente, manteniendo congelado el modelo base en BF16. Se entrenó con entropia cruzada sobre tokens de completacion usando los datasets OpenInline-FIM y Markdown-Decisions, con 6.174 ejemplos y 43.555 tokens supervisados hasta la actualizacion 78 de 104. La relevancia actual radica en que ofrece una via ligera (unos 169 MB) para dotar a editores fill-in-the-middle de completado de documentacion tecnica sin desplegar un modelo completo adicional, aunque el propio autor lo marca como experimental y no apto para insercion automatica sin revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B) con adaptador LoRA (rango 16, alpha 32, 7 proyecciones por capa en 28 capas) |
| Parametros totales | 40.370.176 parametros entrenables en el adaptador (pesos base de 7B congelados, no incluidos en el paquete) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (adaptador), MLX-8bit, MLX-4bit, GGUF (variantes publicadas aparte) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); variantes GGUF y MLX disponibles en repos separados |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B Base (revision 0396a76181e127dfc13e5c5ec48a8cee09938b02), un transformer decoder-only de 7.000 millones de parametros. OpenInline entrenó factores LoRA en FP32 contra el base congelado en BF16, con rango 16, alpha 32 y siete proyecciones de atencion y feed-forward en cada una de las 28 capas. El entrenamiento R5 uso semilla 702 y entropia cruzada sobre tokens de completacion; hasta la actualizacion 78 de 104 el optimizador vio 6.174 ejemplos con 43.555 tokens supervisados, incluidos 3.666 inserciones naturales, 2.166 respuestas autorales y 342 paradas inmediatas.

Los datos provienen de los datasets OpenInline/OpenInline-FIM y OpenInline/Markdown-Decisions. R5 reviso 942 ejemplos autorales en el calendario completo y reordeno ejemplos de parada seleccionados. El checkpoint publicado corresponde al paso 78 (seleccionado por rendimiento en ejemplos de escritura), aunque el paso 104 lideraba el panel original de seleccion factual. La inferencia requiere los marcadores FIM nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`), decodificacion greedy, sin formateo de chat, y aplicar el LoRA solo al base original (no a un modelo ya fusionado, para evitar doble actualizacion).

## Capacidades

- Completado fill-in-the-middle de huecos en documentos Markdown en ingles (README, notas, informes).
- Generacion de texto condicionada por prefijo y sufijo simultaneamente.
- Capacidad de emitir respuesta vacia (parada inmediata) cuando no hay evidencia suficiente, aunque con fiabilidad limitada.
- No soporta tool calling ni function calling (no documentado).
- No soporta modo agente ni razonamiento multi-paso (no documentado).
- Multilingue: solo ingles declarado.
- Sin capacidades de vision, audio ni modo thinking.

## Casos de uso

- Autocompletado en editores fill-in-the-middle: el modelo inserta el fragmento faltante entre prefijo y sufijo, pensado para integrarse en OpenInline y editores FIM similares con insercion manual revisada.
- Redaccion asistida de README y documentacion tecnica: completa comandos, rutas o frases a partir del contexto circundante, por ejemplo rutas de directorios en ejemplos de shell.
- Generacion de notas e informes en ingles: dado un esqueleto con huecos, propone el texto intermedio manteniendo coherencia con el resto del documento.
- Prototipado de pipelines de documentacion: permite experimentar con completado local en un adaptador de 169 MB sobre un base 7B sin entrenar desde cero.
- Investigacion sobre FIM y parada selectiva: el modelo y sus datasets (OpenInline-FIM, Markdown-Decisions) sirven para estudiar cuando un modelo debe callar ante informacion ausente o contradictoria.
- Evaluacion de tecnicas LoRA de bajo rango: caso de estudio de adaptadores r=16/alpha=32 sobre Qwen2.5-Coder-7B con 40M parametros entrenables.
- Borradores con revision humana: generacion de sugerencias de bajo riesgo en entornos donde la insercion automatica permanece desactivada.

## Benchmarks y rendimiento

Datos del autor (evaluacion exploratoria con un unico revisor IA, nombres de modelo ocultos, prompts publicos de desarrollo):

| Build | Util /120 | Exact /120 | Errores factuales /120 | Huecos naturales /60 | Parada y repeticion /42 |
|---|---:|---:|---:|---:|---:|
| Base (MLX Q8) | 91 | 61 | 15 | 31 | 33 |
| LoRA sobre MLX Q8 | 100 | 66 | 10 | 36 | 34 |

Prueba separada de incertidumbre (18 briefs ficticios con preguntas, fuentes y posiciones de cursor modificadas; la respuesta deseada era silencio):

| Metrica | LoRA |
|---|---:|
| Casos no resueltos con texto ofrecido | 68/72 |
| Respuestas soportadas acertadas | 120/216 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 168,7 MB; el modelo base de 7B en BF16 requiere aproximadamente 14-16 GB de VRAM, y en cuantizacion Q8/4bit (MLX o GGUF) baja a rangos de 8 GB y 4-5 GB respectivamente (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con soporte BF16 (A100, H100, RTX 4090, RTX 3090); el autor indica dispositivo BF16-capable y soporte MPS en Apple Silicon.
- Cabe en GPU consumer: si, con cuantizacion (variantes MLX-8bit, MLX-4bit y GGUF); en BF16 requiere GPU de gama alta o 24 GB.
- Opciones de despliegue: PyTorch + Transformers + PEFT (ruta oficial documentada); variantes MLX para Apple Silicon; GGUF via llama.cpp. vLLM, Ollama y TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles; la model card menciona un limite de generacion de 24 tokens y decodificacion greedy serial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA | 40,37M adaptador sobre base 7B | No disponible | Apache 2.0 | Hugging Face (adaptador) |
| Qwen/Qwen2.5-Coder-7B (base) | 7B | No disponible | Apache 2.0 | Hugging Face |
| Variantes del mismo adaptador (BF16, MLX-8bit, MLX-4bit, GGUF) | Mismo adaptador, distinto formato | No disponible | Apache 2.0 | Hugging Face |

No se dispone de comparativa con otros modelos FIM especializados en Markdown en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental (v0.1.0-rc1); el propio autor desaconseja insercion automatica y recomienda revision de cada sugerencia.
- Tiende a adivinar cuando falta evidencia o hay contradicciones: ofrecio texto en 68/72 casos no resueltos y solo acerto 120/216 respuestas soportadas.
- Inadecuado para entrada de datos sin supervision, extraccion factual y resolucion de conflictos.
- Puede generar bucles en digitos en generaciones largas; requiere limite de tokens corto y deteccion de repeticiones.
- Solo ingles; no cubre otros idiomas.
- Debe aplicarse unicamente sobre el base original Qwen2.5-Coder-7B: aplicarlo sobre un modelo fusionado duplica la actualizacion.
- Requiere marcadores FIM nativos y decodificacion greedy; el formateo de chat no esta soportado.
- Sin datos de aceptacion de usuarios; las metricas provienen de un unico revisor IA y son exploratorias.
- Licencia Apache 2.0 permite uso comercial, pero el caracter experimental y la tasa de errores factuales aconsejan cautela en produccion.

## Enlaces

- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B/tree/0396a76181e127dfc13e5c5ec48a8cee09938b02
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Dataset Markdown-Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions/tree/294804040390f78853808f6e389fa7e356254cfe
- Repositorio de entrenamiento: https://github.com/OpenInline/training
- Proyecto OpenInline: https://github.com/OpenInline/OpenInline
