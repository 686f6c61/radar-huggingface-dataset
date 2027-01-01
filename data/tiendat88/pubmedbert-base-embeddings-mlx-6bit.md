# Tiendat88/pubmedbert-base-embeddings-mlx-6bit

## Resumen

`Tiendat88/pubmedbert-base-embeddings-mlx-6bit` es una cuantizacion de 6 bits en formato MLX del modelo de embeddings `NeuML/pubmedbert-base-embeddings`, una variante de PubMedBERT (arquitectura BERT base) especializada en similitud semantica y busqueda sobre texto biomedico en ingles. La conversion la realiza la comunidad (Tiendat88) y no tiene vinculo con los autores originales; el modelo base si proviene de NeuML. Su proposito es ejecutar recuperacion semantica en chips de Apple Silicon mediante la libreria `mlx-embeddings`, reduciendo el peso de 438 MB a 89 MB.

El modelo genera embeddings de frases y parrafos mediante mean pooling sobre la salida del encoder, con truncado a 512 tokens. Con la cuantizacion a 6 bits se mantiene practicamente intacto el rendimiento del original: el autor reporta una caida de 0,4 puntos de nDCG@10 en XQuAD en frente a la version de 8 bits y una similitud coseno de 0,9964 con el modelo sin cuantizar. Es relevante ahora porque permite desplegar busqueda semantica biomedica local en portatiles y equipos de sobremesa Apple, sin GPU dedicada y con un consumo de memoria reducido.

La relevancia practica es limitada pero clara: un encoder pequeno, en ingles, sin generacion de texto, orientado exclusivamente a tareas de retrieval y clustering. No es un modelo conversacional ni soporta tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer bidireccional) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y no se infiere del tamano del repo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (truncado indicado en el ejemplo de uso y en la evaluacion) |
| Tipos de cuantizacion | 6 bits (MLX); existe tambien una version de 8 bits del mismo autor |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato cuantizado MLX, libreria `mlx`) |

Dato adicional: tamano del repositorio 0,1 GB (peso cuantizado 89 MB segun la model card). Modelo base: `NeuML/pubmedbert-base-embeddings`, relacion `quantized`.

## Arquitectura y entrenamiento

Es un encoder BERT base (PubMedBERT) convertido a MLX y cuantizado a 6 bits por el autor de la conversion. La arquitectura es transformer bidireccional con atencion completa; no hay componentes MoE, SSM ni hibrdos. El pooling es mean pooling sobre los estados ocultos, ponderado por la mascara de atencion, y la salida se normaliza L2, tal como se muestra en el codigo de la model card.

No se dispone de informacion sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica especifica de la cuantizacion mas alla de la propia cuantizacion 6-bit de MLX. La model card remite al modelo original (`NeuML/pubmedbert-base-embeddings`) para detalles de entrenamiento, limitaciones y citacion.

## Capacidades

- Generacion de embeddings de frases y parrafos en ingles con mean pooling y normalizacion L2.
- Recuperacion semantica (dense retrieval) y similitud entre textos, tal como indica el pipeline `sentence-similarity`.
- Busqueda sobre corpus biomedicos y cientificos en ingles (dominio PubMed).
- Ejecucion local en Apple Silicon mediante `mlx-embeddings`.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio.
- No es multilingue: solo ingles.

## Casos de uso

- Busqueda semantica en una base de articulos biomedicos: el modelo genera embeddings de titulos y resumenes y una consulta en lenguaje natural se compara por similitud coseno. Es adecuado porque esta entrenado en dominio PubMed y el truncado a 512 tokens cubre la mayoria de resumenes.
- Recuperacion aumentada (RAG) en aplicaciones medicas y cientificas, con la indice de embeddings almacenado localmente en un Mac.
- Deduplicacion y agrupamiento de articulos o registros clinicos por similitud semantica, sin dependencia de la nube.
- Sistemas de recomendacion de literatura: dado un articulo, obtener los mas similares del corpus para un investigador.
- Clasificacion zero-shot por similitud: construir embeddings de etiquetas o prototipos y asignar la clase mas cercana a cada documento.
- Deteccion de duplicados en manifiestos de datos o registros de ensayos clinicos.
- Redaccion asistida de alertas de alerta temprana en herramientas de vigilancia de literatura: agrupar articulos nuevos por tema mediante similitud coseno.
- Despliegue en portatil Apple para prototipos sin GPU dedicada: con 89 MB cabe en cualquier equipo que execute `mlx-embeddings`.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados para la cuantizacion en el dominio en que fue evaluada:

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (sin cuantizar) | 438 MB | 78,9 | 77,8 | - |
| 8-bit MLX | 116 MB | 78,8 | 77,8 | 0,9998 |
| 6-bit MLX (este) | 89 MB | 78,5 | 77,8 | 0,9964 |

