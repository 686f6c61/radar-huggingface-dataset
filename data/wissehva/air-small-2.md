# wissehva/AIR-small-2

## Resumen

AIR-small-2 es un modelo de lenguaje de tipo decoder-only basado en Qwen3-0.6B, afinado mediante LoRA para la tarea de resumen extractivo-abstra ctivo de articulos de noticias en ingles. Lo desarrolla wissehva en el marco del proyecto AIR (Responsible AI studio) de la Universidad de Ciencias Aplicadas de Amsterdam, como componente "ligero" de un sistema de enrutamiento que dirige textos faciles a un modelo pequeno y textos dificiles a uno grande. Sustituye directamente a Qwen3-0.6B sin afinado en ese enrutador, ya que comparte tokenizador y arquitectura.

El modelo tiene 596.049.920 parametros y una ventana de contexto derivada de Qwen3-0.6B. Se entreno con un unico epoch sobre 19.984 articulos del split de entrenamiento de CNN/DailyMail 3.0.0, recortados a 512 tokens, y produce resumenes de una sola parrafo de unas 60 palabras. La relevancia actual reside en que demuestra que un modelo de menos de 600 millones de parametros, con un afinado LoRA de aproximadamente 10 millones de parametros entrenables, puede igualar a la heuristica Lead-3 en ROUGE-1 y ROUGE-2 y superarla en ROUGE-L en una muestra de 1.000 articulos.

