# sHEL1562/Qwen3.8-Flash-Next-ASR-GSQ-RCO-abliterated-IQ3_S-Q8PLE-Basalt

## Resumen

sHEL1562/Qwen3.8-Flash-Next-ASR-GSQ-RCO-abliterated-IQ3_S-Q8PLE-Basalt es una variante cuantizada de un modelo derivado de la familia Qwen3.8 Flash, publicada por el usuario sHEL1562 en Hugging Face el 30 de diciembre de 2026. El nombre del repositorio indica una cadena de transformaciones sucesivas: una version base "Qwen3.8-Flash-Next", una modificacion de tipo "abliterated" (eliminacion de la direccion de rechazo), una cuantizacion IQ3_S y una mezcla de precision Q8PLE, sobre la que se han anadido capacidades de reconocimiento automatico del habla (ASR) y componentes "GSQ" y "RCO".

El modelo se distribuye con la libreria `basalt`, un formato/runtime de pesos propio del ecosistema de quien lo publica, y se etiqueta como MoE (mixture of experts). Los tags declaran soporte multimodal de texto, imagen y audio, aunque la informacion disponible no detalla como se integran esas modalidades ni que codificador se emplea.

Su relevancia es limitada y experimental: no es un lanzamiento oficial de Alibaba/Qwen sino un derivado comunitario con 0 descargas y 0 likes en el momento de la consulta, sin model card descriptiva ni datos de evaluacion. Resulta util para experimentar con cuantizaciones agresivas (IQ3_S) y con adaptaciones ASR sobre modelos abliterated, pero no debe considerarse un modelo verificado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun los tags del repositorio; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S y Q8PLE (segun el nombre del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (campo `license: other`, `license_name: qwen-community-1.0`) |
| Formato de pesos | formato Basalt (`library_name: basalt`); safetensors y GGUF no disponibles |

## Arquitectura y entrenamiento

Los tags declaran arquitectura MoE y una base derivada de Qwen3.8-Flash-Next, pero la model card no incluye informacion sobre numero de parametros, numero de expertos, dimensionalidad, mecanismos de atencion ni longitud de contexto. La cadena de nombre sugiere que la cuantizacion IQ3_S y la mezcla Q8PLE se aplicaron sobre un checkpoint ya modificado ("GSQ-RCO-abliterated") cuyo significado no se documenta.

Tampoco se aportan datos sobre tokens de entrenamiento, composicion del dataset, fases de RLHF o DPO ni sobre el proceso de adaptacion ASR. La modificacion "abliterated" indica por convencion una edicion de pesos que elimina el comportamiento de rechazo, pero no se especifica metodologia ni grado de exito. No hay innovaciones tecnicas documentadas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto: asi se declara en los tags (`text`), sin datos de calidad.
- Procesamiento de imagen: etiqueta `image` presente, sin descripcion del codificador ni tareas soportadas.
- Reconocimiento automatico del habla: el nombre y el tag `asr` indican transcripcion de audio a texto, sin idiomas ni metricas de error documentados.
- Etiquetas think: no se menciona en la informacion disponible un modo de razonamiento explicito.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): solo la etiqueta generica de audio-vision en los tags, sin detalles.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el tag ASR permitiria alimentar audio en castellano o en el idioma de destino y obtener texto; sin metricas WER publicadas, requiere validacion propia con un corpus representativo antes de adoptarlo en flujos internos.
- Prototipado de aplicaciones voz-a-texto para portales educativos: al ser un MoE cuantizado en IQ3_S, el objetivo seria desplegar transcripcion en una GPU de consumo; conviene limitar el alcance a entornos de prueba y evaluar la perdida de precision frente a la cuantizacion original.
- Investigacion sobre tecnicas "abliterated": el checkpoint sirve para comparar el efecto de retirar la direccion de rechazo sobre un modelo MoE Qwen3.8, midiendo tasa de rechazos, coherencia y utilidad en tareas controladas.
- Imagen y texto combinados (prototipos): el tag `image` permitiria probar descripciones breves de capturas o diagramas; sin informacion de resolucion ni arquitectura de vision, la salida debe tratarse como experimental.
- Integracion en pipelines Basalt: el modelo usa un runtime especifico (`basalt`), por lo que es candidato para probar dicha libreria en inferencia local sobre servidores con GPU moderada, pero no es compatible directamente con vLLM, llama.cpp o TGI sin conversion.
- Benchmarking interno de cuantizacion: util como referencia para medir el coste de precision de IQ3_S frente a Q8PLE o a checkpoints de mayor precision, sirviendo de punto de partida para elegir nivel de cuantizacion en despliegues propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay MMLU, HumanEval, GSM8K, WER de ASR ni metricas de memoria o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del numero total de parametros del MoE base, que no se informa. En un MoE cuantizado a 3 bits el vocabulario y las capas de atencion suelen dominar el consumo, pero no hay cifras publicables.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probablemente si se dispone de memoria suficiente para los pesos en formato Basalt, pero sin datos de tamano del checkpoint no puede afirmarse nada concreto.
- Opciones de despliegue: libreria Basalt (`library_name: basalt`). vLLM, llama.cpp, Ollama y TGI no se mencionan y su compatibilidad no esta garantizada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sHEL1562/Qwen3.8-Flash-Next-ASR-GSQ-RCO-abliterated-IQ3_S-Q8PLE-Basalt (este) | MoE, cuantizado IQ3_S/Q8PLE | no disponible | qwen-community-1.0 | Hugging Face, 0 descargas |
| Shockem/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-IQ3_S-Q8PLE-Basalt (base) | MoE (heredado) | no disponible | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next (modelo original de la familia) | MoE, no disponible en esta ficha | no disponible | no disponible | no disponible |

