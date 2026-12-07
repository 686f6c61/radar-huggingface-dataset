# omko-ai/Qwen3.8-27B-llama_cpp-GGUF

## Resumen

Qwen3.8-27B-llama_cpp-GGUF es un conjunto de pesos cuantizados en formato GGUF del modelo Qwen3.8-27B, publicado por el usuario omko-ai. No se trata de un modelo original, sino de una distribucion de builds optimizados para el runtime llama.cpp del modelo base desarrollado por el equipo Qwen. El modelo base es un transformer de 27.000 millones de parametros (26.895.998.464 parametros reales segun safetensors) con capacidad de razonamiento y entrada multimodal de texto e imagen.

La relevancia de estos builds reside en la compresion agresiva: el build IQ2_S ocupa 8,42 GB y permite ejecutar un modelo de 27B en una GPU de 12 GB con una ventana de contexto de 131.072 tokens en modo solo texto, o en una GPU de 16 GB manteniendo el codificador visual. El build Q4_K_M, de 16,56 GB, ofrece una fidelidad casi completa respecto al modelo original BF16, con un 97,1% de coincidencia en el token siguiente y un KLD medio de 0,005.

El autor compara sus builds con otras ocho alternativas publicas (Unsloth, ISTA, bartowski) sobre 894.605 tokens generados por el propio modelo original a partir de 600 prompts de chat, codigo, uso de herramientas, matematicas y multilingue. Los resultados sitúan a los builds de Omko ligeramente por delante de sus competidores en fidelidad a igual tamano. La licencia es la Omko Open Model License (OOML) v1.0, distinta de la Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B) |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262.144 tokens (segun model card); 131.072 tokens probados en GPU de 12 GB y 16 GB |
| Tipos de cuantizacion | IQ2_S (2-bit, 8,42 GB), Q4_K_M (4-bit, 16,56 GB); codificador visual en F16 (0,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | OOML v1.0 (Omko Open Model License); modelo base bajo Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer de aproximadamente 27.000 millones de parametros con capacidad de razonamiento y entrada multimodal (texto e imagen). La model card de esta distribucion no detalla la arquitectura interna del modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones como atencion lineal o decodificacion especulativa.

Lo que si se documenta es el proceso de cuantizacion. El autor genera builds GGUF mediante llama.cpp (build b12969 o superior) y evalua la fidelidad de cada uno frente al modelo original en BF16 usando dos metricas: la tasa de coincidencia del token siguiente (same top token) y la divergencia KL media (mean KLD) sobre los 1.024 tokens mas probables del modelo original. La evaluacion se realiza sobre 894.605 tokens generados por el propio modelo original a partir de 600 prompts de dominios diversos, sin que esos prompts se usaran para construir o seleccionar los builds. El codificador visual se distribuye por separado en un fichero mmproj de 0,9 GB en F16, compatible con todos los builds.

## Capacidades

- Generacion de texto y razonamiento: el modelo base se describe como un modelo de razonamiento de 27B.
- Razonamiento matematico: la evaluacion de fidelidad incluye prompts de matematicas.
- Generacion de codigo: la evaluacion incluye prompts de codigo.
- Uso de herramientas (tool calling): la evaluacion incluye prompts de tool-use, lo que sugiere soporte en el modelo base.
- Capacidades multilingues: la evaluacion incluye prompts multilingues, aunque no se detallan los idiomas concretos.
- Vision: entrada de imagen a texto mediante el codificador visual mmproj (F16, 0,9 GB), con pipeline image-text-to-text.
- Conversacion multi-turno: el modelo esta etiquetado como conversacional.
- Contexto largo: ventana de hasta 262.144 tokens segun la model card.

## Casos de uso

- Despliegue en GPU de consumo de 12 GB: el build IQ2_S (8,42 GB) permite ejecutar un modelo de 27B con contexto de 131.072 tokens en modo solo texto usando `-fa on -ctk q4_0 -ctv q4_0 --no-mmproj`, con un pico medido de 10,3 GiB en una RTX 5080 Laptop. Adecuado para prototipos y uso personal en equipos modestos.
- Analisis de documentos e imagenes en GPU de 16 GB: el build IQ2_S con el codificador visual mmproj cabe con contexto de 131.072 tokens y cuantizacion de cache q8_0, con un pico de 13,3 GiB. Util para extraer informacion de capturas, diagramas o documentos escaneados.
- Razonamiento y matematicas en local: el modelo base es un modelo de razonamiento; el build Q4_K_M (16,56 GB) conserva el 97,1% de coincidencia con el original, lo que lo hace apto para tareas de resolucion de problemas donde la fidelidad importa.
- Generacion de codigo asistida: con prompts de codigo incluidos en la evaluacion y soporte de tool calling en el modelo base, puede integrarse en editores o pipelines de desarrollo que corran sobre llama.cpp.
- Agentes conversacionales multi-turno: la etiqueta conversacional y la ventana de contexto larga permiten mantener sesiones extensas sin truncar el historial.
- Evaluacion de cuantizaciones: los datos de same top token y KLD publicados permiten a investigadores comparar el impacto de la cuantizacion 2-bit frente a 4-bit en un modelo de 27B antes de elegir un build para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente aporta metricas de fidelidad de cuantizacion frente al modelo original BF16:

| Build | Tamano (GB) | Same top token | Mean KLD |
|---|---|---|---|
| Omko IQ2_S | 8,42 | 88,4% | 0,097 |
| Unsloth UD-IQ2_S | 8,42 | 87,8% | 0,106 |
| ISTA IQ2_XS | 8,42 | 85,6% | 0,154 |
| ISTA IQ2_S | 9,26 | 88,0% | 0,104 |
| bartowski IQ2_XS | 9,09 | 83,7% | 0,187 |
| bartowski IQ2_XXS | 8,88 | 82,3% | 0,224 |
| Omko Q4_K_M | 16,56 | 97,1% | 0,005 |
| Unsloth UD-Q4_K_M | 16,56 | 97,0% | 0,006 |
| bartowski Q4_K_M | 17,44 | 96,4% | 0,008 |
| bartowski Q4_K_S | 16,36 | 96,2% | 0,009 |

Medido sobre 894.605 tokens con el mismo build de llama.cpp y los mismos ajustes para todos los builds. Menor KLD es mejor.

## Requisitos de hardware

- VRAM para IQ2_S (8,42 GB): 10,3 GiB de pico en GPU de 12 GB con contexto de 131.072, `-fa on -ctk q4_0 -ctv q4_0 --no-mmproj` (solo texto).
- VRAM para IQ2_S con vision (8,42 GB + 0,9 GB mmproj): 13,3 GiB de pico en GPU de 16 GB con contexto de 131.072, `-fa on -ctk q8_0 -ctv q8_0`.
- VRAM para Q4_K_M (16,56 GB): no se documenta el pico medido; por tamano de pesos requiere al menos 17-18 GB de VRAM para caber completo en GPU.
- GPU recomendadas: RTX 5080 Laptop (medicion del autor); cualquier GPU con 12 GB o 16 GB para IQ2_S; GPU de 24 GB (RTX 3090, RTX 4090) o superiores para Q4_K_M.
- Cabe en GPU de consumo: si, IQ2_S en 12 GB y 16 GB; Q4_K_M en 24 GB.
- Opciones de despliegue: llama.cpp (build b12969 o superior), con binarios Vulkan para Linux/Windows con GPU Intel o AMD; probado por el autor en Linux con CUDA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Omko IQ2_S / Q4_K_M (este repo) | 26,9B | hasta 262.144 | GGUF | OOML v1.0 | Same top token 88,4% / 97,1%; KLD 0,097 / 0,005 |
| Unsloth UD-IQ2_S / UD-Q4_K_M | 26,9B | no disponible | GGUF | no disponible | Same top token 87,8% / 97,0%; KLD 0,106 / 0,006 |
| ISTA IQ2_S / IQ2_XS | 26,9B | no disponible | GGUF | no disponible | Same top token 88,0% / 85,6%; KLD 0,104 / 0,154 |
| bartowski Q4_K_M / IQ2_XXS | 26,9B | no disponible | GGUF | no disponible | Same top token 96,4% / 82,3%; KLD 0,008 / 0,224 |

Todas las alternativas son builds del mismo modelo base Qwen3.8-27B, por lo que comparten arquitectura y parametros; la comparacion se centra en la fidelidad de la cuantizacion y el tamano del fichero.

## Limitaciones y advertencias

- La cuantizacion 2-bit (IQ2_S) introduce degradacion medible: 88,4% de coincidencia con el token siguiente del original y KLD de 0,097, frente al 97,1% y 0,005 del Q4_K_M. Para tareas sensibles a la precision conviene usar el build de 4-bit.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan datos especificos de mitigacion.
- Idiomas soportados: no disponibles; la evaluacion incluye prompts multilingues pero no se enumeran los idiomas.
- La licencia OOML v1.0 es distinta de la Apache 2.0 del modelo base; es necesario revisar los terminos del fichero LICENSE y NOTICE antes de un uso comercial, ya que las restricciones concretas no se detallan en la model card.
- El codificador visual se distribuye como fichero separado (mmproj); sin el, el modelo solo procesa texto.
- El autor probo el procedimiento en Linux con CUDA; en otras plataformas el soporte depende de los binarios de llama.cpp.
- El repositorio tiene muy pocas descargas (6) y ningun like, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen3.8-27B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Pagina de releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Perfil del autor: https://huggingface.co/omko-ai
- Equipo Qwen: https://huggingface.co/Qwen
