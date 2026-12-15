# Urdatorn/oga-macronizer-char-code

## Resumen

`Urdatorn/oga-macronizer-char-code` es el repositorio de codigo de entrenamiento, busqueda de hiperparametros y evaluacion del macronizador de griego antiguo a nivel de caracter desarrollado por Urdatorn (Thörn Cleland y Cullhed) para la version revisada del articulo *Automatic Annotation of Ancient Greek Vowel Length*. No es un modelo de lenguaje generativo, sino un sistema de etiquetado secuencial que predice la cantidad vocalica (marcas de macron y breve) sobre texto en griego antiguo (codigo de idioma `grc`).

El repositorio contiene el codigo fuente (`model.py`, `tokenizer.py`, `train.py`, `hpo.py`, `predict.py`, scripts de Slurm, analisis de errores) y los registros de las ejecuciones que produjeron los checkpoints publicados como `Urdatorn/Makron-seed1`, `-seed2` y `-seed3`. El tamano del repositorio es de 0,1 GB y la licencia es GPL-3.0.

Su relevancia actual radica en que documenta de forma reproducible el pipeline completo: datos plateados descontaminados, seleccion de modelo sobre validacion anotada en oro, busqueda Optuna de hiperparametros y evaluacion con el scorer oficial del benchmark Norma, con resultados de precision mixta del 93,1 % y precision en vocales largas del 70,8 % en la media de tres semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de etiquetado a nivel de caracter (char-level); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Griego antiguo (`grc`) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (tag del repositorio); el repositorio contiene principalmente codigo |

## Arquitectura y entrenamiento

El modelo opera a nivel de caracter con un tokenizador de "char-plane" (`tokenizer.py`, sin cambios respecto a la version original de `Ericu950/oga-macronizer-char`), lo que garantiza compatibilidad bidireccional de checkpoints con el modelo original. La tarea es predecir la cantidad vocalica sobre posiciones dicronas en silabas abiertas del griego antiguo, es decir, decidir si una vocal ambigua lleva macron o breve.

El entrenamiento usa el corpus plateado `Urdatorn/oga-macronized-no-norma` (revision `5d737f8`, regenerado con el grc-macronizer corregido en `a949b76`), del que se han eliminado todas las frases que solapan con el benchmark. La seleccion de modelo se realiza sobre la validacion de Norma, anotada en oro, y el split de test solo se emplea en la evaluacion final. Se ejecuto una busqueda Optuna sobre tasa de aprendizaje y weight decay (24 trials iniciales, 12 trials en la busqueda solo de learning rate), fijando finalmente lr 2,23e-3, weight decay 0,17 y dropout 0, con 30 epocas de entrenamiento para las semillas 1 a 3.

## Capacidades

- Prediccion de cantidad vocalica (macronizacion) en texto de griego antiguo a nivel de caracter.
- Etiquetado de posiciones dicronas en silabas abiertas, con salida por posicion para analisis de errores.
- Inferencia por lotes mediante la clase `MacronPredictor` (`predict.py`).
- Evaluacion integrada contra el scorer oficial de Norma (`evaluate.py`), con metricas por etiqueta (precision, recall, F1, cobertura) y precision balanceada.
- Compatibilidad con el backend `stoicheia` para comparar con Stoicheia-macronizer.
- Soporte de seleccion de checkpoint sobre validacion en oro y parada temprana.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Anotacion automatica de corpus de griego antiguo: el modelo marca automaticamente la cantidad vocalica en ediciones digitales, reduciendo el trabajo manual de filologos sobre miles de lineas de texto.
- Creacion de datos de entrenamiento para modelos mayores: las predicciones del macronizador pueden usarse para generar corpus etiquetados que alimenten modelos de lenguaje especializados en griego antiguo.
- Analisis metrico y prosodico: la salida por posicion permite estudiar patrones de cantidad vocalica en autores y generos concretos.
- Evaluacion reproducible de sistemas de macronizacion: el pipeline con el scorer de Norma permite comparar nuevos modelos contra la linea base con las mismas metricas de la Tabla 1 del articulo.
- Integracion en pipelines de humanidades digitales: el script `predict.py` puede ejecutarse por lotes sobre colecciones completas de textos griegos en un flujo automatizado.
- Investigacion en etiquetado secuencial de bajo recurso: el codigo sirve como referencia para tareas de etiquetado a nivel de caracter con datos plateados y validacion en oro.
- Comparativa de enfoques: el script `rule_based.py` permite contrastar el macronizador basado en reglas con el modelo neuronal usando el mismo scorer.

