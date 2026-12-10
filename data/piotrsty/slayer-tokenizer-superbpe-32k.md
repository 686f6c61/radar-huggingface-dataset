# PiotrSty/slayer-tokenizer-superbpe-32k

## Resumen

Slayer Tokenizer SuperBPE-32k es un tokenizador de nivel de byte basado en SuperBPE, publicado por el usuario PiotrSty bajo licencia Apache-2.0. Forma parte de una familia de tokenizadores con vocabularios de 32k, 64k, 128k y 256k, y esta version concreta emplea un vocabulario de 32 512 tokens. No es un modelo de lenguaje completo, sino el componente de tokenizacion que se situaria en la base de un pipeline de entrenamiento o inferencia con modelos transformer, y se distribuye etiquetado para la tarea de token-classification.

Su propuesta principal es la preservacion exacta del texto original: la etapa de BPE opera a nivel de byte sin normalizacion previa, lo que garantiza un round-trip del 100 % sobre cualquier entrada, incluidos textos en forma NFD. Esto lo diferencia de los tokenizadores que aplican normalizacion Unicode o minificacion de espacios y que, por tanto, no son reversibles bit a bit. La segunda etapa aplica SuperBPE con una longitud maxima de 32 caracteres y hasta 8 simbolos supertokens, una tecnica que agrupa secuencias de tokens frecuentes en unidades mayores para reducir la fertilidad.

El tokenizador esta orientado a dos idiomas, polaco e ingles, con un corpus de entrenamiento que incorpora tambien codigo y JSON de agentes. Sus metricas declaradas de fertilidad son 1,47 para polaco y 1,19 para ingles sobre un conjunto de evaluacion de 1341 muestras en polaco y 635 en ingles. Por su naturaleza, su relevancia practica esta en servir como pieza de preprocesado reproducible para modelos que necesiten reconstruir el texto original sin perdidas, algo critico en tareas de clasificacion de tokens, extraccion de entidades o generacion con verificacion exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE en dos etapas (BPE + SuperBPE) |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (artefactos de tokenizador; no se especifica en la informacion) |

Datos adicionales declarados: tamano de vocabulario de 32 512 tokens, fertilidad de 1,47 en polaco y 1,19 en ingles, y round-trip del 100 % sin normalizacion.

## Arquitectura y entrenamiento

El tokenizador se construye en dos fases. La primera es un BPE de nivel de byte sin normalizacion, con un patron de pre-tokenizacion regex de tipo cl100k-r2l. La ausencia de normalizacion es una decision de diseno deliberada: permite que cualquier secuencia de bytes de entrada se reconstruya de forma exacta a la salida, lo que el autor presenta como condicion de entrada a una clasificacion de tokenizadores sin perdidas. La segunda fase aplica SuperBPE con maxlen de 32 y max_sym de 8, agrupando secuencias frecuentes en supertokens para reducir el numero de tokens por palabra.

El corpus de entrenamiento tiene una composicion declarada de 40 % polaco, 35 % ingles, 15 % codigo y 10 % JSON de agentes. Esta mezcla explica el sesgo bilingue del vocabulario y su utilidad potencial en pipelines de agentes que manejan estructuras JSON. No se especifica en la informacion disponible el volumen total de tokens de entrenamiento, el numero exacto de merges por etapa ni los detalles del conjunto de evaluacion mas alla de sus tamanos (1341 muestras en polaco y 635 en ingles).

## Capacidades

- Tokenizacion byte-level reversible: round-trip del 100 % sobre cualquier texto, incluidos casos en forma Unicode NFD, sin normalizacion intermedia.
- Segmentacion bilingue polaco-ingles con fertilidades declaradas de 1,47 y 1,19 respectivamente.
- Manejo de codigo fuente y de JSON de agentes gracias a la composicion del corpus de entrenamiento.
- Aplicacion a tareas de clasificacion de tokens (pipeline declarado: token-classification), como etiquetado de secuencias y extraccion de entidades.
- Representacion de texto sin perdidas, adecuada para tareas que requieren reconstruir la entrada original byte a byte.
- No dispone de capacidades generativas, de razonamiento, de tool calling ni multimodales: es exclusivamente un componente de tokenizacion.
- No se declara soporte de modo thinking ni de agentes mas alla del uso del tokenizador dentro de pipelines externos.

