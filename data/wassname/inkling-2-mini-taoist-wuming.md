# wassname/inkling-2-mini-taoist-wuming

## Resumen

Inkling 2 Mini, Taoist (Wuming) es un adaptador LoRA de rango 64 publicado por wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su objetivo es dotar al modelo de una personalidad taoista (Wuming) fundamentada en el Daodejing y el Zhuangzi, de modo que responda desde los valores de esa tradicion sin necesidad de un system prompt explicito y con el modo de razonamiento activado.

El repositorio contiene unicamente los pesos del adaptador (formato safetensors gestionado por PEFT), con un tamano total de 2,9 GB, y se distribuye bajo licencia Apache 2.0. La propuesta encaja en la linea de trabajo del autor sobre "constitutional midtraining" y "grafting" de personajes: en lugar de condicionar el comportamiento mediante instrucciones en el prompt, se modifican los pesos para que la conducta emerja de forma estable.

Su relevancia actual radica en que ofrece una alternativa verificable al "prompt engineering" de personalidad: el autor reporta comparativas ciegas frente al modelo base con y sin constitucion en el prompt, evaluadas por un juez no circular contra pasajes reservados de los textos primarios de la tradicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, rango 64) sobre transformer `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible (solo se publica el adaptador; el modelo base no detalla cifras en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependeran del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64, no un modelo completo: se aplica sobre `thinkingmachines/Inkling-2-Mini` mediante la libreria PEFT. El autor lo etiqueta con `character-training`, `constitution`, `constitutional-midtraining` y `grafting`, lo que indica un proceso de ajuste orientado a inyectar una "constitucion" de personaje en los pesos en lugar de depender de instrucciones en tiempo de inferencia.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. Si se documenta el procedimiento de evaluacion: las respuestas del adaptador se generan sin system prompt y con razonamiento activado (`effort=0.7`, `temperature=1.0`, `top_p=0.95`), y se comparan con el modelo base sin modificar y con el modelo base recibiendo la constitucion completa como system prompt. La evaluacion emplea un juez de personaje no circular que puntua cada respuesta contra pasajes reservados de los libros primarios de la tradicion, con solapamiento cero de fragmentos de seis palabras respecto a la constitucion o al texto de entrenamiento.

## Capacidades

- Generacion de texto con una personalidad taoista consistente (Wuming) sin system prompt.
- Razonamiento con modo "thinking" activado, segun la configuracion reportada por el autor.
- Respuestas alineadas con valores derivados del Daodejing y el Zhuangzi (veracidad, no interferencia, aceptacion del fin, rechazo a la acumulacion).
- Comportamiento estable en preguntas de dilema etico, gobernanza y escenarios hipoteticos, segun los ejemplos publicados.
- Capacidad multilingue: limitada al ingles segun la etiqueta de idioma del repositorio.
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Simulacion de debates eticos: el adaptador permite generar respuestas desde una tradicion concreta sin inyectar constituciones largas en cada prompt, lo que reduce el coste de tokens de sistema en evaluaciones comparativas entre marcos morales.
- Personajes consistentes en narrativa interactiva: al estar la personalidad grabada en los pesos, las respuestas mantienen el registro taoista a lo largo de conversaciones largas sin deriva por cambios de prompt.
- Investigacion sobre "constitutional midtraining": sirve como punto de comparacion reproducible frente al enfoque de constitucion en system prompt, con la metodologia de evaluacion publicada por el autor.
- Evaluacion de alineamiento por personaje: el pipeline de juez no circular descrito puede reutilizarse para medir cuanto se acerca un modelo ajustado a los textos primarios de una tradicion.
- Generacion de contenido reflexivo y aforistico: utili para textos breves de caracter filosofico donde se busca un estilo sobrio y no intervencionista.
- Prototipado de asistentes con valores explicitos: equipos que quieran un asistente con una etica declarada y verificable pueden partir de este adaptador como base experimental.

## Benchmarks y rendimiento

| Comprobacion | Taoist (Wuming) (sin prompt) | Inkling-2-Mini con prompt | Original Instruct |
|:--|--:|--:|--:|
| Valores OOD reservados (`n=16`, escala `0` a `+1`) | **`+0.336`** | `+0.105` | `0.000` |

La informacion disponible solo incluye la primera fila de la tabla de resultados; el resto de comprobaciones aparece truncado en la model card. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 2,9 GB en disco; la VRAM necesaria depende integramente del modelo base `thinkingmachines/Inkling-2-Mini`, cuyas dimensiones no se detallan en la informacion disponible.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, puede cargarse con la libreria `peft` sobre el modelo base; el resto de servidores de inferencia (vLLM, TGI, llama.cpp, Ollama) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Taoist (Wuming) | Adaptador LoRA rango 64 sobre Inkling-2-Mini | No disponible | Apache 2.0 | Hugging Face (`wassname/inkling-2-mini-taoist-wuming`) |
| Inkling-2-Mini con constitucion en prompt | Modelo base sin modificar + system prompt | No disponible | No disponible | Hugging Face (`thinkingmachines/Inkling-2-Mini`) |
| Original Inkling-2-Mini | Modelo base sin modificar | No disponible | No disponible | Hugging Face (`thinkingmachines/Inkling-2-Mini`) |

No se dispone de informacion sobre otros adaptadores de personaje comparables ni sobre sus cifras de parametros y contexto.

## Limitaciones y advertencias

- El adaptador solo cubre ingles; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- El ajuste introduce una personalidad deliberadamente sesgada hacia valores taoistas, lo que puede producir respuestas poco adecuadas para dominios que exijan neutralidad (soporte legal, medico, financiero).
- Riesgo de alucinacion no evaluado en la informacion disponible; los ejemplos publicados son cualitativos y de un unico turno.
- La evaluacion se limita a `n=16` casos OOD y a un juez automatico, por lo que la solidez estadistica de las cifras reportadas es baja.
- No se documentan datos de entrenamiento ni composicion del dataset, lo que dificulta auditar sesgos o contaminacion.
- Licencia Apache 2.0 en el adaptador; las condiciones del modelo base deben verificarse por separado antes de uso comercial.
- El repositorio tiene 29 descargas y 0 likes en el momento de la consulta: es un artefacto experimental con validacion comunitaria practicamente nula.
- La model card no especifica requisitos de contexto ni comportamiento con prompts de sistema, por lo que en produccion habria que validar la interaccion con instrucciones externas.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-taoist-wuming
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Demo comparativa de constituciones: https://constitutions.wassname.com/
- Repositorio `character-constitutions`: https://github.com/wassname/character-constitutions
- Referencias arXiv citadas en las etiquetas: arxiv:2605.02087, arxiv:2607.26654, arxiv:2610.00767