## Benchmarks y rendimiento

Resultados en el test de Norma (precision mixta / precision en vocal larga; validacion = precision mixta), segun la model card:

| Semilla | `runs/final` (`880b94a`) | `runs/final-v2` (`5d737f8`) | Validacion v2 |
|---|---:|---:|---:|
| 1 | 91,8 / 66,3 | 93,7 / 73,7 | 94,48 |
| 2 | 91,3 / 60,4 | 92,9 / 70,6 | 94,36 |
| 3 | 90,8 / 58,8 | 92,8 / 68,1 | 94,24 |
| Media | 91,3 / 61,8 | 93,1 / 70,8 | no disponible |

El test contiene 1.916 posiciones evaluadas (dicronas en silabas abiertas con anotacion en oro); la validacion contiene 2.498 posiciones. La metrica "mixed" es micro-promediada: recall = precision, precision = correctas / posiciones marcadas, F1 como media armonica.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamano del modelo no se indica; el repo completo ocupa 0,1 GB, lo que sugiere un modelo pequeno que cabe holgadamente en cualquier GPU consumer).
- GPU recomendadas: no disponibles; los scripts de Slurm estan pensados para nodos Arrhenius GH200, pero la inferencia deberia funcionar en CPU o en GPU consumer.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio, aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: inferencia via `predict.py` (PyTorch); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `Urdatorn/oga-macronizer-char-code` | Codigo + checkpoints Makron-seed1/2/3 | no disponible | no disponible | 93,1 / 70,8 en test Norma (media) | GPL-3.0 |
| `Ericu950/oga-macronizer-char` | Macronizador char-level original | no disponible | no disponible | no disponible | no disponible |
| `Stoicheia-macronizer` | Macronizador alternativo | no disponible | no disponible | no disponible | no disponible |
| `grc-macronizer` (basado en reglas) | Sistema de reglas | no aplica | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Es un repositorio de codigo, no un modelo listo para usar: los pesos publicados son los checkpoints `Makron-seed1/2/3`, no este repositorio.
- Solo cubre griego antiguo (`grc`); no es multilingue ni generativo.
- La precision en vocales largas (70,8 % de media) es notablemente inferior a la precision mixta (93,1 %), lo que limita su uso en contextos donde la distincion de cantidad larga sea critica.
- Las posiciones sin marcar cuentan como incorrectas en la metrica de precision; la metrica "defaults-to-short" trata las no marcadas como breves, lo que puede inflar resultados segun la convencion.
- La evaluacion en test usa 1.916 posiciones y en validacion 2.498, con definiciones de apertura de silaba distintas entre splits (test con lineas de silabificacion, validacion sin ellas).
- Licencia GPL-3.0: impone obligaciones de copyleft que pueden afectar a su integracion en productos propietarios.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede producir etiquetados erroneos en vocabulario o construcciones poco representadas en el corpus plateado.
- Los datos de entrenamiento son plateados (generados automaticamente), por lo que pueden propagar sesgos del grc-macronizer original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Urdatorn/oga-macronizer-char-code
- DOI: https://doi.org/10.57967/hf/11855
- Checkpoints: https://huggingface.co/Urdatorn/Makron-seed1, https://huggingface.co/Urdatorn/Makron-seed2, https://huggingface.co/Urdatorn/Makron-seed3
- Modelo original: https://huggingface.co/Ericu950/oga-macronizer-char
- Dataset de entrenamiento: https://huggingface.co/datasets/Urdatorn/oga-macronized-no-norma
- Benchmark Norma: https://huggingface.co/datasets/Urdatorn/norma
- Codigo original: https://github.com/Urdatorn/grc-macronizer/tree/oga-macronization-improvements/macron_model
