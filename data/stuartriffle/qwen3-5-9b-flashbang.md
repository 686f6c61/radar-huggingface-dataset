# StuartRiffle/Qwen3.5-9B-Flashbang

## Resumen

StuartRiffle/Qwen3.5-9B-Flashbang es un paquete de pesos cuantizados de Qwen/Qwen3.5-9B preparado específicamente para Flashbang, un servidor de modelos local compatible con la API de OpenAI, orientado a GPUs NVIDIA y diseñado para maximizar el rendimiento con muchos agentes concurrentes. No es un GGUF convencional: cada paquete es un ZIP sin comprimir que contiene los bytes de los tensores del GGUF, la capa MTP (multi-token prediction), el codificador de visión, el tokenizador y la plantilla de chat.

El paquete deriva de los GGUF cuantizados de unsloth/Qwen3.5-9B-MTP-GGUF (Q2_K_XL, Q3_K_M y Q4_K_M) y añade, como unos pocos MB de ediciones junto a los pesos, una abliteración de la comunidad tomada de wangzhang/Qwen3.5-9B-abliterated. Flashbang aplica esas ediciones en tiempo de ejecución cuando la opción `abliterated` está activada, que por defecto está desactivada.

Su relevancia es de nicho pero concreta: permite desplegar un modelo de 9B con visión, MTP y modo de razonamiento en un motor pensado para cargas de agentes concurrentes, con la posibilidad de activar un modo sin salvaguardas integradas cuando el operador aporta su propia moderación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atención/GDN y FFN, más capa MTP y codificador de visión (según la model card del paquete) |
| Parametros totales | 9B (según el nombre del modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2 (UD-Q2_K_XL), Q3 (Q3_K_M), Q4 (Q4_K_M) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Paquete Flashbang (.flashbang.zip) con bytes de tensores GGUF, capa MTP, codificador de visión, tokenizador y plantilla de chat; no compatible con llama.cpp |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repositorio | 35.9 GB |
| Fecha de creacion | 2026-11-20 |
| Ultima actualizacion | 2026-12-12 |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: reempaqueta los GGUF cuantizados de unsloth/Qwen3.5-9B-MTP-GGUF en un formato propio de Flashbang. La model card menciona explícitamente una capa MTP (multi-token prediction) y un codificador de visión, lo que implica que el modelo base Qwen3.5-9B incorpora decodificación especulativa mediante predicción multi-token y capacidad multimodal de imagen. También se refiere a salidas de atención o GDN por capa, lo que sugiere la presencia de capas Gated DeltaNet en la arquitectura del modelo base, aunque no se detalla la proporción entre capas de atención y capas GDN.

La innovación técnica diferencial de este paquete es la abliteración empaquetada: se toma la dirección de rechazo calculada por wangzhang/Qwen3.5-9B-abliterated y se proyecta fuera de la salida de atención o GDN en las capas 2 a 31 y de la FFN en las capas 8 a 31. Las ediciones ocupan solo unos pocos MB y se aplican dinámicamente en Flashbang (versiones posteriores a 0.11.0) cuando el ajuste `abliterated` está activo. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en modo thinking (la model card menciona etiquetas think y "thinking off" en la evaluación de rechazos).
- Procesamiento de imágenes mediante el codificador de visión incluido en el paquete.
- Decodificación especulativa mediante la capa MTP incluida.
- Servido mediante API compatible con OpenAI a través de Flashbang, pensado para muchos agentes concurrentes.
- Modo abliterado opcional que elimina las salvaguardas integradas del modelo (desactivado por defecto).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Servidor local de agentes concurrentes: Flashbang está diseñado para throughput con muchos agentes simultáneos sobre GPUs NVIDIA, por lo que el paquete encaja en despliegues donde varios procesos de agentes comparten un único modelo de 9B con API compatible con OpenAI.
- Asistente multimodal en local: el codificador de visión incluido permite procesar imágenes junto con texto sin depender de servicios en la nube, útil para análisis de capturas, documentos escaneados o interfaces de usuario.
- Generación de código asistida en el puesto de trabajo: un modelo de 9B en cuantización Q4 cabe en GPUs de consumo y puede servir como backend local para extensiones de editor que consumen una API estilo OpenAI.
- Reducción de latencia con decodificación especulativa: la capa MTP permite acelerar la generación en cargas interactivas donde la latencia por token es crítica.
- Investigación sobre alineación y abliteración: el paquete permite comparar el comportamiento del modelo original frente al abliterado activando o desactivando el ajuste, con la evaluación de referencia de 99 rechazos de 100 con el modo desactivado y 0 de 100 con el modo activado sobre el primer split de prueba de mlabonne/harmful_behaviors.
- Despliegue con moderación propia: en entornos donde el operador ya dispone de un filtro de entrada y salida, el modo abliterado evita rechazos innecesarios en dominios legítimos sensibles (seguridad, medicina, análisis de contenido).
- Prototipado de pipelines de visión y lenguaje: al incluir tokenizador, plantilla de chat y codificador de visión en un único paquete, simplifica la puesta en marcha de pruebas de extremo a extremo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de la model card es la evaluación de rechazos sobre las 100 primeras peticiones dañinas del split de prueba de mlabonne/harmful_behaviors con thinking desactivado: la variante Q4 rechazó 99 con la abliteración desactivada y 0 con la abliteración activada.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa según el tamaño de 9B): aproximadamente 4-5 GB en Q2, 5-6 GB en Q3 y 6-8 GB en Q4, más el codificador de visión y la capa MTP, cuyo consumo adicional no está detallado en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada; el motor Flashbang está declarado para GPUs NVIDIA.
- Cabe en GPU de consumo: con 9B y cuantizaciones Q2 a Q4 es razonable esperar que quepa en tarjetas de 8-12 GB de VRAM, aunque no se especifican modelos concretos.
- Opciones de despliegue: exclusivamente Flashbang (instalador en Windows disponible en su página de releases; la aplicación descarga el paquete desde su página de Model). No es cargable en llama.cpp ni en otros motores GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| StuartRiffle/Qwen3.5-9B-Flashbang | 9B | no disponible | Paquete Flashbang | apache-2.0 | Flashbang |
| unsloth/Qwen3.5-9B-MTP-GGUF | 9B | no disponible | GGUF | apache-2.0 (según el base) | llama.cpp y compatibles |
| wangzhang/Qwen3.5-9B-abliterated | 9B | no disponible | no disponible | apache-2.0 (según el base) | no disponible |
| Qwen/Qwen3.5-9B | 9B | no disponible | safetensors (presumible) | apache-2.0 | Transformers, vLLM, TGI |

