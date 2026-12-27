# SatyamTank/Qwen3.5-9B-MLX-4bit-filing-check

## Resumen

Qwen3.5-9B-MLX-4bit-filing-check es una modificacion experimental hecha por SatyamTank sobre la cuantizacion 4-bit en formato MLX de Qwen3.5-9B (elaborada por LM Studio Community), orientada a una unica tarea: verificar si un numero extraido de un informe anual 10-K de una empresa estadounidense coincide realmente con la magnitud solicitada o es solo un valor parecido. El ajuste no se basa en entrenamiento: se reescriben directamente pesos de dos neuronas de la capa MLP 30.

La relevancia es metodologica y de investigacion: demuestra que una edicion de pesos de baja dimension (aproximadamente 25 000 de unos 9 000 millones de pesos) puede trasladar al comportamiento externo una senal que el modelo ya representaba internamente, mejorando de forma medible una tarea concreta sin pasos de gradiente ni ejecucion de entrenamiento.

El autor es explicito: el modelo mejora respecto al original en la tarea, pero no alcanza los umbrales que el propio autor fijo para uso real. Debe considerarse un experimento de edicion de modelos, no una herramienta terminada, y no es adecuado para decisiones de inversion o reporte financiero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-9B; edicion de capa MLP 30) |
| Parametros totales | no disponible con verificacion; el autor menciona "unos 9 000 millones" para el modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (archivo modificado: model-00001-of-00002.safetensors) |
| Tamano del repositorio | 6,0 GB |
| Libreria | mlx (MLX) |
| Modelo base | Qwen/Qwen3.5-9B |
| Relacion con el base | quantized |

## Arquitectura y entrenamiento

El modelo parte de la version 4-bit en MLX de Qwen3.5-9B y conserva intacta la arquitectura original; la edicion se limita a dos de las 12 288 neuronas de la capa MLP 30 (numeros 7665 y 5589), que el autor selecciono por ser las dos menos utilizadas. Aproximadamente 25 000 de los cerca de 9 000 millones de pesos recibieron valores nuevos y algunos vecinos que comparten grupo de cuantizacion 4-bit fueron redondeados de nuevo. El resto de pesos es identico al del modelo de LM Studio Community.

El metodo de obtencion de los nuevos valores fue el siguiente: se generaron unas 4 900 preguntas con respuesta conocida a partir de los formularios 10-K de 39 empresas estadounidenses y se registro el estado interno del modelo justo antes de emitir cada respuesta; una unica calculacion de minimos cuadrados hallo el patron que separa "hay una opcion correcta entre las listadas" de "ninguna es correcta". Ese patron se convirtio en los pesos de valor de la neurona, cuya puerta se abre solo en el momento de elegir y cuya salida empuja hacia la opcion o hacia "ninguna"; la segunda neurona compensa el redondeo de la primera. No hubo pasos de gradiente ni ejecucion de entrenamiento. El autor no documenta en la informacion disponible detalles de la arquitectura interna de Qwen3.5-9B (tipo de atencion, datos de preentrenamiento, RLHF/DPO), por lo que esos datos quedan como no disponibles.

## Capacidades

- Evaluacion de afirmaciones financieras del tipo: dada una magnitud solicitada (por ejemplo, equity de los accionistas de la matriz) y una lista de opciones con cifras y etiquetas de conceptos, decidir si existe una coincidencia valida o si se debe responder "ninguna".
- Seleccion entre opciones etiquetadas (a, b, ...) con lectura de la respuesta justo despues de `{"choice": "`, segun el formato de pregunta documentado por el autor.
- Razonamiento sobre importes, etiquetas de conceptos financieros y sumas calculadas dentro de un formulario 10-K, limitado al conocimiento ya presente en el modelo base: no ha aprendido finanzas nuevas.
- Funcionamiento solo en ingles y solo con el formato de pregunta especifico; fuera de ese formato el comportamiento es muy parecido al del modelo original.
- No se documenta soporte de tool calling, function calling, agentes, multimodalidad ni etiquetas think para esta version; la parte de imagen del modelo base, segun el autor, no fue modificada ni probada.

## Casos de uso

- Extraccion digitalizada de estados financieros: en un pipeline que extrae cifras de un 10-K y las compara con las magnitudes solicitadas, el modelo actua como verificador de ultima etapa para marcar potentes coincidencias falsas (por ejemplo, "total equity" frente a "total equity incluyendo participaciones no controladoras"), reduciendo la tasa de aceptacion de opciones erroneas del 47 % al 21 % sobre el conjunto de prueba del autor.
- Control de calidad en extraccion documental con LLM: como segunda opinion independiente de un extractor principal, necesita solo una llamada de inferencia local con el prompt estructurado y produce una decision binaria (opcion valida o "ninguna").
- Investigacion en edicion de modelos: sirve como caso reproducible de edicion de pesos de baja dimension (dos neuronas, aproximadamente 25 000 pesos) sin entrenamiento, para estudiar la relacion entre estado interno y respuesta externa.
- Validacion de un formato de prompt: el propio autor lo emplea como ejemplo para comprobar que un prompt rigido (enunciado, reglas, pregunta, opciones etiquetadas y `[none]`) es necesario para que la edicion tenga efecto.
- Prototipado en Apple Silicon: al estar en MLX y 4-bit, permite ejecutar la verificacion localmente en un Mac con el paquete mlx-lm, sin GPU NVIDIA ni servidores externos, durante la fase de experimentacion.
- Filtro previo de revision humana: al ser mas estricto que el original, puede usarse para reducir el volumen de casos que llegan a revision manual, asumiendo que tambien rechazara algunas respuestas correctas (tasa de acierto en lineas correctas impresas del 96 % frente al 99 % original).
- Pruebas de seguridad de extraccion financiera: util para generar metricas de robustez frente a distracciones tipicas de los 10-K (cifras parecidas, sumas mal calculadas), con las tasas documentadas como referencia.

