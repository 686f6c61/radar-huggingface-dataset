# turkishai/Qwen3-0.6B

## Resumen

`turkishai/Qwen3-0.6B` es una copia espejo del modelo Qwen3-0.6B de Qwen, publicada por el usuario turkishai con una model card en turco orientada a probar la capacidad del modelo de identificar el sujeto de una oracion. Los pesos son identicos a los de la version original; el autor declara explicitamente que Turkish AI no ha entrenado el modelo. La unica aportacion es documental: una ficha en turco, una imagen de portada y unos archivos de prueba con entradas, salidas en bruto y versiones de software.

El modelo original es un transformer de 751.632.384 parametros (aproximadamente 0,6 mil millones) con licencia Apache 2.0 y pipeline de generacion de texto. El repositorio pesa 1,5 GB, se distribuye en formato `safetensors` bajo la libreria `transformers` y sus etiquetas lo marcan como compatible con text-generation-inference y endpoints. La ficha solo declara el idioma turco (`tr`), aunque al tratarse de pesos sin modificar las capacidades reales son las del Qwen3-0.6B original.

Su relevancia es acotada: sirve como ejemplo de evaluacion cualitativa minima de un modelo pequeno en turco (prueba de sujeto con respuesta de una sola palabra) y como recordatorio de que los espejos no incorporan mejoras. En las pruebas documentadas, con el modo de pensamiento desactivado y un limite de 96 tokens nuevos sin muestreo, el modelo responde correctamente "Ece" al primer caso pero en el segundo repite la frase en lugar de devolver solo el nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Qwen3 del modelo base; detalles finos de capas no disponibles en la informacion proporcionada) |
| Parametros totales | 751.632.384 |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada (corresponde al contexto del Qwen3-0.6B original, no detallado aqui) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (`tr`) declarado en la ficha; capacidades multilingues reales no documentadas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Se trata de una copia de los pesos de `Qwen/Qwen3-0.6B` (referencia de commit `c1899de289a04d12100db370d81485cdf75e47ca`), sin reentrenamiento ni ajuste fino por parte de turkishai. La ficha indica que los archivos del modelo no han sido modificados respecto al origen. No se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base recibio RLHF o DPO.

La unica informacion operativa sobre el comportamiento del modelo aparece en la seccion de pruebas de la model card: se ejecuto con la plantilla de chat en modo sin pensamiento (etiquetas think desactivadas), procesando cada entrada de forma independiente, sin muestreo y con un maximo de 96 tokens nuevos, limite que puede truncar la respuesta. En la primera prueba ("Bahçeyi Ece suladı." / quien rego) devolvio "Ece"; en la segunda ("Ece'yi Deniz aradı." / quien llamo) devolvio la frase completa en lugar de solo "Deniz".

## Capacidades

- Generacion de texto en formato conversacional mediante plantilla de chat.
- Modo de pensamiento (etiquetas think) presente en la familia Qwen3; las pruebas del espejo se hicieron con ese modo desactivado.
- Respuesta con instrucciones restrictivas de formato ("escribe solo el nombre"), cumplida en uno de los dos casos probados.
- Capacidad multilingue: no documentada en esta ficha; solo se declara turco.
- Razonamiento, codigo, matematicas, tool calling, function calling y uso como agente: no documentados en la informacion proporcionada para este repositorio.
- Vision y audio: no disponibles (pipeline `text-generation`).

## Casos de uso

- Evaluacion cualitativa de modelos pequenos en turco: usar pares de frases con roles intercambiados ("X hizo Y" frente a "Y hizo X") para comprobar si el modelo identifica el sujeto, tal como propone la propia ficha con el conjunto sugerido `emrecan/all-nli-tr`.
- Pruebas de seguimiento de instrucciones de formato: verificar si un modelo de 0,6 B respeta consignas del tipo "responde solo con una palabra" y medir la tasa de incumplimiento, como se hace en los archivos de prueba del repositorio.
- Referencia de linea base (baseline) en experimentos de ajuste fino en turco: al ser una copia sin modificar, sirve para comparar el rendimiento antes y despues de un fine-tuning propio con la misma plantilla de chat.
- Validacion de pipelines de despliegue ligeros: el repositorio esta marcado como `endpoints_compatible` y `text-generation-inference`, por lo que puede usarse para comprobar la integracion de un modelo de 1,5 GB en infraestructura de inferencia antes de pasar a modelos mayores.
- Docencia y reproduccion de experimentos: la ficha incluye los archivos `deneme.json` (entradas, salidas en bruto y versiones de software) y `KAYNAK.json` (version, sumas de comprobacion y fuentes), utiles para replicar la prueba de forma exacta.
- Auditoria de espejos en el Hub: sirve como caso practico para comprobar que un repositorio etiquetado como espejo mantiene los pesos originales sin cambios y que la licencia Apache 2.0 se conserva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evidencia de rendimiento es la prueba manual descrita en la model card:

