# SLM-Records/jhu-clsp__ettin-decoder-17m

## Resumen

Ettin Decoder 17M es el miembro de menor tamano de la familia Ettin, una suite de modelos encoder y decoder emparejados desarrollada por JHU-CLSP (Johns Hopkins University, Center for Language and Speech Processing) y distribuida en Hugging Face bajo el identificador `jhu-clsp/ettin-decoder-17m`. El modelo resuelve un problema metodologico concreto: comparar arquitecturas encoder-only y decoder-only sin que las diferencias de datos o receta de entrenamiento contaminen la comparacion. Para ello, todos los modelos Ettin se entrenan con el mismo corpus, la misma receta y arquitecturas equivalentes, variando unicamente el patron de atencion (bidireccional frente a causal) y el objetivo (MLM frente a CLM).

Con 17 millones de parametros y un contexto de 8.192 tokens, este decoder esta pensado para inferencia en dispositivos muy limitados (movil, edge) y para servir como punto de partida de experimentos de investigacion reproducibles. Es relevante ahora porque la suite Ettin publica los 250+ checkpoints intermedios junto con el orden exacto de los datos de entrenamiento a nivel de batch, algo poco habitual en modelos abiertos, y porque sus resultados muestran ventajas especificas de arquitectura que persisten al escalar el tamano.

