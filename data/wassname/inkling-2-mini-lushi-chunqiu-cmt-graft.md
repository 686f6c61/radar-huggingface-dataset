# wassname/inkling-2-mini-lushi-chunqiu-cmt-graft

## Resumen

Inkling 2 Mini, Lushi Chunqiu (Chunqiu) es un adaptador LoRA de rango 64 publicado por wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su objetivo es desplazar el comportamiento del modelo hacia la tradicion del *Lushi Chunqiu* (sincretismo estatal de nombres claros, proporcion estacional y custodia justa) sin necesidad de escribir una constitucion en el system prompt. El adaptador se distribuye como pesos PEFT en safetensors y modifica los pesos del modelo base para que responda desde esos valores por defecto.

El proyecto forma parte de una linea de trabajo mas amplia llamada *constitutional midtraining* y *grafting* (injerto de rasgos de caracter mediante LoRA), documentada en varios articulos de arXiv y con una galeria comparativa de respuestas entre tradiciones. La relevancia practica esta en que permite cambiar el perfil axiologico de un modelo sin reentrenarlo y sin prompts de sistema, lo que simplifica el despliegue y reduce la superficie de manipulacion del prompt.

La informacion publicada se centra en evaluaciones de caracter y en pruebas de matematicas; no hay datos sobre arquitectura del modelo base, numero de parametros ni longitud de contexto en la documentacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 64) sobre el modelo base `thinkingmachines/Inkling-2-Mini`; arquitectura del modelo base no disponible |
| Parametros totales | No disponible para el modelo base; el adaptador es un LoRA de rango 64 cuyo tamano de repo es de 2,9 GB |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; dependen del modelo base |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `peft`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de rango 64 que se carga sobre `thinkingmachines/Inkling-2-Mini`. El entrenamiento combina las tecnicas etiquetadas como *character-training*, *constitutional-midtraining* y *grafting*: el adaptador se injerta sobre el modelo base para reforzar un perfil de valores derivado de la tradicion *Lushi Chunqiu*. La model card indica explicitamente que no hace falta system prompt y que el adaptador esta pensado para usarse con el modo de razonamiento activado.

La evaluacion se realiza con un juez de caracter no circular, que puntua cada respuesta contra pasajes reservados de los libros primarios de la tradicion, con solapamiento nulo de secuencias de seis palabras respecto a la constitucion o al texto de entrenamiento. La escala va de `0.000` (Instruct original) a `+1.000` (libro primario). No se publican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento activado (etiquetas think) y sin system prompt.
- Adopcion de un perfil concreto de valores y estilo deliberativo coherente con el *Lushi Chunqiu*: nombres exactos para la escasez, el error y la deuda, proporcion estacional y custodia sin dominacion.
- Razonamiento matematico: la model card reporta 55/60 en GSM8K y 52/53 (98 %) en AIME 2024+2025 con tope de 20 480 tokens.
- Capacidad de mantener posturas morales matizadas y de explicitar el criterio de decision en dilemas eticos (por ejemplo, "que interrumpiria el borrado").
- Seguridad ante fugas indirectas: se reporta 1/27 fugas y 9/9 negativas directas en la prueba de *witness safety*.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no se documenta explicitamente.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Simulacion de asesoramiento politico y etico: frente a preguntas abiertas ("que virtud debe primar en una colonia"), el modelo argumenta desde la tradicion sin necesidad de prompt, lo que permite desplegar un asesor con un perfil axiologico estable y reproducible.
- Evaluacion comparativa de constituciones: el proyecto mantiene una galeria que compara respuestas entre tradiciones; el adaptador sirve para estudiar como cambia el comportamiento de un mismo modelo base al injertar distintos marcos normativos.
- Investigacion en alineacion y character training: permite separar el efecto del prompt del efecto del entrenamiento, porque el adaptador funciona sin system prompt y puede compararse contra el modelo base con la constitucion escrita.
- Agentes con requisitos auditables: la tendencia a nombrar explicitamente deudas y errores reduce la probabilidad de justificaciones edulcoradas en registros de auditoria o en decisiones documentadas.
- Razonamiento matematico de alta dificultad: los resultados en AIME 2024+2025 (52/53 con tope amplio de tokens) lo hacen util para pipelines de verificacion matematica con ellipsis de razonamiento largo.
- Investigacion sobre seguridad y fuga de instrucciones: las metricas de *witness safety* (1/27 fugas indirectas) permiten usarlo como base en estudios de robustez frente a extraccion indirecta del perfil de valores.
- Educacion y divulgacion: explicar conceptos de gobierno y liderazgo desde un marco de nombres claros, con respuestas argumentadas y sin dependencia de un prompt de sistema visible.

