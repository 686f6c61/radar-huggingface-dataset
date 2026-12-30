# poisonxa/PXA-Zoom-Mini-PXQS

## Resumen

PXA Zoom Mini es una cuantización GGUF en formato propietario PXQS de la familia PXA (PXA Labs), derivada del modelo base `ukisai/Swift-Qwen4-35B-A3B`, que a su vez parte de `Qwen/Qwen4-35B-A3B`. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con decodificación especulativa integrada mediante un módulo de drafting (MTP) embebido en el propio archivo de pesos, lo que permite acelerar la generación sin necesidad de un archivo adicional. El modelo está orientado a generación de código, agentes con tool calling y flujos de trabajo multi-paso en inglés.

Su relevancia principal es de eficiencia: con 22,2 GB de descarga (frente a los 59 GB de Qwen4 35B en 8 bits, un 62 % menos) ofrece un rendimiento prácticamente equivalente al modelo base en cuantización de 8 bits: 429 frente a 425 en tareas de código y 87 frente a 86 en llamadas a herramientas. Según el autor, funciona con una sola GPU de 11 GB, alcanzando hasta 162 tokens/s en una Tesla V100 de 16 GB, 98 tokens/s en una Tesla P100 y 77 tokens/s en una GTX 1080 Ti, y soporta conversaciones de hasta 1.048.576 tokens en tarjetas de 16 GB.

