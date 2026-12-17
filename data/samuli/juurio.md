# samuli/juurio

## Resumen

Juurio es un paquete de Python y un conjunto de modelos neuronales pequenos para morfologia finesa de vocabulario abierto, desarrollado por el usuario samuli. Resuelve un problema concreto de las herramientas morfologicas clasicas para finlandes: los analizadores de estados finitos (Giella `fin`, Omorfi, Voikko) solo flexionan palabras presentes en su lexico, por lo que no pueden generar formas de prestamos, neologismos o jerga como `striimata` o `striimaaja`. Juurio destila esas herramientas en modelos neuronales ligeros que, en tiempo de ejecucion, solo requieren PyTorch.

El sistema se organiza en tres componentes: un parser de dependencias neuronales en formato UD para determinar la estructura y el alcance de la clausula, un lexico de excepciones para las formas de palabras conocidas que los realizadores neuronales generan mal, y realizadores neuronales pequenos (nominal, de forma verbal y de verbo finito) que se invocan palabra a palabra solo cuando el lexico no tiene entrada. El repositorio ocupa 0,2 GB y los checkpoints y datos que descarga `juurio setup` rondan los 190 MB.

La relevancia actual es practica: ofrece morfologia finesa de vocabulario abierto sin arrastrar el peso en runtime de un analizador de estados finitos completo ni de una pila de dependencias como Stanza, y expone una API con abstención explicita (`ok=False` y motivo documentado) cuando la operacion no aplica o queda fuera de alcance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: parser de dependencias neuronales UD + lexico de excepciones + realizadores neuronales pequenos (nominal, forma verbal, verbo finito) + motor de reglas para estructura no local |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Finés (fi) |
| Licencia | MIT y CC-BY-4.0 y GPL-3.0 (licencia compuesta; ver ATTRIBUTION.md) |
| Formato de pesos | Checkpoints PyTorch descargados por `juurio setup`; wheel Python `juurio-0.1.1-py3-none-any.whl` |

Otros datos del repositorio: tamano 0,2 GB, libreria PyTorch, dependencias `torch`, `transformers`, `numpy` y `huggingface-hub`, Python 3.12 o superior.

## Arquitectura y entrenamiento

Juurio no es un modelo generativo de texto, sino un sistema de transformacion morfologica. La estructura y el alcance (que clausula, sujeto y objeto) los determina un parser de dependencias neuronales en formato Universal Dependencies. La morfologia de palabras conocidas se resuelve con un lexico de excepciones que almacena las formas en las que los realizadores neuronales fallan. La morfologia de vocabulario abierto (palabras fuera de vocabulario y prestamos) la generan realizadores neuronales pequenos: nominal, de forma verbal y de verbo finito. El motor de reglas se encarga de toda la estructura no local: concordancia, caso del objeto y omision del sujeto.

Los realizadores neuronales se llaman palabra a palabra y solo cuando el lexico no tiene entrada para esa forma. En cuanto a los datos de entrenamiento, la model card indica que Giella `fin` fue la morfologia de la que aprendieron los modelos neuronales, Stanza produjo los analisis plateados (silver parses) para el parser y Voikko se uso para comprobar las formas generadas. No se documenta el numero de tokens ni la composicion del dataset, ni si hubo RLHF o DPO (no aplica a este tipo de sistema). Como innovacion destacable, las formas generadas por un modelo neuronal y no por el lexico de excepciones se marcan en `trace["neural_unverified"]` y en `warnings`, de modo que el llamante sabe cuando una forma no esta verificada.

## Capacidades

- Transformacion de clausulas finitas preservando la gramatica: negacion, tiempo y modo (incluidos el potencial y los tiempos compuestos), pasiva, pregunta, paradigma completo del imperativo (con la serie negativa `älä`), numero con concordancia, grado, encliticos, posesivos y morfologia nominal compuesta con `+`.
- Morfologia nominal a nivel de sintagma (`realize_np`): sistema completo de casos, sufijos posesivos, cliticos y concordancia de modificadores.
- Morfologia verbal no finita a nivel de sintagma (`realize_verbform`): participios (VA, NUT, TAVA, TU y el participio de agente MA) e infinitivos, flexionados en caso y numero con sufijo posesivo opcional.
- Flexion, analisis y lematizacion de palabras sueltas (`inflect`, `analyze`, `lemmatize`).
- Flexion de palabras fuera de vocabulario y prestamos que una morfologia de lexico cerrado no puede tratar (`striimata` a `striimannee`, `striimaaja` a `striimaajillanikin`).
- Abstención explicita: toda llamada devuelve un `Result` con `ok`, `text`, `reason`, `trace` y `warnings`; lo que queda fuera de alcance o no admite la operacion devuelve `ok=False` con un motivo documentado.
- Interfaz de linea de comandos con un comando por funcion de libreria (`juurio transform`, `juurio inflect`, `juurio analyze`, etc.) y salida opcional en JSON y con traza.
- No dispone de generacion de texto libre, razonamiento general, tool calling, agentes ni capacidades multimodales; el contenido semantico, como el encuadre existencial, queda deliberadamente fuera de alcance.

## Casos de uso

