# YukijThird/Inkling-2-Mini-yukij_quant-GGUF

## Resumen

Inkling-2-Mini-yukij_quant-GGUF es una recuantización en formato GGUF del modelo multimodal Inkling-2-Mini desarrollado por Thinking Machines. La publica el usuario YukijThird con el objetivo explícito de que el modelo completo, junto con una ventana de contexto de 128K tokens, quepa en tarjetas gráficas de 12 GB y 16 GB de VRAM usando llama.cpp estándar. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 28.788 millones de parámetros totales y capacidades de entrada image-text-to-text, orientado a código y uso agéntico.

La aportación principal de esta ficha no es un modelo nuevo, sino un trabajo de cuantización con imatrix medido y comparado frente a alternativas de Unsloth, AtomicChat y bartowski. El autor reporta métricas de divergencia KL y coincidencia de token superior sobre un conjunto de evaluación propio (código, transcripciones de agentes y texto en ruso), lo que permite elegir el fichero según la VRAM disponible con criterios cuantitativos y no solo por tamaño.

Es relevante ahora porque demuestra que un MoE de casi 29B parámetros con contexto de 128K puede ejecutarse en GPUs de consumo de gama media-alta (12-16 GB) con una pérdida de calidad acotada, algo que amplía el acceso a modelos multimodales de gran contexto en entornos locales. La licencia Apache-2.0 facilita su uso comercial, aunque el modelo original enlaza una política de uso aceptable adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal image-text-to-text |
| Parametros totales | 28.788.294.144 (28,79B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | GGUF: IQ2_S (build 12GB), IQ3 (build 16GB); tensores de expertos en NVFP4 en el original, mezcla de formatos IQ de 2-3 bits y Q8_0 |
| Idiomas soportados | no disponible (la evaluación incluye texto en ruso, pero no se declara lista oficial) |
| Licencia | Apache-2.0 (con Model Acceptable Use Policy del modelo base) |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj en bf16 |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con arquitectura de mezcla de expertos (MoE) y pipeline image-text-to-text, es decir, acepta imágenes y texto como entrada y genera texto. Los pesos originales publicados por Thinking Machines emplean expertos en formato NVFP4 y el resto de tensores en Q8_0. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de esta recuantización es doble. En el build de 12 GB, el autor rellena con ceros el ancho de los expertos de 1152 a 1280, lo que no altera la salida pero permite aplicar formatos IQ de 2-3 bits a los tensores `down` de los expertos en lugar de mantenerlos a 4,5 bits, evitando que ningún tensor tenga que bajar a 1 bit. En el build de 16 GB se conservan los tensores NVFP4 originales de los expertos donde caben. Las matrices de importancia (imatrix) y los ficheros de tipos de tensor se incluyen en el directorio `recipe/` del repositorio.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 128K tokens.
- Procesamiento de imágenes como entrada (image-text-to-text) mediante el proyector mmproj en bf16.
- Generación y razonamiento sobre código, con ajuste específico del quant para uso en código y agentes.
- Uso agéntico y razonamiento multi-paso, según la orientación declarada del build.
- Compatibilidad con endpoints (`endpoints_compatible`) y plantillas de chat vía `--jinja` en llama.cpp.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no declaradas oficialmente; la evaluación del quant incluye texto en ruso.

## Casos de uso

- Asistente de código en local: con 128K de contexto y un build de 12 GB, un desarrollador puede cargar repositorios completos o varios ficheros en una sola GPU de consumo y obtener sugerencias, refactorizaciones y explicaciones sin enviar código a la nube.
- Agentes autónomos de escritorio: el modelo cabe en 12-16 GB de VRAM y soporta transcripciones largas de agentes, lo que permite mantener historiales de herramientas y observaciones dentro de la ventana de contexto en un equipo personal.
- Análisis de documentación técnica con imágenes: al aceptar image-text-to-text, puede procesar capturas de diagramas de arquitectura, tablas escaneadas o interfaces junto con texto explicativo en un mismo prompt.
- Procesamiento de logs y trazas extensas: los 128K tokens permiten ingerir ficheros de log o trazas de ejecución completos y pedir resúmenes o detección de anomalías en una sola pasada.
- Despliegue en estaciones de trabajo con GPU de 16 GB: el build de 16 GB ofrece mejor fidelidad (KLD 0,0182, 96,54% de coincidencia de token superior) para tareas de producción ligera donde la calidad prima sobre la huella de memoria.
- Evaluación e investigación de cuantizaciones: el repositorio incluye las matrices de importancia y los ficheros de tipos de tensor en `recipe/`, lo que sirve como referencia reproducible para estudiar el impacto de distintas estrategias de cuantización en modelos MoE.
- Chat conversacional con contexto largo en local: atención al cliente o asistentes personales que necesitan recordar conversaciones extensas, ejecutables en una única tarjeta de 12 GB con llama-server.

## Benchmarks y rendimiento

El autor publica métricas de calidad de cuantización medidas con `llama-perplexity --kl-divergence` sobre 30 fragmentos de 1024 tokens (código, transcripciones de agentes y texto en ruso), comparando contra el modelo original. No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

| Clase VRAM | Fichero | Tamano | KLD ↓ | Coincidencia token superior ↑ |
|---|---|---|---|---|
| 12 GB | yukij_quant 12GB | 10,27 GB | 0,0372 | 94,46% |
| 12 GB | unsloth UD-Q2_K_XL | 9,14 GB | 0,0440 | 94,28% |
| 12 GB | AtomicChat AD-IQ2_XXS | 10,43 GB | 0,0472 | 94,04% |
| 12 GB | bartowski IQ2_XXS | 10,32 GB | 0,0494 | 94,03% |
| 16 GB | unsloth UD-Q3_K_XL | 13,63 GB | 0,0159 | 96,77% |
| 16 GB | drofn 16GB-128K | 13,43 GB | 0,0178 | 96,47% |
| 16 GB | AtomicChat AD-IQ3_S | 13,34 GB | 0,0179 | 96,41% |
| 16 GB | yukij_quant 16GB | 13,85 GB | 0,0182 | 96,54% |

El error estándar reportado es de aproximadamente ±0,001 KLD y ±0,2% en coincidencia de token superior. Las mediciones se realizaron en una Intel Arc B580 con Vulkan.

## Requisitos de hardware

- VRAM estimada: 10,27 GB para el build de 12 GB y 13,85 GB para el build de 16 GB, sin contar el proyector multimodal.
- Proyector de imagen: `mmproj-Inkling-2-Mini-bf16.gguf` consume aproximadamente 0,6 GB adicionales de VRAM; hay que reducir `-c` para hacer sitio.
- Medición real: el build de 12 GB ocupa 12.057 de 12.216 MiB en una Intel Arc B580 con la configuración indicada. El encaje en 16 GB está calculado, no medido.
- GPU recomendadas: tarjetas de 12 GB (RTX 3060 12GB, RTX 4070, Arc B580) para el build de 12 GB; tarjetas de 16 GB (RTX 4060 Ti 16GB, RTX 4070 Ti Super, RTX 4080) para el build de 16 GB. Para mayor margen, A100 o H100.
- Cabe en GPU de consumo: sí, en las clases indicadas.
- Opciones de despliegue: llama.cpp (`llama-server`) con `-ngl 99 -c 131072 -np 1 -fa on -ctk q8_0 -ctv q4_0 -b 2048 -ub 32 --cache-ram 0 --jinja`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de quant (KLD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yukij_quant 12GB (este) | 28,79B MoE | 128K | 0,0372 | Apache-2.0 | GGUF en HF |
| unsloth UD-Q2_K_XL | mismo base | 128K | 0,0440 | Apache-2.0 | GGUF en HF |
| AtomicChat AD-IQ2_XXS | mismo base | 128K | 0,0472 | Apache-2.0 | GGUF en HF |
| bartowski IQ2_XXS | mismo base | 128K | 0,0494 | Apache-2.0 | GGUF en HF |
| unsloth UD-Q3_K_XL (16 GB) | mismo base | 128K | 0,0159 | Apache-2.0 | GGUF en HF |

La comparativa se limita a cuantizaciones del mismo modelo base, ya que la información disponible no incluye modelos de distinta familia con los que contrastar. En la clase de 12 GB, este build lidera en KLD y coincidencia de token superior; en la clase de 16 GB, unsloth UD-Q3_K_XL obtiene mejor KLD, y el autor lo reconoce explícitamente.

## Limitaciones y advertencias

- El build de 16 GB no es el mejor de su clase en KLD: unsloth UD-Q3_K_XL lo supera (0,0159 frente a 0,0182); el autor lo publica como base del build sin censura.
- El encaje en 16 GB está calculado a partir de la medición en 12 GB, no medido directamente.
- Las métricas de calidad se midieron en una única plataforma (Intel Arc B580, Vulkan) y sobre un corpus limitado (código, transcripciones de agentes, ruso); pueden no generalizar a otros idiomas o dominios.
- No se declara lista oficial de idiomas soportados; el rendimiento fuera de inglés y ruso es incierto.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de factualidad.
- Sesgos conocidos: no documentados en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base enlaza una Model Acceptable Use Policy que conviene revisar antes de desplegar en producción.
- Existe un build sin censura del mismo autor; su uso conlleva riesgos adicionales de contenido no filtrado.
- El soporte de tool calling no está confirmado explícitamente; verificar antes de integrarlo en pipelines agénticos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/YukijThird/Inkling-2-Mini-yukij_quant-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build sin censura: https://huggingface.co/YukijThird/Inkling-2-Mini-Uncensored-yukij_quant-GGUF
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
