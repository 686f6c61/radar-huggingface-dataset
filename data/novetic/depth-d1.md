# novetic/depth-d1

## Resumen

Novetic Depth D1 es un modelo de investigacion experimental publicado por Novetic en diciembre de 2026 bajo licencia Apache 2.0. Su tarea es la estimacion de profundidad relativa a partir de renders RGB sinteticos de 32x32 pixeles, es decir, un modelo de vision de muy baja resolucion orientado a un problema acotado de prediccion de profundidad monocular.

El modelo se distribuye en formato SafeTensors con un total de 23.617 parametros, lo que lo situa en la categoria de modelos minimos, aptos para ejecucion en CPU. La model card indica que el ejemplo de inferencia se ejecuta localmente en CPU con Python 3.12 y que el paquete incluye parametros de inferencia y sumas SHA256, omitiendo el estado del optimizador.

Su relevancia es limitada y de caracter exploratorio: se trata de un snapshot publico inicial de investigacion, con evaluacion reducida (40 escenas iniciales y 100 escenas adicionales) y sin validacion independiente. No esta pensado para despliegue en produccion ni para tareas de navegacion o control fisico, segun advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 23.617 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en SafeTensors; el ejemplo corre en CPU) |
| Idiomas soportados | no disponible (modelo de vision, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la documentacion disponible. La model card no especifica si se trata de una red convolucional, un transformer de vision u otra familia, ni detalla el numero de capas, dimensiones de las representaciones o mecanismo de atencion.

Respecto al entrenamiento, el autor indica que los datos son renders RGB sinteticos de 32x32 generados por Novetic ("Novetic synthetic training data") y que el objetivo es mapear esas imagenes a profundidad relativa. No se detalla el numero de tokens, el volumen del dataset, la composicion exacta ni si se emplearon tecnicas de ajuste como RLHF o DPO (poco habituales en un modelo de regresion de profundidad). Tampoco se mencionan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El paquete incluye sumas SHA256 para verificacion de integridad y omite el estado del optimizador, lo que sugiere que se publican unicamente los pesos de inferencia.

## Capacidades

- Estimacion de profundidad relativa monocular a partir de imagenes RGB de 32x32 pixeles.
- Generacion de mapas de profundidad sin unidades calibradas (distancias relativas, no metricas).
- Ejecucion en CPU mediante el ejemplo incluido en el repositorio.
- Verificacion de integridad de los pesos mediante SHA256SUMS.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues (es un modelo puramente visual).
- No dispone de modo de razonamiento (thinking), vision de alta resolucion, audio ni otras modalidades.

## Casos de uso

- Prototipado academico de estimacion de profundidad: el modelo sirve como linea base minima para comparar tecnicas de prediccion de profundidad relativa en escenas sinteticas de baja resolucion, gracias a su tamano reducido (23.617 parametros) y a su ejecucion en CPU.
- Validacion de pipelines de datos sinteticos: permite comprobar de extremo a extremo un flujo de generacion de renders 32x32, inferencia y evaluacion de error absoluto relativo medio, util antes de escalar a modelos mayores.
- Pruebas de integracion de SafeTensors y verificacion de integridad: el paquete incluye SHA256SUMS y un ejemplo ejecutable, por lo que es adecuado para validar procesos de descarga, verificacion y carga de pesos en entornos de investigacion.
- Docencia y formacion: su tamano minimo y su dependencia exclusiva de CPU lo hacen util para explicar conceptos de regresion visual, metricas de error relativo y evaluacion en condiciones de iluminacion variable.
- Estudio de robustez ante condiciones de iluminacion: la model card reporta un empeoramiento del error de 0.313 a 0.803 en iluminacion tenue, lo que permite usar el modelo como caso de estudio de degradacion bajo cambios de dominio.
- Comparacion con predictores constantes: el autor reporta 0.2461 frente a 0.5529 de un predictor constante en 40 escenas, por lo que el modelo puede emplearse como referencia en experimentos que midan la ganancia frente a lineas base triviales.

## Benchmarks y rendimiento

Los unicos datos de evaluacion disponibles provienen de la model card del autor:

| Evaluacion | Metrica | Resultado |
|---|---|---|
| 40 escenas sinteticas (run original) | Error absoluto relativo medio | 0.2461 |
| Predictor constante (referencia, 40 escenas) | Error absoluto relativo medio | 0.5529 |
| 100 escenas sinteticas adicionales | Error absoluto relativo medio | 0.313 |
| 100 escenas adicionales, iluminacion tenue | Error absoluto relativo medio | 0.803 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es coherente con la naturaleza del modelo (vision de baja resolucion, sin capacidades de texto).

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; con 23.617 parametros los pesos ocupan del orden de decenas de kilobytes en precision de 32 bits, por lo que cabe en cualquier equipo.
- GPU recomendadas: no se requiere GPU; el ejemplo oficial se ejecuta en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU sin aceleracion.
- Opciones de despliegue: el ejemplo oficial usa Python 3.12 en un entorno virtual con `requirements.txt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables a este caso).
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 23.617 parametros sobre entradas de 32x32, la inferencia en CPU es inmediata, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de un modelo experimental de nicho (profundidad relativa sobre renders sinteticos de 32x32) sin referencias a alternativas en la model card. Por tanto, la comparativa con modelos de la misma categoria se considera no disponible.

## Limitaciones y advertencias

- Las distancias predichas no tienen unidades calibradas; son profundidades relativas, no metricas.
- El autor advierte explicitamente de que el modelo no debe usarse en navegacion ni en control fisico.
- El error absoluto relativo medio empeora de 0.313 a 0.803 bajo iluminacion tenue, lo que indica fragilidad ante cambios de iluminacion.
- La evaluacion se limita a 40 escenas iniciales y 100 escenas adicionales, todas sinteticas; no hay validacion independiente ni pruebas en datos reales.
- Es un snapshot de investigacion experimental; el autor indica que requiere pruebas independientes adicionales antes de cualquier despliegue.
- No se dispone de informacion sobre sesgos, ya que el modelo opera sobre renders sinteticos y no sobre texto ni datos personales.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos de lenguaje, pero si existe riesgo de predicciones de profundidad incorrectas fuera de la distribucion de entrenamiento (escenas sinteticas 32x32).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero exige conservar los avisos de atribucion de las partes upstream.
- La resolucion de entrada esta fijada en 32x32 pixeles, lo que limita severamente la aplicabilidad a imagenes reales de mayor resolucion.
- No se documentan idiomas ni capacidades de texto; cualquier uso fuera de la tarea de profundidad relativa no esta soportado.

## Enlaces

- Hugging Face: https://huggingface.co/novetic/depth-d1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
