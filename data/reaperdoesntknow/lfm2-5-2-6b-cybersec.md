# reaperdoesntknow/LFM2.5-2.6B-CyberSec

## Resumen
LFM2.5-2.6B-CyberSec es un ajuste fino del modelo base LiquidAI/LFM2.5-2.6B, publicado por el usuario reaperdoesntknow, orientado a generacion de texto conversacional sobre tematicas de ciberseguridad en ingles. Segun la model card, el checkpoint esta asociado al dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset y se distribuye en dos formatos: pesos Transformers/Safetensors y exportaciones GGUF en F16, Q8_0 y Q4_K_M.

El modelo resuelve un caso de uso acotado: probar localmente como responde un modelo pequeno de 2.6B de parametros a instrucciones de seguridad informatica y comparar ese comportamiento frente al modelo base sin ajustar. Su relevancia practica radica en que el repositorio empaqueta Transformer y GGUF en un unico espacio, lo que permite desplegar en llama.cpp u Ollama sin conversiones adicionales, y en que un modelo de 2.6B es susceptible de ejecutarse en GPU de consumo.

El autor lo clasifica explicitamente como una publicacion de investigacion: no se publican resultados de benchmarks, comparativas con baseline ni evaluaciones de seguridad. Por tanto, la ficha debe leerse como una descripcion estructural del repositorio y no como aval de capacidad en ciberseguridad.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (etiqueta del repositorio: lfm2); arquitectura interna detallada no disponible |
| Parametros totales | 2.600 millones aproximados, segun el nombre del checkpoint; el dato no esta verificado en la model card |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF F16, Q8_0 y Q4_K_M; bloque de cuantizacion bitsandbytes 4-bit en la configuracion de Transformers |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF |

## Arquitectura y entrenamiento
El checkpoint se construye sobre LiquidAI/LFM2.5-2.6B, del que no se documenta en esta ficha la arquitectura interna, el numero de capas, el tipo de atencion ni la longitud maxima de contexto. El repositorio declara la etiqueta lfm2 y la libreria transformers. La model card no detalla el proceso de entrenamiento, los hiperparametros, el numero de tokens vistos, la composicion del dataset ni si se aplico RLHF, DPO o alguna tecnica de preferencia; estos datos figuran como no disponibles. El export a GGUF y los tags unsloth sugieren un flujo de ajuste fino y cuantizacion en cuatro y ocho bits, pero la card no acredita el metodo exacto.

La unica referencia a datos de entrenamiento es el dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, registrado en los metadatos. El autor advierte que la presencia de esa etiqueta y la existencia de las exportaciones no demuestran por si solas una mejora en capacidad de ciberseguridad. Tampoco se documentan comprobaciones de contaminacion, particiones de test retenidas ni criterios de seleccion de checkpoint. En el plano tecnico destacable, la configuracion incluye bitsandbytes y un unico repositorio sirve tanto para el runtime de Transformers como para llama.cpp con `--jinja`, lo que evita reexportar pesos.

## Capacidades
- Generacion de texto conversacional en ingles con plantilla de chat (`apply_chat_template`).
- Respuesta a instrucciones tecnicas de ciberseguridad: la model card incluye un ejemplo sobre defensa en profundidad.
- Ajuste fino sobre datos de instruccion de seguridad informatica, segun los metadatos del dataset.
- Ejecucion en dos stacks: Transformers con safetensors y llama.cpp/Ollama con GGUF.
- Compatibilidad con endpoints, segun el tag endpoints_compatible.
- Soporte de `tool calling` o `function calling`: no disponible en la informacion proporcionada.
- Capacidades de agentes o razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible.
- Multilingue: limitado al ingles declarado.
- Vision o audio: no disponibles.

