# novetic/lens-v1

## Resumen

Novetic Lens V1 es una publicacion experimental de investigacion de Novetic, fechada en diciembre de 2026, que resuelve una tarea visual muy acotada: identificar la barra mas alta o mas baja de entre tres barras representadas en matrices de escala de grises de 32x32 pixeles. No es un modelo de lenguaje generalista ni un modelo multimodal de proposito general: es una red neuronal pequena entrenada sobre graficos sinteticos generados por el propio autor.

El modelo se distribuye en formato SafeTensors con licencia Apache 2.0 y se ejecuta localmente en CPU mediante un ejemplo en Python 3.12 incluido en el repositorio. Su relevancia es metodologica mas que de producto: sirve como referencia reproducible de un pipeline sintetico completo (generacion de datos, entrenamiento, evaluacion y comparacion contra una linea base trivial) y como banco de pruebas para tareas de percepcion de bajo nivel.

Los metadatos del Hub indican un total de 2307 parametros en los pesos y un tamano de repositorio de 0.0 GB, coherente con un modelo de juguete. No se publican datos de arquitectura, contexto, idiomas ni cuantizaciones en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red neuronal pequena; no se especifica si es MLP, CNN u otra) |
| Parametros totales | 2307 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada fija de 32x32 en escala de grises) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea visual, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (incluye SHA256SUMS para verificacion de integridad; omite estado del optimizador) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna: solo describe que se trata de una red neuronal pequena que consume matrices de 32x32 en escala de grises y responde a preguntas sobre cual de tres barras es la mas alta o la mas baja. No se especifican capas, funciones de activacion, normalizacion ni hiperparametros de entrenamiento.

Los datos de entrenamiento son sinteticos y generados por Novetic, pertenecientes a una unica familia de disenos de graficos y a un vocabulario limitado. No se indica el numero de ejemplos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO (poco probable en una tarea de clasificacion visual de este tipo). La evaluacion publicada se realizo sobre 500 graficos generados, con 1000 preguntas en total.

## Capacidades

- Clasificacion visual de bajo nivel: determinar la barra maxima o minima entre tres barras en imagenes de 32x32 en escala de grises.
- Respuesta a preguntas binarias o de seleccion sobre la escena (que barra es la mas alta, cual la mas baja).
- Inferencia local en CPU mediante el ejemplo incluido en el repositorio.
- Verificacion de integridad de pesos mediante SHA256SUMS.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, segun la informacion disponible.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Validacion de pipelines sinteticos de vision: el modelo permite comprobar de extremo a extremo un flujo de generacion de datos, entrenamiento y evaluacion con una tarea cuyo resultado es verificable de forma determinista.
- Linea base para investigacion en percepcion de graficos: sirve como referencia minima contra la que comparar modelos mayores en tareas de lectura de charts sinteticos.
- Docencia y formacion: ejemplo reproducible de un proyecto de machine learning completo, con descarga via CLI de Hugging Face, entorno virtual, requisitos y script de inferencia en CPU.
- Pruebas de integracion de SafeTensors: util para verificar cargadores, comprobaciones de hash y flujos de despliegue local con un artefacto de 2307 parametros.
- Evaluacion de robustez frente a ruido: al conocer la tarea exacta y disponer de un generador sintetico, se pueden construir experimentos controlados de degradacion de imagen (ruido, oclusion, cambios de contraste).
- Comparacion con heuristicas simples: la model card reporta una linea base de promedio por columna con 847 aciertos frente a 989 del modelo, lo que permite estudiar cuando una red pequena supera a una heuristica trivial en tareas visuales acotadas.

## Benchmarks y rendimiento

| Metrica | Novetic Lens V1 | Linea base (promedio por columna) |
|---|---|---|
| Respuestas correctas | 989 / 1000 | 847 / 1000 |
| Precision | 98.9 % | 84.7 % |
| Graficos evaluados | 500 | 500 |

Los resultados corresponden a la evaluacion limitada descrita por el autor (una unica familia de disenos sinteticos y vocabulario reducido). No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada: practicamente nula; con 2307 parametros el artefacto ocupa unos pocos kilobytes en precision estandar.
- GPU recomendadas: no requiere GPU; el ejemplo oficial se ejecuta en CPU.
- Compatibilidad con GPU de consumo: si, en cualquier GPU o incluso sin ella.
- Opciones de despliegue: el repositorio incluye un script `example.py` con Python 3.12 y un `requirements.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificacion de barras en imagenes sinteticas de 32x32). La unica referencia de comparacion publicada es la linea base heuristica de promedio por columna incluida en la propia model card.

## Limitaciones y advertencias

- Entrenado sobre una unica familia de disenos sinteticos y un vocabulario limitado; no hay evidencia de generalizacion a graficos reales, otros estilos ni otras resoluciones.
- Los resultados publicados (989/1000) proceden de una evaluacion reducida y generada por el propio autor; se requiere validacion independiente antes de cualquier despliegue.
- El autor advierte explicitamente de que se trata de un snapshot de investigacion experimental y que hace falta mas testeo independiente.
- No hay informacion sobre sesgos, aunque al operar sobre datos sinteticos el riesgo principal es el sesgo de dominio (overfitting al generador).
- Riesgo de alucinacion no aplicable en el sentido de generacion de texto, pero si existe riesgo de respuestas erroneas confiadas fuera de la distribucion de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero obliga a conservar los avisos de copyright y licencia del proyecto original.
- No se documentan limitaciones de idioma porque la tarea no implica lenguaje natural.
- El modelo no debe interpretarse como un sistema de lectura de graficos de proposito general.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/novetic/lens-v1
- Descarga via CLI: `hf download novetic/lens-v1 --local-dir lens-v1`
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos.
