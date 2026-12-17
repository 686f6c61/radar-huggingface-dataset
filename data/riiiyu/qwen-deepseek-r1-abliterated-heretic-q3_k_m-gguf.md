# riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic-Q3_K_M-GGUF

## Resumen

`riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic-Q3_K_M-GGUF` es una cuantizacion en formato GGUF (tipo Q3_K_M) de un modelo derivado de la familia Qwen, publicado por el usuario riiiyu. El repositorio no es un modelo entrenado desde cero, sino una conversion mecanica del checkpoint `riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic` realizada con llama.cpp a traves del espacio GGUF-my-repo de ggml.ai. El nombre sugiere una fusion o destilado que combina la base Qwen con capacidades de razonamiento estilo DeepSeek-R1 y un proceso de "abliteration" orientado a reducir los rechazos del modelo.

Los metadatos del Hub indican 1.777.088.000 parametros de pesos completos, lo que situa el modelo en la categoria de aproximadamente 1,8 mil millones de parametros, un tamano manejable en GPU de consumo. El repo ocupa 0,9 GB, coherente con una cuantizacion de 3 bits por peso. Es relevante para desarrolladores que quieran ejecutar localmente un modelo pequeno con razonamiento y sin las restricciones de rechazo tipicas, aunque la falta de documentacion tecnica, licencia e idiomas declarados limita su uso en produccion sin verificacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen; detalles no disponibles) |
| Parametros totales | 1.777.088.000 (~1,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 2048`) |
| Tipos de cuantizacion | Q3_K_M (GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base. Por el nombre y la ascendencia declarada (`base_model: riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic`), se trata presumiblemente de un transformer de la familia Qwen, posiblemente fusionado o destilado con capacidades de razonamiento de DeepSeek-R1, y sometido a un proceso de abliteration (eliminacion o debilitamiento de direcciones de activacion asociadas a rechazos). No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

La unica operacion documentada es la conversion a GGUF mediante llama.cpp y el espacio GGUF-my-repo de ggml.ai, que genera el archivo `qwen-deepseek-r1-abliterated-heretic-q3_k_m.gguf`. La cuantizacion Q3_K_M reduce los pesos a aproximadamente 3 bits con un esquema K-quants mixto, lo que explica que 1,8 B de parametros ocupen 0,9 GB.

## Capacidades

- Generacion de texto autoregresiva mediante llama.cpp (CLI y servidor HTTP).
- Razonamiento y cadenas de pensamiento: el nombre indica herencia de DeepSeek-R1, aunque no hay evaluacion publicada que lo confirme.
- Codigo y matematicas: presumiblemente heredadas de la base Qwen, sin datos verificados.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Modo thinking: no disponible como capacidad documentada; el nombre sugiere razonamiento estilo R1.
- Vision y audio: no disponibles.

## Casos de uso

- Prototipado local de razonamiento en equipos sin GPU dedicada: con 0,9 GB en Q3_K_M, el modelo cabe en CPU y en GPUs de gama baja, permitiendo experimentar con un modelo pequeno de razonamiento antes de escalar a variantes mayores.
- Generacion de texto en aplicaciones de escritorio: integrable via llama.cpp o bindings (llama-cpp-python) en herramientas de linea de comandos, editores o asistentes locales sin dependencia de la nube.
- Evaluacion de modelos "abliterated" para investigacion de seguridad: util para estudiar como la eliminacion de direcciones de rechazo afecta a la tasa de respuestas y a la calidad general, comparando contra el modelo base sin abliterar.
- Chatbots experimentales sin filtros: el proceso de abliteration reduce los rechazos, lo que puede interesar en entornos de investigacion controlados, siempre con supervision humana.
- Servidor HTTP ligero: el ejemplo de `llama-server` con `-c 2048` permite montar una API compatible con endpoints para pruebas de integracion en pipelines internos.
- Fine-tuning o destilado posterior: al ser un modelo de 1,8 B en GGUF, sirve como punto de partida para experimentos de cuantizacion adicional o conversion a otros formatos (safetensors, ONNX) si se dispone del checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9-1,2 GB para el archivo Q3_K_M, mas overhead de contexto (KV cache) que crece con la longitud de contexto; con `-c 2048` el consumo adicional es reducido.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GTX 1650, RTX 3050, RTX 4090, A100 y H100, aunque en estas ultimas el modelo estara infrautilizado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 2 GB o mas; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (CLI y llama-server), Ollama (mediante importacion del GGUF), y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). vLLM y TGI no soportan GGUF de forma nativa sin conversion previa.
- Latencia y throughput estimados: no disponibles; en CPU moderna se espera un throughput bajo (unos pocos tokens por segundo) y en GPU de consumo alto, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic-Q3_K_M-GGUF | ~1,8 B | no disponible | no disponible | GGUF | Cuantizacion Q3_K_M de un modelo abliterated |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 | Apache 2.0 | safetensors, GGUF | Base oficial con licencia clara y benchmarks publicados |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | 32.768 | MIT | safetensors, GGUF | Destilado oficial de R1 sobre Qwen, con evaluaciones |
| Llama-3.2-1B-Instruct | 1,2 B | 131.072 | Llama 3.2 Community | safetensors, GGUF | Alternativa pequena con contexto largo y licencia restrictiva |

La comparativa es aproximada: el modelo de riiiyu no declara licencia ni contexto, por lo que la eleccion frente a las alternativas oficiales depende de la tolerancia a la falta de garantias legales y tecnicas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial ni redistribucion sin consultar al autor; el riesgo legal es alto en produccion.
- Modelo abliterated: la eliminacion de direcciones de rechazo puede degradar la coherencia, aumentar la probabilidad de contenido inapropiado y reducir la fiabilidad en tareas sensibles.
- Riesgo de alucinacion: modelos pequenos (~1,8 B) tienen mayor tendencia a inventar hechos y a fallar en razonamiento complejo; no hay evaluaciones que cuantifiquen este riesgo.
- Contexto limitado en la practica: el ejemplo de servidor usa 2048 tokens; no se documenta la ventana real del modelo base.
- Idiomas no declarados: no hay garantia de buen rendimiento en castellano u otros idiomas distintos del ingles.
- Cuantizacion Q3_K_M: perdida de calidad apreciable frente a Q4_K_M o Q5_K_M; para tareas exigentes conviene una cuantizacion mayor o el checkpoint original.
- Sin benchmarks ni model card tecnica: no se puede verificar el rendimiento real ni la procedencia exacta de los pesos.
- Repositorio con 0 descargas y 0 likes: sin evidencia de uso comunitario ni mantenimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic-Q3_K_M-GGUF
- Modelo base: https://huggingface.co/riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- llama.cpp: https://github.com/ggerganov/llama.cpp
