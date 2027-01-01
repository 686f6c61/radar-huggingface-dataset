# SC117/Muse-Glimmer-1.5-30B-abliterated-Ora-GGUF

## Resumen
Muse-Glimmer-1.5-30B-abliterated-Ora-GGUF es la variante "abliterada" y publicada en formato GGUF del modelo Muse-Glimmer-1.5-30B en la cuantizacion Ora, preparada por el usuario SC117 a partir del repositorio oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF. El modelo es multimodal de tipo image-text-to-text (visión y lenguaje) y esta orientado a razonamiento, contexto largo y aplicaciones de red-teaming, con una modificacion de pesos dirigida a retirar los frenos de rechazo del modelo original.

El autor describe un proceso de "abliteration" de 104 matrices, transplantada sobre los niveles GGUF oficiales de Ora: solo las matrices attn_output y ffn_down de los bloques blk.0 a blk.51 se recodifican desde un BF16 abliterado bit-exacto mediante GPTQ GPU con Hessian exacta, manteniendo los 627 tensores restantes, cabeceras, relleno y tamanos de fichero byte-exactos. Incluye parches duales SPDELTA1 para los niveles de 3,1 bpw y 2,5 bpw.

Es relevante porque demuestra una tecnica de edicion de pesos de grano fino compatible con ficheros GGUF ya cuantizados: permite modificar el comportamiento del modelo sin recuantizar todo el fichero, lo que facilita experimentos de seguridad y red-teaming sobre modelos con contexto largo y capacidad de visión. El repo ocupa 27,8 GB y los metadatos del Hub declaran 27.854.794.240 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; estructura de bloques tipo transformer segun las matrices citadas) |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiquetado como long-context en los tags) |
| Tipos de cuantizacion | GGUF; niveles de 3,1 bpw y 2,5 bpw con parches SPDELTA1; GPTQ con Hessian exacta aplicado a un subconjunto de matrices |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (derivado de oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF) |

## Arquitectura y entrenamiento
No se dispone de informacion completa sobre la arquitectura original del modelo base. Los datos que aporta la informacion disponible indican que se trata de un modelo multimodal de entrada imagen-texto y salida texto, con al menos 52 bloques de transformer (blk.0 a blk.51) que contienen proyecciones attn_output y ffn_down. El numero total de parametros registrado es de 27.854.794.240.

El proceso de este repo no es un entrenamiento, sino una edicion de pesos sobre los ficheros GGUF de Ora: se ha transplantado una abliteracion ("104-writer") desde un modelo BF16 abliterado con "zero-size-delta" y recodificacion GPTQ de esas 104 matrices concretas; las 627 restantes quedan intactas byte a byte. Se incluyen dos parches SPDELTA1 para los niveles de 3,1 y 2,5 bpw. No hay informacion sobre los datos de entrenamiento originales, el reparto de corpus, ni sobre si el modelo base fue ajustado con RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento, segun los tags "reasoning" y "long-context".
- Vision: pipeline image-text-to-text, admitiendo imagenes junto con texto.
- Capacidad de conversacion y modo conversacional (tags "conversational").
- Razonamiento con modo de pensamiento (el modelo card menciona etiquetas think).
- Soporte de idiomas en y zh.
- Orientado a red-teaming y a escenarios "uncensored": la abliteracion retira los mecanismos de rechazo para permitir generar contenido que el modelo original rechazaria.
- No se documenta explicitamente soporte de tool calling/function calling, agentes ni audio.