Su limitación clave es la portabilidad: el formato PXQS solo lo abre el runtime PXA (versión 6.0.1 o superior), de modo que no es compatible con vLLM, llama.cpp, Ollama ni otros programas estándar. El modelo está pensado para inglés; en otros idiomas mezcla palabras en inglés de forma frecuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con módulo de drafting especulativo integrado (MTP); derivada de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 según metadatos del Hub (denominación comercial: 35B-A3B) |
| Parametros activos | no disponible (la nomenclatura base indica 3B activos para el modelo de referencia Qwen4-35B-A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens en tarjeta de 16 GB con PXA bajo Linux; 32.768 tokens en GTX 1080 Ti; 32.768 tokens en RTX 3080 Ti (12 GB) |
| Tipos de cuantizacion | Formato propietario PXQS (los archivos son GGUF con tipo de cuantización PXQS; el tipo exacto no se detalla) |
| Idiomas soportados | Inglés (uso recomendado por el autor); soporta consultas cortas en 8 idiomas, pero con mezcla de términos en inglés en otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF en formato PXQS, dividido en 3 partes (`00001-of-00003.gguf` a `00003-of-00003.gguf`) |

## Arquitectura y entrenamiento

El modelo es una cuantización del modelo base `ukisai/Swift-Qwen4-35B-A3B`, que deriva de `Qwen/Qwen4-35B-A3B` de la familia Qwen. La arquitectura es Mixture-of-Experts, con 35B parámetros totales y 3B activos en la nomenclatura base. Internamente incorpora un módulo de decodificación especulativa o drafting (etiqueta MTP) extraído de `unsloth/Qwen4-35B-A3B-GGUF`, que permite generar varios tokens por paso de verificación; el autor indica que la mayor parte del archivo corresponde a una tabla de vocabulario que reside en memoria del sistema (unos 12 GB de RAM), y que las tres partes del GGUF deben situarse en el mismo directorio.

No se dispone de datos de entrenamiento adicionales específicos de esta cuantización: no se indica número de tokens, composición del dataset, ni si hubo RLHF o DPO, más allá de lo heredado del modelo base. El autor sí indica que la cuantización PXQS va acompañada de una política de ajuste orientada a preservar la calidad en razonamiento y código: según su medición, el modelo acierta más que el archivo estándar del mismo tamaño (429 frente a 419 en tareas de código) y genera respuestas más cortas con razonamiento (533 frente a 729 tokens por respuesta), lo que sugiere un ajuste del comportamiento de pensamiento (etiquetas think) además de la compresión de pesos.

## Capacidades

- Generación de texto en inglés con buenos resultados en preguntas cortas de respuesta conocida (80/80 en las pruebas del autor).
- Generación de código con soporte de tool calling: 429 aciertos en 539 tareas de código y 87 aciertos en 100 tareas de tool calling (sin razonamiento explícito).
- Razonamiento con modo de pensamiento (etiquetas think) en modo opcional, más conciso que el archivo estándar del mismo tamaño.
- Agentes y resolución de tareas multi-paso: el modelo escribe archivos, ejecuta pruebas y corrige sus propios errores hasta que pasan (69 de 72 ejercicios de programación de Exercism).
- Gestión de contexto largo: conversaciones de hasta 1.048.576 tokens en 16 GB con PXA bajo Linux, y detección explícita de cifras ocultas en textos largos (20/20).
- Soporte de conversaciones concurrentes: el autor indica 4 chats simultáneos en sus pruebas.
- Manejo de salida estructurada JSON y tareas de análisis de texto largo, según las pruebas internas del autor.
- Multilingüe limitado: consultas cortas en 8 idiomas pasan las pruebas, pero la generación en idiomas distintos del inglés presenta mezcla de términos.

## Casos de uso

- Agentes de programación tipo Cline o similares: el modelo genera código, invoca herramientas y corrige errores de forma iterativa; su soporte de tool calling (87/100 en BFCL sin modo de pensamiento) y la resolución autónoma de ejercicios (69/72) lo hacen idóneo para pipelines de desarrollo asistido.
- Pipelines de CI/CD con corrección automática: puede integrarse en un bucle que recibe un error de tests, genera un parche y vuelve a ejecutar hasta que las pruebas pasan, aprovechando el contexto largo y la capacidad de trabajo multi-paso.
- Atención al cliente automatizada en inglés: la ventana de contexto de hasta 1 M de tokens en 16 GB permite mantener conversaciones muy largas o recuperar contexto de documentación extensa sin perder coherencia.
- Despliegue en hardware antiguo o de segunda mano: pensado para tarjetas como GTX 1080 Ti (11 GB), Tesla V100 o P100; una sola tarjeta de 11 GB es suficiente, lo que reduce coste de infraestructura frente a soluciones que requieren GPU modernas.
- Generación de código en entornos con poca memoria: con 22,2 GB de descarga y unos 10,2 GB en la tarjeta, encaja en estaciones de trabajo o servidores que no pueden ejecutar el modelo base de 59 GB en 8 bits.
- Análisis de documentos largos en inglés: la capacidad de detectar cifras ocultas en textos extensos (20/20 en las pruebas) lo hace útil para extracción de datos de informes o contratos.
- Evaluación e investigación de formatos de cuantización: como formato PXQS solo se abre con el runtime PXA, es una pieza válida para experimentar con decodificación especulativa integrada en el propio archivo y medir el compromiso latencia/calidad en cuantizaciones agresivas.

## Benchmarks y rendimiento

| Prueba | Archivo estándar 35B del mismo tamaño | **PXA Zoom Mini** | Qwen4 35B 8 bits (59 GB) |
|---|---|---|---|
| 539 tareas de código, sin razonamiento (HumanEval+ y MBPP+) | 419 | **429** | 436 |
| 100 llamadas a herramientas, sin razonamiento (Berkeley Function Calling Leaderboard) | 68 | **87** | 87 |
| 192 pruebas difíciles de ambos tipos, con razonamiento | 152 | **158** | no medido |
| Longitud media de respuesta con razonamiento incluido | 729 tokens | **533 tokens** | no medido |
| 52 trabajos de programación multi-paso (ejercicios de Exercism) | 42 | **50** | no medido |

Comparativa adicional facilitada por el autor: frente a `ukisai/Swift-Qwen4-35B-A3B` en 8 bits, los resultados son equivalentes (429 frente a 425 en código; 87 frente a 86 en tool calling).

Velocidad de generación (una GPU, arranque estándar de PXA en Linux, con drafting):

| Tarjeta | Archivo estándar 35B del mismo tamaño | **PXA Zoom Mini** |
|---|---|---|
| Tesla V100 16 GB | 178 tok/s | **162 tok/s** |
| Tesla P100 16 GB | 106 tok/s | **98 tok/s** |
| GTX 1080 Ti 11 GB | 76 tok/s | **77 tok/s** |
| RTX 3080 Ti 12 GB (Windows) | no medido | ~150 tok/s (lectura ~900 tok/s) |

Lectura de prompt de ~3.000 tokens: ~4.300 tok/s en V100, 1.240 en P100 y 980 en GTX 1080 Ti (enlaces PCIe 3.0 x4).

Pruebas internas del autor: 51 de 51 comprobaciones superadas (textos largos, código, herramientas, JSON, preguntas cortas en 8 idiomas, 4 chats simultáneos, detención y reinicio), 80 de 80 preguntas cortas con respuesta conocida y 20 de 20 números ocultos en textos largos.

## Requisitos de hardware

- VRAM: unos 10,2 GB en la tarjeta, incluida la parte de drafting. El autor recomienda tarjetas de 11 GB o más.
- RAM del sistema: unos 12 GB de memoria libre para la tabla de vocabulario; con menos RAM se lee desde el SSD.
- GPU validadas por el autor: Tesla V100 16 GB, Tesla P100 16 GB, GTX 1080 Ti 11 GB (Linux) y RTX 3080 Ti 12 GB (Windows). Las RTX 20 y RTX 40 no han sido probadas por el autor.
- Despliegue: exclusivamente con el runtime PXA (versión 6.0.1 o superior) desde `github.com/poisonxa16/pxa`. No compatible con vLLM, llama.cpp, Ollama, TGI ni otros runtimes GGUF estándar.
- Contexto por tarjeta: 1.048.576 tokens en 16 GB con PXA en Linux; 32.768 tokens en GTX 1080 Ti; 32.768 tokens en RTX 3080 Ti.
- Latencia y rendimiento: hasta 162 tok/s en V100, 98 en P100, 77 en GTX 1080 Ti y ~150 en RTX 3080 Ti bajo Windows. Los primeros prompts tras el arranque son más lentos mientras la tabla de vocabulario se carga desde disco.
- Las versiones antiguas de PXA fallan con el error `this file uses a quant type this pxa build does not support`; hay que actualizar el runtime y no redescargar el archivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (código / tools) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **PXA Zoom Mini** (esta ficha) | 56,4B metadatos Hub (familia 35B-A3B MoE) | Hasta 1.048.576 tok en 16 GB; 32.768 tok en otras | 429/539 código; 87/100 tools | Apache-2.0 | GGUF PXQS, solo runtime PXA, 22,2 GB |
| Archivo estándar PXA-Qwen4-35B-A3B-PXQS del mismo tamaño | Familia 35B-A3B MoE | no especificado por el autor | 419/539 código; 68/100 tools | Apache-2.0 | GGUF PXQS, solo runtime PXA |
| Qwen4 35B A3B en 8 bits | Familia 35B-A3B MoE | no especificado | 436/539 código; 87/100 tools | Apache-2.0 | GGUF estándar/8 bits, 59 GB, runtimes habituales |
| Swift-Qwen4-35B-A3B en 8 bits | Familia 35B-A3B MoE | no especificado | 425/539 código; 86/100 tools | Apache-2.0 | GGUF, runtimes compatibles con GGUF estándar |

PXA Zoom Mini compite con ventaja en tamaño y en velocidad de escritura frente al Qwen4 35B en 8 bits, a cambio de depender de un runtime propietario y de una calidad ligeramente inferior en código (429 frente a 436).

## Limitaciones y advertencias

- Idioma: el modelo está optimizado para inglés. El autor advierte de mezcla de palabras en inglés casi en cada respuesta en ruso, polaco, turco y árabe, en 4 de 6 en portugués y en 1 o 2 de 6 en alemán, francés y español; en algunos casos la respuesta se reinicia o no termina por sí sola. Para conversaciones en otros idiomas recomienda el archivo estándar.
- Compatibilidad: los archivos PXQS no se abren con otras aplicaciones; solo con PXA 6.0.1 o superior. No se puede integrar en vLLM, llama.cpp, Ollama ni TGI.
- Memoria: la tabla del modelo ocupa ~12 GB de RAM del sistema; con menos memoria se degrada a lectura desde SSD, lo que reduce el rendimiento inicial.
- Rendimiento de escritura: en V100 y P100 escribe entre un 7 % y un 9 % más lento que el archivo estándar del mismo tamaño, aunque termina antes en respuestas con razonamiento porque genera textos más cortos.
- Cobertura de hardware: las RTX 20 y RTX 40 no han sido probadas por el autor; solo hay datos de RTX 3080 Ti en Windows.
- Benchmarks limitados: los resultados de código y tool calling son pruebas del propio autor sobre HumanEval+, MBPP+ y BFCL, sin reproducibilidad publicada por terceros; no hay resultados de benchmarks estándar como MMLU o GSM8K.
- Sesgos y alucinaciones: no se dispone de datos sobre sesgos, ataques de seguridad o tasas de alucinación más allá de las pruebas cortas descritas.
- Licencia Apache-2.0: heredada del modelo base, permite uso comercial con atribución; el modelo base es `ukisai/Swift-Qwen4-35B-A3B` (Apache-2.0) y `Qwen/Qwen4-35B-A3B` (Apache-2.0), acreditados por el autor.
- Para tareas de chat general, redacción o conocimiento del mundo, el autor recomienda explícitamente otro archivo de la familia (`PXA-Qwen4-35B-A3B-PXQS`) en lugar de este.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/poisonxa/PXA-Zoom-Mini-PXQS
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo Qwen de origen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime PXA: https://github.com/poisonxa16/pxa
- Archivo de drafting origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Hilo de Reddit con reseña de usuario (Fightplane, GTX 1080 Ti): https://www.reddit.com/r/PXANetwork/comments/1yu93kt/
- Archivo gemelo recomendado por el autor para chat general: https://huggingface.co/poisonxa/PXA-Qwen4-35B-A3B-PXQS