Notas de evaluacion segun el autor: XQuAD en con 600 consultas sobre 240 pasajes; SciFact con 300 consultas sobre una muestra de 2.000 resumenes de un corpus de 5.183 resumenes, por lo que las puntuaciones no son comparables con las de la tabla publica del dataset completo. Los textos se truncan a 512 tokens. Solo se evaluo en ingles. No hay datos de MMLU, HumanEval ni GSM8K, ya que el modelo no genera texto.

## Requisitos de hardware

- VRAM/memoria estimada: 89 MB en peso cuantizado a 6 bits, segun la model card; el original ocupa 438 MB, el 8-bit 116 MB. No se dispone de informe de pico de memoria en ejecucion.
- GPU recomendadas: no aplica en el sentido de NVIDIA/AMD; el modelo esta preparado para Apple Silicon (chips de la serie M) mediante `mlx-embeddings`.
- Cabe en Apple Silicon de cualquier generacion razonable por tamano; para NVIDIA/AMD seria necesario desplegar el modelo original con `sentence-transformers` o `text-embeddings-inference`, ya que el formato MLX no es portable.
- Opciones de despliegue: `mlx-embeddings` (libreria declarada en la model card). Para el modelo base no cuantizado: `sentence-transformers`, vLLM (si aplica), TGI con pooling. La model card no documenta despliegue con llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles (no se publican datos de rendimiento de inferencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este: pubmedbert-base-embeddings-mlx-6bit | no disponible (BERT base) | 512 tokens | Apache 2.0 | safetensors MLX, 6 bits | Hugging Face, conversión comunitaria |
| `NeuML/pubmedbert-base-embeddings` | no disponible (BERT base) | no disponible en la informacion | Apache 2.0 | safetensors | Hugging Face, oficial ese modelo |
| `Tiendat88/pubmedbert-base-embeddings-mlx-8bit` | no disponible (BERT base) | 512 tokens (implicito en evaluacion) | Apache 2.0 | safetensors MLX, 8 bits | Hugging Face, misma conversion |
| Alternativas generales en ingles (p. ej. BERT y sentence-transformers) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han incluido otros modelos comparables porque la informacion proporcionada no los lista con datos verificables.

## Limitaciones y advertencias

- Es un conversión comunitaria no oficial: posibles problemas de conversion o comportamiento distinto del original. La model card no ofrece garantia de paridad funcional.
- Solo ingles: cualquier uso en castellano u otros idiomas no esta soportado ni evaluado.
- Dominio biomedico: para textos generales de otro tipo se esperan resultados inferiores; no se han publicado pruebas al respecto.
- Truncado a 512 tokens: textos mas largos pierden informacion.
- El modelo no genera texto ni admite razonamiento, agentes o tool calling; intentar usarlo como chat producira resultados sin sentido.
- Riesgo de alucinacion: no aplica a la generacion, pero existe el riesgo habitual de recuperacion: un embedding equivocado o un documento mal indexado puede recuperar pasajes erroneos sin aviso.
- Sesgos conocidos: no se documentan sesgos en la model card, pero un corpus PubMed tiene sesgo hacia literatura anglosajona y hacia temas de investigacion mas publicados; no hay analisis publicado.
- Licencia Apache 2.0: permite uso comercial, con obligacion de mantener el aviso de licencia y las patentes implicitas; ver el repositorio original para detalles de la licencia y la atribucion.
- No se han publicado resultados de benchmarks del modelo en el dataset completo de SciFact; los numeros son sobre muestra y no comparables con leaderboards.
- No hay informe de consumo de memoria en inferencia ni de latencia, por lo que debe medirse antes de desplegar en produccion.
- Repo neuvo (0 descargas y 0 likes en el momento de la consulta): poca validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tiendat88/pubmedbert-base-embeddings-mlx-6bit
- Modelo base: https://huggingface.co/NeuML/pubmedbert-base-embeddings
- Cuantizacion 8-bit del mismo autor: https://huggingface.co/Tiendat88/pubmedbert-base-embeddings-mlx-8bit
- Libreria de despliegue: https://github.com/Blaizzy/mlx-embeddings
- Papers, blogs, repos o demos adicionales: no disponibles en la informacion proporcionada.