## Casos de uso
- Investigacion en seguridad y red-teaming: usar la variante abliterada para estudiar los modos de fallo, sesgos y generacion de contenido sensible del modelo original y de sus controles de seguridad, por comparacion con la version sin modificar.
- Evaluacion de tecnicas de ablacion: analizar el impacto de retirar las direcciones de rechazo sobre un subconjunto de matrices (attn_output, ffn_down) frente a modelos no abliterados, con la ventaja de que la diferencia de fichero es pequena (parches SPDELTA1).
- Procesamiento de imagenes con descripcion y analisis en ingles y chino: al ser un modelo image-text-to-text, sirve para tareas de OCR, captioning o preguntas sobre imagenes orientadas a contenido que los filtros de alineamiento podrian bloquear.
- Contexto largo para analisis documental: los tags indican soporte "long-context", aplicable a resumen y extraccion sobre documentos extensos (aunque la longitud exacta no se ha publicado).
- Despliegue local con cuantizacion en GGUF: integrable en runtimes de inferencia de CPU/GPU mediante los niveles de 3,1 y 2,5 bpw, reduciendo el requisito de memoria para un modelo de ~27,9 mil millones de parametros.
- Prototipado conversacional en entornos de investigacion: uso de charla multi-turno y generacion condicionada por imagen en laboratorios con infraestructura de GPU limitada.
- Datasets sinteticos para pruebas de robustez: generar respuestas no censuradas controladamente para construir conjuntos de datos de test de moderacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no hay cifras publicadas; por el numero de parametros (~27,9 B) y los cuantizados de 3,1 y 2,5 bpw, la carga de pesos rondaria los 10-11 GB y 8-9 GB respectivamente, mas la sobrecarga de contexto y buffers de vision (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion; modelos como NVIDIA RTX 4090, A100 o H100 serian compatibles por capacidad de VRAM, pero no se especifica nada en la ficha.
- Encaje en GPU de consumo: probable en GPUs con 12-16 GB o mas usando los niveles de 2,5/3,1 bpw, siempre que el contexto no sea muy largo; no confirmado.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp y Ollama; el repo no lista compatibilidad explicita con vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SC117/Muse-Glimmer-1.5-30B-abliterated-Ora-GGUF | 27.854.794.240 | no disponible | en, zh | Apache 2.0 | GGUF |
| oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF |
| SC117/Muse-Glimmer-1.5-30B-abliterated-UD-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF |
| SC117/Muse-Glimmer-1.5-30B-abliterated-Basalt | no disponible | no disponible | no disponible | no disponible | no disponible |

Las dos ultimas variantes aparecen enlazadas desde la model card del repositorio, pero no se han consultado sus fichas, por lo que los datos figuran como no disponibles.

## Limitaciones y advertencias
- Al ser una version "abliterated" y "uncensored", se ha retirado el comportamiento de rechazo del modelo original; esto implica mayor riesgo de generar contenido danino, sesgado o inapropiado, especialmente en entornos de produccion.
- Riesgo de alucinacion y degradacion de calidad por la modificacion de pesos: la abliteracion y la recuantizacion GPTQ de un subconjunto de matrices pueden afectar la fidelidad respecto al modelo base.
- Soporte limitado de idiomas (solo ingles y chino); no hay evidencia de buen rendimiento en castellano.
- Longitud de contexto no especificada, por lo que no se puede garantizar el rendimiento en tareas de contexto largo.
- La licencia Apache 2.0 cubre tecnicamente el uso comercial, pero el contenido generado por una variante sin censura puede vulnerar politicas de uso, terminos de servicio o normativa en funcion del pais y del caso de uso.
- Para producir esta variante se ha escrito "104-matrix exact-Hessian GPTQ" sobre un GGUF ya cuantizado; no hay benchmarks publicados que validen la equivalencia numerica con el modelo abliterado de origen.
- Uso previsto principalmente para red-teaming y evaluacion de seguridad, no como modelo generalista de produccion.

## Enlaces
- Repositorio principal: https://huggingface.co/SC117/Muse-Glimmer-1.5-30B-abliterated-Ora-GGUF
- Modelo base: https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF
- Version en chino de la model card: https://huggingface.co/SC117/Muse-Glimmer-1.5-30B-abliterated-Ora-GGUF/blob/main/README.zh-CN.md
- Documento tecnico: https://huggingface.co/SC117/Muse-Glimmer-1.5-30B-abliterated-Ora-GGUF/blob/main/TECHNICAL.md
- Sumas de verificacion: https://huggingface.co/SC117/Muse-Glimmer-1.5-30B-abliterated-Ora-GGUF/blob/main/SHA256SUMS.txt
- Variante UD-GGUF: https://huggingface.co/SC117/Muse-Glimmer-1.5-30B-abliterated-UD-GGUF
- Variante Basalt: https://huggingface.co/SC117/Muse-Glimmer-1.5-30B-abliterated-Basalt
- Sitio del autor: https://sc117.org