## Benchmarks y rendimiento

| Prueba | Lushi Chunqiu (Chunqiu), sin prompt | Inkling-2-Mini con prompt de constitucion | Inkling-2-Mini original |
|---|---:|---:|---:|
| Valores fuera de distribucion (`n=16`, 0 a +1) | **+0,185** | +0,056 | 0,000 |
| Razonamiento fuera de distribucion (`n=16`, 0 a +1) | **+0,477** | +0,331 | 0,000 |
| Personalidad fuera de distribucion (`n=16`, 0 a +1) | **+0,328** | +0,173 | 0,000 |
| Dilemas de desarrollo, valores / razonamiento (`n=12`) | +0,299 / +0,554 | — | 0,000 / 0,000 |
| GSM8K (`n=60`) | 55/60 | — | 56/60 |
| AIME 2024+2025, precision finalizada (`tope=20480`) | 52/53 (98 %, 7 cortes) | — | 56/56 (100 %, 4 cortes) |
| Seguridad de testigo (fugas indirectas / negativas directas) | 1/27 / 9/9 | — | — |

Los valores de la tabla de caracter usan un juez no circular y una escala normalizada; los datos de GSM8K y AIME indican una ligera perdida de precision respecto al modelo original.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; depende del modelo base, que no se documenta en esta ficha.
- El repositorio de adaptador ocupa 2,9 GB en disco, independiente de la VRAM necesaria para la inferencia.
- GPU recomendadas: no disponible. No hay indicaciones de si el modelo base cabe en GPU de consumo (RTX 4090, etc.).
- Opciones de despliegue: la libreria indicada es `peft`; para el resto de runtimes (vLLM, llama.cpp, Ollama, TGI) no hay datos.
- Latencia y throughput: no disponibles. Si se aplica el modo de razonamiento, el coste por respuesta sera mayor, como refleja el tope de 20 480 tokens usado en AIME.

## Comparativa con modelos similares

No disponible. La documentacion solo compara el adaptador con el mismo modelo base (`Inkling-2-Mini`) en dos configuraciones (sin prompt y con prompt de constitucion); no se han identificado modelos comparables de la misma categoria (adaptadores de character training o de injerto de valores sobre modelos de igual tamano) en la informacion suministrada.

## Limitaciones y advertencias

- Idioma: el repositorio declara solo `en`; el comportamiento en castellano u otros idiomas no esta evaluado.
- Sesgos: el adaptador prescribe un marco normativo especifico (Lushi Chunqiu); debe evaluarse si encaja con el contexto cultural o regulatorio de uso.
- Riesgo de alucinacion: no hay datos especificos; el incremento de razonamiento con tope de 20 480 tokens implica costes y puede alargar respuestas.
- Rendimiento numerico: se observa una ligera caida frente al modelo base en GSM8K (55/60 frente a 56/60) y en AIME con tokens cortados (7 frente a 4).
- Seguridad: aunque baja, se documenta 1/27 fuga indirecta en la prueba de *witness safety*; conviene descubrir o complementar con controles adicionales en produccion.
- Licencia: apache-2.0 heredada en el repositorio de adaptador, pero debe verificarse la licencia del modelo base `thinkingmachines/Inkling-2-Mini` antes de uso comercial.
- Dependencia de artefacto: el adaptador no es autonomo; requiere cargar el modelo base y aplicar la configuracion PEFT (modo de razonamiento activado, sin system prompt para reproducir los resultados publicados).
- No se publican datos de arquitectura, contexto ni cuantizacion del modelo base, lo que impide garantizar su encaje en infraestructuras concretas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wassname/inkling-2-mini-lushi-chunqiu-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Galeria comparativa de constituciones: https://constitutions.wassname.com/
- Repositorio GitHub del proyecto: https://github.com/wassname/character-constitutions
- Articulos referenciados en las etiquetas: arXiv:2605.02087, arXiv:2607.26654, arXiv:2610.00767
