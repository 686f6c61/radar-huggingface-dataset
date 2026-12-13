# SlayerLab/Slayer1B-Poetry

## Resumen

Slayer1B-Poetry es un adaptador LoRA de generacion de poesia en ingles construido sobre el modelo base SlayerLab/Slayer1B-1.09, un modelo causal de aproximadamente 1.000 millones de parametros desarrollado por SlayerLab. El adaptador se entreno mediante preentrenamiento continuado (continued pretraining, CPT) sobre texto en verso sin procesar, con el objetivo de desplazar el estilo generativo del modelo padre desde la prosa descriptiva y enciclopedica hacia la poesia lineada con imagenes y registro lirico.

El modelo resuelve un problema concreto de adaptacion de dominio: el modelo base, ante aperturas breves como "The night" o "On the shore", tiende a continuar con pasajes explicativos de tipo enciclopedico. El adaptador LoRA modifica esa distribucion para producir versos con saltos de linea, aliteraciones y motivos emocionales, manteniendo intactos los pesos del modelo padre. Es relevante como caso de estudio reproducible de CPT con LoRA, ya que el autor publica cuadernos Jupyter que documentan el entrenamiento, la evaluacion y las tecnicas de SFT y RL sobre el mismo modelo base.

La informacion disponible es limitada: el repositorio ocupa 0,2 GB (coherente con un adaptador LoRA, no con un modelo completo), no tiene descargas ni likes registrados, y la model card no publica especificaciones tecnicas detalladas como numero de tokens de entrenamiento, longitud de contexto o resultados de benchmarks. El autor es explicito al senalar que las muestras demuestran adaptacion de dominio, no una mejora medida en calidad literaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelo base Slayer1B-1.09); adaptador LoRA |
| Parametros totales | No disponible (modelo base de aproximadamente 1B; el adaptador LoRA no declara su numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SlayerLab/Slayer1B-1.09, un modelo de lenguaje causal de aproximadamente 1.000 millones de parametros. La adaptacion se realizo mediante LoRA (Low-Rank Adaptation) con preentrenamiento continuado sobre texto en verso sin procesar. Segun la model card, los pesos de poesia publicados se entrenaron exclusivamente con CPT; las lecciones de SFT y RL incluidas en los cuadernos son experimentos didacticos nuevos y no forman parte del adaptador liberado.

El autor documenta el proceso en una serie de cuadernos Jupyter: comparacion de generaciones (00), preentrenamiento continuado sobre verso (01), ajuste supervisado con perdida solo en la respuesta (02), RL basado en recompensa con REINFORCE y penalizacion KL contra el modelo padre congelado (03), y promediado de checkpoints (04). La model card advierte que la recompensa del RL de juguete mide forma, no calidad literaria. No se especifican el numero de tokens de entrenamiento, la composicion del corpus de poesia ni detalles de la implementacion LoRA (rango, alpha, modulos objetivo).

## Capacidades

- Generacion de texto causal en ingles con continuacion de aperturas breves.
- Adaptacion de estilo hacia verso lineado, imagenes y voz lirica (frente a la prosa descriptiva del modelo padre).
- Generacion de poesia corta: estrofas de pocas lineas con motivos como la soledad, el canto o el dolor.
- Uso de recursos retoricos basicos: saltos de linea, aliteracion ("Foamed and frothed") y registro emocional.
- Capacidad de servir como caso de estudio de CPT con LoRA sobre un modelo base reproducible.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Generacion de poesia para prototipos creativos: el adaptador transforma aperturas breves en estrofas lineadas, util para demos de escritura asistida donde se busca un registro lirico en lugar de prosa explicativa.
- Estudio de adaptacion de dominio con LoRA: sirve como ejemplo reproducible de como un adaptador de bajo rango desplaza el estilo de un modelo base de 1B sin reentrenarlo por completo, usando los cuadernos publicados como guia.
- Docencia de preentrenamiento continuado: el cuaderno 01 permite inspeccionar objetivos de siguiente token y comparar salidas antes y despues del CPT en un entorno sin GPU para la leccion 00.
- Generacion de variaciones estilisticas controladas: con temperatura 1.0, top-k 50 y penalizacion de repeticion 1.1 (configuracion documentada por el autor) se pueden producir multiples continuaciones poeticas de una misma apertura para exploracion creativa.
- Base para experimentos de SFT y RL: los cuadernos 02 y 03 permiten entrenar pares peticion/poema y aplicar REINFORCE con penalizacion KL, usando el adaptador de poesia como punto de partida.
- Evaluacion comparativa de estilo: las tres parejas antes/despues documentadas sirven para construir protocolos de evaluacion de estilo (verso frente a prosa) en proyectos de investigacion sobre control de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye tres comparaciones cualitativas antes/despues con las mismas condiciones de muestreo (temperatura 1.0, top-k 50, penalizacion de repeticion 1.1, semilla 1234, maximo de 96 tokens nuevos, supresion de EOS durante los primeros 16 tokens). El propio autor advierte que no constituyen una evaluacion amplia ni ciega.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al tratarse de un adaptador LoRA sobre un modelo base de aproximadamente 1B, los requisitos vendrian determinados por el modelo padre Slayer1B-1.09, cuyas especificaciones de VRAM no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; un modelo de aproximadamente 1B suele caber en GPU de consumo, pero no hay datos confirmados para este caso concreto.
- Opciones de despliegue: la model card no especifica soporte para vLLM, llama.cpp, Ollama o TGI. La libreria declarada es pytorch y el repositorio incluye codigo personalizado (tag custom-code), por lo que la carga requiere la implementacion del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones detalladas de modelos alternativos de poesia o de adaptadores LoRA comparables, por lo que no es posible establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Calidad literaria limitada: el autor reconoce que el adaptador puede producir frases torpes, palabras malformadas (por ejemplo, "tirpe'r") y poemas muy cortos; las muestras demuestran adaptacion de dominio, no una victoria medida en preferencia humana.
- Alucinacion y fluidez: las tres muestras documentadas incluyen escenas dificiles de seguir, repeticiones ("island") y finales truncados por el limite de tokens.
- Evaluacion no ciega: las comparaciones antes/despues proceden de indicaciones diagnosticas existentes del proyecto, no de una evaluacion amplia ni ciega; la semilla compartida no iguala las trayectorias de muestreo.
- Cobertura idiomatica: solo se declara ingles; no hay soporte multilingue documentado.
- Contexto: no se publica la longitud de contexto del modelo base ni del adaptador.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Slayer1B-1.09, ya que el adaptador hereda sus dependencias.
- Produccion: el repositorio incluye codigo personalizado y no declara integracion con frameworks de despliegue estandar; la adopcion en produccion requeriria validacion adicional.
- Madurez del proyecto: cero descargas y cero likes en el momento de la consulta, con una unica actualizacion registrada, lo que indica un proyecto reciente y sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Slayer1B-Poetry
- Modelo base: https://huggingface.co/SlayerLab/Slayer1B-1.09
- Cuaderno 00, comparacion de generaciones: tutorials/00_generation_comparison.ipynb (referenciado en la model card)
- Cuaderno 01, preentrenamiento continuado: tutorials/01_cpt.ipynb (referenciado en la model card)
- Cuaderno 02, ajuste supervisado: tutorials/02_sft.ipynb (referenciado en la model card)
- Cuaderno 03, RL basado en recompensa: tutorials/03_rl.ipynb (referenciado en la model card)
- Cuaderno 04, promediado de checkpoints: tutorials/04_checkpoint_averaging.ipynb (referenciado en la model card)
- Guia de configuracion y ensenanza: tutorials/README.md (referenciado en la model card)
- Codigo del bucle de entrenamiento: tutorials/slayer_training.py (referenciado en la model card)
- Evidencia de validacion: tutorials/VALIDATION.md (referenciado en la model card)
