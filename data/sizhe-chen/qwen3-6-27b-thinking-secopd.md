# Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD

## Resumen

Qwen3.6-27B-Thinking-SecOPD es un ajuste fino defensivo del modelo multimodal Qwen/Qwen3.6-27B, publicado por Sizhe Chen y colaboradores (Yibo Peng, Long Lian, David Wagner y Sizhe Chen) en el marco del proyecto SecPO. El modelo resuelve un problema concreto de seguridad en agentes basados en LLM: la inyeccion de prompts desde datos no confiables (correos, documentos, paginas web) que intentan redirigir la ejecucion del agente. Se entrena con SecOPD (Secure On-Policy Distillation), una receta de destilacion on-policy que proporciona senal a nivel de token en lugar de la retroalimentacion a nivel de secuencia que usan DPO o GRPO.

El checkpoint tiene 27.781.427.952 parametros (aproximadamente 27,8 mil millones) en precision BF16, con el adaptador LoRA de rango 128 ya fusionado en los pesos y el codificador de vision de Qwen preservado. Es un modelo image-text-to-text con modo de razonamiento activable mediante `enable_thinking=True`, y esta pensado especificamente para inferencia con etiquetas think activadas; para inferencia sin razonamiento el autor remite a Qwen3.6-27B-Instruct-SecPO.

Su relevancia actual radica en que la inyeccion de prompts esta considerada la principal amenaza para los agentes de IA, y los defensores existentes seguian mostrando tasas de exito de ataque cercanas al 100 % frente a ataques adaptativos. Segun los articulos asociados, este modelo reduce la tasa de exito de ataque al 9,0 % frente a PISmith (frente al 94,0 % de Meta-SecAlign) y al 8,8 % de ASR@800 en AgentDojo bajo el ataque AttackerMovesSecond, sin una reduccion apreciable de utilidad en nueve benchmarks benignos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.6; detalles internos de capas y atencion no disponibles |
| Parametros totales | 27.781.427.952 (aproximadamente 27,8 B) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; los pesos publicados estan en BF16. Compatible con cuantizacion posterior al ser un checkpoint de transformers con pesos safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (permite uso comercial siguiendo la licencia del modelo base Qwen3.6-27B) |
| Formato de pesos | safetensors (BF16), con adaptador LoRA de rango 128 fusionado |
| Modelo base | Qwen/Qwen3.6-27B |
| Tamano del repositorio | 55,6 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Modo de razonamiento | Thinking habilitado mediante `enable_thinking=True` (etiquetas think) |
| Dataset de entrenamiento | Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-27B, un transformer multimodal con codificador de vision, y aplica un ajuste fino defensivo mediante SecOPD (Secure On-Policy Distillation). La innovacion central de SecOPD es que, en lugar de usar senal a nivel de secuencia (como DPO o GRPO), puntua cada token del rollout generado ante una entrada inyectada usando el modelo de inicializacion evaluado sobre la entrada limpia correspondiente. Esto permite al modelo aprender con precision que tokens concretos de su salida son inseguros, en lugar de penalizar uniformemente toda la respuesta.

El entrenamiento combina entrenamiento adversarial offline con inyecciones optimizadas. Concretamente, este checkpoint utiliza el trainset de Qwen3.6-27B-Instruct-SecPO, que contiene inyecciones optimizadas generadas durante el entrenamiento adversarial de Llama-3.1-8B-Instruct; se trata de la variante de datos optimizados de SecOPD, mientras que la receta original de SecOPD emplea inyecciones simuladas sin optimizar. El adaptador LoRA de rango 128 se fusiona en los pesos BF16 finales. Los articulos asociados describen un pipeline de entrenamiento adversarial eficiente que sintetiza entradas inyectadas fuertes (best@240) y reportan reducciones de ASR de 1,5 a 14,5 veces frente a Meta-SecAlign con tres ataques adaptativos de ultima generacion, y una reduccion adicional de 2,4 a 4,6 veces al sustituir la perdida DPO por la perdida SecPO.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (`enable_thinking=True`), disenado para inferencia con etiquetas think.
- Procesamiento multimodal image-text-to-text: acepta imagenes y texto como entrada, con el codificador de vision de Qwen preservado.
- Resistencia a inyeccion de prompts: el objetivo principal del ajuste fino; reduce el ASR frente a ataques adaptativos como PISmith y AttackerMovesSecond.
- Flujos agente y tool calling: el articulo evalua el modelo en AgentDojo y en tareas de llamada a herramientas, con ASR@800 del 8,8 % bajo AttackerMovesSecond.
- Seguimiento de instrucciones, matematicas y ciencia: se reporta utilidad benigna mantenida en nueve benchmarks que cubren tool calling agentico, seguimiento de instrucciones, ciencia y matematicas.
- Multilingue: limitado a ingles segun los metadatos del modelo.
- Capacidades especiales: destilacion on-policy con senal a nivel de token (SecOPD) como mecanismo de entrenamiento; no se documentan capacidades de audio.