## Benchmarks y rendimiento

Resultados en el conjunto de prueba de 28 empresas no utilizadas para construir la edicion (los umbrales de aprobacion se fijaron antes del test, segun el autor):

| Metrica | Original | Editado | Necesario para uso real |
|---|---|---|---|
| Numeros correctos conservados | 91 % (205/226) | 92 % (208/226) | al menos 95 % |
| Opciones erroneas parecidas aceptadas | 47 % (120/254) | 21 % (53/254) | como maximo 10 % |
| Confusiones clasicas aceptadas | 51 % (108/213) | 13 % (27/213) | como maximo 10 % |
| Sumas calculadas erroneas aceptadas | 77 % (112/146) | 41 % (60/146) | sin umbral fijado |
| Sumas calculadas correctas conservadas | 92 % (74/80) | 82 % (66/80) | sin umbral fijado |
| Lineas correctas impresas en los estados conservadas | 99 % (193/195) | 96 % (188/195) | sin umbral fijado |

En 14 preguntas ordinarias, 12 respuestas fueron identicas a las del original y 2 fueron distintas pero correctas. En la demostracion de `example.py` (7 preguntas sobre una empresa inventada), el original acierta 5 de 7 y esta version 7 de 7; el autor aclara que es una demostracion, no un test. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 6,0 GB de pesos en safetensors (4-bit MLX); no se dispone de una estimacion oficial de VRAM ni de memoria unificada para inferencia.
- Entorno de ejecucion declarado: MLX sobre Apple Silicon con mlx-lm; el autor indica que no se probo ningun otro entorno. No hay datos de despliegue con vLLM, llama.cpp, Ollama o TGI.
- No cabe en el esquema de GPU NVIDIA porque el formato de pesos es MLX; en Apple Silicon el requisito es memoria unificada suficiente para los 6,0 GB de pesos mas el estado de ejecucion, cifra no especificada en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Cuantizacion | Licencia | Relacion |
|---|---|---|---|---|---|---|
| Qwen3.5-9B-MLX-4bit-filing-check | Qwen/Qwen3.5-9B | ~9 000 millones (no disponible con verificacion) | no disponible | 4-bit MLX | apache-2.0 | Objeto de esta ficha; edicion experimental de dos neuronas |
| lmstudio-community/Qwen3.5-9B-MLX-4bit | Qwen/Qwen3.5-9B | ~9 000 millones (no disponible con verificacion) | no disponible | 4-bit MLX | apache-2.0 | Version sin editar de la que parte; mismo resto de pesos |
| Qwen/Qwen3.5-9B | - | ~9 000 millones (no disponible con verificacion) | no disponible | pesos originales (segun el autor) | apache-2.0 | Modelo base de referencia |

No se dispone de datos de benchmarks ni de modelos comparables adicionales de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No ha aprendido finanzas nuevas: solo aprovecha mejor el conocimiento ya presente en el modelo base.
- Sigue aceptando numeros erroneos, sobre todo sumas calculadas incorrectas (41 % de aceptacion), por lo que no debe usarse para decisiones de inversion ni para reporte.
- La edicion hace el modelo mas estricto: empeora la conservacion de sumas calculadas correctas (92 % a 82 %) y de lineas impresas correctas (99 % a 96 %).
- La columna de numeros correctos se evaluo contra las respuestas de un modelo externo alojado, no contra anotacion humana: mide acuerdo con ese modelo.
- Las mismas 28 empresas habian servido para probar dos versiones anteriores del experimento con otras preguntas, lo que condiciona la independencia del conjunto de prueba segun el propio autor.
- Solo se probaron formularios 10-K de empresas estadounidenses, en ingles, en formato texto y con mlx-lm sobre Apple Silicon; la parte de imagen del modelo base no se modifico ni se probo.
- Requiere el formato de pregunta documentado (estados, reglas, una pregunta, opciones etiquetadas y `[none]` al final); fuera de ese formato el comportamiento se parece mucho al del original.
- Licencia Apache 2.0 heredada del base; la modificacion es independiente y no cuenta con el aval de Qwen ni de LM Studio Community.
- Sesgos conocidos: no disponible en la informacion proporcionada; al tratarse de un modelo derivado de Qwen3.5-9B, los sesgos del original se conservan, pero no se documentan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SatyamTank/Qwen3.5-9B-MLX-4bit-filing-check
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Cuantizacion MLX original de LM Studio Community: https://huggingface.co/lmstudio-community/Qwen3.5-9B-MLX-4bit
- Equipo Qwen del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
