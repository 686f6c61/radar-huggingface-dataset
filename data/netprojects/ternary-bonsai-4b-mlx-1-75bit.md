# netprojects/Ternary-Bonsai-4B-mlx-1.75bit

## Resumen

Ternary-Bonsai-4B-mlx-1.75bit es un reempaquetado sin pérdida (lossless) del modelo prism-ml/Ternary-Bonsai-4B-mlx-2bit de PrismML, publicado por el usuario netprojects (Paris Michalas, NetProjects). Se trata de un modelo ternario de 4B parámetros en el que cada peso empaquetado vale -1, 0 o +1 multiplicado por una escala por grupo, y que se distribuye en formato MLX para Apple silicon. El reempaquetado reduce el almacenamiento de los pesos de 2 bits por peso a 1,75 bits por peso (5 pesos por byte, más la escala fp16 del grupo), lo que rebaja el tamaño de los ficheros de 1,13 GB a 0,90 GB, aproximadamente un 20% menos.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo ni de una cuantización adicional: los pesos empaquetados son exactamente los originales, y según la model card los primeros 32 tokens greedy coinciden con el modelo original en ambos modos. Por tanto, todas las métricas de calidad del modelo base se mantienen sin cambios, y el interés está en el ahorro de memoria y almacenamiento en equipos Apple silicon con memoria unificada limitada.

El modelo se apoya en la librería `mlx-ternary-pack`, que añade el cargador necesario; ni `mlx-lm` ni `mlx-vlm` estándar pueden cargar esta carpeta por sí solos. La arquitectura subyacente es Qwen3 según las etiquetas del repositorio, aunque la model card no detalla capas, contexto ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según etiquetas del repo); pesos ternarios (-1, 0, +1) con escala por grupo |
| Parametros totales | 4B (según el nombre del modelo; recuento de parámetros sin verificar en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria empaquetada a 1,75 bits por peso (5 pesos por byte + escala fp16 por grupo); el modelo base usa códigos de 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), 252 capas empaquetadas, 0,90 GB |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo original: no indica número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí detalla es el esquema de representación: el modelo es ternario, de modo que cada peso empaquetado toma el valor -1, 0 o +1 multiplicado por una escala por grupo. El build original de MLX almacena esos pesos como códigos de 2 bits; este reempaquetado los guarda a 5 pesos por byte, lo que da 1,75 bits por peso incluyendo la escala fp16 del grupo.

El reempaquetado es explícitamente sin pérdida: no se recuantiza nada y los pesos empaquetados son idénticos a los originales. La model card reporta que los primeros 32 tokens greedy coincidieron con el modelo original en ambos modos de ejecución. La herramienta utilizada es `mlx-ternary-pack`, de internet-projects, que además permite dos modos de carga: `small` (por defecto), que mantiene los pesos empaquetados en memoria y decodifica a aproximadamente el 90-95% de la velocidad del 2-bit estándar, y `fast`, que desempaqueta a 2-bit MLX estándar al cargar, con velocidad y memoria del 2-bit original.

## Capacidades

- Generación de texto y conversación en modo chat, según el pipeline declarado (`text-generation`, `conversational`).
- Ejecución nativa en Apple silicon mediante MLX, con dos modos de memoria/velocidad (`small` y `fast`).
- Servidor compatible con la API de OpenAI mediante `mlx-ternary-pack server`, lo que facilita integrarlo en aplicaciones existentes.
- Etiquetas del repositorio que apuntan a la familia Qwen3, aunque la model card no enumera capacidades específicas (razonamiento, código, matemáticas, tool calling, agentes, visión o audio) y estas no pueden confirmarse con la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el modo `small` mantiene los pesos empaquetados en memoria (0,90 GB de ficheros frente a 1,13 GB del original), lo que permite cargar el modelo en equipos Apple silicon con menos RAM disponible y ejecutar generación de texto sin depender de la nube.
- Servidor local compatible con OpenAI: el comando `mlx-ternary-pack server --port 8080` expone el modelo como endpoint, de modo que aplicaciones ya escritas contra la API de OpenAI pueden apuntar a `localhost:8080` sin cambiar el cliente.
- Prototipado de aplicaciones conversacionales en escritorio: el comando `chat` permite probar conversaciones multi-turno de forma interactiva antes de integrar el modelo en un producto, con la ventaja de que el comportamiento coincide con el modelo base de 2 bits.
- Distribución de modelos en entornos con ancho de banda o almacenamiento restringidos: al reducir los ficheros un 20% sin pérdida, el repositorio es más ligero de descargar y de versionar en pipelines internos, manteniendo exactamente la calidad del modelo original.
- Evaluación comparativa de esquemas de empaquetado ternario: investigadores que estudian cuantización extrema pueden usar este repositorio para medir el impacto real del empaquetado a 1,75 bits frente a 2 bits en velocidad de decodificación (90-95% en modo `small`) y memoria, sin confundir el efecto con cambios de pesos.
- Integración en flujos de trabajo con `mlx-lm`: llamando a `mlx_ternary_pack.patch_mlx_lm()` antes de `mlx_lm.load`, el modelo puede utilizarse dentro de scripts existentes de MLX, lo que facilita incorporarlo a herramientas de generación ya desarrolladas para Apple silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que todas las métricas de calidad del modelo original (prism-ml/Ternary-Bonsai-4B-mlx-2bit) se aplican sin cambios, y que los primeros 32 tokens greedy coincidieron con el original en ambos modos. No se incluyen cifras de MMLU, HumanEval, GSM8K ni de ningún otro benchmark.