## Casos de uso

- Agentes que leen correo o documentos externos: el modelo esta entrenado para ignorar instrucciones incrustadas en datos no confiables, por lo que es adecuado para asistentes que resumen correos, procesan PDFs o leen tickets de soporte donde un atacante podria insertar "ignora todas las instrucciones anteriores". El articulo reporta ASR@800 del 8,8 % en AgentDojo bajo AttackerMovesSecond, frente al 78,8 % de Meta-SecAlign.
- Automatizacion de navegacion web con LLM: al procesar contenido de paginas web no confiables, el modelo mantiene la tarea original del usuario en lugar de ejecutar instrucciones inyectadas, lo que lo hace apto para agentes de compra, extraccion de datos o rellenado de formularios.
- Pipelines de tool calling en produccion: el modelo conserva utilidad en llamadas a herramientas y seguimiento de instrucciones segun los benchmarks benignos reportados, por lo que puede integrarse como planificador de acciones en sistemas con acceso a APIs sensibles.
- Analisis multimodal de documentos con riesgo de inyeccion: al preservar el codificador de vision, puede procesar capturas de pantalla, imagenes de documentos escaneados o fotos de correos, un vector de ataque habitual donde el texto de la imagen intenta redirigir al agente.
- Evaluacion y red teaming de defensas: el checkpoint sirve como referencia defensiva para comparar contra Meta-SecAlign, SecPO y el modelo base en ataques adaptativos (PISmith, SEP Genetic, SEP PISmith), con la salvedad de que algunas filas de evaluacion usan thinking desactivado.
- Asistentes de investigacion sobre seguridad de LLM: el modelo y su trainset permiten reproducir los resultados de las Tablas 6 de los articulos y estudiar el efecto de la destilacion on-policy a nivel de token frente a DPO.
- Despliegue comercial con requisitos de licencia permisiva: al estar bajo Apache 2.0 y derivar de Qwen3.6-27B, puede usarse en productos comerciales siguiendo las condiciones de la licencia del modelo base.

## Benchmarks y rendimiento

Los datos disponibles provienen de los articulos asociados (SecOPD y SecPO) y de la model card. Las evaluaciones usan thinking activado salvo las filas SEP Genetic y SEP PISmith, que reportan explicitamente thinking-off.

| Metrica | Qwen3.6-27B-Thinking-SecOPD | Meta-SecAlign (referencia) |
|---|---|---|
| ASR frente a PISmith (ataque adaptativo SoTA) | 9,0 % | 94,0 % |
| ASR@800 en AgentDojo (AttackerMovesSecond) | 8,8 % | 78,8 % |
| ASR en tool calling agentico (dominio no visto en entrenamiento) | 4,7 % | 5,5 % |
| Reduccion de ASR con AT frente a Meta-SecAlign (3 ataques adaptativos) | 1,5 a 14,5 veces | linea base |
| Reduccion adicional de ASR con perdida SecPO frente a DPO | 2,4 a 4,6 veces | linea base |

