# Specificat/reading-helper-tagger

## Resumen

Reading-helper-tagger es un modelo ONNX de etiquetado a nivel de carácter desarrollado por Specificat, diseñado para preparar texto en francés de cara a la enseñanza de la lectura. Para cada carácter de una frase, el modelo predice una de seis etiquetas que indican cómo debe presentarse visualmente al alumno: letra leída de forma aislada, inicio de grupo grafémico (dígrafos y trigrafos como "ou", "ch", "eau"), continuación de ese grupo, letra muda, espacio portador de liaison o carácter no relevante. El modelo sustituye a los motores basados en reglas que tradicionalmente se usaban para esta tarea, con una mejora sustancial en precisión.

Se trata de un modelo pequeño, de aproximadamente 25 millones de parámetros, que opera a nivel de carácter y no de subpalabra, con una ventana máxima de 256 caracteres por pasada. Su relevancia radica en que resuelve un problema lingüísticamente complejo del francés —la relación opaca entre ortografía y pronunciación, incluyendo homógrafos, letras mudas y liaisons— con un enfoque aprendido en lugar de heurístico, y con un coste computacional mínimo que permite ejecución en CPU.

El modelo se distribuye exclusivamente en formato ONNX en cuatro variantes de cuantización (32, 16, 8 y 4 bits), con la variante int8 recomendada para CPU. Requiere ONNX Runtime 1.23 o superior por el uso de la operación `Attention` del opset 23. La licencia es CC BY-SA 4.0, heredada de Lexique 3.83, una de las fuentes de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer a nivel de carácter con operación `Attention` (opset 23 de ONNX); detalles internos no disponibles |
| Parametros totales | Aproximadamente 25 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 caracteres por pasada |
| Tipos de cuantizacion | 32 bits (referencia), 16 bits, int8 (cuantización dinámica), int4 (bloques de 32, `MatMulNBits`) |
| Idiomas soportados | Francés (fr) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`model.onnx`, `model.fp16.onnx`, `model.int8.onnx`, `model.int4.onnx`) |

## Arquitectura y entrenamiento

El modelo es un transformer que procesa texto a nivel de carácter: cada carácter se normaliza (NFC, apóstrofo recto, minúsculas) y se mapea a un índice de vocabulario, con 0 para relleno y 1 para carácter desconocido. La salida son logits de dimensión 6, correspondientes a las etiquetas `L`, `B`, `I`, `S`, `_` y `-`. La arquitectura interna concreta (número de capas, dimensiones, cabezas de atención) no se detalla en la información disponible. El modelo usa la operación `Attention` del opset 23 de ONNX, lo que impone ONNX Runtime 1.23 o superior.

El entrenamiento se realizó sobre 897.263 frases durante 20 épocas, con etiquetado automático obtenido alineando la pronunciación con la ortografía. Las fuentes de datos son Tatoeba (687.737 frases, CC BY 2.0 FR), libros de Wikisource de dominio público (99.601 frases, con validación y test nunca vistos en entrenamiento), Lexique 3.83 (100.980 frases de vocabulario y 7.866 de homógrafos, CC BY-SA 4.0) y casos frontera escritos a mano (homógrafos en "-ent", finales, "ill", h aspirada, liaisons obligatorias y prohibidas). La pronunciación proviene de espeak-ng, sustituida por la de Lexique o la de los casos manuales cuando existe. No se menciona RLHF ni DPO.

## Capacidades

- Etiquetado carácter a carácter de texto francés en seis clases para visualización pedagógica.
- Identificación de grupos grafémicos que se leen juntos (dígrafos y trigrafos como "ou", "ch", "eau", "en").
- Detección de letras mudas (e final, s del plural, "-ent" de tercera persona del plural).
- Detección de espacios portadores de liaison ("les‿amis").
- Resolución de homógrafos según la lectura más probable ("ils content" frente a "il est content").
- Discriminación entre consonante de liaison pronunciada (etiquetada como letra o grupo) y letra muda.
- Inferencia en CPU con latencia de milisegundos por frase.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un modelo puramente discriminativo de token classification.

## Casos de uso

- Aplicaciones de aprendizaje de lectura infantil: el modelo etiqueta cada carácter de una frase para que la interfaz pinte en verde los grupos grafémicos, en gris las letras mudas y dibuje arcos de liaison, ayudando al alumno a segmentar palabras como "couvent" o "poules".
- Generación de materiales didácticos impresos: un pipeline puede procesar listas de frases y producir versiones anotadas con colores y marcas de liaison para fichas escolares, con 2,8 ms por frase en int8 sobre CPU.
- Corrección automática de ejercicios de lectura: dada una frase y la segmentación esperada, el modelo permite validar o generar la segmentación de referencia sin intervención manual.
- Herramientas de accesibilidad para lectores con dificultades fonológicas: la visualización de grupos grafémicos y letras mudas puede integrarse en lectores de texto que resalten la estructura fónica de cada palabra.
- Preprocesado lingüístico en pipelines de síntesis de voz educativa: las etiquetas de liaison y de letras mudas pueden informar la conversión grafema-fonema en sistemas TTS orientados a la enseñanza.
- Investigación en fonética y didáctica del francés: el modelo permite analizar corpus extensos (Tatoeba, Wikisource) y extraer estadísticas sobre patrones de liaison, letras mudas y homógrafos a escala, con precisión superior al 99,9 % en letras en los conjuntos de prueba.
- Filtrado y control de calidad de corpus: al comparar las etiquetas del modelo con anotaciones humanas se pueden detectar frases problemáticas o errores de transcripción en corpus de lectura.

