# Peter84626/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF es una distribucion en formato GGUF de un modelo de lenguaje de 4.326 millones de parametros (4,3B) publicado por el usuario Peter84626 en Hugging Face. El modelo deriva del checkpoint xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, que a su vez combina componentes de la familia Qwen3.5 con destilacion de un modelo DeepSeek V4 Pro. La version aqui descrita ha sido cuantizada por mradermacher y publicada bajo licencia Apache 2.0.

Se trata de un modelo de texto con capacidades declaradas de razonamiento, matematicas, STEM y soporte multimodal (se incluyen ficheros mmproj para vision). La etiqueta "heretic/uncensored/abliterated" indica que se ha aplicado una tecnica de abliteration o supresion de rechazos para reducir los filtros de seguridad del modelo base, lo que lo orienta a casos de uso donde se requiere baja censura en las respuestas.

Por su tamano (4,3B parametros) y su empaquetado en GGUF con cuantizaciones desde Q2_K hasta f16, el modelo esta pensado para inferencia local en hardware de consumo. Es relevante para desarrolladores que buscan un modelo pequeno, multilingue (en, zh, ko, ja, es, ru), con capacidades de razonamiento y sin restricciones de contenido, desplegable en llama.cpp, Ollama o TGI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tags; detalles no disponibles) |
| Parametros totales | 4.326.350.848 (4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 41,0 GB con multiples cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del repositorio, que apuntan a la familia Qwen3.5 y a un proceso de destilacion desde DeepSeek V4 Pro. Los tags incluyen "reasoning", "distillation", "sft", "mtp", "math" y "stem", lo que sugiere un entrenamiento supervisado (SFT) sobre datos de razonamiento, matematicas y disciplinas STEM, con posible uso de multi-token prediction (MTP). No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

El checkpoint base ha sido sometido a una tecnica de abliteration o "heretic" que elimina o atenua la direccion de rechazo en el espacio de activaciones, reduciendo la tendencia del modelo a negarse a responder. Esta modificacion se aplica sobre los pesos y no consta documentacion tecnica del procedimiento exacto. La cuantizacion GGUF la realiza mradermacher con su pipeline habitual (convert_type hf, output_tensor_quantised 1), e incluye ficheros mmproj para capacidades multimodales.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento (etiquetas think, segun los tags "reasoning").
- Matematicas y problemas STEM, reforzados por el entrenamiento declarado.
- Capacidades multimodales (vision) mediante los ficheros mmproj incluidos.
- Multilingue en ingles, chino, coreano, japones, espanol y ruso.
- Respuestas sin censura o con filtros de rechazo atenuados (abliterated).
- Destilacion de un modelo mayor (DeepSeek V4 Pro) para transferir capacidades de razonamiento.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente local de razonamiento: desplegado en llama.cpp u Ollama en una GPU de consumo, el modelo puede resolver problemas de matematicas y logica paso a paso gracias a su modo de pensamiento y a los 4,3B parametros que caben en cuantizaciones Q4.
- Generacion de codigo y scripts en entornos sin conexion: su tamano reducido permite ejecutarlo en portatiles con GPU de 8 GB, util para autocompletado y explicacion de codigo en local.
- Traduccion y atencion al cliente multilingue: cubre seis idiomas (en, zh, ko, ja, es, ru), adecuado para chatbots que atienden usuarios en espanol y otras lenguas con un unico modelo pequeno.
- Analisis de documentos con imagenes: los ficheros mmproj habilitan entrada visual, util para extraer informacion de capturas, diagramas o formularios en pipelines de digitalizacion.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated, sirve para estudiar el comportamiento de modelos sin filtros de rechazo y comparar con sus versiones alineadas.
- Prototipado rapido de aplicaciones de IA: su licencia Apache 2.0 y su empaquetado GGUF facilitan integrarlo en demos y pruebas de concepto sin coste de licencia.
- Generacion de contenido creativo sin restricciones: para guiones, ficcion o material editorial donde los filtros de seguridad estandar resultan limitantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,1 GB (Q2_K) y 8,8 GB (f16); las cuantizaciones recomendadas Q4_K_M ocupan 2,9 GB y Q5_K_M 3,3 GB.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) para cuantizaciones Q4/Q5; A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas; las cuantizaciones Q2/Q3 caben incluso en 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (TGI, segun tags), transformers con el checkpoint base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF | 4,3B | no disponible | Apache 2.0 | Version GGUF abliterated, multilingue, con vision |
| Qwen3.5-4B (base de la familia) | ~4B | no disponible | Apache 2.0 | Modelo original alineado, sin abliteration |
| Llama 3.2 3B Instruct | 3,2B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | Alternativa pequena alineada, solo texto |
| Phi-3.5-mini | 3,8B | 128K (segun documentacion publica de Microsoft) | MIT | Enfocado a razonamiento y codigo |

La comparativa se limita a datos generales de categoria; no se dispone de resultados de benchmarks de este checkpoint concreto para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Al ser un modelo abliterated, la supresion de rechazos puede aumentar la probabilidad de generar contenido danino, ofensivo o inexacto; no es adecuado para produccion orientada al publico sin moderacion adicional.
- Riesgo de alucinacion elevado por su tamano reducido (4,3B) y por la destilacion; requiere verificacion factual en usos criticos.
- La longitud de contexto no esta documentada; no se debe asumir una ventana larga sin comprobacion empirica.
- Aunque la licencia es Apache 2.0, el modelo base y los datos de entrenamiento pueden arrastrar obligaciones o restricciones no documentadas; conviene revisar la trazabilidad antes de uso comercial.
- El multilingue esta declarado pero no evaluado; el rendimiento en espanol puede ser inferior al de modelos entrenados especificamente en esa lengua.
- No se documenta soporte de tool calling ni de agentes, por lo que no se debe asumir su disponibilidad en pipelines automatizados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria; usar con cautela en entornos de produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Peter84626/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