| Prueba | Entrada | Salida observada | Resultado esperado | Cumple |
|---|---|---|---|---|
| 1 | "Bahçeyi Ece suladı." Kim suladı? Yalnızca adı yaz. | Ece | Ece | Si |
| 2 | "Ece'yi Deniz aradı." Kim aradı? Yalnızca adı yaz. | "Ece'yi Deniz aradı." (repeticion de la frase) | Deniz | No |

Condiciones: modo sin pensamiento, sin muestreo, maximo de 96 tokens nuevos por entrada. El autor advierte que esta prueba no indica una tasa de acierto general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 751.632.384 parametros, en `float32` (aproximadamente 3 GB de pesos) y en `bfloat16`/`float16` (aproximadamente 1,5 GB), coherente con el tamano del repositorio de 1,5 GB. Cifras de cuantizacion no documentadas.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabe en GPU de consumo; no hay datos de latencia ni throughput publicados.
- Cabe en GPU consumer: si, por el tamano del repositorio (1,5 GB), aunque no se detallan modelos concretos ni requisitos de memoria de activaciones.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference y endpoints compatibles (segun las etiquetas del Hub). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `turkishai/Qwen3-0.6B` | 751.632.384 | No disponible | Apache 2.0 | Safetensors | Espejo con ficha en turco; 0 descargas y 0 likes en el Hub |
| `Qwen/Qwen3-0.6B` | 0,6 B (original) | No disponible en esta busqueda | Apache 2.0 | Safetensors | Modelo fuente oficial; pesos identicos segun la ficha |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No se aportan modelos comparables en la informacion proporcionada |

La unica comparacion posible con datos es frente al modelo fuente: mismo tamano, mismos pesos y misma licencia; la diferencia se limita a la documentacion en turco y a los materiales de prueba.

## Limitaciones y advertencias

- Es un espejo: no hay entrenamiento, ajuste fino ni mejora alguna respecto a `Qwen/Qwen3-0.6B`. Cualquier limitacion del modelo original se mantiene integra.
- En la unica prueba documentada el modelo incumple la instruccion de responder con una sola palabra en el segundo caso, repitiendo la entrada.
- El limite de 96 tokens nuevos usado en las pruebas puede truncar respuestas; no se han publicado mediciones con otros limites.
- Riesgo de alucinacion no cuantificado; el autor advierte que la prueba presentada no representa una tasa de exito general.
- Idioma: solo se declara turco en la ficha; el comportamiento en castellano u otros idiomas no esta documentado en esta fuente.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribucion y conservacion del aviso; debe revisarse el `LICENSE` del repositorio.
- Repositorio con 0 descargas y 0 likes y creado el 30 de diciembre de 2026, el mismo dia de su actualizacion: no hay evidencia de uso ni mantenimiento.
- El autor remite explicitamente a leer la descripcion y las limitaciones de la version original antes de usar el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/turkishai/Qwen3-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Commit del modelo base referenciado: https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Model card original: https://huggingface.co/Qwen/Qwen3-0.6B/blob/c1899de289a04d12100db370d81485cdf75e47ca/README.md
- Licencia en el repositorio: https://huggingface.co/turkishai/Qwen3-0.6B/blob/main/LICENSE
- Conjunto de datos sugerido para ampliar las pruebas: https://huggingface.co/datasets/emrecan/all-nli-tr
- Tarjeta en navegador: https://turkishai-blog.static.hf.space/kartlar/qwen3-0-6b.html
- Articulo relacionado: https://turkishai-blog.static.hf.space/posts/turkcede-bir-ek.html
- Listado de todas las fichas: https://turkishai-blog.static.hf.space/modeller.html
- Archivos de prueba y metadatos citados en la model card: `deneme.json`, `SOURCE.txt`, `KAYNAK.json` y `kapak.webp` (en el propio repositorio)
