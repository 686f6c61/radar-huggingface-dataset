# veripazari/Nimbus

## Resumen

Nimbus es un paquete de tokenizer y processor de tipo BPE, no un modelo de lenguaje con pesos. Lo desarrolla Magibu AI Research, un grupo turco centrado en procesamiento de lenguaje natural para turco y otras lenguas de bajos recursos, y esta distribuido en Hugging Face por el usuario veripazari como archivo comunitario de la documentacion original. Su funcion es proporcionar una tokenizacion mas eficiente para turco y un pipeline multimodal (texto, imagen, video, razonamiento y llamadas a herramientas) compatible con la infraestructura de Qwen/Qwen3.8-27B.

El artefacto combina el vocabulario BPE propio de Magibu, de 65.536 unidades, con el tokenizer de Qwen/Qwen3.8-27B, que parte de 248.044 entradas. El resultado es un vocabulario final de 262.111 tokens, ampliado a 262.144 con tokens especiales, limitado a 2^18 entradas. Incluye un archivo de mapeo de identificadores que permite inicializar embeddings del modelo extendido a partir del modelo fuente durante el entrenamiento.

Su relevancia es acotada pero concreta: no sirve para inferencia directa, sino como componente de preprocesado para quien entrene o adapte un modelo Qwen3.8-27B al turco. La ficha describe el paquete tal como esta publicado; los datos de rendimiento, hardware y benchmarks no aplican al no contener pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE (ByteLevel) con processor multimodal; no incluye pesos de modelo |
| Parametros totales | no disponible (el repositorio no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base Qwen/Qwen3.8-27B) |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | Turco (tr); diseno orientado a turco y lenguas de bajos recursos |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible; se distribuyen ficheros de tokenizer, processor, plantilla de chat y `merged-to-original-token-ids.json` |

Datos de composicion del vocabulario:

| Campo | Valor |
|---|---:|
| Vocabulario del tokenizer destino (Qwen) | 248.044 |
| Vocabulario fuente de Magibu | 65.536 |
| Tokens nuevos inyectados | 44.670 |
| Tokens destino eliminados por limite | 30.603 |
| Vocabulario final del modelo | 262.111 |
| Total con tokens especiales | 262.144 |
| Reglas de merge anadidas desde la fuente | 147.768 |
| Reglas de merge del destino conservadas | 198.581 |

## Arquitectura y entrenamiento

El paquete se construye mediante una fusion de vocabularios BPE. Se parte del tokenizer de Qwen/Qwen3.8-27B y se inyectan 44.670 tokens nuevos procedentes del vocabulario Magibu de 65.536 unidades, descartando 30.603 tokens del destino para respetar el limite de 2^18 (262.144) entradas. La representacion del vocabulario Magibu se convierte al formato ByteLevel (`Ġ`) que espera la infraestructura de Transformers, y se anaden 147.768 reglas de merge de la fuente manteniendo 198.581 reglas del destino. Los nombres de clase tecnicos y el protocolo de tokens especiales se conservan para no romper la compatibilidad con Hugging Face Transformers.

El processor admite flujos de texto, imagen, video, razonamiento y llamadas a herramientas, y la plantilla de chat esta marcada con la identidad de Magibu AI y con el turco como idioma de respuesta por defecto. El fichero `merged-to-original-token-ids.json` mapea cada identificador del tokenizer fusionado a uno o varios identificadores del tokenizer fuente, lo que permite inicializar los embeddings del vocabulario extendido a partir del modelo original. No se documentan datos de entrenamiento, numero de tokens, composicion del corpus ni tecnicas de alineacion como RLHF o DPO, porque el artefacto no entrena ningun modelo.

## Capacidades

- Tokenizacion BPE optimizada para turco, con vocabulario propio de 65.536 unidades integrado en el de Qwen.
- Compatibilidad con `AutoTokenizer` y `AutoProcessor` de Transformers.
- Plantilla de chat integrada con turco como idioma de respuesta por defecto.
- Processor preparado para flujos multimodales: texto, imagen y video.
- Soporte declarado para flujos de razonamiento y de llamadas a herramientas (tool calling) a nivel de formato de prompt.
- Mapeo de identificadores para transferencia de embeddings entre el vocabulario fusionado y el original.
- No realiza generacion de texto, razonamiento, codigo ni matematicas por si mismo: esas capacidades dependen del modelo Qwen/Qwen3.8-27B sobre el que se use.

## Casos de uso

