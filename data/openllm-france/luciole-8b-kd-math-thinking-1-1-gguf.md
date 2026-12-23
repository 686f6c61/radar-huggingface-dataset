# OpenLLM-France/Luciole-8B-KD-Math-Thinking-1.1-GGUF

## Resumen

Luciole-8B-KD-Math-Thinking-1.1-GGUF es la version cuantizada en formato GGUF del modelo Luciole-8B-KD-Math-Thinking-1.1, desarrollado por LINAGORA dentro del consorcio OpenLLM-France (proyecto France2030, financiado por Bpifrance). Se trata de un modelo de generacion de texto de 8.360.209.920 parametros (aproximadamente 8,36 mil millones), orientado a matematicas y razonamiento con un modo de pensamiento explicito, y especializado en frances e ingles.

El modelo parte del modelo base Luciole-8B-KD-Math-Thinking-1.1, que a su vez emplea destilacion de conocimiento (KD) sobre un modelo de 8B con capacidades matematicas reforzadas. La version GGUF esta pensada para inferencia local y despliegue en entornos con recursos limitados mediante llama.cpp y ecosistemas compatibles, y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que ofrece un modelo abierto, con licencia permisiva y soporte nativo de frances, con un modo de razonamiento que puede utilizarse en tareas de matematicas, generacion de codigo y resolucion de problemas paso a paso, todo ello ejecutable en hardware de consumo gracias a la cuantizacion GGUF. El repositorio tiene un tamano de 73,7 GB, lo que indica la presencia de multiples niveles de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible) |
| Parametros totales | 8.360.209.920 (aproximadamente 8,36B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (multiples niveles; el repo ocupa 73,7 GB, niveles concretos no disponibles) |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de un transformer de aproximadamente 8,36B de parametros. El sufijo "KD" del nombre indica que el modelo se ha entrenado mediante destilacion de conocimiento (knowledge distillation), y "Math-Thinking" indica una especializacion en matematicas con modo de razonamiento explicito (etiquetas think).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal en la informacion proporcionada. El modelo se distribuye como version cuantizada del modelo base mediante llama.cpp, y la model card advierte de un bug actual en llama.cpp (issue 30518) que impide su uso con Ollama hasta que se corrija.

## Capacidades

- Generacion de texto conversacional en frances e ingles.
- Razonamiento matematico con modo de pensamiento explicito (etiquetas think).
- Resolucion de problemas paso a paso mediante razonamiento multi-paso.
- Generacion de codigo (capacidad implicita en modelos de la familia, no documentada explicitamente en la informacion disponible).
- Soporte de conversaciones multi-turno (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades de tool calling / function calling: no documentadas en la informacion disponible.
- Capacidades de agentes: no documentadas en la informacion disponible.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Tutoria matematica en frances: el modelo puede resolver problemas matematicos paso a paso mostrando su razonamiento mediante el modo thinking, lo que resulta adecuado para entornos educativos francoparlantes gracias a su soporte nativo de frances.
- Inferencia local en hardware de consumo: al estar en formato GGUF, puede ejecutarse con llama.cpp en portatiles o estaciones de trabajo con GPU consumer, permitiendo prototipado sin depender de la nube.
- Generacion de codigo asistida en entornos con requisitos de soberania de datos: su licencia Apache 2.0 y su origen europeo (consorcio OpenLLM-France) lo hacen adecuado para proyectos que exigen control sobre la infraestructura.
- Chatbot conversacional bilingue frances-ingles: el tag "conversational" y el soporte de ambos idiomas permiten desplegar asistentes multi-turno en atencion al usuario.
- Investigacion en destilacion de conocimiento: el modelo sirve como referencia para estudiar el efecto de la KD en modelos de 8B especializados en matematicas.
- Evaluacion comparativa de cuantizaciones GGUF: el repositorio con multiples niveles de cuantizacion (73,7 GB en total) permite medir el impacto de la cuantizacion en el rendimiento matematico.
- Integracion en pipelines de generacion de texto con endpoints compatibles: el tag "endpoints_compatible" facilita su despliegue en infraestructuras de inferencia estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 8,36B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 5-6 GB de VRAM, pero este dato no se confirma en la informacion proporcionada.
- GPU recomendadas: no especificadas en la informacion disponible.
- Cabe en GPU consumer: si, al estar en formato GGUF y con 8,36B de parametros es viable en GPU consumer, aunque los niveles concretos de cuantizacion y sus requisitos no se detallan.
- Opciones de despliegue: llama.cpp (soporte confirmado); Ollama no es funcional actualmente debido al bug de llama.cpp (issue 30518). vLLM, TGI y otros no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria (8B, abierto, licencia permisiva, soporte de frances) con otros modelos de la familia Luciole y con modelos abiertos de ~8B, pero no se aportan cifras que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Luciole-8B-KD-Math-Thinking-1.1-GGUF | 8,36B | No disponible | Apache 2.0 | Hugging Face (GGUF) |
| Luciole-8B-KD-Math-Thinking-1.1 (base) | 8,36B | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de ~8B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de generacion de texto; no se aportan evaluaciones especificas de fidelidad.
- Limitaciones de contexto o idioma: solo se declaran frances e ingles; el rendimiento en otros idiomas no esta garantizado. La longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del proyecto France2030 y la atribucion a LINAGORA SAS.
- Caveat importante para produccion: la model card advierte de que actualmente es imposible usar el modelo con Ollama debido a un bug en llama.cpp (issue 30518); hasta que se corrija, el despliegue via Ollama no es funcional.
- El modelo es una version cuantizada: la cuantizacion puede degradar el rendimiento matematico respecto al modelo base en precision completa, aunque no se aportan mediciones.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su soporte en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/OpenLLM-France/Luciole-8B-KD-Math-Thinking-1.1-GGUF
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-8B-KD-Math-Thinking-1.1
- Seccion de prueba con Ollama del modelo base: https://huggingface.co/OpenLLM-France/Luciole-8B-KD-Math-Thinking-1.1#test-with-ollama
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Issue de llama.cpp sobre el bug de Ollama: https://github.com/ggml-org/llama.cpp/issues/30518
