# novetic/trace-d1

## Resumen

Novetic Trace d1 es una red neuronal de muy pequeno tamano publicada por Novetic como release de investigacion 1.0 bajo licencia Apache 2.0. No es un modelo de lenguaje: es un clasificador binario que predice la clase de un billete a partir de cuatro estadisticos de una transformada wavelet (varianza, asimetria, curtosis y entropia), en ese orden. El modelo no procesa imagenes ni fotografias; recibe exclusivamente esos cuatro valores numericos.

La arquitectura es un perceptron multicapa con dos capas ocultas de 32 y 16 unidades, entrenado sobre 1.011 filas del dataset Banknote Authentication de UCI tras eliminar duplicados y aplicar una particion estratificada 75/25 con semilla 42. El modelo acierta 337 de 337 ejemplos de validacion cruzada en el split, aunque con ruido gaussiano simulado al 20% de la desviacion tipica de cada caracteristica la precision baja a 329/337, y al 40% cae a 307/337.

Su relevancia es acotada: sirve como referencia reproducible de un benchmark de cuatro caracteristicas y como ejemplo de empaquetado de pesos en SafeTensors con inferencia local sin dependencias de Transformers, no como herramienta para decisiones financieras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) con dos capas ocultas de 32 y 16 unidades |
| Parametros totales | 713 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija de 4 caracteristicas numericas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numerico, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors); no compatible con pipelines estandar de Transformers |

## Arquitectura y entrenamiento

El modelo es una red neuronal pequena que recibe cuatro estadisticos wavelet (varianza, asimetria, curtosis y entropia) y devuelve una puntuacion de clase 1 sin calibrar; el umbral de prueba recomendado es 0,5. Las dos capas ocultas tienen 32 y 16 unidades. El cargador lee SafeTensors de forma local mediante `model.py`; una pipeline estandar de Transformers no puede cargar esta arquitectura.

El entrenamiento se realizo sobre 1.011 filas del dataset Banknote Authentication de UCI (Volker Lohweg, CC BY 4.0), tras eliminar filas duplicadas y aplicar una particion estratificada 75/25 con semilla 42. El modelo clasifico correctamente 185 filas de clase 0 y 152 de clase 1 (337/337). Como referencia, la regresion logistica obtuvo 335/337. Los datos provienen de una unica fuente y pueden aparecer escaneos relacionados a ambos lados del split. La evaluacion con ruido gaussiano independiente al 20% de la desviacion tipica de cada caracteristica (NumPy `default_rng(17)`) redujo la precision a 329/337, y al 40% a 307/337. No se documento validacion con escaneres independientes.

## Capacidades

- Clasificacion binaria de un vector de cuatro caracteristicas numericas (varianza, asimetria, curtosis, entropia) en clase 0 o clase 1.
- Salida como puntuacion de clase 1 sin calibrar; umbral de decision recomendado de 0,5.
- Inferencia local sin servicio alojado ni clave de API, leyendo pesos SafeTensors con `model.py`.
- Reproduccion del experimento completo desde el archivo original de UCI mediante `python model.py path/to/archive.zip`.
- Evaluacion adicional con perturbaciones gaussianas mediante `python evaluate.py path/to/dataset.zip`.
- No soporta imagenes, texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Reproduccion de un benchmark academico de cuatro caracteristicas: ejecutar `model.py` sobre el archivo de UCI para verificar el split 75/25 con semilla 42 y las cifras 337/337, 329/337 y 307/337 en un entorno controlado con dos hilos OpenMP y OpenBLAS.
- Prueba de robustez frente a ruido: aplicar perturbaciones gaussianas al 20% y 40% de la desviacion tipica de cada caracteristica con `default_rng(17)` para medir la degradacion de la precision y comparar con la regresion logistica de referencia (335/337).
- Docencia de empaquetado de modelos: usar el repositorio como ejemplo minimo de red neuronal con pesos en SafeTensors y cargador propio, sin depender de Transformers.
- Integracion en pipelines de investigacion como clasificador de referencia: servir de linea base para comparar clasificadores mas complejos sobre el mismo conjunto de cuatro estadisticos wavelet.
- Validacion de infraestructura de inferencia local: comprobar que un entorno Python 3.12 aislado con las dependencias fijadas de `requirements.txt` reproduce las predicciones de referencia.
- Estudio de calibracion de umbrales: analizar el comportamiento de la puntuacion sin calibrar alrededor del umbral 0,5 en el conjunto de validacion.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision en split 75/25 (337 ejemplos) | 337/337 |
| Precision con ruido gaussiano al 20% de la desviacion tipica | 329/337 |
| Precision con ruido gaussiano al 40% de la desviacion tipica | 307/337 |
| Regresion logistica de referencia | 335/337 |
| Filas de entrenamiento | 1.011 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el repositorio ocupa 0,0 GB y el modelo tiene 713 parametros, por lo que cabe en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU es suficiente.
- Cabe en GPU de consumo: si, aunque no es necesario; el cuello de botella es la carga de Python y las dependencias, no el calculo.
- Opciones de despliegue: inferencia local con Python 3.12 y `model.py` leyendo SafeTensors; no es compatible con vLLM, llama.cpp, Ollama ni TGI, y una pipeline estandar de Transformers no puede cargarlo.
- Latencia y throughput: no disponibles; para reproducir la configuracion de referencia se recomienda usar dos hilos de OpenMP y OpenBLAS.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Novetic Trace d1 | MLP (4 caracteristicas) | 713 | No aplica | 337/337; 329/337 con ruido al 20%; 307/337 al 40% | Apache 2.0 | Hugging Face |
| Regresion logistica (referencia del autor) | Modelo lineal | No disponible | No aplica | 335/337 | No disponible | Referencia interna del model card |
| Modelos de vision para clasificacion de billetes | CNN / ViT | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos publicados de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo recibe numeros, no imagenes: no puede procesar una fotografia ni verificar moneda.
- No debe usarse para aceptar o rechazar divisas ni para decisiones financieras; el archivo de origen no documenta un mapeo fiable a acciones de negocio.
- Las salidas son puntuaciones de clase 1 sin calibrar; el umbral 0,5 es solo una recomendacion de prueba.
- Los datos provienen de una unica fuente y pueden aparecer escaneos relacionados en ambos lados del split, lo que puede inflar la precision reportada.
- Falta validacion con escaneres independientes; el ruido gaussiano simulado no reproduce un escaner real.
- La precision cae de 337/337 a 307/337 con perturbaciones al 40% de la desviacion tipica, lo que indica sensibilidad al ruido en las caracteristicas.
- Los resultados numericos pueden variar entre plataformas.
- La licencia Apache 2.0 cubre codigo y pesos de Novetic; el dataset original de UCI mantiene su propia licencia CC BY 4.0 y no se incluye en el repositorio.
- No hay informacion sobre sesgos, idiomas ni cuantizacion porque el modelo no opera sobre texto ni imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/novetic/trace-d1
- Archivos y versiones: https://huggingface.co/novetic/trace-d1/tree/main
- Notas de release: https://huggingface.co/novetic/trace-d1/blob/main/RELEASE_NOTES.md
- Dataset original (UCI Banknote Authentication): https://archive.ics.uci.edu/static/public/267/banknote+authentication.zip
- DOI del dataset: https://doi.org/10.24432/C55P57
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
