# Swight5/Kimi-K3.1-Pro-NVFP4-2.8T-A104B-Opus-5.6-Behavior-Spec

## Resumen

Kimi-K3.1-Pro-NVFP4-2.8T-A104B-Opus-5.6-Behavior-Spec es una variante del checkpoint cuantizado `nvidia/Kimi-K3.1-Pro-NVFP4` publicada por el usuario Swight5, que incorpora un "system prompt" integrado en el codificador de chat. El modelo subyacente es un transformer multimodal de mezcla de expertos (MoE) con 2,8 billones de parametros totales y 104.000 millones activados, ventana de contexto de 1.048.576 tokens y entrada de texto e imagenes con salida de texto. Los pesos no han sido modificados: todos los ficheros `.safetensors` son identicos a los del repositorio original en el commit `3af0462972c9cc07e5ba6e0867b44f961ce95e9b`.

La aportacion del repositorio es `BEHAVIOR_SPEC.md`, una especificacion operativa de aproximadamente 6.800 tokens que el codificador `encoding_k3.py` inserta automaticamente como primer mensaje de sistema en cada conversacion. Segun el autor, el texto fue redactado por Claude Opus 5.6 a peticion del propietario del repositorio, pero no se trata de un modelo Claude ni incorpora pesos, prompts de Anthropic ni entrenamiento adicional alguno.

Su relevancia es acotada y experimental: demuestra un patron de empaquetado de instrucciones dentro de un checkpoint cuantizado de gran escala para despliegues con vLLM o SGLang, pero el propio autor advierte de que el modelo no ha sido evaluado con este prompt y que los resultados publicados por NVIDIA no deben asumirse validos en esta variante. El repositorio no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de mezcla de expertos (MoE), con capas de atencion KDA y MLA |
| Parametros totales | 2,8 T (recuento sin verificar por el autor del repositorio) |
| Parametros activos | 104 B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 en expertos MoE enrutados, MXFP8 en expertos compartidos y atencion KDA, BF16 en capas MLA; etiquetado global como `modelopt_mixed` y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | `other` / NVIDIA Open Model Agreement |
| Formato de pesos | safetensors (con codigo personalizado en Python) |

| Dato adicional | Valor |
|---|---|
| Modalidad de entrada y salida | Texto e imagenes de entrada, texto de salida (`image-text-to-text`) |
| Tamano del repositorio | 1.605,2 GB (checkpoint de aproximadamente 1,6 TB) |
| Hardware soportado | NVIDIA Blackwell, sobre Linux |
| Libreria | Model Optimizer (`trust_remote_code` obligatorio) |
| Modelo base | `nvidia/Kimi-K3.1-Pro-NVFP4` (relacion: cuantizado) |
| Prompt de sistema integrado | Aproximadamente 6.800 tokens (`BEHAVIOR_SPEC.md`) |
| Fecha de creacion | 2026-12-30 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer multimodal de mezcla de expertos descrito en la model card de NVIDIA como de 2,8 billones de parametros totales y 104.000 millones activados por token. La cuantizacion es mixta y selectiva: los expertos MoE enrutados se almacenan en NVFP4, los expertos compartidos y la atencion KDA en MXFP8, y las capas MLA (attention con latente multi-cabeza) permanecen en BF16. Esta combinacion reduce el peso del checkpoint hasta aproximadamente 1,6 TB manteniendo en precision alta las componentes mas sensibles. El pipeline declarado es `image-text-to-text`, lo que implica procesador de vision integrado en el repositorio, aunque su arquitectura concreta no se detalla.

No hay entrenamiento asociado a este repositorio: segun el autor, no se ha entrenado, afinado, destilado, fusionado ni recuantizado nada, y toda diferencia de comportamiento procede del prompt. La unica innovacion tecnica anadida es el mecanismo de inyeccion en el codificador de chat: si no hay mensaje de sistema inicial, la especificacion se inserta como tal; si existe uno, se coloca la especificacion, una linea `---` y despues las instrucciones del usuario; si el mensaje solo declara herramientas, la especificacion se antepone como mensaje separado; y si la especificacion ya esta presente, no se duplica. Los tokens especiales, los canales de razonamiento (etiquetas think), el manejo de imagenes y las llamadas a herramientas en formato XTML se renderizan exactamente igual que en el codificador original.

## Capacidades