La licencia Apache 2.0 y la disponibilidad de pesos en safetensors y en GGUF (BF16) para llama.cpp lo hacen desplegable en hardware modesto, incluidos portatiles con Apple Silicon, con una latencia mediana de 913 ms por resumen en un M4 Pro de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptadores LoRA fusionados |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el entrenamiento recorta a 512 tokens y la base Qwen3-0.6B soporta contextos mayores |
| Tipos de cuantizacion | BF16, float32; GGUF BF16 para llama.cpp |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (`qwen3-lora-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de 0.6B parametros. El afinado se realizo con LoRA de rango 16, alpha 32, dropout 0.05 y aplicado a todas las capas lineales: aproximadamente 10 millones de parametros entrenables sobre los 0.6B totales, con el resto congelado. Los adaptadores se fusionaron en los pesos finales, de modo que el artefacto publicado es un modelo denso estandar sin dependencia de PEFT en inferencia. El entrenamiento uso 1 epoch, AdamW, learning rate 2e-4 con 5% de warm-up y decaimiento lineal, batch efectivo de 16, pesos en float32 con computo en bfloat16, y duro 71 minutos en una NVIDIA A10 en SURF Research Cloud. La perdida de validacion fue 1.72 sobre 200 articulos.

Los datos de entrenamiento son 19.984 articulos del split de entrenamiento de CNN/DailyMail 3.0.0: los primeros 20.000 tras barajar con semilla 42, menos 16 cuyos highlights superan los 256 tokens. Los articulos se recortan a 512 tokens y el objetivo es la concatenacion de los highlights en una sola parrafo. El prompt solicita la longitud del objetivo redondeada a 10 palabras, de modo que el modelo aprende a seguir la longitud pedida. La perdida solo computa el resumen, no el prompt, lo que evita que el modelo repita el articulo. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y resumen abstractivo de articulos de noticias en ingles, con salida de una parrafo de longitud controlable (alrededor de 60 palabras por defecto).
- Seguimiento de instrucciones de longitud: el prompt indica el numero de palabras objetivo redondeado a 10.
- Capacidad de resumen sobre entradas de hasta 512 tokens sin recorte interno adicional; mas alla, la calidad decae.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingue: solo ingles; el resto de idiomas esta fuera del alcance declarado.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Resumen de noticias en un enrutador de inferencia: el modelo actua como el "modelo ligero" de AIR para articulos faciles, y el enrutador deriva los dificiles a un modelo mayor. Su latencia de 913 ms en un M4 Pro y su huella de 0.6B lo hacen adecuado para ese primer escalon.
- Generacion de resumenes de boletines y agregadores de prensa: para articulos de 200 a 800 palabras en ingles, produce un parrafo de unas 60 palabras con ROUGE-L de 0.374 en la muestra de evaluacion, superando a Lead-3.
- Preprocesado de corpus para busqueda y recuperacion: condensar articulos de noticias en resumenes de una parrafo antes de indexarlos en un motor de busqueda o en un sistema RAG, reduciendo el almacenamiento y el coste de embeddings.
- Despliegue en local o en el borde: con pesos GGUF BF16 y llama.cpp, puede ejecutarse en portatiles Apple Silicon o en CPU sin GPU dedicada, util para prototipos y demos sin infraestructura cloud.
- Filtrado y triaje de contenido periodistico: clasificar o etiquetar articulos por su resumen generado en pipelines de moderacion o curacion editorial, siempre con revision humana.
- Educacion e investigacion: como caso de estudio reproducible de afinado LoRA sobre un modelo pequeno con presupuesto de una sola GPU A10 y 71 minutos de entrenamiento, util para cursos de IA responsable y evaluacion de modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre los primeros 1.000 articulos de una muestra de 2.000 del split de test de CNN/DailyMail 3.0.0 (semilla 42). Ningun valor esta verificado de forma independiente.

| Metodo | ROUGE-1 | ROUGE-2 | ROUGE-L | Palabras | Repeticiones | Latencia |
|---|---|---|---|---|---|---|
| Lead-3 (tres primeras frases) | 0.403 | 0.177 | 0.365 | 78 | no disponible | 11 ms |
| Qwen3-0.6B sin afinado | 0.357 | 0.105 | 0.318 | 56 | no disponible | 918 ms |
| AIR-small-1 (SmolLM2-135M) | 0.362 | 0.148 | 0.337 | 63 | 17% | 504 ms |
| AIR-small-2 | 0.403 | 0.176 | 0.374 | 60 | 3% | 913 ms |

Desglose por subgrupo (ROUGE-L):

| Subgrupo | Articulos | Lead-3 | Qwen3-0.6B sin afinado | AIR-small-1 | AIR-small-2 |
|---|---|---|---|---|---|
| Menos de 400 palabras | 241 | 0.387 | 0.341 | 0.378 | 0.410 |
| 400 a 800 palabras | 464 | 0.366 | 0.319 | 0.340 | 0.374 |
| Mas de 800 palabras | 295 | 0.344 | 0.296 | 0.300 | 0.345 |
| Estilo CNN (dateline `(CNN)`) | 84 | 0.241 | 0.244 | 0.231 | 0.257 |
| Otros (mayoritariamente Daily Mail) | 916 | 0.376 | 0.324 | 0.347 | 0.385 |

AIR-small-2 es el mejor metodo en todos los subgrupos. La latencia se midio en un portatil Apple M4 Pro de 24 GB, mediana por resumen.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en BF16 (596M parametros x 2 bytes) y unos 2,4 GB en float32, mas overhead de activaciones y cache KV.
- GPU recomendadas: NVIDIA A10 (usada en entrenamiento), A100, H100 para lotes grandes; RTX 4090 y RTX 3090 sobradas para inferencia individual.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas de VRAM (RTX 3060, RTX 4060, GTX 1660 Super en adelante), y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp con el GGUF BF16 incluido, vLLM o TGI para safetensors, Ollama si se convierte el GGUF, y Hugging Face Transformers con `pipeline("text-generation")`.
- Latencia y throughput: mediana de 913 ms por resumen en un Apple M4 Pro de 24 GB; no se han publicado cifras de throughput en GPU en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE-L (misma muestra) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIR-small-2 | 596M | no disponible (entrenado a 512 tokens) | 0.374 | Apache 2.0 | safetensors y GGUF |
| AIR-small-1 (SmolLM2-135M) | 135M | no disponible | 0.337 | no disponible en la informacion | Hugging Face |
| Qwen3-0.6B sin afinado | 596M | no disponible | 0.318 | Apache 2.0 | safetensors, GGUF y multiples formatos |
| Lead-3 (heuristica) | no aplica | no aplica | 0.365 | no aplica | no aplica |

No se dispone de comparacion con otros modelos de resumen afinados de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: cualquier otro idioma esta fuera del alcance declarado y no fue evaluado.
- Entrada muy corta: con textos de muy pocas palabras (por ejemplo, una instruccion de 17 palabras) el modelo inventa contenido y repite frases.
- Textos que no son noticias: en un correo de equipo de 90 palabras copia fragmentos en lugar de resumir; el modelo solo vio datos periodisticos.
- Articulos largos: los articulos se recortaron a 512 tokens durante el entrenamiento, por lo que la calidad cae en entradas mas largas y la ventaja frente a Lead-3 se reduce.
- Estilo CNN: los articulos con dateline `(CNN)` obtienen ROUGE-L aproximadamente 0.13 inferior en todos los metodos, porque sus highlights son mas abstractos; el subgrupo es pequeno (84 articulos).
- Riesgo de alucinacion: ROUGE mide solapamiento, no correccion factual, y no detecta hechos inventados; el autor advierte que no debe usarse donde un error factual cause dano sin revision humana contra la fuente.
- Fuera de alcance: documentos legales o medicos, y cualquier uso sin verificacion humana del resumen.
- Repeticiones: el 3% de los resumenes contiene una frase duplicada, frente al 17% de AIR-small-1.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento fuera del dominio de noticias en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wissehva/AIR-small-2
- Modelo predecesor AIR-small-1: https://huggingface.co/wissehva/AIR-small-1
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset CNN/DailyMail 3.0.0: https://huggingface.co/datasets/abisee/cnn_dailymail
- Framework de model cards de Google: https://modelcards.withgoogle.com/about
- Guia de model cards de BoKSA (HBO-ICT, HvA): https://boksa.hbo-ict-hva.nl/profiles/ai-engineer/design-and-realise/model-cards/#model-cards
