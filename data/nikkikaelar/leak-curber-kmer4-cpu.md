# nikkikaelar/leak-curber-kmer4-cpu

## Resumen

Leak-CURBER k-mer 4 CPU es un clasificador lineal de secuencias de proteinas que predice un numero EC (Enzyme Commission) por proteina. Lo publica el usuario nikkikaelar bajo la etiqueta de investigacion ANTIMEME RESEARCH / 001, como envio independiente al contrato del evaluador Leak-CURBER, disenado para ejecutarse en CPU con restricciones estrictas (2 vCPU, 16 GB de RAM, 900 s, sin GPU ni red). El modelo no es una red neuronal profunda: es un clasificador lineal softmax sobre una representacion de 8.192 4-meros exactos de caracteres, con normalizacion TF sublineal y L2, y una cabeza de 4.614 clases EC.

Su relevancia no esta en el rendimiento absoluto, sino en el diagnostico que documenta: con particiones aleatorias obtiene 0.8267 de credito EC L4, pero cuando el conjunto de test se separa por componentes de homologia (identidad maxima >= 0.385 con cualquier proteina de entrenamiento) la puntuacion cae a 0.0386 ± 0.0039. El autor presenta esta caida como evidencia de que buena parte del rendimiento en particiones aleatorias de este tipo de tareas corresponde a recuperacion de homologia y no a aprendizaje de funcion. Aun asi, el modelo supera a una linea base de frecuencias (0.0015 ± 0.0025) en el regimen mas estricto, lo que indica que queda algo de senal util.

El repositorio ocupa 0,1 GB, con 56,9 MB de pesos en disco, y la inferencia procesa 11.367 entradas en 3,4 s usando 2 vCPU sin red. Se distribuye con licencia MIT y los datos de auditoria asociados estan en un dataset aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal softmax sobre representacion de 8.192 4-meros exactos de caracteres con TF sublineal y normalizacion L2; no es una red neuronal profunda ni un transformer |
| Parametros totales | 37.797.888 pesos mas sesgo |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica en el sentido habitual; una prediccion por secuencia completa de protein a |
| Tipos de cuantizacion | no disponible; los pesos se almacenan como tensores NumPy (56,9 MB en disco) sin cuantizacion aplicada |
| Idiomas soportados | en (segun la model card) |
| Licencia | MIT |
| Formato de pesos | tensores NumPy cargados con la libreria numpy; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

No hay red profunda. El modelo tokeniza la secuencia de aminoacidos en 4-meros exactos de caracteres (vocabulario de 8.192) y aplica una ponderacion TF sublineal seguida de normalizacion L2. Sobre esa representacion se entrena una cabeza lineal softmax con 4.614 clases EC, lo que da lugar a 8.192 x 4.614 = 37.797.888 pesos de matriz mas el vector de sesgo correspondiente. No hay capas de atencion, convoluciones ni representaciones contextuales: el modelo ignora por completo el orden de los 4-meros mas alla de la ventana local, y no puede distinguir secuencias con el mismo multiconjunto de 4-meros en orden distinto.

El entrenamiento se realizo sobre `starkAhmed43/leak-curber-enzyme-classification` (commit `4ff037c68457af5d69ecebdd73775d96d9aeb5bf`), archivo `data/train.parquet` con sha256 `36e95a32896dd5aa…`: 186.488 secuencias unicas de proteinas y 223.764 pares proteina-EC. Se entrenaron 20 epocas con batch 512 y tasa de aprendizaje 0.001, semilla 0. No se documentan RLHF, DPO ni ninguna otra tecnica de ajuste por preferencias, ni datos complementarios fuera de ese archivo. El autor mantiene como restriccion de diseno que el vocabulario de salida queda acotado a las 4.614 clases EC vistas en entrenamiento, por lo que el modelo no puede emitir una EC nueva.

## Capacidades

- Prediccion de un numero EC (clasificacion de funcion enzimatica) a partir de la secuencia de aminoacidos de una proteina.
- Clasificacion multiclase sobre 4.614 clases EC de L4 mediante softmax; la puntuacion del reto usa unicamente la primera prediccion.
- Procesado por lotes de hasta 11.367 secuencias en 3,4 s en 2 vCPU, sin GPU y sin red.
- Salida en JSONL, una linea por secuencia unica, compatible con el contrato del evaluador Leak-CURBER.
- Ejecucion reproducible en contenedor Docker linux/amd64 con compilacion en 37 s y ejecucion con `--network none`, `--cpus 2`, `--memory 16g`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multicapa ni comportamiento de agente.
- No dispone de modo de vision ni de audio.
- Capacidad multilingue limitada a ingles (en).
- Capacidad especial: interpretabilidad por construccion, ya que el peso de cada 4-mero hacia cada clase EC es directamente inspeccionable y el modelo es un baseline de audiotoria de fuga de datos en benchmarks de proteomica.