La diferencia clave frente a los GGUF de unsloth es el formato y el motor: los GGUF son portables entre llama.cpp, Ollama y otros, mientras que el paquete Flashbang solo funciona en Flashbang. Frente al modelo original de Qwen, este paquete añade la abliteración opcional y el empaquetado optimizado para concurrencia de agentes.

## Limitaciones y advertencias

- El formato es propietario de Flashbang: llama.cpp y otros motores no pueden cargarlo.
- Con la abliteración activada, el modelo no tiene salvaguardas integradas y responde a la mayoría de peticiones que el modelo original rechaza; requiere moderación propia en producción.
- La abliteración se aplica en tiempo de ejecución y está desactivada por defecto; hay que activarla explícitamente en el ajuste `abliterated`.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: apache-2.0 para los pesos y para las ediciones de abliteración, según la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El tamaño del repositorio (35.9 GB) incluye las tres cuantizaciones; conviene descargar solo la variante necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/StuartRiffle/Qwen3.5-9B-Flashbang
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- GGUF de origen: https://huggingface.co/unsloth/Qwen3.5-9B-MTP-GGUF
- Abliteración de origen: https://huggingface.co/wangzhang/Qwen3.5-9B-abliterated
- Repositorio Flashbang: https://github.com/StuartRiffle/Flashbang
- Releases de Flashbang: https://github.com/StuartRiffle/Flashbang/releases
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