## Benchmarks y rendimiento

Resultados de "frases perfectas" (todas las etiquetas de la frase correctas) por variante de cuantización, según la model card:

| Conjunto de prueba | 32 bits | 16 bits | int8 | int4 |
|---|---|---|---|---|
| test (Tatoeba) | 99,75 % | 99,75 % | 99,74 % | 99,75 % |
| test_livres | 98,64 % | 98,64 % | 98,63 % | 98,66 % |
| test_homographes | 98,75 % | 98,75 % | 98,69 % | 98,75 % |
| test_frontiere | 95,22 % | 95,22 % | 95,22 % | 95,22 % |

Comparación con un motor basado en reglas (modelo de 32 bits):

| Conjunto de prueba | Frases | Reglas | Modelo | Letras correctas (modelo) | Liaisons: precisión / recall (modelo) |
|---|---|---|---|---|---|
| test (Tatoeba) | 6.914 | 55,2 % | 99,8 % | 99,99 % | 99,9 % / 99,9 % |
| test_livres | 9.645 | 42,3 % | 98,6 % | 99,97 % | 99,7 % / 99,7 % |
| test_homographes | 1.756 | 37,5 % | 98,8 % | 99,94 % | 99,9 % / 100 % |
| test_frontiere | 293 | 65,5 % | 95,2 % | 99,75 % | 96,5 % / 98,0 % |

Velocidad en CPU ARM64 con 4 hilos y lotes de 16 frases: 6,6 ms/frase (32 bits, 102 MB), 5,6 ms/frase (16 bits, 51 MB), 2,8 ms/frase (int8, 26 MB) y 3,3 ms/frase (int4, 17 MB).

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para CPU. En GPU, la variante fp16 ocupa 51 MB y la de 32 bits 102 MB de memoria.
- GPU recomendadas: cualquiera con soporte ONNX Runtime; no se especifican modelos concretos. Para CPU, la variante int8 es la recomendada por el autor.
- Cabe en cualquier GPU de consumo e incluso en navegador (variante fp16).
- Despliegue: ONNX Runtime 1.23 o superior, con `CPUExecutionProvider` o proveedor GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 2,8 a 6,6 ms por frase en CPU ARM64 según cuantización; throughput no especificado más allá de estos valores por frase con lotes de 16.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de etiquetado carácter a carácter para lectura en francés. La model card únicamente compara con un motor basado en reglas del propio autor, cuyos resultados se recogen en la sección de benchmarks (55,2 % frente a 99,8 % de frases perfectas en Tatoeba). Para alternativas de token classification multilingües o de conversión grafema-fonema: no disponible.

## Limitaciones y advertencias

- Variedad de referencia: francés estándar; las pronunciaciones regionales no están cubiertas.
- Las liaisons facultativas siguen los criterios de espeak-ng; solo las obligatorias y prohibidas se verificaron manualmente.
- Homógrafos que solo el significado desambigua ("les fils": hijos o hilos de hierro) se resuelven eligiendo la lectura más probable, lo que puede fallar en contextos ambiguos.
- Nombres propios y palabras extranjeras son menos fiables.
- Ventana máxima de 256 caracteres: es necesario dividir en frases, lo que puede perder contexto en usos que cruzan límites de frase.
- Requiere ONNX Runtime 1.23 o superior; versiones anteriores no soportan la operación `Attention` del opset 23.
- Licencia CC BY-SA 4.0: el uso comercial es posible, pero las obras derivadas deben distribuirse bajo la misma licencia y es obligatorio citar Lexique (New, Pallier et al.), Tatoeba y Wikisource.
- El modelo no genera texto ni razona: cualquier alucinación se limita a etiquetas incorrectas en caracteres concretos, no a contenido inventado.
- No se detallan sesgos demográficos ni de otro tipo; al operar sobre ortografía y pronunciación estándar, puede infrarepresentar variedades no estándar del francés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Specificat/reading-helper-tagger
- Lexique 3.83: https://www.lexique.org
- Tatoeba: https://tatoeba.org
- Wikisource: https://wikisource.org
- espeak-ng: https://github.com/espeak-ng/espeak-ng
- ONNX Runtime: https://onnxruntime.ai