- Generacion de texto y razonamiento de un solo turno y multi-turno con una ventana de 1.048.576 tokens.
- Procesamiento multimodal de imagen y texto combinados (`image-text-to-text`), devolviendo texto.
- Razonamiento explicito mediante canales de pensamiento, con parser dedicado `kimi_k3` en vLLM y SGLang.
- Llamada a herramientas y funciones: el autor documenta llamadas XTML y soporte de `--enable-auto-tool-choice` con `--tool-call-parser kimi_k3` en vLLM, y `--tool-call-parser kimi_k3` en SGLang.
- Flujos de agente multi-paso derivados del soporte de tool calling y de la especificacion de comportamiento incluida, orientada a razonamiento, programacion, uso de herramientas y escritura.
- Generacion de codigo, matematicas y tareas tecnicas segun la especificacion operativa integrada, aunque sin evaluacion publicada que lo cuantifique.
- Desactivable por llamada: `apply_chat_template(..., behavior_spec=False)` reproduce la salida del codificador original; los servidores que reenvian `chat_template_kwargs` permiten al cliente enviar `behavior_spec: false`.
- Procesamiento de audio, reconocimiento de voz o generacion de imagen: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones de multiples turnos con un historial de hasta 1.048.576 tokens, de modo que un hilo largo, un historial de tickets y documentos adjuntos caben en una unica llamada sin truncado ni troceado previo.
- Agentes autonomos con herramientas: el soporte de llamadas XTML y los parsers `kimi_k3` de vLLM y SGLang permiten construir agentes que encadenan busquedas, ejecucion de comandos y consultas a APIs en varios pasos dentro de un bucle de razonamiento.
- Revision de codigo y generacion en entornos CI/CD: con 104.000 millones de parametros activos y contexto de un millon de tokens puede recibir un repositorio completo o un conjunto de parches y proponer cambios, integrándose como servicio tras vLLM con `--max-model-len 1048576`.
- Analisis de documentos tecnicos con imagenes: el pipeline `image-text-to-text` permite pasar capturas de diagramas, planos, graficos o tablas escaneadas junto a preguntas de texto, util en ingenieria y auditoria documental.
- Investigacion sobre prompts de sistema a gran escala: el repositorio sirve como banco de pruebas de un prompt fijo de 6.800 tokens, con lineas base limpia mediante `behavior_spec=False`, para medir el efecto de la especificacion en tareas comparables.
- Despliegue con caches de prefijo: al ser un texto constante de unos 6.800 tokens, los servidores con prefix caching evitan recomputarlo y amortizan el coste adicional de entrada en cargas concurrentes.
- Asistentes de razonamiento largo: tareas como sintesis de literatura, analisis de expedientes o planificacion multi-etapa que requieren mantener coherencia a lo largo de cientos de miles de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el repositorio no ha sido evaluado, que ningun modelo se ejecuto para producirlo y que los resultados publicados por NVIDIA se midieron sin este prompt y no deben suponerse aplicables a esta variante.

## Requisitos de hardware

