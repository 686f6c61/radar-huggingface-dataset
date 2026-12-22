# toccifrancesco/futo-keyboard-lm-it

## Resumen

FUTO Keyboard LM IT es un modelo de lenguaje compacto de 53,9 millones de parámetros, desarrollado por toccifrancesco como proyecto personal (no afiliado a FUTO), destinado a autocorrección y predicción de la siguiente palabra en la aplicación FUTO Keyboard para Android. Está entrenado desde cero sobre un corpus compuesto aproximadamente por un 70 % de italiano, un 25 % de inglés y un 5 % de frases con mezcla de ambas lenguas, con el objetivo de ejecutarse íntegramente en el teléfono sin conexión a servidores.

El modelo emplea una arquitectura tipo Llama (12 capas, dimensión 512, 8 cabezas de atención) con un vocabulario de 15.008 tokens, y se distribuye en formato GGUF con cuantización Q8_0 (unos 58 MB). Su relevancia radica en que demuestra que un modelo entrenado en una GPU integrada (Radeon 890M) durante 28 horas sobre 1.000 millones de tokens puede ofrecer corrección de erratas, restauración de acentos y expansión de abreviaturas de chat en un dispositivo móvil de gama media con latencias de unos 28 ms por pulsación.

La ficha se centra en sus especificaciones, arquitectura, capacidades y limitaciones documentadas por el autor, así como en su encaje dentro de la aplicación FUTO Keyboard y en las alternativas disponibles para tareas similares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), 12 capas, dimensión 512, 8 cabezas |
| Parametros totales | 53.916.160 (aproximadamente 53 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | Italiano (principal), inglés, frases con mezcla de ambos |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (archivo `it-futo-53m-v2-20261218-q8_0.gguf`, ~58 MB) |
| Vocabulario | 15.008 tokens |
| Libreria | gguf |
| Pipeline | text-generation |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer tipo Llama con 12 capas, dimensión de modelo 512 y 8 cabezas de atención, lo que arroja un total de 53,9 millones de parámetros. El vocabulario consta de 15.008 tokens, dimensionado para cubrir italiano, inglés y fenómenos de code-switching sin inflar el tamaño del embedding. Se distribuye únicamente en GGUF cuantizado a Q8_0, un formato pensado para inferencia en dispositivos con recursos limitados.

El entrenamiento se realizó desde cero sobre aproximadamente 1.000 millones de tokens, con una composición aproximada del 70 % en italiano, 25 % en inglés y 5 % en frases que mezclan ambas lenguas. Las fuentes de datos declaradas son Wikipedia y proyectos afines, páginas web (FineWeb) y subtítulos (OpenSubtitles); los textos no se distribuyen con el modelo. El autor indica que el slang, las abreviaturas y los errores de tipografía se incorporaron en parte de forma sintética para enseñar al modelo a corregirlos. El entrenamiento completo se llevó a cabo en 28 horas sobre una GPU integrada Radeon 890M. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Generación de texto orientada a la corrección y a la predicción de la siguiente palabra en un teclado virtual.
- Corrección de erratas y restauración de acentos en italiano: `ciai` → `ciao`, `perche` → `perché`, `piu` → `più`.
- Expansión de abreviaturas de chat habituales, por ejemplo `cmq` → `comunque`.
- Predicción de la siguiente palabra: 16-23 % de acierto al primer intento y 28-36 % dentro de las tres primeras sugerencias.
- Comportamiento conservador con jerga (`boh`, `raga`, `bro`) y con formas como `qual'è`, que normalmente deja intactas.
- Capacidad de operar en modo bilingüe italiano-inglés, aunque con menor rendimiento en abreviaturas y símbolos matemáticos.
- Inferencia íntegramente local en el teléfono, sin depender de servicios en la nube.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Autocorrección en tiempo real en FUTO Keyboard: el modelo se integra en la aplicación Android y evalúa cada palabra al pulsar la barra espaciadora, corrigiendo erratas y acentos sin salir del dispositivo. Es su caso de uso principal y el único soportado oficialmente.
- Restauración de acentos en italiano escrito rápido: usuarios que escriben sin acentos (`perche`, `piu`, `cosi`) obtienen la forma correcta en la barra de sugerencias o directamente aplicada, lo que reduce el esfuerzo de edición posterior.
- Expansión de abreviaturas en mensajería: al escribir `cmq`, `xke` o similares, el modelo propone la forma desarrollada (`comunque`), útil en contextos informales donde el usuario quiere pasar a un registro más cuidado.
- Predicción de la siguiente palabra para acelerar la escritura: con un 28-36 % de acierto dentro de las tres primeras sugerencias, permite completar frases comunes con un solo toque en dispositivos móviles.
- Uso en entornos sin conectividad o con requisitos de privacidad: al ejecutarse en local con un archivo de 58 MB, encaja en escenarios donde no se pueden enviar pulsaciones a servidores externos, como dispositivos corporativos o usuarios con restricciones de privacidad.
- Evaluación e investigación sobre modelos de teclado en lenguas romances: al estar entrenado desde cero y publicar métricas de corrección y latencia, sirve como referencia reproducible para estudiar el equilibrio entre modelo y diccionario en teclados predictivos.
- Integración en variantes de FUTO Keyboard o forks: la licencia CC BY-SA 4.0 permite reutilizar y adaptar el modelo en proyectos derivados que deban mantener la misma licencia, por ejemplo para añadir otros idiomas o ajustar el comportamiento de corrección.

## Benchmarks y rendimiento

Los resultados publicados por el autor provienen de un simulador que usa el código nativo de FUTO Keyboard y reproduce su regla de corrección al pulsar la barra espaciadora, con los diccionarios incluidos en la aplicación. Los erratas se simularon sobre textos excluidos del entrenamiento, con 1.000 palabras por valor. Cuando aparecen tres cifras, corresponden a registros hablado / web / enciclopédico.

| Metrica | Solo italiano activo | Italiano + ingles activos |
|---|---|---|
| Refusi corregidos | 68 / 67 / 67 % | 67 / 66 / 69 % |
| Palabra correcta al menos en la barra | 87 / 86 / 87 % | 86 / 87 / 88 % |
| Refusi cambiados a la palabra equivocada | 9 / 11 / 9 % | 11 / 13 / 10 % |
| Palabras correctas cambiadas por error | 0,5 / 0,4 / 0,4 % | 0,6 / 0,7 / 1,0 % |
| Abreviaturas de chat corregidas (23 casos) | 78 % | 52 % |
| Matemática manuscrita dejada intacta (53 casos) | 91 % | 74 % |

Predicción de la siguiente palabra: 16-23 % de acierto al primer intento y 28-36 % dentro de las tres primeras sugerencias.

Latencia medida en un teléfono de gama media con Dimensity 7300: aproximadamente 28 ms por pulsación, frente a 17-19 ms del modelo inglés oficial de FUTO Keyboard. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 58 MB para el archivo GGUF Q8_0; el modelo cabe holgadamente en cualquier dispositivo con más de 100 MB de memoria libre.
- GPU recomendadas: no requiere GPU dedicada; está diseñado para ejecutarse en CPU móvil. El autor lo probó en un Dimensity 7300 (gama media) con ~28 ms por pulsación.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en GPU integradas como la Radeon 890M usada para el entrenamiento.
- Opciones de despliegue: FUTO Keyboard (Android, versión 0.1.30 probada en Play Store) mediante importación del archivo GGUF en Settings → Languages & Models → Italian → transformer model. Al ser GGUF, es compatible con llama.cpp y, en principio, con otros runtimes GGUF, aunque no se documenta su uso fuera de FUTO Keyboard.
- Latencia y throughput estimados: ~28 ms por tecla en Dimensity 7300 con solo italiano activo; el autor advierte de que con dedos reales los números serán distintos de los obtenidos en el simulador.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada, salvo la referencia del propio autor al modelo inglés oficial de FUTO Keyboard, del que solo se indica que tarda 17-19 ms por pulsación frente a los ~28 ms de este modelo. No hay datos públicos en la información disponible sobre parámetros, contexto, licencia ni benchmarks de ese modelo oficial.

| Modelo | Parametros | Contexto | Latencia por tecla | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| futo-keyboard-lm-it (este modelo) | ~53,9 M | no disponible | ~28 ms (Dimensity 7300) | CC BY-SA 4.0 | Hugging Face, GGUF |
| Modelo ingles oficial de FUTO Keyboard | no disponible | no disponible | 17-19 ms | no disponible | integrado en FUTO Keyboard |

## Limitaciones y advertencias

- Con varias lenguas activas, FUTO Keyboard da menos peso al modelo y más al diccionario: las abreviaturas de chat caen del 78 % al 52 % y los símbolos matemáticos manuscritos pasan de 91 % a 74 % de conservación.
- Pares como `ce`/`c'è`, `e`/`è` y `a`/`ha` suelen quedar solo como sugerencia, porque la aplicación decide antes de ver la palabra siguiente.
- `E'` no se convierte en `È`: la aplicación no pasa al modelo los apóstrofos escritos.
- Los errores que forman otra palabra válida (`gare` por `fare`) casi siempre permanecen sin corregir.
- Con solo italiano activo, `im` escrito en lugar de `in` se convierte a menudo en `il`.
- No hay soporte de escritura por deslizamiento (swipe) en el modelo.
- Puede sugerir palabras vulgares o reflejar estereotipos presentes en los textos de entrenamiento.
- Riesgo de alucinación: no se documenta explícitamente, pero al ser un modelo generativo entrenado sobre web y subtítulos, puede producir sugerencias plausibles pero incorrectas fuera de los patrones vistos en entrenamiento.
- Restricciones de licencia: CC BY-SA 4.0 exige atribución y compartir bajo la misma licencia cualquier obra derivada; conviene revisar las implicaciones para uso comercial en productos derivados.
- Proyecto personal no afiliado a FUTO; no hay garantía de soporte ni de compatibilidad con versiones futuras de FUTO Keyboard más allá de la 0.1.30.
- La evaluación se realizó con un simulador y no con usuarios reales; el propio autor advierte de que los resultados con dedos reales diferirán.

## Enlaces

- Hugging Face: https://huggingface.co/toccifrancesco/futo-keyboard-lm-it
- FUTO Keyboard: https://keyboard.futo.org
- FineWeb (dataset de páginas web mencionado): no se proporciona enlace en la información disponible
- OpenSubtitles (fuente de subtítulos mencionada): no se proporciona enlace en la información disponible
- Wikipedia (fuente de datos mencionada): no se proporciona enlace en la información disponible
