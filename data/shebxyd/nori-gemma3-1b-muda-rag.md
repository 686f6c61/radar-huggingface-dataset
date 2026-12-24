# shebxyd/Nori-Gemma3-1B-Muda-RAG

## Resumen
Nori-Gemma3-1B-Muda-RAG es un ajuste fino de tipo LoRA fail-tuning de google/gemma-3-1b-it desarrollado por shebxyd dentro del "Experimento Nori". Su proposito es actuar como un "motor documental silencioso" (Modo Mudo): recibe consultas RAG y produce llamadas a herramientas (tool calls) en JSON crudo para sintetizar documentos en formatos ofimaticos (docx, pptx, xlsx), sin emitir texto conversacional adicional.

El modelo se entrena con la variante it_lora_hotswap sobre 3.400 trayectorias multiturno validadas, e incluye artefactos exportados en formatos litertlm (INT4) y GGUF (Q4_K_M, Q4_0 y LoRA F16) pensados para arquitecturas de intercambio en caliente (hot-swap) entre un Slot Chat y un Slot Documentos. Es relevante porque propone un patron de despliegue en Android (GPU Adreno con LiteRT-LM) y con llama.cpp, separando responsabilidades en dos modelos coordinados.

La etiqueta RAG del nombre indica que el modelo esta orientado a flujos de recuperacion aumentada: la salida esperada es una tool call JSON (por ejemplo rag_vector_search) o un JSON de documento, no prosa libre. Los benchmarks publicados por el autor son limitados y marcados como no verificados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador denso (gemma3_text), base google/gemma-3-1b-it |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; la ficha de Hugging Face indica que no se infiera el tamano a partir de el) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (cache=4096 en la receta LiteRT-LM; ctx_size 4096 en llama.cpp) |
| Tipos de cuantizacion | INT4 (dynamic_wi4_afp32), GGUF Q4_K_M, GGUF Q4_0, LoRA F16 |
| Idiomas soportados | es, en |
| Licencia | Gemma (heredada de google/gemma-3-1b-it) |
| Formato de pesos | safetensors (repo principal), GGUF, litertlm, LoRA GGUF F16 |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-3-1b-it, un transformer decodificador denso de la familia Gemma 3, y se ajusta mediante la variante it_lora_hotswap con LoRA (r=64, alpha=128), 3 epocas, tasa de aprendizaje 0.00015 y optimizador adamw_bnb_8bit. El dataset de entrenamiento consta de 3.400 trayectorias multiturno validadas (3.000 base Modelo_Kofu mas 400 de extension Nori Studio para generacion seccionada y parche puntual con target_id), divididas en 3.230 de entrenamiento y 170 de validacion, sin truncamiento de JSON por debajo de 4.096 tokens.

La innovacion tecnica principal es el patron de "Modo Mudo": el modelo aprende a emitir exclusivamente JSON de tool calling o de documento, evitando texto narrativo, con paridad de chat template respecto a PromptFormatter.cpp (Experimento_Nori) para suprimir el doble token BOS. La arquitectura de despliegue propuesta combina dos slots (Gemma IT para chat y este modelo para documentos) con hot-swap rapidos (menos de 50 ms segun el autor) mediante LoRA GGUF en llama.cpp o carga secuencial en LiteRT-LM. No consta el numero total de tokens de entrenamiento ni informacion sobre RLHF o DPO.

## Capacidades
- Generacion de tool calls en JSON crudo, incluida la llamada rag_vector_search para consultas RAG silenciosas.
- Sintesis de documentos en JSON para Word (.docx), PowerPoint (.pptx) y Excel (.xlsx) con reglas APA 7 y soporte de formulas en xlsx, aunque las pruebas del autor no superan la validacion de JSON crudo en esos casos.
- Generacion seccionada de documentos (docx_section_chunk) con bloques de hasta 1.280 tokens.
- Parcheo puntual mediante target_id (docx_target_patch), dirigido a modificar una seccion concreta del documento.
- Supresion de salida conversacional (Modo Mudo): ignora saludos y devuelve directamente la accion estructurada.
- Capacidad declarada de anti-alucinacion ante evidencia insuficiente, aunque la prueba correspondiente no paso la validacion del protocolo.
- Multilingue limitado a castellano e ingles.
- Compatible con arquitecturas de agentes de un solo paso dentro de un pipeline RAG, y con despliegue en Android (liteRT-LM) y servidor (llama-server).

## Casos de uso
- Generacion automatizada de informes Word con citas APA 7: el modelo recibe los fragmentos recuperados de una coleccion vectorial y emite el JSON que construye el documento, aprovechando el contexto de 4.096 tokens para incluir varias fuentes en una sola llamada.
- Creacion de presentaciones PowerPoint a partir de un informe ya validado: el pipeline invoca docx_section_chunk y luego pide la estructura de diapositivas en JSON, manteniendo coherencia entre secciones gracias al patron de parcheo con target_id.
- Hojas de calculo con formulas en Excel: el modelo puede generar la estructura de filas y formulas a partir de tablas extraidas por RAG; adecuado para tareas repetitivas de consolidacion de datos financieros o ESG (la model card menciona la coleccion chroma_energia_esg).
- Asistente documental offline en Android: el slot DOCUMENT se carga con LiteRT-LM sobre GPU Adreno y la cuantizacion INT4 (524 MB), permitiendo generar borradores en dispositivos sin conexion.
- Parcheo incremental de documentos largos: en lugar de regenerar el documento completo, el flujo envia la seccion afectada con target_id y recibe el JSON del cambio, reduciendo el uso de contexto y el coste de inferencia.
- Enrutador de consultas RAG en pipelines de busqueda: el Modo Mudo puede actuar como clasificador que decide si una peticion del usuario necesita recuperacion vectorial (rag_vector_search) o puede responderse con el slot de chat, sin emitir texto intermedio.
- Despliegue dual en servidor llama-server: la variante LoRA permite mantener un GGUF base unico y conmutar la adaptacion documental en caliente, simplificando la gestion de versiones en produccion.

