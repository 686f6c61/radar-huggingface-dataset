# OpenInline/Qwen2.5-Coder-7B-Java-FIM-GGUF

## Resumen

OpenInline/Qwen2.5-Coder-7B-Java-FIM-GGUF es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-7B Base de Qwen, especializado en generacion de codigo Java en modo fill-in-the-middle (FIM). El ajuste consiste en un LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones query, key, value y output de los ultimos 12 bloques de atencion, entrenado con 20.000 ejemplos y 277.254 posiciones de tokens supervisadas durante 320 pasos. El modelo resultante se convirtio a formato GGUF y se cuantizo en dos variantes: Q8_0 (8,10 GB) y Q4_K_M (4,68 GB).

El modelo esta disenado para completar fragmentos de codigo Java insertando el contenido que falta en un punto marcado por el cursor, usando el formato de prompt FIM con etiquetas especiales (fim_prefix, fim_suffix y fim_middle). Su relevancia radica en que ofrece una alternativa ligera y de bajo coste computacional para asistentes de codigo integrados en editores y pipelines, con licencia Apache 2.0 y pesos en GGUF que permiten ejecucion en hardware de consumo.

Al estar basado en Qwen2.5-Coder-7B, hereda la arquitectura transformer del modelo original, con aproximadamente 7.615.616.512 parametros totales segun los metadatos del Hub. No se dispone de informacion sobre la longitud de contexto efectiva del ajuste ni sobre los idiomas soportados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-Coder-7B Base) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0: 8,10 GB; Q4_K_M: 4,68 GB) |

## Arquitectura y entrenamiento

El modelo parte del snapshot Qwen2.5-Coder-7B Base de Qwen y aplica un LoRA de rango 16 con alpha 32 sobre las proyecciones query, key, value y output de los ultimos 12 bloques de atencion. El entrenamiento se realizo durante 320 pasos (hasta el paso 320 de 320) con una semilla de 702, consumiendo 20.000 ejemplos y 277.254 posiciones de tokens supervisadas, contando el token de fin. Los datos de entrenamiento provienen de extractos de Java del dataset OpenInline/OpenInline-FIM, seleccionando fragmentos de identificadores, comparaciones, cadenas de metodos y expresiones de cadena, incluidos casos donde un literal null termina la condicion y otros donde debe continuar. Los objetivos se tomaron de los ficheros fuente originales.

Tras el entrenamiento, el modelo fusionado en BF16 se convirtio a GGUF y se cuantizo de forma independiente a Q8_0 y Q4_K_M. El repositorio de entrenamiento del proyecto (github.com/OpenInline/training) documenta los metodos de investigacion, aunque el corpus publico por si solo no especifica la seleccion exacta ni el orden de actualizacion. Los extractos de entrenamiento conservan los terminos de sus fuentes: 8.586 filas Apache-2.0, 303 BSD-2-Clause, 228 BSD-3-Clause y 10.883 MIT.

## Capacidades

- Generacion de codigo Java en modo fill-in-the-middle (FIM): completa el codigo que falta entre un prefijo y un sufijo dados, usando las etiquetas especiales fim_prefix, fim_suffix y fim_middle.
- Completado de identificadores, comparaciones, cadenas de metodos y expresiones de cadena en fragmentos Java.
- Generacion de texto condicionada por el contexto del fichero fuente (prefijo y sufijo).
- Soporte de decodificacion greedy (temperatura 0) segun el ejemplo de la model card.
- Compatibilidad con el formato GGUF y con la libreria llama.cpp (ejemplo con llama-completion).
- Capacidad conversacional declarada en los tags del Hub (conversational), aunque el ejemplo de uso emplea el tokenizador base y prompt FIM sin conversacion.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente de autocompletado en editores de codigo: el modelo recibe el codigo Java antes y despues del cursor y genera la insercion faltante. Es adecuado porque su entrenamiento especifico en FIM con extractos Java cubre identificadores, comparaciones y cadenas de metodos.
- Generacion de expresiones y condiciones en revisiones de codigo: puede completar comparaciones y expresiones booleanas en fragmentos Java, aunque la model card advierte de errores en autocomparaciones con la cuantizacion Q4_K_M.
- Integracion en pipelines de CI/CD para sugerencias de parches: al ejecutarse con llama.cpp y formato GGUF, puede desplegarse en entornos con recursos limitados para proponer completados que luego se validan con tests.
- Prototipado rapido de funciones Java en entornos de desarrollo: con el fichero Q4_K_M (4,68 GB) puede ejecutarse en GPUs de consumo, facilitando pruebas locales de completado de codigo.
- Generacion de fragmentos de codigo en documentacion tecnica: el modelo puede completar ejemplos Java insertados en guias o tutoriales a partir del contexto circundante.
- Evaluacion comparativa de cuantizaciones en produccion: el repositorio ofrece dos variantes (Q8_0 y Q4_K_M) para medir el compromiso entre precision y huella de memoria en tareas de completado Java.
- Automatizacion de tareas de edicion acotadas: para cambios donde la informacion decisiva esta junto al cursor, el modelo muestra mejoras frente al modelo base sin ajustar (646 de 1.482 coincidencias exactas naturales frente a 577).

