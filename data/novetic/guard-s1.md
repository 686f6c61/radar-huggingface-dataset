# novetic/guard-s1

## Resumen

Novetic Guard s1 es un clasificador binario de spam para mensajes SMS cortos en ingles, desarrollado por Novetic y publicado como release de investigacion 1.0. No es una red neuronal: se trata de una maquina de vectores soporte (SVM) lineal que puntua texto mediante secuencias de caracteres y palabras hasheadas. Los margenes positivos indican sospecha de spam, y el autor advierte explicitamente de que un margen no es una probabilidad.

El modelo se entrena sobre el archivo UCI SMS Spam Collection (4.191 mensajes de entrenamiento, con un 25% de grupos reservados mediante GroupShuffleSplit y semilla 42). En la evaluacion original detecta 180 de 199 mensajes spam y marca por error 3 de 1.184 mensajes legitimos, con precision del 98,36%, recall del 90,45% y F1 del 94,24%. Un baseline de naive Bayes multinomial obtiene un F1 del 76,40%.

Su relevancia es acotada: es un ejemplo de modelo minimo, reproducible y de licencia Apache 2.0, con pesos compactos (271.958 bytes en SafeTensors frente a 4.194.456 bytes del vector original), pero con un alcance deliberadamente restringido. Los propios autores indican que no detecta de forma fiable estafas modernas y que no sirve para asegurar un sistema de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SVM lineal sobre caracteristicas hasheadas de caracteres y palabras |
| Parametros totales | 90.579 (metadatos del Hub); vector denso reconstruido de 50.470 coeficientes mas intercepto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (puntuacion de mensajes SMS cortos; sin ventana declarada) |
| Tipos de cuantizacion | no disponible; pesos almacenados en float16 con indices int32 para los 45.289 valores no nulos, reconstruidos a float64 en inferencia |
| Idiomas soportados | ingles (unico idioma evaluado; otros idiomas fuera del alcance declarado) |
| Licencia | Apache 2.0 (codigo y pesos); el dataset UCI original mantiene CC BY 4.0 |
| Formato de pesos | SafeTensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo es una SVM lineal que transforma cada mensaje en un vector disperso mediante hashing de secuencias de caracteres y de palabras. La salida es un margen continuo: los valores positivos senalan spam candidato para revision. No emplea atencion, capas transformer ni decodificacion autoregresiva, y no es compatible con un pipeline estandar de Transformers; requiere el `model.py` incluido en el repositorio.

El entrenamiento usa el UCI SMS Spam Collection de Tiago Almeida y Jos Hidalgo. Antes de dividir, los mensajes se normalizan (se pliegan mayusculas, se sustituyen secuencias de digitos y se eliminan puntuacion y espacios) para agrupar plantillas identicas. GroupShuffleSplit reserva el 25% de los grupos con semilla 42, dejando 4.191 mensajes de entrenamiento. La version compacta deriva de Guard v1 (SHA-256 `0c1e99e788eaaf13859892bf9d842ed37f21ac5fd7c3fb2b198a817825b26eff`): el vector original se redondea de float64 a float16 y se almacenan solo los 45.289 valores no nulos con indices int32, manteniendo el intercepto. Al restaurar el vector cambian 50.470 coeficientes con diferencia absoluta maxima de 0,00034118 y distancia L2 de 0,00289881. Las 1.383 decisiones sobre el split reservado coinciden con el modelo original, con un cambio maximo de puntuacion de 0,00022548. No se han demostrado mejoras de velocidad ni de memoria.

## Capacidades

- Clasificacion binaria de mensajes SMS cortos en ingles: devuelve un margen donde los valores positivos indican spam sospechoso.
- Deteccion de plantillas de spam clasicas del corpus UCI (premios, premios en efectivo, llamadas para reclamar).
- Puntuacion por lotes de listas de mensajes mediante la funcion `predict` del script local.
- Ejecucion completamente local sin servicio alojado ni clave de API.
- Reproduccion del experimento desde el archivo UCI original con verificacion de huella del archivo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No es multilingue: solo se ha evaluado en ingles.

## Casos de uso