- Entrenamiento o fine-tuning de un Qwen3.8-27B adaptado al turco: se usa el tokenizer fusionado y `merged-to-original-token-ids.json` para inicializar los embeddings del vocabulario ampliado desde el modelo fuente, reduciendo el coste de adaptacion.
- Preprocesado de corpus turcos en pipelines de NLP: la tokenizacion BPE con vocabulario especifico mejora la relacion caracteres/token en turco frente al tokenizer original, lo que reduce la longitud efectiva de las secuencias.
- Construccion de asistentes conversacionales en turco: la plantilla de chat con idioma de respuesta por defecto en turco sirve como formato base para prompts de sistema y turnos multi-turno.
- Prototipado de pipelines multimodales: el processor admite entradas de imagen y video junto a texto, util para experimentar con modelos que acepten esos formatos.
- Formateo de prompts para agentes con tool calling: el processor genera las secuencias de llamada a herramientas segun el protocolo del modelo base, lo que facilita integrar funciones externas en flujos de agentes.
- Investigacion sobre eficiencia de tokenizacion en lenguas de bajos recursos: los datos de fusion (tokens inyectados, eliminados y reglas de merge) permiten reproducir y comparar estrategias de extension de vocabulario.
- Archivado y trazabilidad de artefactos de NLP: el repositorio conserva licencia, metadatos y referencias al origen, util para equipos que necesitan auditar la procedencia de un tokenizer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paquete no contiene pesos de modelo, por lo que no procede medir MMLU, HumanEval, GSM8K ni metricas equivalentes. Tampoco se documentan mediciones de compresion de tokens (tokens por palabra en turco) ni comparativas de fertilidad frente al tokenizer original.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el paquete solo contiene ficheros de tokenizer y processor, que ocupan del orden de megabytes y se cargan en CPU.
- GPU recomendadas: no aplica para el tokenizer. Para el modelo base Qwen/Qwen3.8-27B, los requisitos dependen de sus pesos y cuantizacion, datos no incluidos en esta informacion.
- GPU de consumo: el tokenizer funciona en cualquier maquina; el modelo base requiere hardware acorde a su tamano, no especificado aqui.
- Despliegue: se integra con Transformers (`AutoTokenizer`, `AutoProcessor`). Su uso en vLLM, llama.cpp, Ollama o TGI depende de que esos motores acepten el tokenizer fusionado y el vocabulario extendido, lo que no se documenta en la informacion disponible.
- Latencia y throughput: no disponibles; no hay pesos ni mediciones publicadas.

## Comparativa con modelos similares

| Artefacto | Tipo | Vocabulario | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Nimbus (veripazari) | Tokenizer/processor BPE fusionado | 262.144 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B (tokenizer original) | Tokenizer del modelo base | 248.044 | no disponible en esta informacion | Hugging Face |
| magibu/Nimbus (original) | Tokenizer/processor BPE de origen | 65.536 fuente | Apache 2.0 segun la model card | Hugging Face |

No se dispone de datos de rendimiento comparado entre estos artefactos, ni de otros tokenizers turcos con los que contrastar metricas de fertilidad o cobertura.

## Limitaciones y advertencias

- No es un modelo: no genera texto ni responde prompts por si mismo; requiere un modelo base compatible con el vocabulario extendido.
- El repositorio figura con 0.0 GB y 0 descargas, lo que sugiere que los ficheros pueden no estar completamente subidos o que el artefacto no se ha validado en uso real.
- El limite de 2^18 tokens obligo a eliminar 30.603 tokens del vocabulario destino; cualquier texto que dependiera de esos tokens se tokenizara de forma distinta y podria degradar el rendimiento respecto al modelo original.
- El mapeo de identificadores es imprescindible para inicializar embeddings; usarlo de forma incorrecta produce embeddings mal alineados y perdida de calidad en el fine-tuning.
- La model card esta redactada en turco y no documenta sesgos, tasas de alucinacion ni evaluaciones; esas propiedades dependen del modelo sobre el que se aplique.
- El soporte linguistico declarado se limita al turco; no hay evidencia de cobertura para castellano ni para otras lenguas.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de atribucion y revisar los ficheros `LICENSE` y `NOTICE` del repositorio.
- El paquete se presenta como una redistribucion rebautizada del tokenizer de Magibu; conviene verificar la proveniencia y el estado del repositorio original antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/Nimbus
- Repositorio original de Magibu: https://huggingface.co/magibu/Nimbus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Web de Magibu AI: https://magibu.ai
- Hugging Face de Magibu: https://huggingface.co/magibu
- Plataforma de distribucion: https://veripazari.com.tr