El modelo se compara directamente con su checkpoint base en Hugging Face, que anade las capas de cuantizacion GSQ/RCO y abliteration; el modelo original de la familia Qwen3.8 Flash no esta documentado en la informacion suministrada, por lo que no puede contrastarse rendimiento ni parametros.

## Limitaciones y advertencias

- Informacion incompleta: no hay model card descriptiva, ni parametros, ni contexto, ni metricas; cualquier uso en produccion exige una evaluacion propia.
- Cuantizacion agresiva: IQ3_S con mezcla Q8PLE introduce perdida de precision notable frente a 8 o 16 bits, especialmente en tareas de razonamiento y de codigo.
- Modelo abliterated: la eliminacion del direccionamiento de rechazo incrementa el riesgo de contenido inapropiado, sesgos y respuestas inseguras; requiere filtros adicionales en produccion.
- ASR no verificado: la capacidad de transcripcion proviene del nombre del repositorio y del tag `asr`, sin especificacion de idiomas ni WER.
- Licencia: qwen-community-1.0 impone condiciones comunitarias, no estandares abiertos (Apache 2.0 o MIT); conviene revisar `LICENSE` antes de cualquier uso comercial.
- Ecosistema cerrado: el formato Basalt no es compatible con los runtimes habituales, lo que limita el despliegue y las herramientas de cuantizacion disponibles.
- Adopcion nula: 0 descargas y 0 likes indican ausencia de verificacion comunitaria.
- Riesgo de alucinacion: no evaluado; en derivados cuantizados y abliterated tiende a ser mayor.

## Enlaces

- Hugging Face: https://huggingface.co/sHEL1562/Qwen3.8-Flash-Next-ASR-GSQ-RCO-abliterated-IQ3_S-Q8PLE-Basalt
- Modelo base: https://huggingface.co/Shockem/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-IQ3_S-Q8PLE-Basalt
- Licencia (referenciada como `LICENSE` en el repositorio): https://huggingface.co/sHEL1562/Qwen3.8-Flash-Next-ASR-GSQ-RCO-abliterated-IQ3_S-Q8PLE-Basalt/blob/main/LICENSE
- Paper, blog o demo: no disponibles
