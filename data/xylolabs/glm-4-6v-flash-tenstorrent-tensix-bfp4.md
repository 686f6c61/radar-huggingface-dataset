# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4 es una cuantización del modelo multimodal GLM-4.6V-Flash (desarrollado por zai-org) realizada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix. El modelo base es un transformer multimodal de tipo image-text-to-text que acepta imágenes y texto y genera texto, con un total de 10.292.777.472 parámetros según los pesos en safetensors del repositorio. Esta versión concreta no modifica la arquitectura: reempaqueta los pesos en formatos de bloque de coma flotante (bfloat4_b y bfloat8_b) propios de TT-NN y tt-metal.

La relevancia de esta ficha es doble. Por un lado, documenta una ruta de despliegue de un VLM de unos 10.000 millones de parámetros sobre hardware NPU no convencional (Tenstorrent Blackhole), con un tamaño empaquetado de 9.317 GB para la variante BFP4 y 9.430 GB para la variante BFP4 mix. Por otro, cuantifica la pérdida de calidad de forma explícita: la model card reporta una KL media frente a BF16 de 0,023789 para BFP4 y de 0,021668 (con top-1 del 92,8 %) para BFP4 mix, medidas sobre 16.248 y 16.256 posiciones de texto en inglés y coreano.

El modelo conserva la licencia MIT del modelo base y declara soporte de chino e inglés. Está pensado para investigadores y desarrolladores que necesiten ejecutar un VLM en hardware Tenstorrent o experimentar con cuantización de bloque de coma flotante, no como sustituto directo de los pesos originales en GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia GLM-4.6V), pesos reempaquetados para TT-NN |
| Parametros totales | 10.292.777.472 (10,29 B); 9,40 B corresponden al decodificador de texto y la cabeza LM |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4: attention y MLP down en bfloat4_b, MLP gate y up en bfloat8_b, resto en bf16. BFP4 mix: igual, pero attention q/k/v y MLP down en bfloat8_b en las capas 0-2; 8,03 bits por peso |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio), con empaquetado adicional para TT-NN (ttnn.bfloat4_b / ttnn.bfloat8_b); carpetas bfp4/ y bfp4-mix-packed/ |

## Arquitectura y entrenamiento

El modelo base GLM-4.6V-Flash es un transformer multimodal que procesa entradas de imagen y texto y produce texto; esta versión mantiene esa arquitectura y solo cambia la representación numérica de los pesos. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO, por lo que esos datos deben consultarse en la ficha del modelo original de zai-org.

La innovación técnica de esta publicación es el pipeline de cuantización de bloque de coma flotante para Tensix, implementado en el repositorio tensix-bfp-gptq. El esquema asigna bfloat4_b a las matrices de atención y a la proyección down del MLP, bfloat8_b a las proyecciones gate y up del MLP, y deja el resto en bf16. La variante mix sube a bfloat8_b las proyecciones q/k/v y down en las tres primeras capas para reducir el error acumulado. La model card incluye además instrucciones de permutación de las 80 matrices q_proj y k_proj (reordenación de filas por cabezas de 128 filas) para el empaquetado en TT-NN, un detalle crítico para que las implementaciones coloquen correctamente los pares rotatorios.

## Capacidades

- Generación de texto condicionada por imagen: pipeline image-text-to-text, con plantilla de chat aplicada mediante `apply_chat_template`.
- Comprensión de imágenes y respuesta en lenguaje natural, heredada del modelo base GLM-4.6V-Flash.
- Conversación multi-turno mediante plantilla de chat (roles user/assistant).
- Capacidades multilingües limitadas a chino e inglés según la model card.
- Ejecución sobre NPU Tenstorrent Tensix (Blackhole) mediante tensix-runner, con soporte de BFP8 y BFP4 para el decodificador de texto.
- Empaquetado y verificación de matrices individuales con ttnn (`ttnn.as_tensor`, layout TILE, DRAM_MEMORY_CONFIG).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Despliegue de un VLM de 10 B en hardware Tenstorrent: cargar la carpeta bfp4/ con tensix-runner sobre Blackhole permite ejecutar el decodificador de texto sin GPU convencional, aprovechando el formato nativo bfloat4_b/bfloat8_b de Tensix.
- Investigación en cuantización de bloque de coma flotante: la KL media frente a BF16 (0,023789 en BFP4, 0,021668 en BFP4 mix) y el top-1 del 92,8 % permiten comparar esquemas de cuantización con una referencia numérica concreta sobre WikiText-2 y Wikipedia en coreano.
- Descripción de imágenes en inglés o chino: el pipeline image-text-to-text admite preguntas sobre una imagen y respuestas en esos dos idiomas, útil para prototipos de accesibilidad o catalogación.
- Validación de pipelines TT-NN: los scripts pack_tensix.py y verify_grid.py del repositorio permiten comprobar el round-trip de pesos empaquetados y detectar errores de layout antes de desplegar.
- Evaluación de hardware alternativo: sirve como banco de pruebas para medir si una NPU Tensix es viable frente a GPU para inferencia multimodal de 10 B con cuantización agresiva.
- Reproducción de experimentos de cuantización: el repositorio tensix-bfp-gptq y el fichero de configuración configs/glm46v-flash.toml documentan la receta exacta (variante por capas, commit d7047b7) para replicar los pesos.
- Integración en flujos de transformers: la carga con `AutoModelForImageTextToText` en bfloat16 y `device_map="auto"` permite usar la carpeta bfp4/ como checkpoint compatible antes de empaquetar para Tensix.