## Casos de uso
- Evaluacion comparativa frente al modelo base: ejecutar el mismo conjunto de prompts de ciberseguridad contra `LiquidAI/LFM2.5-2.6B` y contra este checkpoint para medir si el ajuste cambia el estilo y la precision de las respuestas. El autor propone explicitamente esta comparacion como uso previsto.
- Chats locales de estudio de ciberseguridad: desplegar la version Q4_K_M con Ollama para consultar conceptos como defensa en profundidad, segmentacion de red o gestion de secretos en un entorno aislado, sin depender de APIs externas.
- Desarrollo de arneses de evaluacion: usar los dos formatos del repositorio (Transformers y GGUF) para validar que los resultados de un mismo harness son coherentes entre runtime de PyTorch y llama.cpp.
- Pruebas de cuantizacion: comparar F16, Q8_0 y Q4_K_M sobre los mismos prompts de seguridad para documentar la degradacion de calidad que introduce cada nivel de compresion y decidir cual usar en produccion o en una workstation con memoria limitada.
- Formacion interna y laboratorios: servir el modelo con una plantilla de chat en un aula o taller de seguridad, con una ventana de contexto minima no documentada y un fichero de pesos de 11,8 GB (repositorio completo con todas las exportaciones).
- Prototipado de asistentes documentales de seguridad: como generador de borradores de politicas o listas de comprobacion que despues revisa un analista humano, asumiendo que no hay evaluacion de seguridad ni de alucinaciones publicada.
- Pipeline de CI para la conversion de formato: usar el repositorio como material de pruebas de herramientas que parsean configuraciones con bitsandbytes y ficheros GGUF, verificando versiones fijadas de Transformers, Accelerate y bitsandbytes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica de forma explicita que el repositorio no publica benchmarks, comparativas con baseline ni evaluaciones de seguridad, y enumera que evidencia faltaria: una particion de test retenida frente al modelo base sin cambios, benchmarks con nombre de ciberseguridad y de capacidad general, harness reproducible con semillas e hashes de revision, evaluacion de seguridad y abuso, y resultados separados para Transformers y para cada cuantizacion GGUF.

## Requisitos de hardware
- VRAM estimada: no disponible como cifra oficial. El repositorio ocupa 11,8 GB e incluye F16, Q8_0 y Q4_K_M; la model card no publica requisitos de memoria.
- El alcance del recuento de parametros no esta verificado segun la ficha de Hugging Face, por lo que no debe derivarse VRAM a partir del tamano de los pesos.
- GPU recomendadas: no disponible. Un modelo de 2.600 millones de parametros es, en principio, candidato a GPU de consumo, pero ninguna evaluacion publicada en el repositorio acredita memoria, latencia o throughput.
- Opciones de despliegue documentadas: Transformers con `AutoModelForCausalLM` y `device_map="auto"`, llama.cpp (`llama-cli -hf ... --jinja`) y Ollama (`ollama run hf.co/reaperdoesntknow/LFM2.5-2.6B-CyberSec:Q4_K_M`). vLLM o TGI no se mencionan en la model card.
- Entorno de ejecucion: el autor recomienda fijar y probar las versiones exactas de Transformers, Accelerate, bitsandbytes y del dispositivo, dada la presencia de un bloque de cuantizacion bitsandbytes en la configuracion.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reaperdoesntknow/LFM2.5-2.6B-CyberSec | ~2.6B (segun nombre) | No disponible | No publicado | Apache-2.0 | Hugging Face, safetensors y GGUF |
| LiquidAI/LFM2.5-2.6B (modelo base) | ~2.6B (segun nombre) | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion verificable es frente al modelo base LiquidAI/LFM2.5-2.6B; no se aportan datos de benchmarks que permitan ordenar ambos modelos en capacidad de ciberseguridad o general.

## Limitaciones y advertencias
- El modelo puede generar instrucciones incorrectas, obsoletas, inseguras o perjudiciales; la propia model card lo advierte.
- La ciberseguridad es un dominio de doble uso: los mismos textos que sirven para defensa pueden aplicarse a abuso.
- No se documentan sesgos concretos, pero tampoco evaluaciones de sesgo; el idioma declarado es solo ingles, sin datos de cobertura fuera de ese idioma.
- Riesgo de alucinacion no cuantificado: no hay evaluacion de alucinaciones ni pruebas de hechos en el repositorio.
- No se documentan el preprocesado, las comprobaciones de contaminacion, los hiperparametros completos de entrenamiento ni los criterios de seleccion de checkpoint.
- Las versiones cuantizadas pueden comportarse de forma distinta al checkpoint de Transformers; el autor pide resultados separados por formato.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con atribucion y conservacion del aviso de licencia, pero el autor no ofrece garantia sobre la adecuacion del modelo a un uso productivo concreto.
- No usar como unica base para respuesta a incidentes, divulgacion de vulnerabilidades, control de acceso u otras decisiones con consecuencias graves.
- No ejecutar comandos generados sin revision y aislamiento previos.
- El estado de evaluacion es nulo: no hay test retenido ni baseline documentado, de modo que no puede afirmarse que el ajuste mejore realmente el comportamiento del modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-2.6B-CyberSec
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Dataset: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Coleccion CIx de modelos de ciberseguridad: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
