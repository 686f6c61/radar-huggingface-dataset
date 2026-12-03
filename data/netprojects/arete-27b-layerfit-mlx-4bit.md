# netprojects/Arete-27B-LayerFit-MLX-4bit

## Resumen

Arete-27B-LayerFit-MLX-4bit es una cuantizacion de 4 bits del modelo NousResearch/Arete-27B (un fine-tune de Qwen3.8-27B) publicada por NetProjects y optimizada especificamente para Apple Silicon mediante la tecnica propietaria LayerFit. El modelo conserva la torre de vision en bf16 y empaqueta la cabeza de prediccion multi-token (MTP) de Qwen3.8-27B en 8 bits, lo que permite decodificacion especulativa con el propio modelo como draft. Ocupa 16,5 GB en disco y esta pensado para Macs de 32 GB de memoria unificada.

El problema que resuelve es el de ejecutar un modelo multimodal de aproximadamente 28.200 millones de parametros en hardware de consumo Apple sin degradar en exceso la calidad respecto al original en bf16. LayerFit aplica una busqueda por capa que asigna mas bits a las partes del modelo mas sensibles a la cuantizacion (MLP, atencion, atencion lineal, embeddings y cabeza de salida) manteniendo el mismo presupuesto de tamano. Segun el autor, esto eleva la coincidencia top-1 con bf16 del 92,5% al 93,7% y reduce el error KL un 32% frente a una cuantizacion estandar de 4 bits.

Es relevante ahora porque el ecosistema MLX permite cargar el modelo con mlx-lm, mlx-vlm y LM Studio sin conversiones adicionales, lo que facilita el despliegue local de un modelo multimodal con capacidades de razonamiento, codigo y tool calling en equipos de sobremesa y portatiles Apple. La licencia Apache-2.0 y el formato safetensors estandar simplifican su integracion en flujos de trabajo existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.8-27B) con atencion lineal y cabeza de prediccion multi-token (MTP); pesos en MLX |
| Parametros totales | 28.206.101.232 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits mixto por capa (LayerFit); torre de vision en bf16; cabeza MTP en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 16,5 GB |

## Arquitectura y entrenamiento

El modelo base NousResearch/Arete-27B es un fine-tune de Qwen3.8-27B, por lo que hereda la arquitectura de este ultimo: un transformer con atencion lineal en parte de sus bloques y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa. La model card no detalla la composicion del dataset de entrenamiento del modelo base, el numero de tokens utilizados ni si se aplicaron fases de RLHF o DPO; esa informacion corresponde a la card de NousResearch/Arete-27B, no incluida en la informacion disponible.

La innovacion principal de esta publicacion es LayerFit, un procedimiento de cuantizacion que mide la sensibilidad de cada componente (MLP, atencion, bloques de atencion lineal, embeddings y cabeza de salida) a la reduccion de bits y distribuye el presupuesto de cuantizacion de forma no uniforme. El autor indica que la receta de bits se calculo sobre el modelo base Qwen3.8-27B y se revalido sobre Arete-27B; el detalle exacto esta en el archivo `layerfit-recipe.json` del repositorio. La torre de vision se mantiene en bf16 para preservar la calidad de entrada de imagen, y la cabeza MTP se cuantiza a 8 bits para habilitar decodificacion especulativa con el propio modelo como draft.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento (thinking mode) activable o desactivable; el autor reporta 2/2 pruebas superadas en modo thinking.
- Generacion de codigo; el autor reporta 3/3 pruebas de codigo superadas.
- Matematicas: 47/50 en GSM8K-50 con thinking desactivado.
- Entrada de imagen (image-text-to-text); el autor reporta prueba de entrada de imagen superada.
- Tool calling / function calling; el autor reporta prueba de tool call superada.
- Decodificacion especulativa mediante la cabeza MTP incluida en el build.
- Capacidades multilingues: no disponible el detalle de idiomas soportados.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede generar y revisar codigo en el propio equipo sin conexion, aprovechando el soporte de tool calling para integrarse con editores o terminales, y la cabeza MTP para acelerar la decodificacion en tareas de autocompletado.
- Atencion al cliente automatizada: al ser un modelo conversacional con soporte de tool calling, puede gestionar dialogos multi-turno e invocar APIs de consulta de pedidos o estado de cuenta, ejecutandose en local para evitar enviar datos sensibles a la nube.
- Analisis de documentos e imagenes: la torre de vision en bf16 permite describir fotos, capturas o diagramas y extraer informacion estructurada, util para clasificacion de recibos o revision de interfaces.
- Razonamiento matematico asistido: con el modo thinking activado, sirve para resolver problemas paso a paso en entornos educativos o de validacion de calculos, con la opcion de desactivar el razonamiento para respuestas rapidas.
- Automatizacion de tareas con agentes: la combinacion de tool calling y decodificacion especulativa permite construir agentes multi-paso que consultan herramientas locales en un Mac de 32 GB.
- Prototipado e investigacion en Apple Silicon: investigadores pueden evaluar el comportamiento de un modelo de 28B multimodal cuantizado a 4 bits sin infraestructura GPU dedicada, comparando variantes de 2, 2.5, 3, 4, 6 y 8 bits publicadas por el mismo autor.
- Generacion de codigo en pipelines de CI/CD: el modelo puede integrarse como paso de revision estatica o generacion de tests en flujos locales, aunque su orientacion a Apple Silicon limita su uso en servidores Linux sin MLX.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no verificados de forma independiente):

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 47/50 |
| Coding | 3/3 |
| Tool call | pass |
| Thinking | 2/2 |
| Image input | pass |

