# yuri1921/Sovereign-Qwen2.5-1B-Hybrid-v3

## Resumen

Sovereign-Qwen2.5-1B-Hybrid-v3 es un contenedor de un solo fichero en formato AGIX v3 publicado por el usuario yuri1921, pensado para la aplicacion Nexus Architect (catalogo de modelos on-device). No es un modelo entrenado: el fichero `sovereign_qwen2.5_1b_instruct_v3.agix` (1.117.327.360 bytes) empaqueta byte a byte el GGUF oficial de `Qwen/Qwen2.5-1.5B-Instruct-GGUF` en cuantizacion Q4_K_M dentro del bloque 1, mientras que los bloques 2 y 3 estan vacios.

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.540 millones de parametros aproximados (el nombre del repositorio menciona "1B" pero el checkpoint base es el de 1.5B) con 32.768 tokens de contexto, plantilla ChatML y licencia Apache-2.0. Su relevancia es practica: permite distribuir un asistente conversacional cuantizado en un unico contenedor deterministico, verificable mediante SHA-256, que se extrae en el dispositivo y se ejecuta con llama.rn.

Al tratarse de un simple envoltorio de empaquetado, las capacidades y limites reales son los del checkpoint Qwen2.5-1.5B-Instruct original; no hay entrenamiento adicional, RLHF propio ni modulos extra en la v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), empaquetado en contenedor AGIX v3 |
| Parametros totales | ~1.54B (checkpoint base Qwen2.5-1.5B-Instruct; el nombre del repo indica 1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Q4_K_M incluida en el contenedor; el GGUF de origen solo esta en esa cuantizacion |
| Idiomas soportados | no disponibles en la ficha del repo (el modelo base Qwen2.5 es multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | AGIX v3 (GGUF Q4_K_M en bloque 1); fuente GGUF, no safetensors |
| Tamano del fichero | 1.117.327.360 bytes |
| SHA-256 del contenedor | f6a3d8a895f548519735e54425f09a0b1bd04e441af4d6dd1464f84463950b3c |
| SHA-256 del GGUF origen | 6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e |
| Pagina del contenedor | 4096 bytes, magic `AGIX`, version 3 |
| Plantilla de chat | ChatML (`tokenizer.chat_template` oficial de Qwen) |

## Arquitectura y entrenamiento

La arquitectura efectiva es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atencion causal, normalizacion RMSNorm, proyecciones QKV con sesgo y capas MLP de tipo SwiGLU, entrenado por Alibaba Qwen. La ventana de contexto es de 32.768 tokens y la plantilla oficial es ChatML, lo que permite formatear correctamente turnos system/user/assistant.

No se ha realizado ningun entrenamiento al crear este repositorio. Segun la model card, el bloque 1 del contenedor AGIX es byte-identico al GGUF `qwen2.5-1.5b-instruct-q4_k_m.gguf` de `Qwen/Qwen2.5-1.5B-Instruct-GGUF`, y el bloque 2 y el bloque 3 estan vacios (offset 1.117.327.360, tamano 0). El contenedor no incluye reserva de plasticidad, memoria de tipo "hippocampus" ni registros de modo trading, pese al sufijo "Hybrid" del nombre. El proceso de empaquetado es determinista y verificable con `SHA256SUMS.txt`, que lista tanto el contenedor como el GGUF de origen.

## Capacidades

- Generacion de texto conversacional multi-turno con la plantilla ChatML.
- Razonamiento basico y generacion de codigo acotada al tamano del modelo base (1.5B), con capacidad notablemente inferior a modelos de 7B o superiores.
- Matematicas y tareas de sentido comun de complejidad baja-media.
- Function calling / tool calling segun el soporte del modelo base Qwen2.5-1.5B-Instruct (el empaquetado no anade ni elimina capacidades).
- Capacidad multilingue heredada de Qwen2.5 (la lista exacta de idiomas no figura en la info disponible).
- Empaquetado de un solo fichero con integridad verificable por SHA-256, orientado a distribucion on-device.
- Extraccion en el dispositivo del bloque 1 y ejecucion mediante llama.rn en la app Nexus Architect.
- Sin modo de razonamiento extendido, vision ni audio: no hay datos que indiquen esas capacidades.
- Sin capacidades de agente multi-paso propias del empaquetado; solo las que permita el modelo base.

## Casos de uso

- Asistentes on-device en aplicaciones moviles: extraccion del bloque 1 con llama.rn y ejecucion local en Android o iOS sin conexion, con un fichero de 1,1 GB y verificacion de integridad por SHA-256.
- Distribucion de modelos en catalogo propio: integracion en la app Nexus Architect para gestionar descargas y versiones de checkpoints cuantizados en un formato unico AGIX v3.
- Chat local de baja latencia para busqueda y resumen: con contexto de 32.768 tokens se pueden resumir documentos cortos o mantener conversaciones largas en dispositivos con poca memoria.
- Prototipado rapido de pipelines RAG en local: usar el GGUF Q4_K_M con llama.cpp o Ollama para pruebas sin depender de servicios en la nube.
- Automatizacion de tareas sencillas de texto en el borde (clasificacion ligera, reescritura, respuestas a FAQs) donde un modelo de 1.5B en Q4_K_M es suficiente en CPU o en una NPU/GPU integrada.
- Verificacion de integridad de artefactos en cadena de suministro de modelos: el contenedor AGIX y el SHA-256 del GGUF origen permiten auditar que el fichero servido coincide con el checkpoint oficial de Qwen antes de desplegarlo.
- Evaluacion comparativa de formatos de empaquetado: usar el contenedor como referencia para medir el coste de extraccion y ejecucion con llama.rn frente a cargar el GGUF directamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta mediciones propias y, al tratarse de un empaquetado byte-identico del GGUF Q4_K_M de Qwen2.5-1.5B-Instruct, el rendimiento esperado es el del modelo base, sin datos verificados en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,2 GB con la cuantizacion Q4_K_M incluida (ejecutable tambien en CPU con RAM equivalente).
- GPU recomendadas para uso general: cualquier GPU consumer con 4 GB o mas; en movil, GPU/NPU integradas.
- Cabe en GPU consumer: si, en tarjetas de 4 GB o superiores (RTX 3050, RTX 4060, GTX 1650 4GB, iGPU recientes) y en dispositivos moviles con memoria unificada.
- Opciones de despliegue: llama.rn (objetivo principal del contenedor AGIX), llama.cpp tras extraer el bloque 1, Ollama (usando el GGUF de origen), y cualquier runtime que acepte GGUF Q4_K_M; vLLM y TGI no soportan GGUF directamente sin conversion a safetensors.
- Latencia y throughput estimados: no disponibles; dependen del dispositivo. En movil, un modelo de 1.5B en Q4_K_M suele generar entre 10 y 30 tokens/s en CPU/GPU modernas, pero no hay mediciones aportadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Sovereign-Qwen2.5-1B-Hybrid-v3 (este) | ~1.54B | 32.768 | AGIX v3 (GGUF Q4_K_M) | Apache-2.0 | no disponible |
| Qwen2.5-1.5B-Instruct (oficial) | ~1.54B | 32.768 | safetensors / GGUF | Apache-2.0 | no disponible en esta ficha |
| Llama 3.2 1B Instruct | ~1.24B | 128.000 | safetensors / GGUF | Llama 3.2 Community License | no disponible en esta ficha |
| Gemma 2 2B Instruct | ~2.6B | 8.192 | safetensors / GGUF | Gemma Terms of Use | no disponible en esta ficha |

La unica diferencia material frente al Qwen2.5-1.5B-Instruct oficial es el contenedor AGIX v3; el contenido del bloque 1 es identico al GGUF de origen. Llama 3.2 1B ofrece contexto mucho mayor (128.000) pero con una licencia comunitaria con restricciones; Gemma 2 2B tiene contexto menor (8.192) y terminos de uso propios.

## Limitaciones y advertencias

- Es un empaquetado, no un modelo nuevo: las capacidades, sesgos y errores son los de Qwen2.5-1.5B-Instruct Q4_K_M.
- El nombre del repositorio indica "1B" pero el checkpoint base es el de 1.5B; conviene no asumir el tamano por el nombre.
- Riesgo de alucinacion alto en tareas complejas de razonamiento o codigo por el tamano del modelo (1.5B) y la cuantizacion Q4_K_M, que introduce perdida adicional respecto al original en BF16.
- No hay datos sobre idiomas soportados en la ficha del repositorio; para aplicaciones multilingues conviene consultar la ficha del modelo base.
- La licencia Apache-2.0 es permisiva para uso comercial, pero el autor del repositorio no incluye avisos adicionales ni garantias de soporte; el repositorio no tiene descargas ni actividad que permitan inferir mantenimiento.
- El contenedor solo es consumible por la app Nexus Architect (que extrae el bloque 1 y lo pasa a llama.rn); otros runtimes no interpretan AGIX v3 directamente y requieren extraer el GGUF.
- El proceso de empaquetado no aporta mejoras de calidad: no hay modulos adicionales, datos de entrenamiento propios ni ajustes alineados con el nombre "Hybrid".
- Verificar el SHA-256 antes de desplegar, ya que el modelo se distribuye como artefacto unico y la integridad es la unica garantia documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yuri1921/Sovereign-Qwen2.5-1B-Hybrid-v3
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- GGUF oficial de origen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Magic del contenedor AGIX v3 y especificacion de bloques: descritos en la model card del repositorio (no se ha publicado un enlace externo a la especificacion en la informacion disponible)
- llama.rn (runtime de ejecucion on-device): no se ha incluido enlace en la informacion disponible