## Benchmarks y rendimiento

La model card incluye una comparativa de formato con decodificacion greedy de hasta 128 tokens, rejugada con OpenInline 0.10.1. Las columnas de coincidencias exactas visibles son mayores mejor; las tres ultimas (ofertas no deseadas, repeticiones severas y autocomparaciones incorrectas) son menores mejor.

| Despliegue | Natural /210 | Short /225 | Source /779 | Evidence /144 | Total /959 | Intact offers /68 | Repeats /1.099 | Self-comparisons /1.099 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Q4_K_M | 78 | 195 | 504 | 84 | 621 | 9 | 0 | 0 |
| Q8_0 | 90 | 208 | 536 | 76 | 642 | 4 | 0 | 5 |
| Q4_K_M | 90 | 206 | 535 | 68 | 634 | 4 | 0 | 18 |

Ademas, en dos paneles Java previamente usados, las coincidencias exactas naturales pasaron de 577 a 646 de 1.482 y de 182 a 191 de 391 frente al modelo sin ajustar del mismo tamano. El segundo panel incluyo 288 huecos de comparacion (251 a 254 exactas) y 224 literales booleanos (187 a 186 exactas). En 144 preguntas construidas que requieren evidencia del fichero circundante, las coincidencias bajaron de 84 a 76. Ambas rutas ofrecieron texto en los 72 casos de informacion faltante. Las marcas de repeticion visible severa pasaron de 9 a 2 en 2.127 peticiones del primer panel y de 0 a 0 en 999 del segundo. Estas mediciones usan el adaptador sobre una base MLX de 8 bits y OpenInline 0.10.1, y describen el adaptador en esa configuracion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,10 GB para Q8_0 y 4,68 GB para Q4_K_M, segun el tamano de los ficheros GGUF; hay que anadir la memoria del contexto y del runtime.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, Q4_K_M cabe en GPUs de consumo con al menos 6-8 GB de VRAM y Q8_0 requiere alrededor de 10 GB o mas.
- Cabe en GPU de consumo: Q4_K_M si, en GPUs con VRAM suficiente (el dato concreto de modelos no esta disponible); Q8_0 es mas exigente.
- Opciones de despliegue: llama.cpp (ejemplo con llama-completion en la model card), y por el formato GGUF es compatible con ecosistemas GGUF como Ollama o servidores compatibles con endpoints, aunque no se documentan explicitamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FIM Java | Licencia | Formato |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-GGUF (Q8_0) | 7,6B | No disponible | 642/959 total exactas en panel diagnostico | Apache 2.0 | GGUF |
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-GGUF (Q4_K_M) | 7,6B | No disponible | 634/959 total exactas en panel diagnostico | Apache 2.0 | GGUF |
| Qwen2.5-Coder-7B Base (Q4_K_M) | 7,6B | No disponible | 621/959 total exactas en panel diagnostico | Apache 2.0 (terminos Qwen) | GGUF |
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16 | 7,6B | No disponible | No disponible (modelo base del ajuste) | Apache 2.0 | BF16 |

La comparativa se limita a las variantes del mismo modelo y su base, ya que no se proporcionan datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M produce autocomparaciones incorrectas: se detectaron 18 sugerencias erroneas del tipo `actual == actual` en prompts construidos, frente a 5 con Q8_0 y 0 con la base Q4_K_M. Conviene revisar cada edicion y ejecutar tests.
- El modelo ofrece completados incluso cuando falta informacion requerida: lo hizo en los 72 prompts donde faltaba un hecho necesario, por lo que no debe usarse sin revision humana.
- En tareas que dependen de hechos ubicados en otras partes del fichero (preguntas de evidencia), el ajuste rinde peor que la base sin adaptar: 76 frente a 84 coincidencias exactas en 144 preguntas construidas. Para ese tipo de trabajo se recomienda considerar la base 7B Q4_K_M sin ajustar.
- Las mediciones de la model card son diagnosticas y no establecen tasas de error en produccion ni aceptacion de usuarios.
- Los extractos de entrenamiento conservan los terminos de sus fuentes (Apache-2.0, BSD-2-Clause, BSD-3-Clause y MIT); la licencia del modelo no relicencia el texto fuente upstream.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion fuera del ambito de codigo, limitaciones de contexto o de idioma.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse los terminos originales de Qwen y las atribuciones incluidas en el repositorio (QWEN-LICENSE, NOTICE, TRAINING-CREDITS.txt).

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-GGUF
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Snapshot base de Qwen2.5-Coder-7B: https://huggingface.co/Qwen/Qwen2.5-Coder-7B/tree/0396a76181e127dfc13e5c5ec48a8cee09938b02
- Repositorio de entrenamiento: https://github.com/OpenInline/training
- Contacto para retirada de fuentes: models@openinline.dev