Comparativa de cuantizacion (harness del autor, solo pesos de lenguaje, frente a su build bf16 de NousResearch/Arete-27B):

| Variante | Coincidencia top-1 con bf16 | Error KL |
|---|---|---|
| 4-bit estandar | 92,5% | 0,0277 |
| LayerFit 4-bit | 93,7% | 0,0189 (32% menor) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval u otros benchmarks estandar del modelo base.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,5 GB en disco; el autor recomienda un Mac de 32 GB para dejar margen a macOS y prompts largos (la descarga ocupa como maximo en torno al 60% de la memoria).
- GPU recomendadas: Apple Silicon con 32 GB de memoria unificada (M-series Pro/Max). Para 16 GB existe el build de 2 bits (9,3 GB, solo texto) y el de 2,5 bits (11,5 GB); para 24 GB el de 3 bits (13,1 GB); para 48 GB o mas los builds de 6 y 8 bits.
- Cabe en GPU de consumo: si, en Macs Apple Silicon; no esta pensado para GPUs NVIDIA.
- Opciones de despliegue: mlx-lm (texto), mlx-vlm (imagen), LM Studio, y decodificacion especulativa con `--draft-model` y `--draft-kind mtp`.
- Ajuste opcional de memoria: `sudo sysctl iogpu.wired_limit_mb=12800` para permitir que la GPU use mas memoria (hasta reiniciar).
- Latencia y throughput: no disponibles de forma numerica; el autor indica que la cabeza MTP acelera la decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-LayerFit-MLX-4bit | 28,2B | no disponible | MLX safetensors 4-bit | Apache-2.0 | Hugging Face, 50 descargas |
| NousResearch/Arete-27B (base) | 28,2B aprox. | no disponible | safetensors bf16 | Apache-2.0 | Hugging Face |
| Arete-27B-MTP-MLX-6bit / 8bit (mismo autor) | 28,2B aprox. | no disponible | MLX safetensors 6/8-bit | Apache-2.0 | Hugging Face |
| Arete-27B-LayerFit-MLX-3bit (mismo autor) | 28,2B aprox. | no disponible | MLX safetensors 3-bit | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con modelos de otros fabricantes de tamano similar.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de calidad respecto a bf16: el propio autor reporta un 93,7% de coincidencia top-1, no el 100%.
- Los benchmarks publicados (GSM8K-50, coding 3/3, tool call, thinking, imagen) son pruebas reducidas del autor y no sustituyen a evaluaciones estandar independientes.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible; al ser un fine-tune de Qwen3.8-27B, hereda los del modelo base, no documentados aqui.
- La longitud de contexto no se especifica en la model card.
- El modelo esta empaquetado en formato MLX y orientado a Apple Silicon; no es directamente utilizable en GPUs NVIDIA ni en servidores x86 sin conversion.
- El build de 4 bits requiere 32 GB de memoria unificada; en Macs de 16 GB solo cabe el build de 2 bits (solo texto) o el de 2,5 bits en modo stretch.
- Licencia Apache-2.0 permite uso comercial, pero LayerFit es una marca registrada de NetProjects y el autor no esta afiliado al publicador de NousResearch/Arete-27B; conviene revisar LICENSE y NOTICE del repositorio.
- El modelo tiene muy poca traccion (50 descargas, 0 likes) y fue creado en noviembre de 2026, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Build de 2 bits: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-2bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-2.5bit
- Build de 3 bits: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-3bit
- Build de 6 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-8bit
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
