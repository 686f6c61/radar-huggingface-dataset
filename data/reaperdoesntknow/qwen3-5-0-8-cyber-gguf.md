# reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF

## Resumen

Qwen3.5-0.8-Cyber-GGUF es una publicacion de la comunidad que empaqueta el modelo Qwen/Qwen3.5-0.8B en formato GGUF con cinco niveles de cuantizacion (BF16, Q8_0, Q6_K, Q4_K_M y Q2_K_L), ademas de un proyector multimodal opcional (BF16-mmproj). La sube el usuario reaperdoesntknow como parte de una coleccion de modelos de ciberseguridad denominada CIx. El modelo base tiene 752.393.024 parametros y una ventana de contexto no documentada en la informacion disponible.

El problema que resuelve es el despliegue local de un modelo de menos de 1.000 millones de parametros en entornos con recursos limitados: el binario de cuantizacion Q4_K_M ocupa aproximadamente 529 MB, y el Q2_K_L baja a 484 MB, lo que permite ejecucion en CPU y en GPU consumer. El autor no documenta el conjunto de datos de fine-tuning ni resultados de evaluacion, de modo que la etiqueta "Cyber" debe interpretarse como nombre de variante del repositorio y no como una afirmacion verificada de capacidades.

Su relevancia actual es principalmente practica: se trata de un artefacto reproducido de forma reproducible con llama.cpp y Ollama, util para prototipado de bajo coste y comparativas de cuantizacion. El repo acumula 20.690 descargas y 2 likes a fecha de la ultima actualizacion (24 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se documenta en la informacion proporcionada; derivada del modelo base Qwen/Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 (metadatos del Hub) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (1,52 GB), Q8_0 (812 MB), Q6_K (630 MB), Q4_K_M (529 MB), Q2_K_L (484 MB); proyector multimodal BF16-mmproj (207 MB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion proporcionada no documenta la arquitectura interna. Se trata de una conversion a GGUF del modelo base Qwen/Qwen3.5-0.8B, cuyo desarrollo corresponde a Qwen (Alibaba). El repositorio registra como herramientas de conversion Unsloth y llama.cpp, pero no detalla la receta de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si se aplicaron fases de alineamiento como RLHF o DPO.

El historial publico tampoco documenta el conjunto de datos de fine-tuning empleado para la variante. La model card del autor indica explicitamente que no hay resultados de evaluacion ni documentacion del proceso de ajuste, por lo que cualquier afirmacion sobre capacidades especificas de ciberseguridad en esta variante no esta respaldada por artefactos publicados. Ademas del modelo de lenguaje, el repositorio incluye un proyector multimodal (mmproj) y configuracion con componentes de vision, si bien el propio autor advierte de que la ruta multimodal de extremo a extremo no ha sido validada para esta version.

## Capacidades

- Generacion de texto en modo conversacional, segun el identificador de la pipeline (text-generation) y la etiqueta "conversational".
- Razonamiento y generacion de codigo: no documentados de forma especifica para esta variante.
- Matematicas: no documentadas.
- Tool calling y function calling: no documentados.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (idiomas no disponibles).
- Multimodalidad: existe un proyector BF16 (mmproj) con configuracion que incluye componentes de vision, pero la ruta de extremo a extremo no esta validada; debe verificarse localmente antes de depender de ella.

## Casos de uso

- Prototipado en portatiles o entornos sin GPU: con 529 MB en Q4_K_M o 484 MB en Q2_K_L, el modelo se puede ejecutar con llama.cpp en CPU, lo que permite probar prompts conversacionales en maquinas modestas.
- Experimentacion con modelos de menos de 1.000 millones de parametros: sirve como banco de pruebas para comparar calidad frente a memoria ocupada entre niveles de cuantizacion (BF16 a Q2_K_L) en pipelines de desarrollo.
- Despliegue en aplicaciones de escritorio o embebidas: las cuantizaciones pequenas y la licencia Apache-2.0 permiten empotrar el modelo en herramientas locales de asistencia o autocompletado sin costes de servicio gestionado.
- Filtros de texto y clasificacion ligera: el tamanio y la latencia de un modelo de 0,75B hacen viable procesar lotes de mensajes o registros en pipelines locales de bajo presupuesto, siempre que se valide la calidad frente a alternativas.
- Comparativas de cuantizacion reproducibles: el repositorio publica cinco variantes con tamanios conocidos, por lo que sirve para medir el efecto de la cuantizacion en perplejidad o en evaluaciones internas del equipo.
- Generacion de borradores para revision humana: en tareas de redaccion asistida o resumenes cortos, con salida revisada por una persona y sin uso como fuente de verdad.
- Verificacion experimental de la ruta multimodal: el proyector BF16-mmproj permite probar si la entrada de imagen funciona en llama.cpp, pero el autor recomienda validarlo antes de usarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara expresamente que el repositorio no incluye resultados de evaluacion ni lineas base de comparacion, y tampoco se ha documentado el dataset de fine-tuning.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB para BF16; entre 812 MB y 484 MB para las cuantizaciones Q8_0, Q6_K, Q4_K_M y Q2_K_L, sin contar el contexto ni el proyector multimodal (207 MB).
- GPU recomendadas: no disponibles en la documentacion. Por el tamanio, cualquier GPU consumer moderna (Inferior a 8 GB) puede alojar el modelo con margen; se recomienda verificar en la practica.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual, incluso con cuantizaciones BF16.
- Opciones de despliegue: llama.cpp (llama-cli con flag --jinja) y Ollama (ollama run hf.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF:Q4_K_M). Tambien es compatible con endpoints, segun las etiquetas del repositorio.
- Latencia y throughput estimados: no disponibles (no se publican medidas).

## Comparativa con modelos similares

No hay datos de benchmarks en la informacion proporcionada que permitan una comparativa de rendimiento. A continuacion se ofrece una comparativa estructural limitada a los datos disponibles del repositorio y de su modelo base.

| Modelo | Parametros | Contexto | Cuantizaciones GGUF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF | 752.393.024 | No disponible | BF16, Q8_0, Q6_K, Q4_K_M, Q2_K_L (+ mmproj) | Apache-2.0 | Hugging Face (GGUF, llama.cpp, Ollama) |
| Qwen/Qwen3.5-0.8B (base) | 752.393.024 | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Otros modelos de menos de 1.000 millones de parametros | No disponible | No disponible | No disponible | No disponible | No disponible |

Para elegir entre alternativas sera necesario ejecutar evaluaciones propias sobre tareas representativas, ya que el repositorio no publica comparativas ni lineas base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. El autor advierte de que las salidas pueden ser incorrectas, incompletas, sesgadas o inseguras.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks ni documentacion del dataset, no puede acotarse el comportamiento en tareas sensibles.
- Limitaciones de contexto e idioma: la ventana de contexto y los idiomas soportados no estan disponibles en la informacion publicada.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion, con las obligaciones habituales de atribucion y avisos; no debe interpretarse como aprobacion para usos sensibles. El autor desaconseja expresamente usar el modelo como fuente autorizada en decisiones de seguridad, legales, medicas u operativas.
- Ruta multimodal sin verificar: la mera presencia del mmproj no implica que la entrada de imagen funcione de extremo a extremo en esta release.
- Calidad dependiente de la cuantizacion: la cuantizacion reduce memoria, pero puede alterar la calidad de salida; en particular, Q2_K_L tiene una perdida esperada mayor.
- Estado de evaluacion: sin benchmarks publicados ni receta de fine-tuning documentada; la etiqueta "Cyber" no debe leerse como una afirmacion verificada de capacidades.
- Uso en produccion: se recomienda validar en el caso de uso concreto antes de depender del modelo, y monitorear las salidas si se despliega en un servicio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Coleccion CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
