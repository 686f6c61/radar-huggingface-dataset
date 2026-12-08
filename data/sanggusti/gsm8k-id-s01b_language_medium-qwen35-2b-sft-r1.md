# sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r1

## Resumen

El modelo `sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r1` es un ajuste fino supervisado (SFT) publicado en Hugging Face por el usuario sanggusti. Se trata de un derivado de la familia Qwen 3.5, concretamente de una variante de aproximadamente 2.000 millones de parametros (1.881.825.088 segun los pesos en safetensors), entrenado con la libreria TRL sobre el framework transformers. El nombre del repositorio sugiere que el ajuste se ha orientado a tareas de razonamiento matematico sobre el conjunto de datos GSM8K en indonesio, con una configuracion de idioma etiquetada como "medium" y una variante identificada como "s01b".

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un modelo pequeno, de tipo texto, con arquitectura `qwen3_5_text`, pensado para generacion de texto conversacional. Al ser un ajuste fino de un modelo base reciente, resulta interesante como ejemplo de adaptacion de un modelo de ~2B a un dominio concreto (problemas matematicos de nivel escolar en indonesio) con recursos modestos. No obstante, la model card esta practicamente vacia (generada automaticamente por la plantilla de Hugging Face) y no aporta informacion sobre datos de entrenamiento, hiperparametros ni evaluacion.

Por tanto, esta ficha se construye a partir de los metadatos del repositorio y de las convenciones habituales de la familia Qwen, marcando explicitamente como "no disponible" todo aquello que el autor no ha documentado. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto de investigacion personal mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar via herramientas externas) |
| Idiomas soportados | no disponible (el nombre sugiere indonesio para la tarea GSM8K) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Etiquetas | trl, sft, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `qwen3_5_text`, es decir, un transformer decoder-only de la familia Qwen 3.5 orientado exclusivamente a texto (sin torre de vision ni audio). El numero de parametros (1.881.825.088) corresponde a una variante pequena de la familia, probablemente en el rango de 2B. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni longitud de contexto nativa, ya que la model card no incluye la seccion de especificaciones tecnicas.

En cuanto al entrenamiento, las etiquetas indican que se ha aplicado un ajuste fino supervisado (SFT) mediante la libreria TRL. El nombre del repositorio (`gsm8k-id-...-sft-r1`) sugiere que el conjunto de datos de entrenamiento es GSM8K traducido o adaptado al indonesio, con una variante de configuracion "language_medium" y una semilla o run identificada como "s01b". No se documentan hiperparametros, numero de tokens de entrenamiento, composicion del dataset, ni si hubo fases posteriores de RLHF o DPO. Tampoco se indica si se emplearon tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en formato chat (etiqueta `conversational`).
- Razonamiento matematico de nivel escolar, presumiblemente orientado a problemas tipo GSM8K en indonesio.
- Generacion de cadenas de razonamiento paso a paso, segun la convencion de la familia Qwen y el sufijo "r1" del nombre.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible; el nombre sugiere foco en indonesio, pero no se confirma.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponible.
- Compatibilidad con endpoints de Hugging Face (etiqueta `endpoints_compatible`).

## Casos de uso

- Experimentacion academica con SFT sobre modelos pequenos: el modelo sirve como referencia para reproducir pipelines de ajuste fino con TRL sobre Qwen 3.5 en tareas de matematicas, gracias a su tamano manejable (~1,9B) y a los pesos en safetensors.
- Evaluacion de transferencia linguistica en razonamiento matematico: permite estudiar como un modelo de ~2B se comporta en problemas GSM8K adaptados al indonesio, comparando con el modelo base sin ajustar.
- Generacion de explicaciones paso a paso en entornos educativos: el modelo puede producir soluciones detalladas a problemas aritmeticos de primaria, util para prototipos de tutoria automatica en indonesio.
- Base para posteriores ajustes (continued fine-tuning): al ser un checkpoint SFT pequeno, es un punto de partida razonable para RLHF, DPO o destilacion en dominios matematicos.
- Pruebas de integracion con transformers y endpoints compatibles: la etiqueta `endpoints_compatible` permite desplegarlo en infraestructura de inferencia gestionada para validar pipelines de generacion de texto.
- Investigacion sobre sesgos y calidad en datasets traducidos: al entrenarse sobre GSM8K en indonesio, sirve para analizar artefactos de traduccion automatica en tareas de razonamiento.
- Prototipado rapido en CPU o GPU de gama baja: con ~1,9B parametros y pesos en safetensors, se puede cuantizar a 4 bits y ejecutar en equipos consumer para demos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8-4,2 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion orientativa para un modelo de ~1,9B).
- VRAM estimada en cuantizacion 8 bits: ~2 GB para pesos.
- VRAM estimada en cuantizacion 4 bits: ~1,1-1,3 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090, A10, L4); para 4 bits basta con 4 GB.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 6 GB o mas, y en CPU con llama.cpp/Ollama si se convierte a GGUF.
- Opciones de despliegue: transformers (nativo), vLLM (si la arquitectura `qwen3_5_text` esta soportada en la version instalada), TGI, llama.cpp/Ollama previa conversion a GGUF, y endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles; al no haber benchmarks publicados no se puede estimar con rigor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r1 | ~1,88B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen 3.5 base (variante ~2B, modelo del que deriva) | ~2B (segun familia) | no disponible en esta ficha | depende de la variante Qwen | Hugging Face |
| Qwen2.5-Math-1.5B-Instruct | ~1,5B | 32.768 tokens (referencia de la familia) | Apache 2.0 (referencia) | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | ~1,5B | 32.768 tokens (referencia) | MIT (referencia) | Hugging Face |

Nota: los datos de los modelos comparativos provienen de sus fichas publicas habituales y se incluyen como referencia orientativa; no se han verificado contra la informacion proporcionada en esta consulta, por lo que deben confirmarse en sus respectivas model cards.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni uso previsto, lo que impide validar su calidad de forma rigurosa.
- Licencia no especificada: no se puede asumir uso comercial; hay que contactar con el autor o consultar la licencia del modelo base Qwen 3.5.
- Riesgo de alucinacion: como todo modelo de ~2B ajustado con SFT sobre un dataset acotado, puede generar razonamientos plausibles pero incorrectos, especialmente fuera del dominio GSM8K.
- Sesgos desconocidos: al no documentarse la composicion del dataset ni el proceso de filtrado, no se pueden evaluar sesgos linguisticos o culturales derivados de la traduccion al indonesio.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el foco parece ser el indonesio, por lo que el rendimiento en castellano u otros idiomas es incierto.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base.
- 0 descargas y 0 likes: modelo sin validacion por parte de la comunidad; no recomendado para produccion sin evaluacion propia.
- Fecha de creacion futura (2026-12-08) en los metadatos: posible inconsistencia que conviene verificar antes de confiar en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r1
- Paper de referencia sobre impacto ambiental (citado en la model card): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML (citada en la model card): https://mlco2.github.io/impact
- Documentacion de TRL (libreria de entrenamiento): https://huggingface.co/docs/trl
- Documentacion de transformers: https://huggingface.co/docs/transformers
