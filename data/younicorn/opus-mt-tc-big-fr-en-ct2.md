# Younicorn/opus-mt-tc-big-fr-en-CT2

## Resumen

`Younicorn/opus-mt-tc-big-fr-en-CT2` es una conversion a CTranslate2 del modelo de traduccion automatica `Helsinki-NLP/opus-mt-tc-big-fr-en`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro de la familia OPUS-MT. El modelo resuelve la tarea de traduccion de frances a ingles (`fr` a `en`) mediante una arquitectura Marian transformer encoder-decoder de tipo text2text, optimizada para inferencia de baja latencia.

La relevancia de esta variante concreta radica en su empaquetado: el autor publica dos carpetas (`float16/` e `int8_float16/`) dentro de un unico repositorio de 0,7 GB, de modo que el tipo de computo se selecciona en tiempo de carga. La version `int8_float16` ocupa 238 MB, aproximadamente la mitad que la `float16` (467 MB), con una perdida minima de calidad medida en chrF sobre el conjunto de evaluacion wmt-fr-en (62,21 frente a 62,35). Esta combinacion de tamano reducido y calidad casi identica lo hace adecuado para despliegues en GPU de consumo o en entornos con memoria limitada.

El modelo se distribuye bajo licencia CC-BY-4.0, con 56 descargas registradas y sin likes en el momento de la consulta. No se dispone de informacion sobre el numero exacto de parametros ni sobre la longitud maxima de contexto en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian transformer encoder-decoder (familia opus-mt-tc) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (CPU Intel) |
| Idiomas soportados | en, fr (traduccion fr a en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia OPUS-MT `tc-big`, una linea de modelos de traduccion neuronal basados en la arquitectura Marian transformer con encoder y decoder. La variante `tc-big` corresponde a un tamano ampliado respecto a los modelos OPUS-MT estandar, entrenada sobre corpus multilingues agregados del proyecto OPUS. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta ficha concreta no reside en el entrenamiento sino en la conversion a CTranslate2: el repositorio almacena dos conjuntos de pesos con precisiones distintas y permite elegir el tipo de computo en el momento de la carga. La carpeta `float16/` puede cargarse como cualquiera de los tipos float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 o int16 (este ultimo para CPU Intel), mientras que `int8_float16/` admite unicamente los tipos int8. Segun las mediciones del autor en una RTX 4070 Ti, la version float16 alcanza 109,6 frases por segundo en GPU con 1.017 MB de memoria, y la int8_float16 alcanza 96,2 frases por segundo con 1.049 MB.

## Capacidades

- Traduccion automatica de frances a ingles en modo text2text.
- Traduccion de texto plano sin capacidades de vision, audio ni multimodalidad.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al par fr-en declarado en la model card.
- Ejecucion en GPU CUDA y en CPU, con seleccion de precision en tiempo de carga.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede procesar articulos, manuales y guias en frances y devolver texto en ingles con una calidad medida de 62,21-62,35 chrF en wmt-fr-en, suficiente para documentacion interna y publicaciones de bajo riesgo editorial.
- Localizacion de interfaces y contenidos web: al ocupar solo 238 MB en int8_float16, puede desplegarse junto a otros servicios en una misma GPU de consumo para traducir cadenas de texto y contenidos dinamicos en tiempo real.
- Preprocesado de corpus para entrenamiento: se puede usar como paso previo para normalizar textos franceses a ingles antes de alimentar pipelines de analisis, clasificacion o indexacion, aprovechando su velocidad de 96-110 frases por segundo en GPU.
- Atencion al cliente multilingue: integrado en un sistema de mensajeria, traduce las consultas de usuarios francoparlantes al ingles para que un modelo mayor o un agente humano las procese, reduciendo la necesidad de personal bilingue.
- Traduccion por lotes en entornos sin GPU: la carpeta `float16/` admite carga en CPU (incluido int16 en CPU Intel), lo que permite procesar volumenes moderados de texto en servidores sin acelerador grafico.
- Moderacion de contenido: traduccion previa de comentarios y publicaciones en frances a ingles para aplicar clasificadores entrenados solo en ingles, con un coste de memoria inferior a 1,1 GB en GPU.
- Investigacion en traduccion automatica: como punto de partida cuantizado para comparar precisiones int8 frente a float16 en tareas de evaluacion, dado que el autor publica metricas chrF de ambas variantes.

## Benchmarks y rendimiento

| Metrica | float16 | int8_float16 |
|---|---|---|
| Calidad (wmt-fr-en, chrF) | 62,35 | 62,21 |
| Velocidad (GPU, frases/s) | 109,6 | 96,2 |
| Memoria del proceso (MB) | 1.017 | 1.049 |
| Tamano en disco (MB) | 467 | 238 |

Mediciones realizadas por el autor en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, con carga ligera; lotes mayores incrementan el consumo de memoria. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,1 GB de memoria de proceso en GPU con carga ligera, segun las mediciones del autor; lotes mayores requieren mas memoria.
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB de VRAM libre; el autor valido el modelo en una RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU NVIDIA moderna (GTX 10xx en adelante) gracias a su huella inferior a 1,1 GB.
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo), con soporte CUDA y CPU; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 109,6 frases/s en float16 y 96,2 frases/s en int8_float16 sobre RTX 4070 Ti con CTranslate2 y CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (wmt-fr-en chrF) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-tc-big-fr-en-CT2 (int8_float16) | no disponible | no disponible | 62,21 | cc-by-4.0 | CTranslate2, 238 MB |
| Helsinki-NLP/opus-mt-tc-big-fr-en | no disponible | no disponible | no disponible en la informacion | cc-by-4.0 | Transformers (pesos originales) |
| Helsinki-NLP/opus-mt-fr-en | no disponible | no disponible | no disponible en la informacion | cc-by-4.0 | Transformers (modelo estandar OPUS-MT) |

La comparativa se limita a variantes de la misma familia OPUS-MT, ya que no se dispone de datos de benchmarks de alternativas externas en la informacion proporcionada. La ventaja de esta ficha frente al modelo base es el formato CTranslate2 con doble precision y su menor huella en disco; la desventaja es que no se puede cargar directamente con la libreria Transformers sin conversion.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo entrenado sobre corpus OPUS, es previsible que herede sesgos de genero y dominio de los textos de entrenamiento, aunque no se cuantifican.
- Riesgo de alucinacion: en traduccion automatica el riesgo se manifiesta como omisiones, repeticiones o traducciones inventadas en segmentos ambiguos o fuera de dominio; no se han publicado tasas de error.
- Limitaciones de contexto o idioma: solo cubre el par fr-en; no se documenta la longitud maxima de contexto, por lo que textos muy largos deberan segmentarse.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; es obligatorio citar al autor y la licencia en productos derivados.
- Caveats para produccion: el modelo esta empaquetado para CTranslate2 y no para Transformers; la carpeta `int8_float16/` solo admite tipos int8, lo que limita la precision seleccionable; las metricas de velocidad y memoria provienen de una unica GPU (RTX 4070 Ti) y pueden variar en otro hardware; el repositorio tiene muy poca traccion (56 descargas, 0 likes), por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-tc-big-fr-en-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-fr-en
- Repositorio OPUS-MT (Helsinki-NLP): https://github.com/Helsinki-NLP/OPUS-MT
- CTranslate2: https://github.com/OpenNMT/CTranslate2
