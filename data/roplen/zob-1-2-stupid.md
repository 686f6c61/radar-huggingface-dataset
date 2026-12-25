# roplen/zob-1.2-stupid

## Resumen

Zob 1.2 Stupid es un modelo de lenguaje de tipo base, con 10 059 840 parametros, desarrollado por el usuario roplen como proyecto personal de aficionado y entrenado desde cero en una unica RTX 4060. Sigue una arquitectura de estilo Llama (6 capas, d_model de 320, 5 cabezas, SwiGLU de 864 y embeddings atados) con una ventana de contexto de 512 tokens y un tokenizador BPE a nivel de bytes de 8192 tokens que separa los digitos uno a uno.

El modelo resuelve un objetivo acotado: continuar texto en ingles (cuentos infantiles, dialogos de estilo SODA, codigo Python y aritmetica sencilla). Se distribuye en formato GGUF para llama.cpp, Ollama y LM Studio, con licencia Apache 2.0. Su relevancia es didactica: siendo un modelo de bolsillo de 10 M de parametros permite estudiar el ciclo completo de entrenamiento, cuantizacion y despliegue en un ordenador domestico.

No dispone de plantilla de chat ni modo de razonamiento: es una base preentrenada que prolonga un prefijo dado. El propio autor advierte que estos modelos confunden hechos, inventan contenido y pierden el hilo, por lo que su uso es recreativo y educativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de estilo Llama (6 capas, d_model 320, 5 cabezas, SwiGLU 864, embeddings atados) |
| Parametros totales | 10 059 840 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF en precision completa F32 (el autor indica que cuantizar aporta poco en un modelo tan pequeno) |
| Idiomas soportados | Ingles (y Python como lenguaje de codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (arquitectura estandar `llama`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer estandar de estilo Llama, con 6 capas, dimension de modelo de 320, 5 cabezas de atencion, capa feed-forward SwiGLU de 864 unidades y embeddings de entrada y salida atados. El tokenizador es un BPE a nivel de bytes con un vocabulario de 8192 tokens, con la particularidad de que los digitos se separan uno a uno, lo que facilita las tareas aritmeticas.

El entrenamiento se realizo desde cero en 3070 pasos, consumiendo aproximadamente 850 millones de tokens procedentes de cuatro datasets: TinyStories V2 (parte generada con GPT-4), dialogos de SODA, codigo Python (con un factor de repeticion de x4) y aritmetica de SimpleMath. Ademas, algunos ejemplos aritmeticos se generaron con un script propio, siempre correctos. No hay informacion sobre fases de RLHF, DPO u otros ajustes por preferencias; el resultado es un modelo base puro sin formato conversacional.

## Capacidades

- Generacion de texto en ingles: continuacion de cuentos infantiles y parrafos narrativos de estilo TinyStories.
- Generacion de dialogos: reproduccion de intercambios conversacionales de estilo SODA, sin control de turnos ni plantilla de chat.
- Generacion de codigo Python: continuacion de fragmentos de codigo procedentes de python-codes-25k.
- Aritmetica basica: resuelve operaciones sencillas con un 5 % de acierto; el tokenizador separa digitos para favorecer este tipo de calculo.
- No dispone de tool calling ni de function calling (es un modelo base sin instrucciones).
- No soporta razonamiento multi-paso ni modo de pensamiento (no hay etiquetas think en la model card).
- Capacidad multilingue limitada al ingles; el propio autor la declara asi.

## Casos de uso

- Aprendizaje practico de trainig desde cero: permite reproducir el pipeline completo (tokenizacion, preentrenamiento, exportacion a GGUF y validacion con llama.cpp) en una sola GPU domestica, comparando la salida de PyTorch y de llama.cpp.
- Docencia sobre LLM: sirve para ilustrar conceptos como contexto finito (512 tokens), embeddings atados, precision F32 o el papel de la cuantizacion en modelos pequenos.
- Banco de pruebas de infraestructura de inferencia: con solo 10 M de parametros, permite validar scripts de llama.cpp, Ollama o LM Studio sin coste de computo.
- Generacion de microcuentos infantiles: la continuacion de un prefijo tipo `Once upon a time` produce narrativas breves coherentes con el dominio de TinyStories, util como juguete educativo.
- Generacion de dialogos sinteticos: util como generador de ejemplos de conversacion de baja calidad para pruebas de pipelines de datos.
- Demo interactiva educativa: el modelo cabe en cualquier portatil con CPU y puede mostrarse en talleres o clases sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica bits per character (BPC) sobre los cuatro dominios de entrenamiento y la precision en aritmetica:

| Dominio | Bits per character |
|---|---|
| Cuentos | 0.601 |
| Dialogos | 0.808 |
| Python | 1.238 |
| Matematicas | 0.925 |

Precision en aritmetica: 5 %. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Inferencia en CPU: viable en cualquier ordenador moderno; con 10 M de parametros en F32 el modelo ocupa decenas de MB en memoria.
- Inferencia en GPU consumer: cabe con holgura en cualquier GPU actual (por ejemplo, RTX 4060 o superior), aunque no la necesita.
- Entrenamiento: el autor lo realizo en una unica RTX 4060.
- Despliegue: llama.cpp (`llama-cli -m zob-1.2-stupid.gguf`), Ollama (`ollama run hf.co/roplen/zob-1.2-stupid` o creacion local con Modelfile), LM Studio (buscando `roplen/zob-1.2-stupid`) y cualquier runtime compatible con el formato GGUF y la arquitectura `llama`.
- Validacion: el autor comprobo frente al modelo original en PyTorch que llama.cpp (motor de LM Studio) produce los mismos tokens y la misma salida greedy en todos los prompts de prueba, con probabilidades logaritmicas dentro de 0.01.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Objetivo |
|---|---|---|---|---|
| Zob 1.2 Stupid | 10 M | 512 tokens | Apache 2.0 | Base preentrenada de texto (cuentos, dialogos, Python, aritmetica) |
| TinyStories 1M–33M | 1–33 M | No disponible | CDLA-Sharing-1.0 (dataset) | Cuentos infantiles sinteticos |
| Modelos Llama de 8B | 8 B | 4096+ tokens | Llama license | Generacion de texto general |

No se han localizado benchmarks comparativos publicados entre este modelo y alternativas; la tabla recoge solo dimension y licencia.

## Limitaciones y advertencias

- Modelo base sin formato de chat: no hay plantilla de turnos ni instrucciones; se usa simplemente continuando texto.
- Contexto muy corto (512 tokens): mas alla de ese limite el modelo nunca fue entrenado y el texto se desmorona.
- Alucinacion y confusion de hechos: el autor advierte de que estos modelos pequenos inventan y pierden el hilo.
- Aritmetica con solo 5 % de acierto: no sirve para calculo real.
- Sesgos desconocidos: al entrenarse sobre TinyStories, SODA, Python y SimpleMath puede heredar sesgos de esos datasets; no hay evaluacion de sesgos publicada.
- Uso comercial: los pesos estan bajo Apache 2.0, pero los datasets conservan sus licencias originales (CDLA-Sharing-1.0, CC-BY-4.0, MIT, MIT), por lo que conviene revisarlas antes de reutilizar el modelo en productos.
- No apto para produccion: el propio autor lo plantea como proyecto de diversion y aprendizaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roplen/zob-1.2-stupid
- Dataset roneneldan/TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset allenai/soda: https://huggingface.co/datasets/allenai/soda
- Dataset flytech/python-codes-25k: https://huggingface.co/datasets/flytech/python-codes-25k
- Dataset ProCreations/SimpleMath: https://huggingface.co/datasets/ProCreations/SimpleMath