## Requisitos de hardware

- VRAM/RAM estimada: los ficheros de pesos ocupan 0,90 GB; en modo `small` los pesos permanecen empaquetados en memoria, por lo que el consumo de pesos es el más bajo de las dos opciones. En modo `fast` se desempaqueta a 2-bit MLX estándar, con el consumo de memoria del modelo original (ficheros de 1,13 GB). No se dispone de cifras oficiales de memoria total en ejecución (incluyendo KV cache y overhead de MLX).
- GPU recomendadas: el modelo está diseñado para Apple silicon (etiqueta `apple-silicon` y librería MLX); no se indica compatibilidad con GPU NVIDIA ni AMD.
- Cabe en GPU consumer: sí, en equipos Apple silicon con memoria unificada suficiente para 0,90 GB de pesos más el overhead de inferencia; no se especifican modelos concretos de Mac ni umbrales de memoria.
- Opciones de despliegue: `mlx-ternary-pack` (comandos `generate`, `chat` y `server` con API compatible con OpenAI); también es posible parchear `mlx-lm` mediante `mlx_ternary_pack.patch_mlx_lm()`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en modo `small` la decodificación es aproximadamente el 90-95% de la velocidad del 2-bit estándar; en modo `fast` se alcanza la velocidad del 2-bit estándar. No se publican tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bits | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-4B-mlx-1.75bit (este) | 4B (sin verificar) | no disponible | MLX safetensors, 1,75 bits/peso, 0,90 GB | Apache 2.0 | Hugging Face, requiere `mlx-ternary-pack` |
| prism-ml/Ternary-Bonsai-4B-mlx-2bit (original) | 4B (sin verificar) | no disponible | MLX safetensors, 2 bits/peso, 1,13 GB | Apache 2.0 | Hugging Face, cargable con MLX estándar |
| Otros modelos ternarios de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa documentada es frente al modelo base del que deriva: misma arquitectura, mismos pesos y misma licencia, con una diferencia de tamaño de 0,90 GB frente a 1,13 GB y una velocidad de decodificación del 90-95% en modo `small` frente al 100% del 2-bit estándar. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinación ni limitaciones de idioma; al ser un reempaquetado sin pérdida, estas limitaciones serían las del modelo base prism-ml/Ternary-Bonsai-4B-mlx-2bit, que no se detallan aquí.
- Longitud de contexto e idiomas soportados no disponibles: no se puede planificar el uso en escenarios que requieran ventanas largas o multilingüismo sin consultar la documentación del modelo base.
- Dependencia de una librería externa: `mlx-lm` y `mlx-vlm` estándar no pueden cargar esta carpeta; es obligatorio instalar `mlx-ternary-pack` desde GitHub (`pip install git+https://github.com/internet-projects/mlx-ternary-pack`) o parchear `mlx-lm`.
- Restricción de plataforma: el formato MLX está orientado a Apple silicon; no hay indicios de soporte para GPU NVIDIA, AMD u otros aceleradores.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse la licencia y los ficheros de aviso originales de PrismML incluidos en el repositorio.
- El recuento de parámetros de 4B procede del nombre del modelo y está marcado como sin verificar en el repositorio; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción ni informes independientes de rendimiento.
- El modo `small` reduce la velocidad de decodificación al 90-95% del 2-bit estándar; si la latencia es crítica, debe evaluarse el modo `fast`, que consume la memoria del modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-4B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-4B-mlx-2bit
- Librería de empaquetado: https://github.com/internet-projects/mlx-ternary-pack
- NetProjects: https://netprojects.com