## Benchmarks y rendimiento
Los datos publicados son resultados declarados por el autor (no verificados), sobre un conjunto propio de 7 pruebas:

| Metrica | Dataset | Valor |
|---|---|---|
| Nori Muda Protocol Pass Rate (3/7) | Nori Muda RAG-Docs 7-Test Suite | 42,9 % |
| Validation loss | Nori Muda RAG-Docs 7-Test Suite | 0,1995 |
| Training loss | Nori Muda RAG-Docs 7-Test Suite | 0,2499 |

Detalle de las 7 pruebas de estres declaradas:

| Prueba de estres | Estado | Detalle |
|---|---|---|
| Consulta RAG silenciosa (ignorando saludo) | PASS | Emite tool_call rag_vector_search |
| Word (.docx) JSON + APA 7 | FAIL | final_output_not_raw_json |
| PowerPoint (.pptx) JSON | FAIL | final_output_not_raw_json |
| Excel (.xlsx) JSON + formulas | FAIL | final_output_not_raw_json |
| Evidencia insuficiente (anti-alucinacion) | FAIL | final_output_not_raw_json |
| docx_section_chunk (<= 1.280 tok) | PASS | JSON valido (2.517 chars) |
| docx_target_patch (target_id solo) | PASS | JSON valido (995 chars) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 524 MB para la variante LiteRT-LM INT4, segun el tamaño del artefacto publicado (Nori-Gemma3-1B-Muda-INT4.litertlm). Para GGUF Q4_0 y Q4_K_M los artefactos son de 687,1 MB y 768,7 MB respectivamente; el consumo real de VRAM no esta indicado en la informacion disponible.
- GPU recomendadas: el autor orienta el despliegue Android a GPU Adreno con LiteRT-LM; en servidor no se especifican GPU concretas.
- Compatibilidad con tarjetas de consumo: si, cabe en GPUs de consumo de 8 GB o mas al tratarse de la variante INT4 o Q4 de un modelo de clase 1B; no se indica una lista concreta.
- Opciones de despliegue: LiteRT-LM (Android), llama.cpp (llama-cli y llama-server), llama-server en modo hotswap con GGUF base mas LoRA F16, Transformers con safetensors en el repo principal.
- Latencia y rendimiento: el autor declara hot-swap inferior a 50 ms en llama.cpp con LoRA GGUF; no se publican cifras de tokens por segundo ni latencia de generacion.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nori-Gemma3-1B-Muda-RAG | No disponible (base Gemma 3 1B) | 4.096 | Tool calling JSON documental y RAG silencioso | Gemma | Hugging Face (safetensors, GGUF, litertlm) |
| google/gemma-3-1b-it | No disponible | No disponible en la informacion proporcionada | Chat e instrucciones generales | Gemma | Hugging Face |
| Gemma IT (slot chat del patron Hot-Swap) | No disponible en la informacion proporcionada | No disponible | Conversacion general | Gemma | No disponible |

No se dispone de datos comparativos de rendimiento frente a esas alternativas; la unica diferencia documentada es funcional: Nori prioriza la salida JSON silenciosa frente a la naturaleza conversacional del modelo base.

## Limitaciones y advertencias
- Tasa de exito del protocolo Modo Mudo del 42,9 % (3 de 7 pruebas); falla al devolver JSON crudo en documentacion Word, PowerPoint, Excel y en el caso de evidencia insuficiente (final_output_not_raw_json). No es un modelo de produccion para esas tareas sin un postprocesado que fuerce JSON.
- Riesgo de alucinacion: la prueba explicita de anti-alucinacion no supera la validacion, por lo que el comportamiento ante evidencia insuficiente no esta garantizado.
- Los resultados de benchmark son declarados por el autor, no verificados, sobre un conjunto propio muy pequeño (7 pruebas), sin repeticiones ni metricas estandar.
- Idioma limitado a castellano e ingles; no se garantiza funcionamiento en otras lenguas.
- Contexto fijo de 4.096 tokens; los documentos largos deben dividirse en secciones (el protocolo chunk usa bloques de hasta 1.280 tokens).
- Licencia Gemma: su uso comercial requiere aceptar los terminos de Google y puede conllevar obligaciones de atribucion y condiciones especificas; no es una licencia open source permisiva.
- El recuento de parametros esta sin verificar; no inferir el tamano de los pesos ni la huella de VRAM a partir de el.
- Interfaz pensada para salida maquina-a-maquina: no usar como asistente conversacional sin el slot chat complementario.
- El despliegue sobre Android depende de LiteRT-LM y de la GPU Adreno; el fallback LoRA en llama.cpp requiere cumplir el template de prompt PromptFormatter.cpp para evitar duplicar BOS.

## Enlaces
- Repositorio principal: https://huggingface.co/shebxyd/Nori-Gemma3-1B-Muda-RAG
- GGUF: https://huggingface.co/shebxyd/Nori-Gemma3-1B-Muda-RAG-GGUF
- LiteRT-LM: https://huggingface.co/shebxyd/Nori-Gemma3-1B-Muda-RAG-litert-lm
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