## Casos de uso

- Deteccion de fuga de homologia en benchmarks de prediccion enzimatica: sirve como linea base barata para comparar la caida de rendimiento entre particiones aleatorias y particiones separadas por homologia; en este modelo la caida es de 0.8267 a 0.0386, lo que permite cuantificar cuanto del resultado de un benchmark se explica por identidad de secuencia y no por aprendizaje funcional.
- Evaluacion de contratos de inferencia en CPU sin red: el modelo se ejecuta dentro de las restricciones del evaluador (2 vCPU, 16 GB RAM, 900 s) y puede usarse para validar canalizaciones de evaluacion antes de lanzar modelos mas pesados, como ESM-2 650M + MLP.
- Clasificacion masiva de secuencias con presupuesto de computo minimo: en entornos sin GPU y sin acceso a red, 3,4 s para 11.367 entradas lo hace viable para tamizados iniciales de tablas de proteinas donde solo se necesita una senal gruesa de funcion.
- Baseline reproducible para trabajos de metodos: dado que la representacion (8.192 4-meros, TF sublineal, L2) y la cabeza lineal estan completamente especificadas, cualquier investigador puede reconstruir el modelo y usarlo como suelo de referencia frente a embeddings contextuales.
- Estudio de sensibilidad a la identidad de entrenamiento: el autor reporta puntuaciones en tres regimenes (aleatorio 0.8267, separado 0.70 con 0.5835, separado 0.385 con 0.0386), y el modelo permite trazar curvas de rendimiento frente al umbral de identidad maxima con secuencias de entrenamiento usando el dataset de auditoria `nikkikaelar/leak-curber-homology-audit`.
- Auditoria de datasets de proteinas: el clasificador permite detectar secuencias con funcion asignada de forma ambigua o fuera del vocabulario de 4.614 clases al revisar la distribucion de probabilidades del softmax sobre un lote.
- Reproduccion verificable de experimentos: el codigo, los tests y el informe se publican en `outerheaven199X/leak-curber-independent`, con shas de datos y semilla, lo que permite reproducir la puntuacion en canalizaciones de investigacion independientes.

## Benchmarks y rendimiento

El autor reporta credito EC L4 fraccional, media ± desviacion estandar entre 3 pliegues. La columna "separado 0.385" retiene componentes de homologia completos, de modo que ninguna proteina de test comparte >= 0.385 de identidad con ninguna proteina de entrenamiento; 37.298 proteinas de test por pliegue.

| Modelo | Particion aleatoria | Separado 0.70 | Separado 0.385 |
|---|---|---|---|
| Linea base de frecuencias | 0.0102 ± 0.0008 | 0.0065 ± 0.0019 | 0.0015 ± 0.0025 |
| 4-mer lineal (este modelo) | 0.8267 ± 0.0017 | 0.5835 ± 0.0201 | 0.0386 ± 0.0039 |
| ESM-2 650M + MLP (solo investigacion) | 0.9086 ± 0.0015 | 0.8519 ± 0.0076 | 0.2738 ± 0.0250 |

Datos de eficiencia del autor:

| Metrica | Valor |
|---|---|
| Compilacion de imagen | 37 s, linux/amd64 (presupuesto 1.800 s) |
| Inferencia | 3,4 s para 11.367 entradas, 2 vCPU, sin red (presupuesto 900 s) |
| Salida | 542.161 bytes, una linea por secuencia unica |
| Pesos en disco | 56,9 MB |
| Comprobacion entre versiones | 11.367 entradas de validacion del reto con EC L4 0.3109, pero todas esas secuencias tambien aparecen en la version etiquetada del articulo, por lo que sus etiquetas son derivables publicamente |

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia enteramente en CPU. Uso de memoria especificado por el contrato del evaluador: 16 GB de RAM, con margen amplio dado que los pesos ocupan 56,9 MB.
- CPU: minimo 2 vCPU para cumplir el tiempo de 3,4 s en 11.367 entradas; el presupuesto del contrato es 900 s, por lo que el margen es de mas de dos ordenes de magnitud.
- GPU recomendadas: no aplica; no hay implementacion para acelerador.
- Cabe en cualquier portatil o incluso en un telefono moderno, dado que no necesita GPU y el almacenamiento de pesos es inferior a 60 MB.
- Opciones de despliegue: script Python `predict.py` con NumPy o imagen Docker linux/amd64 construida con `docker build --platform linux/amd64 -t ec-model .`; el autor indica ejecucion con `--user 1000:1000 --network none --cpus 2 --memory 16g`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 3,4 s para 11.367 entradas en 2 vCPU, aproximadamente 3.340 entradas por segundo.

