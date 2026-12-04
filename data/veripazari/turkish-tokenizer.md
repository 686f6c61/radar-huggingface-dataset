# veripazari/turkish-tokenizer

## Resumen

`veripazari/turkish-tokenizer` es un tokenizador BPE (Byte Pair Encoding) entrenado especificamente para turco, no un modelo de lenguaje completo. Lo desarrollo originalmente nursimakgul y VeriPazari lo ha rearchivado en Hugging Face como contribucion a la comunidad de IA en turco, preservando la documentacion original. Su funcion es convertir texto turco en tokens de forma eficiente para alimentar el entrenamiento o la inferencia de modelos de lenguaje en ese idioma.

El vocabulario es de 50.000 tokens y la eficiencia declarada es de 3,6 a 4,7 caracteres por token, lo que reduce el numero de tokens necesarios frente a tokenizadores genericos multilingues (habitualmente menos eficientes en turco por su morfologia aglutinante). Se entreno con CC-100 Turkish, libros de texto de ciencias del MEB (Ministerio de Educacion turco) y textos turcos adicionales, con un total superior a 100 MB de texto.

Es relevante para quien entrene modelos GPT-2 style en turco desde cero o quiera adaptar un pipeline existente a un vocabulario mas eficiente en ese idioma. No incluye pesos de modelo ni capacidades generativas: es exclusivamente un componente de preprocesado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (Byte Pair Encoding) |
| Parametros totales | no disponible (no es un modelo de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no disponible (no aplica a tokenizadores) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | no disponible (tokenizador serializado, cargable con `PreTrainedTokenizerFast`) |

Datos adicionales del tokenizador:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario | 50.000 tokens |
| Eficiencia | 3,6-4,7 caracteres por token |
| Datos de entrenamiento | CC-100 Turkish + libros de ciencias del MEB + textos turcos |
| Volumen de entrenamiento | mas de 100 MB de texto turco |
| Tasa de tokens desconocidos | declarada como baja |

## Arquitectura y entrenamiento

El tokenizador usa BPE, un algoritmo de segmentacion subpalabra que fusiona iterativamente los pares de bytes mas frecuentes hasta alcanzar el vocabulario objetivo de 50.000 tokens. Esta pensado para capturar la morfologia aglutinante del turco, donde una sola palabra puede acumular varios sufijos, de modo que las raices y los sufijos frecuentes quedan representados como unidades separadas y se reduce la fragmentacion.

El corpus de entrenamiento combina CC-100 Turkish (texto web), libros de texto de ciencias del MEB y textos turcos adicionales, superando los 100 MB. La model card declara buen comportamiento en morfologia turca, preservacion de terminos cientificos y baja tasa de tokens desconocidos, pero no aporta metricas cuantitativas de evaluacion ni detalla hiperparametros del entrenamiento BPE. Tampoco se documenta si se aplico normalizacion Unicode especifica, pre-tokenizacion o un conjunto de tokens especiales (BOS, EOS, PAD, UNK).

## Capacidades

- Segmentacion de texto turco en tokens subpalabra mediante BPE.
- Carga directa con `transformers` a traves de `PreTrainedTokenizerFast`.
- Eficiencia declarada de 3,6 a 4,7 caracteres por token en turco.
- Cobertura razonable de morfologia turca y terminos cientificos segun la model card.
- Tasa de tokens desconocidos declarada como baja.
- No incluye generacion de texto, razonamiento, codigo, vision, audio ni tool calling: es un componente de preprocesado.
- No soporta agentes ni multi-step reasoning por si mismo.
- No se documentan tokens especiales ni plantillas de chat.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco desde cero: el tokenizador sirve como capa de entrada para un modelo GPT-2 style; la model card cita como referencia un modelo de 355M de parametros entrenado durante 200 horas en una A100.
- Adaptacion de pipelines existentes a turco: si un equipo entrena un modelo pequeño especifico de dominio (legal, medico, educativo), este tokenizador reduce el numero de tokens por frase frente a vocabularios multilingues y abarata el entrenamiento.
- Preprocesado de corpus turcos para analisis: tokenizar grandes volumenes de texto (CC-100, prensa, documentacion) antes de calcular frecuencias, embeddings o indices invertidos.
- Modelos de dominio cientifico o educativo en turco: el corpus incluye libros de ciencias del MEB, lo que favorece la preservacion de terminologia tecnica en ese ambito.
- Investigacion en morfologia computacional: util para estudiar como BPE segmenta raices y sufijos aglutinantes y comparar estrategias de tokenizacion en lenguas aglutinantes.
- Base para experimentos de eficiencia de tokenizacion: permite medir caracteres por token y tasa de UNK frente a tokenizadores genericos en tareas turcas concretas.
- Componente en pipelines de evaluacion: tokenizar referencias y generaciones para calcular metricas tipo BLEU, ROUGE o perplexity en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara cualitativamente buen rendimiento en morfologia turca, preservacion de terminos cientificos, eficiencia de 3,6 a 4,7 caracteres por token y baja tasa de tokens desconocidos, sin cifras verificables.

## Requisitos de hardware

- VRAM para inferencia: practicamente nula; un tokenizador BPE ocupa unos pocos MB en memoria y no requiere GPU.
- GPU recomendadas: no aplica para el tokenizador; la model card menciona A100 para entrenar un modelo de 355M de parametros con este vocabulario.
- Cabe en cualquier GPU consumer y tambien en CPU; no hay requisito de aceleracion.
- Opciones de despliegue: `transformers` (`PreTrainedTokenizerFast`), y conversion a otros formatos si el pipeline lo requiere (por ejemplo, tokenizadores compatibles con `tokenizers` de Hugging Face).
- Latencia y throughput: no disponibles de forma oficial; al ser BPE puro, el coste por documento es bajo y proporcional al numero de caracteres.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idioma | Eficiencia declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veripazari/turkish-tokenizer | 50.000 | Turco | 3,6-4,7 char/token | MIT | Hugging Face |
| nursimakgul/turkish-tokenizer (original) | 50.000 | Turco | 3,6-4,7 char/token | MIT | Hugging Face |
| Tokenizadores multilingues genericos (p. ej. los de modelos tipo Llama o Mistral) | variable | Multiples | no disponible para turco | variable | Hugging Face |

La comparacion directa con tokenizadores multilingues no puede cuantificarse con los datos disponibles; la ventaja teorica de un vocabulario especifico de turco es una mayor eficiencia en lenguas aglutinantes, pero no se aportan mediciones comparativas.

## Limitaciones y advertencias

- Es un tokenizador, no un modelo: no genera texto ni resuelve tareas de NLP por si mismo.
- La model card no documenta hiperparametros de entrenamiento, tokens especiales ni normalizacion Unicode, lo que dificulta reproducir el entrenamiento.
- No hay metricas cuantitativas publicadas de eficiencia, UNK rate ni evaluacion morfologica; las afirmaciones de la model card son cualitativas.
- El corpus de entrenamiento (CC-100 + libros del MEB) puede introducir sesgos de dominio y de registro; no se documenta filtrado de contenido.
- Licencia MIT: permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento si se usa en productos regulados.
- Solo cubre turco; no es adecuado para otros idiomas ni para mezcla de idiomas sin un tokenizador complementario.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion externa.
- La fecha de creacion indicada (2026-12-04) es futura respecto al momento habitual de consulta; conviene verificar la integridad del repositorio antes de depender de el.

## Enlaces

- Hugging Face: https://huggingface.co/veripazari/turkish-tokenizer
- Repositorio original: https://huggingface.co/nursimakgul/turkish-tokenizer
- Plataforma VeriPazari: https://veripazari.com.tr
