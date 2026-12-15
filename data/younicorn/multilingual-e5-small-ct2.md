# Younicorn/multilingual-e5-small-CT2

## Resumen

multilingual-e5-small-CT2 es una conversion a CTranslate2 del modelo de embeddings multilingue intfloat/multilingual-e5-small, publicada por el usuario Younicorn. Se trata de un modelo de representacion de frases y pasajes orientado a recuperacion de informacion (retrieval) y busqueda semantica, no de un modelo generativo. La conversion ofrece dos carpetas con precisiones distintas (`float16` e `int8_float16`) que permiten elegir el tipo de computo en el momento de la carga.

La relevancia de esta publicacion radica en que CTranslate2 permite ejecutar el modelo con alto rendimiento en GPU y CPU, reduciendo el peso del repositorio a 0,4 GB y ofreciendo velocidades de miles de consultas por segundo en una GPU de consumo. El modelo base es pequeno (familia E5 small) y esta pensado para indexar y consultar grandes volumenes de texto en pipelines de RAG o busqueda vectorial.

La ficha se apoya en los datos disponibles en la model card y en la informacion de Hugging Face; cualquier dato no publicado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder) para embeddings de texto, base intfloat/multilingual-e5-small |
| Parametros totales | no disponible (familia "small" del modelo base; cifra exacta no publicada en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (int16 para CPU Intel) |
| Idiomas soportados | no disponible en la ficha (el modelo base es multilingue) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (carpetas `float16/` y `int8_float16/`) |
| Tamano del repositorio | 0,4 GB |
| Tamano por carpeta | `float16/`: 264 MB; `int8_float16/`: 148 MB |
| Libreria | ctranslate2 |

## Arquitectura y entrenamiento

El modelo es una conversion de intfloat/multilingual-e5-small a CTranslate2. El modelo base pertenece a la familia E5 (EmbEddings from bidirectional Encoder rEpresentations), basada en un transformer encoder bidireccional entrenado para producir embeddings de frases y pasajes utiles en tareas de recuperacion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion de esta publicacion es operativa: se almacenan dos modelos con precisiones distintas y el tipo de computo se elige al cargar. La carpeta `float16/` puede cargarse como float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 o int16 (este ultimo para CPU Intel); la carpeta `int8_float16/` ocupa la mitad de espacio y se carga con los tipos int8. Las mediciones publicadas se realizaron en una NVIDIA RTX 4070 Ti de 12 GB con CTranslate2 y CUDA.

## Capacidades

- Generacion de embeddings de texto para recuperacion y busqueda semantica (no es un modelo generativo).
- Recuperacion de informacion (retrieval) evaluada en los conjuntos bitext-fr-en y squad-en.
- Ejecucion en GPU CUDA y en CPU.
- Seleccion del tipo de computo en tiempo de carga entre float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16.
- Soporte multilingue heredado del modelo base intfloat/multilingual-e5-small (los idiomas concretos no estan listados en la informacion disponible).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Busqueda semantica en corpus multilingues: el modelo genera embeddings de consultas y documentos para recuperar los pasajes mas relevantes mediante similitud vectorial; su naturaleza multilingue permite consultar en un idioma y recuperar contenido en otro.
- Pipelines de RAG (generacion aumentada por recuperacion): se usa como componente de recuperacion para indexar una base documental y devolver los fragmentos mas pertinentes antes de pasarlos a un modelo generativo.
- Indexacion a gran escala con requisitos de memoria ajustados: la carpeta `int8_float16/` ocupa 148 MB y reduce el consumo de memoria, adecuada para desplegar en servidores con recursos limitados o en CPU.
- Servicio de busqueda de baja latencia: con 5879,9 consultas por segundo en `float16` y 6845,5 en `int8_float16` sobre una RTX 4070 Ti, es apto para atender volumenes altos de consultas en tiempo real.
- Deduplicacion y agrupacion de textos: los embeddings permiten calcular similitud entre documentos para detectar duplicados o agrupar contenidos similares en procesos de limpieza de datos.
- Clasificacion y filtrado por similitud: comparar la representacion de un texto con representaciones de referencia para etiquetar o filtrar contenido en tareas de moderacion o enrutamiento.
- Recuperacion en entornos sin GPU: al poder ejecutarse en CPU con tipos int8 o int16, es viable en estaciones de trabajo o servidores sin acelerador grafico.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA:

| Carpeta | Tamano | Calidad (retrieval bitext-fr-en, ndcg10) | Calidad (retrieval squad-en, ndcg10) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|---|
| `float16/` | 264 MB | 97,29 % | 87,20 % | 5879,9 consultas/s | 557 MB |
| `int8_float16/` | 148 MB | 97,15 % | 87,34 % | 6845,5 consultas/s | 377 MB |

La memoria indicada corresponde a la carga ligera del proceso; lotes mayores consumen mas memoria. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria en inferencia: 557 MB para `float16/` y 377 MB para `int8_float16/` en carga ligera, segun las mediciones del autor.
- GPU recomendada en las mediciones: NVIDIA RTX 4070 Ti (12 GB) con CUDA.
- Cabe en GPU de consumo: si, con un consumo de memoria inferior a 600 MB en carga ligera, por lo que es viable en tarjetas de gama media y baja con CUDA.
- Ejecucion en CPU: soportada; `float16/` admite el tipo int16 para CPU Intel y `int8_float16/` los tipos int8.
- Opciones de despliegue: CTranslate2 (libreria declarada); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Rendimiento: 5879,9 consultas/s en `float16` y 6845,5 consultas/s en `int8_float16` en GPU; la latencia no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multilingual-e5-small-CT2 | no disponible | no disponible | ndcg10 97,29 % (bitext-fr-en) y 87,20 % (squad-en) en float16 | MIT | Hugging Face, formato CTranslate2 |
| intfloat/multilingual-e5-small (modelo base) | no disponible | no disponible | no disponible en la informacion proporcionada | MIT (segun el modelo base referenciado) | Hugging Face |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar la conversion con su modelo base; no se dispone de datos de otros modelos comparables.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings, por lo que no puede usarse para generar texto, responder preguntas de forma directa ni mantener conversaciones.
- La longitud maxima de contexto no esta documentada en la informacion disponible, lo que impide garantizar el tratamiento de textos largos.
- Los idiomas concretos soportados no estan listados; la condicion multilingue se hereda del modelo base y no se detalla.
- No se publican datos sobre sesgos, riesgo de alucinacion ni comportamiento en dominios especificos.
- El rendimiento publicado se midio en una unica GPU (RTX 4070 Ti) y con cargas ligeras; en lotes mayores la memoria y la latencia variaran.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base intfloat/multilingual-e5-small antes de desplegar en produccion.
- El repositorio tiene un uso muy bajo (35 descargas, 0 likes) y fue creado y actualizado en diciembre de 2026, por lo que carece de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/multilingual-e5-small-CT2
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