## Comparativa con modelos similares

| Aspecto | 4-mer lineal (este modelo) | ESM-2 650M + MLP | Linea base de frecuencias |
|---|---|---|---|
| Parametros | 37.797.888 | aproximadamente 650 M | no aplica |
| Representacion | 8.192 4-meros, TF sublineal, L2 | embeddings contextuales ESM-2 | frecuencias globales |
| Contexto | no aplica | basado en transformer | no aplica |
| EC L4, particion aleatoria | 0.8267 ± 0.0017 | 0.9086 ± 0.0015 | 0.0102 ± 0.0008 |
| EC L4, separado 0.385 | 0.0386 ± 0.0039 | 0.2738 ± 0.0250 | 0.0015 ± 0.0025 |
| Licencia | MIT | segun distribucion de ESM-2 | no disponible |
| Disponibilidad | repo de 0,1 GB, CPU | solo investigacion segun la model card | linea base trivial |

Comparativa adicional: no se han documentado en la informacion disponible otros modelos comparables especificos para esta tarea con particiones separadas por homologia.

## Limitaciones y advertencias

- No es un predictor de homologos remotos: con 0,0386 de EC L4 queda muy por debajo de los 0,2738 que alcanzan los embeddings de ESM-2 bajo la misma separacion, y el propio autor lo senala como no siendo el hallazgo de investigacion.
- No tiene posicion en la clasificacion del reto: el reto se cerro el 2026-11-07, doce dias antes de esta publicacion, y no se envio ninguna puntuacion.
- No es una metrica privada retenida: la comprobacion entre versiones puntua 11.367 entradas de validacion del reto con 0,3109 de EC L4, pero todas esas secuencias aparecen tambien en la version etiquetada del articulo, de modo que las etiquetas son derivable publicamente y el numero no debe tratarse como evidencia independiente.
- Vocabulario acotado: no puede emitir una EC ausente de las 4.614 clases de entrenamiento.
- El modelo ignora el orden global de la secuencia salvo dentro de la ventana de 4 caracteres; dos proteinas con identico multiconjunto de 4-meros reciben la misma prediccion.
- Riesgo de sobreajuste a la distribucion de entrenamiento: la caida de 0,8267 a 0,0386 al separar componentes de homologia indica que el comportamiento fuera de la distribucion es practicamente nulo.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; al depender de frecuencias de 4-meros hereda la composicion aminoacidica del dataset `starkAhmed43/leak-curber-enzyme-classification`.
- Restricciones de licencia: el codigo y los pesos son MIT, pero el dataset de entrenamiento no se redistribuye y la version del articulo tiene terminos CC BY-NC-SA, que se aplican a esos datos y no a este codigo; los derechos de autor originales se conservan en `NOTICE`. Es un lanzamiento independiente y no un componente oficial del benchmark; debe citarse a los autores de Leak-CURBER.
- Caveat de produccion: solo idioma ingles segun la model card, aunque la tarea (secuencias de proteinas) no es una tarea linguistica; el valor del campo de idioma es informativo y no limita el uso cientifico.
- Inferencia determinista sin cuantizacion: no hay variantes cuantizadas, de modo que el consumo de almacenamiento es fijo en 56,9 MB para los pesos y el total del repo es de 0,1 GB, principalmente por datos y figuras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikkikaelar/leak-curber-kmer4-cpu
- Dataset de auditoria de homologia: https://huggingface.co/datasets/nikkikaelar/leak-curber-homology-audit
- DOI del dataset de auditoria: 10.57967/hf/11715 (revision `57b3609`)
- Codigo, tests y informe: https://github.com/outerheaven199X/leak-curber-independent
- Benchmark Leak-CURBER (upstream): https://github.com/bisect-group/Leak-CURBER
- Dataset de clasificacion enzimatica: starkAhmed43/leak-curber-enzyme-classification (commit `4ff037c68457af5d69ecebdd73775d96d9aeb5bf`)