- Normalizacion y generacion de formas en correctores y asistentes de escritura en finlandes: el sistema puede conjugar un verbo o declinar un sintagma en un caso y numero concretos, y marcar como no verificadas las formas generadas por los realizadores neuronales para que el corrector las revise.
- Tratamiento de prestamos y neologismos en contenidos digitales: palabras como `striimata` o `striimaaja`, ausentes del lexico de Giella u Omorfi, se flexionan correctamente, lo que permite generar titulares, textos de interfaz o descripciones de producto con terminologia nueva.
- Generacion de variantes gramaticales para pruebas y aumento de datos: `transform` con operaciones como `past`, `passive`, `pluperfect`, `negative` o `question` permite producir pares de frases equivalentes en tiempo, modo y voz para entrenar o evaluar otros modelos de lenguaje en finlandes.
- Preprocesado linguistico en pipelines de busqueda y recuperacion: `analyze` y `lemmatize` proporcionan analisis morfologico y lematizacion palabra a palabra sin necesidad de desplegar Stanza ni un analizador de estados finitos completo, lo que reduce el peso del runtime.
- Sistemas de accesibilidad y ensenanza de finlandes como segunda lengua: `realize_np` y `realize_verbform` generan paradigmas de casos, posesivos, cliticos, participios e infinitivos flexionados, utiles para ejercicios y tablas de conjugacion.
- Integracion en herramientas de edicion con requisitos de licencia permisiva: al combinar MIT, CC-BY-4.0 y GPL-3.0 segun el componente, el proyecto puede elegir la pieza adecuada para distribucion comercial o para software libre, consultando ATTRIBUTION.md.
- Verificacion de formas generadas en produccion: el campo `warnings` y `trace["neural_unverified"]` permiten enrutar a revision humana o a un validador adicional las formas que no proceden del lexico de excepciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numerica; los checkpoints y datos ocupan aproximadamente 190 MB, por lo que el modelo cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el sistema funciona en CPU y en GPU con la build CUDA de PyTorch. Para uso en CPU conviene instalar primero la build CPU-only (`pip install torch --index-url https://download.pytorch.org/whl/cpu`) y evitar la descarga de varios GB de CUDA.
- Cabe en GPU consumer: si, dado el tamano de los checkpoints; no se detallan modelos concretos.
- Opciones de despliegue: paquete Python instalable desde el wheel del repositorio, con `juurio setup` para descargar y verificar los checkpoints y `juurio doctor` para comprobar el estado; interfaz de linea de comandos con un comando por funcion de libreria.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Herramienta | Tipo | Vocabulario | Runtime | Licencia |
|---|---|---|---|---|
| Juurio | Parser neuronal UD + lexico de excepciones + realizadores neuronales + reglas | Abierto (flexiona OOV y prestamos) | Solo PyTorch | MIT y CC-BY-4.0 y GPL-3.0 |
| Giella `fin` | Morfologia de estados finitos | Cerrado (solo palabras del lexico) | Motor FST | No disponible en la informacion proporcionada |
| Omorfi | Morfologia de estados finitos (motor de Voikko) | Cerrado | Motor FST | No disponible en la informacion proporcionada |
| Voikko | Interfaz sobre Omorfi | Cerrado | Motor FST | No disponible en la informacion proporcionada |
| Stanza | Parser de dependencias neuronal | No aplica (analisis sintactico) | Pila de dependencias grande | No disponible en la informacion proporcionada |

La diferencia clave es que Juurio flexiona palabras fuera de vocabulario, algo que las herramientas de estados finitos no pueden hacer, y lo hace con un runtime mucho mas ligero que Stanza. Giella `fin`, Stanza y Voikko se usaron solo para construir los modelos y datos de Juurio.

## Limitaciones y advertencias

- El contenido semantico, como el encuadre existencial, queda deliberadamente fuera de alcance; el sistema transforma morfologia y sintaxis, no significado.
- Las formas generadas por los realizadores neuronales en lugar del lexico de excepciones se marcan como `neural_unverified` en la traza y en los avisos; conviene tratarlas como no verificadas en produccion.
- Solo cubre finlandes (fi); no hay soporte multilingue.
- La licencia es compuesta (MIT, CC-BY-4.0 y GPL-3.0) y depende del componente; hay que revisar ATTRIBUTION.md antes de un uso comercial o de redistribucion.
- Requiere Python 3.12 o superior y la instalacion arrastra `torch`, `transformers`, `numpy` y `huggingface-hub`; en maquinas sin GPU, la build por defecto de PyTorch incluye CUDA y supone una descarga de varios GB.
- No se documentan sesgos, tasas de alucinacion ni limites de contexto, porque el sistema no es un modelo generativo de texto libre.
- No se publican benchmarks ni estimaciones de latencia o throughput, por lo que el rendimiento debe medirse en el entorno de despliegue concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuli/juurio
- Archivo de atribucion y licencias: https://huggingface.co/samuli/juurio/blob/main/ATTRIBUTION.md
- Wheel de instalacion: https://huggingface.co/samuli/juurio/resolve/main/juurio-0.1.1-py3-none-any.whl
- Giella `fin`: https://github.com/giellalt/lang-fin
- Omorfi: https://github.com/flammie/omorfi
- Voikko: https://voikko.puimula.org/
- Stanza: https://stanfordnlp.github.io/stanza/
- PyTorch CPU-only: https://download.pytorch.org/whl/cpu