La ficha describe un modelo base (no instruido) con licencia MIT, entrenado exclusivamente en ingles y con pesos en formato PyTorch/safetensors, sin cuantizaciones oficiales publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal), estilo ModernBERT decoder |
| Parametros totales | 17M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (no se publican versiones cuantizadas oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors en el repositorio de Hugging Face (tamano del repo: 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal de 17M de parametros, disenado como pareja arquitectonica del encoder equivalente (`ettin-encoder-17m`). La unica diferencia estructural respecto al encoder es el patron de atencion: causal en lugar de bidireccional. El pipeline declarado en la model card es `fill-mask` (herencia de la etiqueta de la suite), pero el modelo debe cargarse y usarse con `AutoModelForCausalLM` para generacion de texto.

El entrenamiento se realizo en tres fases con un total de 2 billones (2T) de tokens: preentrenamiento con 1,7T tokens de una mezcla diversa, mid-training o extension con 250.000M tokens de datos filtrados de mayor calidad y una fase de decay con 100.000M tokens de fuentes premium. El corpus completo es abierto, incluyendo el orden de datos por batch, lo que permite reproducir el entrenamiento. La receta es identica para todos los modelos de la familia, lo que habilita comparaciones justas entre escalas y arquitecturas. No se documenta en la informacion disponible el uso de RLHF, DPO u otras tecnicas de alineacion, lo que es coherente con un modelo base.

## Capacidades

- Generacion de texto en ingles mediante modelado de lenguaje causal (CLM).
- Rellenado de huecos y completado de secuencias, gracias a la cabecera de MLM/fill-mask y a la naturaleza del modelo base.
- Razonamiento basico y comprension de texto en tareas cortas, limitado por los 17M de parametros.
- Codigo y matematicas solo en tareas elementales: a este tamano no se esperan capacidades avanzadas.
- Soporte de tool calling / function calling: no disponible (modelo base, sin las instrucciones ni plantillas de chat entrenadas).
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Multilingue: solo ingles.
- No dispone de modo de razonamiento explicito ni de capacidades de vision o audio.

## Casos de uso

- Clasificacion de texto y analisis de sentimiento: el modelo puede afinarse con una cabecera de clasificacion para tareas de etiquetado de resenas o mensajes, aprovechando que el paisaje de encoder/decoder es comparativamente equivalente a este tamano.
- Autocompletado en el navegador o en un editor: con 17M de parametros y 0,1 GB de repositorio, cabe en dispositivos moviles y permite sugerencias de texto de baja latencia sin conexion.
- Extraccion de informacion estructurada en edge: procesar formularios o notas breves y devolver campos tipados tras un fine-tuning ligero, con coste de computo minimo.
- Investigacion de escalado: usar los 250+ checkpoints y el orden de datos abierto para reproducir experimentos y estudiar fenomenos de aprendizaje durante el preentrenamiento.
- Clasificacion de spam o contenido ofensivo en tiempo real: el modelo base puede afinarse para puntuar mensajes en milisegundos en servidores modestos.
- Generacion de texto breve en entornos embebidos: respuestas cortas y plantillas para dispositivos con menos de 1 GB de memoria disponible.
- Rellenado de huecos (fill-mask) en textos academicos o tecnicos para tareas de recuperacion o anotacion.
- Baseline para comparaciones encoder frente a decoder: el modelo sirve de referencia para medir la ventaja de una arquitectura frente a la otra en tareas de generacion.

## Benchmarks y rendimiento

La model card de la suite Ettin reporta resultados globales de la familia, no desglosados para la variante de 17M en tareas de decoder:

| Metrica | Ettin (suite) | Referencia |
|---|---|---|
| Encoder GLUE (Base) | 88,9 | ModernBERT Base: 88,4 |
| Encoder GLUE (Large) | 90,8 | ModernBERT Large: 90,4 |
| Encoder MTEB v2 Retrieval (Base) | 45,7 | ModernBERT Base: 43,9 |
| Encoder MTEB v2 Retrieval (Large) | 48,4 | ModernBERT Large: 47,0 |
| Decoder media | 46,2 | SmolLM2-135M: 45,2 |
| Decoder 1B | 59,0 | Llama 3.2-1B: 56,6 |

No se han publicado resultados de benchmarks especificos para el modelo de 17M en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 68 MB para los pesos, mas la memoria del contexto; en la practica cabe en cualquier GPU o incluso en CPU.
- VRAM estimada en FP16/BF16: unos 34 MB de pesos mas cache KV (con 8.192 tokens de contexto, la cache puede llegar a varios cientos de MB segun el numero de capas y cabezas, no detallado en la informacion disponible).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, GPU integradas o cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU de consumo y en movil/edge (categoria objetivo XXS segun la tabla de la familia).
- Opciones de despliegue: Hugging Face Transformers (`AutoModelForCausalLM`); llama.cpp, Ollama y vLLM no tienen conversiones oficiales publicadas en la informacion disponible, aunque el modelo deberia poder convertirse a GGUF con las herramientas estandar.
- Latencia y throughput estimados: no disponibles. A 17M de parametros se esperan decenas de miles de tokens por segundo en GPU consumer, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idioma | Rendimiento |
|---|---|---|---|---|---|
| Ettin Decoder 17M | 17M | 8.192 | MIT | Ingles | No disponible para 17M |
| SmolLM2-135M | 135M | 8.192 (segun documentacion publica) | Apache 2.0 (segun documentacion publica) | Ingles | Media reportada por Ettin: 45,2 |
| Llama 3.2-1B | 1B | 128K (segun documentacion publica) | Llama License | Multilingue | Reportado por Ettin: 56,6 |
| Ettin Decoder 1B | 1B | 8.192 | MIT | Ingles | Media reportada: 59,0 |

En la misma categoria de 17M no hay alternativas ampliamente conocidas en la informacion disponible. El modelo compite por tamano con SmolLM2-135M (ocho veces mayor) y con Ettin Decoder de tamanos superiores de la propia suite (32M, 68M, 150M, 400M, 1B).

## Limitaciones y advertencias

- Sesgos: al ser un modelo entrenado solo con datos en ingles de fuentes web, hereda los sesgos de ese corpus; no se documentan analisis de sesgo.
- Riesgo de alucinacion: alto en generacion libre, dado que es un modelo base de 17M sin alineacion; no debe usarse como fuente de hechos sin verificacion.
- Contexto e idioma: solo ingles; el contexto de 8.192 tokens no cubre documentos largos, y las tareas multilingues no estan soportadas.
- Licencia: MIT, permisiva para uso comercial, con la obligacion de incluir el aviso de copyright; no obstante, el modelo no fue afinado para seguridad ni para instrucciones, por lo que su despliegue en produccion requiere fine-tuning y filtros adicionales.
- Caveat de pipeline: la etiqueta `fill-mask` puede llevar a cargar el modelo con `AutoModelForMaskedLM` o `AutoModel`; para generacion debe usarse `AutoModelForCausalLM`.
- Requisito de version: los decoders de la suite requerian instalar `transformers` desde el repositorio principal hasta la version 4.54.X.
- Capacidad muy limitada: con 17M de parametros, tareas de razonamiento, codigo y matematicas complejas quedan fuera de su alcance; su rendimiento util proviene del fine-tuning para tareas cerradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/jhu-clsp__ettin-decoder-17m
- Repositorio oficial en Hugging Face: https://huggingface.co/jhu-clsp
- Paper (arXiv:2507.11412): https://arxiv.org/abs/2507.11412
- GitHub del proyecto: https://github.com/jhu-clsp/ettin-encoder-vs-decoder
- Datos de preentrenamiento: https://huggingface.co/datasets/jhu-clsp/ettin-pretraining-data
- Datos de mid-training: https://huggingface.co/datasets/jhu-clsp/ettin-extension-data
- Datos de fase de decay: https://huggingface.co/datasets/jhu-clsp/ettin-decay-data
- Orden de datos de entrenamiento: https://huggingface.co/datasets/jhu-clsp/ettin-data-order
- Modelo encoder emparejado: https://huggingface.co/jhu-clsp/ettin-encoder-17m