- Filtrado previo de bandeja de entrada en un entorno de investigacion: puntuar lotes de SMS y enviar a revision humana los que superen un umbral de margen positivo, aprovechando la precision del 98,36% para reducir falsos positivos en la cola de revision.
- Etiquetado asistido de corpus: usar el margen como senal debil para preanotar mensajes spam en un conjunto de datos propio antes de la revision manual.
- Baseline reproducible en articulos y pruebas: servir como referencia ligera (F1 94,24% frente al 76,40% de naive Bayes) para comparar clasificadores de spam en SMS.
- Docencia y formacion en machine learning: ejemplo completo y autocontenido de pipeline con normalizacion, agrupacion por plantillas, GroupShuffleSplit y evaluacion con precision, recall y F1.
- Pruebas de integracion de carga de SafeTensors en entornos sin Transformers: validar un cargador propio que reconstruye un vector denso float64 desde pesos dispersos.
- Auditoria de robustez: ejecutar el conjunto de estres de diez ejemplos escritos a mano y la variante sin puntuacion para medir la degradacion del modelo antes de considerarlo en produccion.

## Benchmarks y rendimiento

| Metrica | Guard s1 | Baseline naive Bayes multinomial |
|---|---|---|
| Precision | 98,36% | no disponible |
| Recall | 90,45% | no disponible |
| F1 | 94,24% | 76,40% |
| Verdaderos positivos (spam) | 180 de 199 | no disponible |
| Falsos positivos (legitimos) | 3 de 1.184 | no disponible |

Evaluaciones adicionales publicadas por el autor:

| Prueba | Resultado |
|---|---|
| Test original sin puntuacion | 179 verdaderos positivos y 4 falsos positivos |
| Conjunto de estres manual (10 spam, 10 benignos) | 5 de 10 spam detectados; 0 de 10 benignos marcados |
| Equivalencia con Guard v1 en el split reservado | 1.383 de 1.383 decisiones coincidentes; cambio maximo de puntuacion 0,00022548 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (271.958 bytes en disco); el vector denso float64 reconstruido ocupa aproximadamente 400 KB. El consumo real lo domina el interprete de Python.
- GPU recomendadas: no se requiere GPU; la inferencia es viable en CPU.
- Cabe en cualquier GPU consumer y en equipos sin GPU.
- Opciones de despliegue: ejecucion local con Python 3.12 en entorno aislado, dependencias fijadas en `requirements.txt` y carga mediante `model.py`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni pipelines estandar de Transformers.
- Latencia y throughput: no disponibles; el autor indica que no se han demostrado mejoras de velocidad. Para reproducir la configuracion de referencia se recomienda usar dos hilos de OpenMP y OpenBLAS.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Novetic Guard s1 | SVM lineal con hashing | 90.579 (metadatos); 50.470 coeficientes | no disponible | 94,24% | Apache 2.0 | Hugging Face, inferencia local |
| Naive Bayes multinomial (baseline del autor) | Modelo probabilistico | no disponible | no disponible | 76,40% | no disponible | no disponible |
| Guard v1 (version original) | SVM lineal | vector denso de 4.194.456 bytes | no disponible | equivalente en el split reservado | Apache 2.0 | referenciado por SHA-256 en la model card |

No se dispone de comparativas con clasificadores de spam neuronales o con modelos de lenguaje en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de estres manual detecta solo 5 de 10 ejemplos de spam: la generalizacion a estafas modernas es debil.
- Las plantillas antiguas de SMS y mensajes similares pueden inflar los resultados del benchmark original.
- Los margenes no son probabilidades; no deben interpretarse como confianza calibrada.
- El modelo no esta evaluado en idiomas distintos del ingles, ni frente a inyeccion de prompt, ni como mecanismo de seguridad.
- El autor recomienda mantener una persona en el bucle de revision y prohibe implicitamente el bloqueo automatico de mensajes y su uso como sistema de prevencion de estafas.
- El paquete incluye pesos hasheados y ningun mensaje en bruto, pero el hashing no garantiza privacidad.
- Los mensajes borderline pueden cambiar de etiqueta respecto a Guard v1; hay que usar el `model.py` y los pesos correspondientes de forma conjunta.
- Los resultados numericos pueden variar entre plataformas.
- Arquitectura no compatible con Transformers: requiere el codigo del repositorio y fijar las dependencias.
- Licencia Apache 2.0 para codigo y pesos; el dataset UCI subyacente mantiene CC BY 4.0 y no se incluye en el paquete.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB: la adopcion y el soporte de la comunidad son inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/novetic/guard-s1
- Archivos y versiones: https://huggingface.co/novetic/guard-s1/tree/main
- Notas de la release: https://huggingface.co/novetic/guard-s1/blob/main/RELEASE_NOTES.md
- Dataset UCI SMS Spam Collection (archivo): https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip
- Dataset UCI SMS Spam Collection (DOI): https://doi.org/10.24432/C5CC84
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