## Benchmarks y rendimiento

| Metrica | BFP4 (bfp4/) | BFP4 mix (bfp4-mix-packed/) | Referencia |
|---|---|---|---|
| Tamano empaquetado (GB) | 9,317 | 9,430 | no disponible |
| Bits por peso | no disponible | 8,03 | no disponible |
| KL media a BF16 | 0,023789 | 0,021668 | llama.cpp Q4_K_M: 0,023830 |
| Top-1 (%) | no disponible | 92,8 | no disponible |
| Posiciones evaluadas | 16.248 | 16.256 | 16.256 |
| Corpus | WikiText-2 test + Wikipedia coreano, plantilla chat y texto plano | Igual | Igual |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra de VRAM; el modelo está orientado a memoria DRAM de NPU Tensix. El tamaño empaquetado es de 9,317 GB (BFP4) y 9,430 GB (BFP4 mix), lo que da una cota inferior del espacio de pesos.
- GPU recomendadas: no aplica de forma nativa; la ruta soportada es Tenstorrent Blackhole con tt-metal y TT-NN. La carga en transformers con `device_map="auto"` requiere memoria suficiente para los pesos en bfloat16 (aproximadamente 20,6 GB solo de pesos), por lo que no cabe en GPU de consumo de 8-12 GB sin cuantización adicional.
- ¿Cabe en GPU de consumo? No en bfloat16. La carpeta bfp4/ está pensada para Tensix, no para CUDA.
- Opciones de despliegue: tensix-runner (commit 9f98058 o posterior) para bfp4-mix-packed/; transformers con `AutoModelForImageTextToText` para bfp4/; ttnn para empaquetado y verificación de matrices; tensix-bfp-gptq para desempaquetar a una rejilla BF16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4 (este) | 10,29 B | no disponible | MIT | Tenstorrent Tensix (Blackhole) | Cuantización BFP4/BFP8 con KL 0,023789 |
| zai-org/GLM-4.6V-Flash (base) | 10,29 B | no disponible | MIT | GPU convencional | Pesos originales sin cuantizar; referencia de calidad |
| llama.cpp Q4_K_M (referencia de cuantización) | no disponible | no disponible | no disponible | CPU/GPU | KL 0,023830 en el mismo corpus, comparable a BFP4 |

No se dispone de datos de benchmarks de tareas que permitan comparar rendimiento funcional con otros VLM de tamaño similar.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL media de 0,023789 (BFP4) y 0,021668 (BFP4 mix) frente a BF16, con top-1 del 92,8 % en la variante mix.
- El corpus de evaluación de la KL es limitado (WikiText-2 y Wikipedia en coreano); no cubre dominios como código, matemáticas o imágenes.
- Idiomas declarados solo chino e inglés; el rendimiento en castellano no está documentado.
- La ruta de ejecución nativa es Tensix/Blackhole; no es un checkpoint listo para vLLM, TGI, llama.cpp u Ollama.
- Las matrices q_proj y k_proj requieren una permutación específica de filas por cabeza para el empaquetado TT-NN; una implementación incorrecta del layout rompe los pares rotatorios.
- La carpeta bfp4-mix-packed/ exige tensix-runner en el commit 9f98058 o posterior; versiones anteriores no son compatibles.
- Licencia MIT heredada del modelo base: permite uso comercial, pero conviene verificar las condiciones del modelo original de zai-org y de los datasets de entrenamiento.
- Riesgo de alucinación y sesgos del modelo base no documentados en esta ficha; deben evaluarse con el modelo original.
- No se documentan capacidades de tool calling ni de agentes; no asumirlas en producción.
- El repositorio tiene 178 descargas y 0 likes en el momento de la consulta, lo que indica validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Commit del pipeline usado para la variante mix: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/18335e6d58efa3444d2e82f125e917156b86f637
- Configuración por defecto glm46v-flash.toml: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/d7047b702de0c2db120c43a59a186575a10d08c4
- Runner para Tensix: https://github.com/XylolabsInc/tensix-runner/tree/9f980586303b96b43d51c831289e1543c7ad447f
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Paper referenciado (arXiv:2507.01006): https://arxiv.org/abs/2507.01006