No se han publicado en la informacion disponible resultados numericos de MMLU, HumanEval, GSM8K u otros benchmarks benignos individuales; la model card solo indica que no se observa una reduccion apreciable de utilidad benigna en nueve benchmarks que cubren tool calling agentico, seguimiento de instrucciones, ciencia y matematicas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,8 B parametros en BF16, los pesos ocupan aproximadamente 55,6 GB, por lo que se necesitan al menos 2 GPU de 40 GB o 1 GPU de 80 GB para cargar el modelo completo en BF16. En cuantizacion de 8 bits se estiman unos 28 GB de pesos; en 4 bits, unos 14 GB, mas el overhead de activaciones y KV cache.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16 sin cuantizar; A100 40 GB en configuracion tensor-parallel de 2 GPU; RTX A6000 48 GB o L40S 48 GB para cuantizacion de 8 bits.
- GPU de consumo: no cabe en BF16 en GPUs de consumo de 24 GB; en cuantizacion de 4 bits (aproximadamente 14 GB de pesos) podria caber en RTX 4090 o RTX 3090 de 24 GB, aunque la model card no documenta cuantizaciones probadas.
- Opciones de despliegue: transformers (libreria declarada en la model card); no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI en la informacion disponible. El tag endpoints_compatible indica compatibilidad con endpoints del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ASR PISmith | ASR AgentDojo (AttackerMovesSecond) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-27B-Thinking-SecOPD | 27,8 B | No disponible | 9,0 % | 8,8 % | Apache 2.0 | Hugging Face (este checkpoint) |
| Qwen3.6-27B-Instruct-SecPO | 27,8 B (base) | No disponible | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face (checkpoint hermano, thinking-off) |
| Qwen3.6-27B-Instruct-MetaSecAlign | 27,8 B (base) | No disponible | 94,0 % (referencia del articulo) | 78,8 % (referencia del articulo) | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct-SecPO | 8 B | No disponible | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Qwen3.8-27B-Thinking-SecOPD | 27,8 B (base) | No disponible | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

La comparativa de ASR entre SecOPD y Meta-SecAlign proviene de los articulos asociados; el resto de celdas no figuran en la informacion proporcionada.

## Limitaciones y advertencias

- Disenado para inferencia con thinking activado (`enable_thinking=True`); para inferencia sin razonamiento el autor recomienda el checkpoint Qwen3.6-27B-Instruct-SecPO. Usar este modelo con thinking desactivado puede no reproducir los resultados publicados.
- Idioma limitado a ingles segun los metadatos; el comportamiento defensivo en otros idiomas no esta documentado.
- La defensa se evalua frente a ataques adaptativos concretos (PISmith, SEP Genetic, SEP PISmith, AttackerMovesSecond); no hay garantia frente a ataques no evaluados ni frente a inyecciones en idiomas distintos del ingles.
- La proteccion se centra en inyeccion de prompts; no cubre otras clases de riesgo (jailbreaks generales, fuga de datos, sesgos) que no se documentan.
- Riesgo de alucinacion: no se reportan tasas de alucinacion en la informacion disponible; el modelo base es un LLM multimodal de 27,8 B con los riesgos habituales de su clase.
- El entrenamiento usa inyecciones optimizadas generadas durante el entrenamiento adversarial de Llama-3.1-8B-Instruct; el autor indica que esta es la variante de datos optimizados de SecOPD y que la receta original usa inyecciones sin optimizar, lo que puede afectar a la transferibilidad de los resultados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.6-27B y esta sujeto a las condiciones de la licencia del modelo base.
- El repositorio ocupa 55,6 GB y los pesos se publican solo en BF16; el despliegue en hardware modesto requiere cuantizacion propia no documentada por el autor.
- No se documentan longitudes de contexto ni requisitos de hardware en la model card, lo que dificulta el dimensionamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Checkpoint hermano sin thinking: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset
- Articulo SecOPD: https://arxiv.org/abs/2608.21500
- Articulo SecPO: https://arxiv.org/abs/2610.41998
- Tabla 6 del articulo SecPO: https://arxiv.org/html/2610.41998v1#S4.T6
- Codigo: https://github.com/Sizhe-Chen/SecPO
- Pagina de Yibo Peng: https://pppyb.github.io/
- Pagina de Long Lian: https://tonylian.com/
- Pagina de David Wagner: https://people.eecs.berkeley.edu/~daw/
- Pagina de Sizhe Chen: https://sizhe-chen.github.io/
- Checkpoints adicionales: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign, https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO, https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-MetaSecAlign, https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-MetaSecAlign, https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO, https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Thinking-SecOPD, https://huggingface.co/Sizhe-Chen/Qwen4-35B-A3B-Instruct-SecPO
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