## Casos de uso

- Preprocesado de corpus bilingues polaco-ingles: el tokenizador segmenta texto en ambos idiomas con fertilidades bajas (1,47 y 1,19), lo que reduce el numero de tokens necesarios y, con ello, el coste computacional de entrenar o inferir con un modelo que lo adopte.
- Clasificacion de tokens y extraccion de entidades: al preservar exactamente los offsets y el contenido original, es adecuado para tareas de etiquetado donde la correspondencia entre token y caracter original debe ser exacta.
- Procesamiento de JSON de agentes: la inclusion de un 10 % de JSON de agentes en el corpus favorece una segmentacion eficiente de estructuras de llamadas a herramientas, util en pipelines de function calling que necesitan serializar y deserializar payloads.
- Tokenizacion de codigo fuente: el 15 % de codigo en el corpus permite segmentar identificadores y sintaxis de programacion con menos tokens que un tokenizador puramente natural, lo que resulta util en herramientas de analisis estatico o de generacion asistida de codigo.
- Verificacion y auditoria de texto: el round-trip garantizado al 100 % permite reconstruir la entrada original sin ambiguedad, lo que sirve en sistemas de trazabilidad, firma de documentos o comparacion exacta de cadenas.
- Investigacion sobre tokenizadores sin perdidas: sirve como referencia reproducible para comparar fertilidad y reversibilidad frente a tokenizadores con normalizacion, dentro de estudios sobre el impacto del preprocesado en el rendimiento de modelos.
- Integracion en pipelines de NLP para polaco: dado el menor soporte de herramientas para este idioma, ofrece una alternativa especifica con metricas declaradas sobre un conjunto de evaluacion en polaco.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas propias del tokenizador sobre el conjunto de evaluacion held-out:

| Metrica | Valor |
|---|---|
| Fertilidad PL | 1,47 |
| Fertilidad EN | 1,19 |
| Round-trip | 100 % (lossless, sin normalizacion) |
| Vocabulario | 32 512 |

No se han publicado resultados de benchmarks comparativos con otros tokenizadores (por ejemplo, fertilidad frente a cl100k, Llama o Gemini) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; un tokenizador no requiere GPU y se ejecuta en CPU con consumo de memoria del orden de decenas de megabytes.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: al ser un artefacto de tokenizador, su uso depende de la libreria que lo cargue; la informacion disponible no especifica el formato exacto de los ficheros ni las librerias compatibles (tokenizers, transformers u otras).
- Latencia y throughput: no disponibles en la informacion proporcionada; en general, la tokenizacion es una operacion de coste muy bajo frente a la inferencia del modelo, pero no se aportan cifras concretas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre tokenizadores comparables (fertilidad, vocabulario, licencia o round-trip) que permitan establecer una comparacion rigurosa. La familia declarada por el autor incluye variantes de 32k, 64k, 128k y 256k, pero no se aportan sus metricas. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Cobertura linguistica limitada: solo se declaran polaco e ingles; el rendimiento en otros idiomas, incluido el castellano, no esta documentado y previsiblemente sera peor.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling por si mismo; cualquier expectativa de ese tipo es un error de uso.
- Ausencia de benchmarks externos: las metricas de fertilidad y round-trip son autodeclaradas por el autor y no se acompanan de comparaciones independientes.
- Corpus de entrenamiento no auditado: la composicion (40 % PL, 35 % EN, 15 % codigo, 10 % JSON) se declara sin detalle sobre procedencia, licencias de las fuentes ni posibles sesgos de dominio.
- Adopcion nula: cero descargas y cero likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Fecha de creacion y actualizacion poco habitual (diciembre de 2026), lo que conviene verificar antes de integrarlo en produccion.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero conviene revisar los terminos de las fuentes del corpus si se redistribuye el tokenizador entrenado.
- Sin garantias de compatibilidad con frameworks concretos: la informacion no especifica el formato de los artefactos, por lo que la integracion requerira verificacion practica.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/slayer-tokenizer-superbpe-32k
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