- VRAM estimada: el propio autor advierte de que no se debe inferir tamano de pesos ni VRAM a partir del recuento de parametros sin verificar. Como dato objetivo, el repositorio ocupa 1.605,2 GB y el checkpoint se describe como de aproximadamente 1,6 TB, por lo que la carga completa exige memoria agregada de ese orden y reparto multivector.
- GPU recomendadas: NVIDIA Blackwell, sobre Linux, segun la model card de NVIDIA. No se especifican modelos concretos en la informacion disponible.
- Compatibilidad con GPU de consumo: no disponible. La cuantizacion NVFP4 y el soporte declarado exclusivamente en Blackwell hacen inviable asumir ejecucion en RTX 4090 o similares sin confirmacion del fabricante.
- Despliegue: vLLM (`--tensor-parallel-size 8 --max-model-len 1048576 --max-num-seqs 256 --load-format fastsafetensors --trust-remote-code --reasoning-parser kimi_k3 --enable-auto-tool-choice --tool-call-parser kimi_k3`, con `VLLM_USE_RUST_FRONTEND=0` obligatorio para que se aplique la especificacion) y SGLang (`--tp 8 --trust-remote-code --max-running-requests 256 --reasoning-parser kimi_k3 --tool-call-parser kimi_k3`). Transformers con `AutoTokenizer` y `trust_remote_code=True` funciona para inspeccionar la plantilla de chat.
- Nota critica de despliegue: el frontend Rust de vLLM tiene su propio renderizador de Kimi K3 y nunca invoca el codificador de este repositorio, por lo que la especificacion se omitiria sin aviso; algunas versiones recientes lo seleccionan automaticamente. Comprobacion: enviar un mensaje de una palabra sin system prompt y leer `usage.prompt_tokens`; si esta por debajo de unos 200 tokens, el codificador no esta activo.
- Latencia y throughput: no disponibles. El autor señala que ni vLLM ni SGLang se ejecutaron con este repositorio y que las notas de servidor proceden de leer su codigo fuente en diciembre de 2026.
- Coste adicional de prompt: unos 6.800 tokens de entrada por conversacion, amortiguables con prefix caching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Evaluacion | Disponibilidad |
|---|---|---|---|---|---|
| Swight5/Kimi-K3.1-Pro-NVFP4-2.8T-A104B-Opus-5.6-Behavior-Spec | 2,8 T totales / 104 B activos | 1.048.576 tokens | NVIDIA Open Model Agreement (`other`) | No evaluado; prompt adicional de unos 6.800 tokens | Repositorio HF, 0 descargas, 0 likes; requiere `trust_remote_code` |
| nvidia/Kimi-K3.1-Pro-NVFP4 | 2,8 T totales / 104 B activos | 1.048.576 tokens | NVIDIA Open Model Agreement | Con resultados publicados por NVIDIA | Repositorio HF de NVIDIA; pesos identicos a este |
| moonshotai/Kimi-K3.1-Pro | no disponible en la informacion proporcionada | 1.048.576 tokens (segun la model card de NVIDIA) | no disponible | Resultados publicados por Moonshot AI | Repositorio HF de Moonshot AI |

La comparativa se limita a las tres referencias presentes en la ficha: este repositorio es funcionalmente equivalente a `nvidia/Kimi-K3.1-Pro-NVFP4` salvo por el prompt integrado, y `moonshotai/Kimi-K3.1-Pro` es el modelo original del que deriva la version cuantizada por NVIDIA. No se dispone de datos para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El nombre incluye "Opus-5.6" pero no es un modelo Claude: el autor aclara que Claude Opus 5.6 solo redacto el texto de la especificacion, que no se anaden pesos de Claude ni prompts de Anthropic y que no debe esperarse un rendimiento tipo Claude.
- No existe evaluacion alguna del modelo con este prompt; cualquier cifra de NVIDIA no es trasladable a esta variante.
- La especificacion anade unos 6.800 tokens de entrada a cada conversacion, con impacto directo en coste y latencia si el servidor no aplica prefix caching.
- La especificacion no es un control de seguridad: los clientes API pueden desactivarla reenviando `behavior_spec: false` en `chat_template_kwargs`, y `apply_chat_template(..., behavior_spec=False)` la omite directamente.
- Riesgo silencioso de no aplicacion: si el servidor usa el frontend Rust de vLLM u otro renderizador propio de Kimi K3, el codificador de este repositorio no se invoca y el prompt se pierde sin advertencia. Conviene verificar `usage.prompt_tokens`.
- Edicion del prompt: hay que modificar simultaneamente `BEHAVIOR_SPEC.md` y `behavior_spec.py`, porque Transformers copia solo ficheros `.py` a su cache de codigo remoto y el codificador lee `behavior_spec.py` en ese contexto.
- Licencia: se rige por la NVIDIA Open Model Agreement, no por una licencia open source estandar; es necesario revisar sus terminos antes de cualquier uso comercial o redistribucion. La model card original queda sustituida por la del repositorio, que remite a la de NVIDIA para evaluacion, datos de calibracion, limitaciones y consideraciones eticas.
- Sin datos de sesgos, idiomas soportados ni evaluaciones de alucinacion en la informacion disponible.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio en el entorno de inferencia.
- El recuento de parametros no esta verificado por el autor del repositorio y no debe usarse para estimar VRAM.
- Hardware restringido: soporte declarado solo en NVIDIA Blackwell sobre Linux.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Swight5/Kimi-K3.1-Pro-NVFP4-2.8T-A104B-Opus-5.6-Behavior-Spec
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Kimi-K3.1-Pro-NVFP4
- Modelo original de Moonshot AI: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Ficheros citados en la model card: `BEHAVIOR_SPEC.md`, `SYSTEM_PROMPT.txt`, `behavior_spec.py`, `encoding_k3.py`, `tokenization_kimi.py`
- Commit de referencia de los pesos: `3af0462972c9cc07e5ba6e0867b44f961ce95e9b`
