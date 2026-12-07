# rakdaf08/gado-sentiment

## Resumen

GADO-sentiment es la tercera etapa del pipeline GADO (Guess language, Translate, Detect Opinion), un sistema de tres fases disenado para el analisis de sentimiento en lenguas regionales de Indonesia. El modelo es un fine-tuning de IndoBERT y NusaBERT sobre los conjuntos de datos NusaWrites y NusaX-senti, desarrollado por Raka Daffa Iftikhaar como proyecto final de la asignatura IF5153 Advanced Natural Language Processing en el Institut Teknologi Bandung (grupo 10).

El repositorio contiene los pesos de multiples variantes organizadas por rol: un modelo de tres clases para indonesio (macro-F1 de validacion 0,944), un modelo binario para indonesio (0,921) y un modelo multilingue binario para cinco lenguas regionales (0,819). La variante `multi5-nusabert` se entrena conjuntamente en javanes, sundanes, minangkabau, madures y batak toba, lo que permite puntuar directamente madures y batak toba cuando no existe modelo de traduccion disponible.

El modelo resuelve el problema del analisis de sentimiento en lenguas de bajos recursos, donde la mayoria de los sistemas comerciales no ofrecen cobertura. Es relevante por su enfoque de calibracion por temperatura en los modelos binarios y por documentar explicitamente sus modos de fallo (negacion y confusion con la clase neutra). Se trata de un trabajo de investigacion academica, no de una herramienta lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (IndoBERT / NusaBERT, fine-tuning) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con frases cortas) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision completa) |
| Idiomas soportados | indonesio (ind), javanes (jav), sundanes (sun), minangkabau (min), madures (mad), batak toba (bbc) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la familia BERT: IndoBERT para las variantes en indonesio y NusaBERT para las variantes multilingues y binarias. Se trata de un encoder transformer clasico con cabeza de clasificacion para sentimiento (tres etiquetas: negativo, neutro, positivo; o dos etiquetas en las variantes binarias). El repositorio incluye los pesos de los barridos de hiperparametros y arquitecturas que respaldan la seleccion final, de modo que la eleccion del modelo ganador por rol es reproducible.

El entrenamiento se realizo sobre NusaWrites y NusaX-senti. La variante `multi5-nusabert` se entreno conjuntamente en javanes, sundanes, minangkabau, madures y batak toba. Los modelos binarios incorporan calibracion por temperatura ajustada sobre un split de validacion, aplicada unicamente cuando reduce el ECE (error de calibracion esperado) de validacion. El modelo de tres clases usado en la demo no esta calibrado, porque su split de ajuste era demasiado pequeno para fijar una temperatura de forma segura. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador).

## Capacidades

- Clasificacion de sentimiento en tres clases (negativo, neutro, positivo) para texto en indonesio.
- Clasificacion binaria de sentimiento para indonesio (variante `cind-indobert`).
- Clasificacion binaria directa en cinco lenguas regionales: javanes, sundanes, minangkabau, madures y batak toba (variante `multi5-nusabert`).
- Puntuacion de confianza calibrada (probabilidad aproximada) en los modelos binarios.
- Puntuacion de confianza no calibrada en el modelo de tres clases (ordenacion, no probabilidad).
- Manejo de texto code-mixed (mezcla de idiomas), segun la motivacion del nombre gado-gado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No soporta vision ni audio.

## Casos de uso

- Analisis de opinion en redes sociales en indonesio: clasificar comentarios y publicaciones en negativo, neutro o positivo con el modelo de tres clases, aprovechando su macro-F1 de 0,91 en test.
- Monitorizacion de reputacion en lenguas regionales: puntuar directamente texto en javanes o sundanes con `multi5-nusabert` cuando no hay traduccion disponible, o enrutar por traduccion cuando exista modelo para esa lengua.
- Investigacion linguistica comparada: usar las variantes por rol para medir el rendimiento del sentimiento en lenguas de bajos recursos y reproducir los barridos de hiperparametros incluidos.
- Filtrado de resenas de productos en mercados regionales indonesios: aplicar el clasificador binario para separar opiniones positivas de negativas en catalogos con texto en minangkabau o madures.
- Etiquetado asistido de corpus: pre-anotar grandes volumenes de frases cortas para revision humana posterior, dado el bajo coste de inferencia de un encoder BERT.
- Docencia y proyectos academicos: servir como referencia reproducible de fine-tuning, calibracion por temperatura y seleccion de modelos por validacion.
- Deteccion de quejas en atencion al cliente: clasificar mensajes individuales en indonesio para priorizar casos negativos, aceptando la limitacion de frases cortas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Macro-F1 validacion, 3 clases indonesio (`nx-nusabert-ind-ep20-lr5e-05`) | 0,944 |
| Macro-F1 test, 3 clases indonesio | 0,91 |
| Macro-F1 validacion, binario indonesio (`cind-indobert`) | 0,921 |
| Macro-F1 validacion, binario regional (`multi5-nusabert`) | 0,819 |
| Macro-F1 pipeline, texto indonesio gold (techo) | 0,904 |
| Macro-F1 pipeline, traduccion automatica + sentimiento | 0,857 |
| Macro-F1 pipeline, puntuacion directa del texto regional | 0,841 |

La ruta por traduccion supera a la puntuacion directa en 1,5 puntos de media y en 4,1 puntos en sundanes. Para madures y batak toba no hay diferencia, ya que no existe modelo de traduccion y ambos casos recurren a la puntuacion directa.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; al tratarse de un encoder BERT, la inferencia cabe holgadamente en GPUs de consumo (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas; cualquier GPU con al menos 8 GB permitiria inferencia en precision completa de un encoder de este tipo.
- Cabe en GPU de consumo: previsiblemente si (gama RTX 30/40), aunque el autor no lo confirma.
- Opciones de despliegue: transformers (libreria declarada); el autor no documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos alternativos en la informacion disponible. Como referencia de categoria, el modelo se situa en la linea de clasificadores de sentimiento basados en IndoBERT y NusaBERT para indonesio y lenguas regionales, pero no se dispone de datos de terceros para una tabla comparativa fiable.

## Limitaciones y advertencias

- Solo se ha probado con frases cortas individuales; los parrafos no estan evaluados.
- La negacion y la confusion con la clase neutra son los modos de error dominantes.
- Seis de las doce lenguas que reconoce el pipeline GADO no tienen modelo de sentimiento; el pipeline lo indica en lugar de adivinar.
- El modelo de tres clases no esta calibrado: sus puntuaciones ordenan confianza pero no miden probabilidad.
- Es un trabajo de investigacion de curso, no una herramienta de produccion para decisiones con consecuencias.
- La licencia del modelo es Apache-2.0, pero NusaX (usado para los modelos de tres clases) es CC BY-SA 4.0, lo que puede condicionar la redistribucion derivada.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas en textos ambiguos o code-mixed.
- El repositorio tiene 0 descargas y 0 likes: no hay validacion de la comunidad ni mantenimiento confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rakdaf08/gado-sentiment
- Repositorio GitHub del pipeline GADO: https://github.com/rakdaf08/GADO
- Tabla de datos y referencias del proyecto: https://github.com/rakdaf08/GADO#data-and-references
- Dataset NusaWrites: https://huggingface.co/datasets/indonlp/nusawrites
- Dataset NusaX-senti: https://huggingface.co/datasets/indonlp/NusaX-senti
