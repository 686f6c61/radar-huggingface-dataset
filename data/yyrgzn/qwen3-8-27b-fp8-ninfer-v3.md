# yyrgzn/Qwen3.8-27B-FP8-NInfer-v3

## Resumen
Qwen3.8-27B-FP8-NInfer-v3 es un artefacto de pesos empaquetados en formato nativo de NInfer (fichero `Qwen3.8-27B-FP8-v3-full.ninfer`, 28,20 GiB) derivado del checkpoint oficial cuantizado `Qwen/Qwen3.8-27B-FP8`, a su vez construido sobre `Qwen/Qwen3.8-27B`. Lo publica el usuario `yyrgzn` y no es un modelo nuevo: es una reconversión de formato y de esquema de escalado para que el motor de inferencia NInfer pueda ejecutar el modelo sin descomprimir a BF16 en cada paso. El resultado es un único artefacto que integra las torres de texto, visión, MTP y DFlash2 más los recursos de frontend.

El interés es de ingeniería de despliegue: el checkpoint original almacena las proyecciones lineales en E4M3 con una rejilla de escalas BF16 `weight_scale_inv` por bloque de 128×128, mientras que NInfer trabaja con almacenamiento por fila (una escala BF16 por fila de salida, `fp8_row_maxabs`). El autor documenta que la conversión entre ambos esquemas alcanza el límite de precisión del formato (L2 relativa global del 2,6 %, sin NaN) y que todas las proyecciones grandes de texto quedan en el banco FP8, de modo que prefill y decodificación usan las rutas de tensor cores con activaciones FP8 en lugar de dequantizar a BF16.

Es relevante ahora porque el artefacto incluye las rutas FP8 A8 para arquitecturas sm_89 (RTX 4090), que aterrizaron en NInfer en diciembre de 2026, y porque el propio autor reporta medidas sobre un RTX 4090 de 48 GB con peticiones de 115-117K tokens: prefill medio de 2,48k tokens por segundo con la ruta activada. El repositorio acumula 106 descargas y 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM` (declarada en el artefacto); multimodal texto-imagen con torre de visión, MTP y DFlash2 |
| Parametros totales | no disponible (el nombre del modelo indica 27B; la model card no publica el desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como dato oficial; la model card reporta pruebas con peticiones de 115-117K tokens |
| Tipos de cuantizacion | FP8 E4M3 por fila con escala BF16 (258 tensores: embeddings, head y proyecciones de texto); Q8 group-32 en FP16 para MTP (28 tensores); Q4/Q5/Q6 group-64 en FP16 para DFlash2 (55/54/1 tensores); BF16 completo para visión, gating GDN `a`/`b` y control (627 tensores); FP32/INT32 (96/1 tensores) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 (contenedor propio, no Transformers, no safetensors, no GGUF); texto FP8 E4M3 con escala por fila |
| Pipeline | image-text-to-text |
| Tamano del artefacto | 30.275.067.136 bytes (28,20 GiB) |
| SHA-256 | `437d1d1aaeb16e20c252fa194471e6d869edab68d04d78198c9b2cf146d31c43` |
| Objetos almacenados | 1.126 (1.120 tensores y 6 recursos) |
| Version de contenedor | 3 |
| Id de artefacto | `66ef2afa4acd42cfb55dfea28daadb96` |
| Nombre publico | `qwen3.8-27b-fp8` |
| Plantilla de chat | `qwen3_8.jinja` (sobreescribible con `--chat-template FILE`); por defecto thinking activado, effort `xhigh`, razonamiento de turno cerrado retenido |

## Arquitectura y entrenamiento
El artefacto no documenta el entrenamiento del modelo base; hereda la arquitectura `Qwen3_5ForCausalLM` del checkpoint `Qwen/Qwen3.8-27B` y del cuantizado `Qwen/Qwen3.8-27B-FP8`. Lo que sí describe la model card es la cirugía de formato y precisión aplicada. El lector `compressed-tensors` de NInfer amplía su firma para resolver matrices `F8_E4M3` acompañadas de un `weight_scale_inv` por bloque de 128×128, con la rejilla tomada de `quantization_config.weight_block_size` o derivada por divisibilidad. Cada código E4M3 se decodifica en FP32, donde mantisa E4M3 por escala BF16 se representa sin redondeo, y se recodifica con una única escala BF16 por fila de salida. La decodificación se verificó bit a bit contra un oráculo independiente (tabla E4M3 × rejilla BF16) sobre tensores reales como el gate/up del MLP, `q_proj` de atención completa y `o_proj` de MTP, incluidas filas que cruzan fronteras de bloque.

La selección de operadores es deliberada mediante el override `qwfp8ovr.py`: solo intercepta el embedding de tokens, la output head y las proyecciones estándar de atención y MLP de texto. Las proyecciones de gating `a`/`b` del bloque GDN se mantienen en BF16 directo por no ser adecuadas para FP8 por fila, y visión, MTP y DFlash2 caen en la receta base con selección groupwise Q4-Q8. La torre de visión procede del propio tower visual BF16 completo del checkpoint; los pesos de visión y los especulativos solo se cargan si se seleccionan al arrancar. Los objetos descomprimidos (gate/up del MLP, q/k/gate/v de atención con selección por cabeza intercalada, filas de embedding) cumplen el límite teórico de medio ulp de la escala por fila, con L2 relativa global de ~2,6 % (2,62-2,65 % en las familias de proyección muestreadas), atribuible al ruido inherente de E4M3 con distinta granularidad de escala; `a_projection` del GDN es BF16 bit a bit y el artefacto no contiene NaN. La model card oficial del checkpoint FP8 por bloques reporta un rendimiento casi idéntico al original en BF16.

## Capacidades
- Generación de texto conversacional multi-turno con pipeline `image-text-to-text`.
- Entrada multimodal de imagen y texto (torre de visión BF16 completa incluida en el artefacto).
- Modo de razonamiento activado por defecto con nivel de esfuerzo `xhigh` y retención del razonamiento de turnos cerrados, según la plantilla `qwen3_8.jinja`.
- Decodificación especulativa mediante las cabezas MTP (Q8 group-32) y DFlash2 (Q4/Q5/Q6 group-64), cargables de forma opcional al inicio.
- Ejecución de atención con `--kv-dtype fp8` para mantener las matrices KV en el mismo tipo que los pesos.
- Rutas de tensor cores FP8 con activaciones A8 en sm_89 mediante compilación con `-DCMAKE_CUDA_ARCHITECTURES=89` y `-DNINFER_SM89_FP8=ON` (desactivado por defecto) y arranque con `--ada-fp8`.
- Tool calling, uso como agente, matemáticas y capacidades multilingües: no disponibles como datos explícitos en la información proporcionada.

## Casos de uso
- Atención al cliente automatizada: el modelo puede sostener conversaciones multi-turno con historial largo; el autor reporta pruebas con peticiones de 115-117K tokens en un RTX 4090 de 48 GB, lo que permite arrastrar contexto de cliente extenso sin truncar.
- Asistentes sobre documentación con imágenes: al ser un artefacto `image-text-to-text` con torre visual BF16 completa, sirve para extraer datos de capturas, diagramas o informes escaneados dentro de un flujo de pregunta-respuesta.
- Razonamiento complejo por lotes en servidor propio: la plantilla fija thinking on con effort `xhigh`, adecuado para tareas de análisis donde interesa conservar el razonamiento de turnos cerrados como contexto.
- Despliegue en estación de trabajo con RTX 4090: el artefacto está optimizado para sm_89 con la ruta FP8 A8 activada por `--ada-fp8`; con 28,20 GiB de pesos cabe en tarjetas de 32 GB o más sin dequantizar durante la ejecución.
- Servicio de prefill largo: con peticiones de decenas o cientos de miles de tokens, la ruta FP8 evita convertir a BF16 en cada paso; el autor mide 2,48k tokens/s de prefill medio en RTX 4090 de 48 GB con prompts de 115-117K.
- Aprovechamiento de decodificación especulativa: al cargar MTP y DFlash2 al arranque se puede reducir la latencia de decodificación en tareas de generación larga, como resúmenes extensos o generación de informes.
- Validación de integridad en pipelines de despliegue: el SHA-256 publicado permite comprobar el artefacto en un paso de CI antes de servirlo con NInfer, evitando pesos corruptos en producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única medida de rendimiento aportada es de inferencia en hardware concreto: en un RTX 4090 de 48 GB, con la ruta FP8 A8 activada y prompts de 115-117K tokens (issue #794 del repositorio `iamwavecut/ninfer-all`), el prefill promedio alcanza 2,48k tokens/s. No se detallan cifras de decodificación ni resultados de MMLU, HumanEval, GSM8K u otras pruebas.

La model card aporta además métricas de fidelidad de la conversión: L2 relativa global de ~2,6 % (2,62-2,65 % en las familias muestreadas), coincidencia dentro del medio ulp de la escala por fila en cada fila analizada y ausencia de NaN en el artefacto.

## Requisitos de hardware
- VRAM estimada para inferencia: el artefacto ocupa 28,20 GiB en disco; con la caché KV en FP8 (`--kv-dtype fp8`) el margen mínimo práctico apunta a tarjetas de 32 GB, y el autor mide sobre un RTX 4090 de 48 GB.
- GPU recomendadas por el autor: RTX 4090 y RTX Pro 6000 (etiquetas `rtx-4090` y `rtx-pro-6000` del repositorio).
- Cabe en GPU consumer: sí, en RTX 4090; para aprovechar las unidades FP8 A8 en sm_89 hay que compilar con `-DCMAKE_CUDA_ARCHITECTURES=89` y `-DNINFER_SM89_FP8=ON` (opción desactivada por defecto; una build sm_89 estándar es solo A16) y arrancar con `--ada-fp8`.
- Opciones de despliegue: exclusivamente el motor NInfer v3; el artefacto no es un checkpoint de Transformers, ni safetensors, ni GGUF, por lo que no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin reconversión desde el checkpoint oficial.
- Latencia y throughput estimados: prefill medio de 2,48k tokens/s en RTX 4090 48 GB con prompts de 115-117K tokens; sin datos de decodificación.
- Selección de pesos al arranque: visión y especulativos (MTP, DFlash2) solo se cargan si se eligen, lo que reduce el consumo cuando no se usan.

## Comparativa con modelos similares

| Modelo | Formato / cuantizacion | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yyrgzn/Qwen3.8-27B-FP8-NInfer-v3 | Artefacto NInfer v3, FP8 E4M3 por fila, Q4-Q8 groupwise, BF16 en visión y gating GDN | 28,20 GiB | No disponible | Apache 2.0 | Hugging Face, solo motor NInfer |
| Qwen/Qwen3.8-27B-FP8 | Checkpoint oficial con FP8 E4M3 por bloques de 128×128 (compressed-tensors) | no disponible | no disponible | Apache 2.0 | Hugging Face; consume con puntuaciones distribuidas/pesadas |
| Qwen/Qwen3.8-27B | BF16 original | no disponible | no disponible | Apache 2.0 | Hugging Face; motor estándar (Transformers y otros) |

Las diferencias clave frente al checkpoint oficial FP8 son el esquema de escalado (por fila en lugar de por bloque de 128×128), el empaquetado en un contenedor único con visión, MTP, DFlash2 y recursos de frontend, y la orientación específica a las rutas FP8 A8 de NInfer en sm_89. No hay datos comparativos de rendimiento entre el artefacto NInfer y el checkpoint oficial más allá de la afirmación de la model card oficial de que el FP8 por bloques rinde de forma casi idéntica al BF16.

## Limitaciones y advertencias
- No es un checkpoint portable: solo lo carga NInfer v3. Ni Transformers, ni safetensors, ni GGUF, ni vLLM, llama.cpp, Ollama o TGI lo consumen directamente.
- La ruta rápida FP8 A8 en sm_89 está desactivada por defecto en las builds de NInfer; sin `-DNINFER_SM89_FP8=ON` y `--ada-fp8` se ejecuta en modo A16 más lento.
- Requiere una build reciente del motor: las unidades sm_89 FP8 A8 aterrizaron en diciembre de 2026 según el autor.
- Las proyecciones de gating `a`/`b` del bloque GDN no pueden ir en FP8 por fila y quedan en BF16 directo; cualquier despliegue que asuma FP8 en toda la red debe revisar esa excepción.
- La cuantización introduce ruido inherente de E4M3: L2 relativa global de ~2,6 % frente a la decodificación fuente, aunque el autor verifica que es el límite matemático del formato.
- El artefacto está creado el 2026-10-01 y actualizado el 2026-12-24, con 106 descargas y 1 like; el ecosistema de usuarios que lo han validado es muy pequeño.
- No se publican idiomas soportados, número de parámetros desglosado, longitud de contexto oficial ni resultados de benchmarks; toda evaluación de calidad tendría que hacerse por cuenta propia.
- Sesgos conocidos, riesgo de alucinación y restricciones adicionales de licencia: no disponibles en la información proporcionada (la licencia es Apache 2.0, sin cláusulas adicionales descritas).
- La verificación de integridad del fichero está documentada con SHA-256; conviene ejecutarla antes de servir el artefacto, dado que es un único fichero de 28,20 GiB sin distribución estándar.

## Enlaces
- Hugging Face: https://huggingface.co/yyrgzn/Qwen3.8-27B-FP8-NInfer-v3
- Modelo base BF16: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint oficial FP8: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Plantilla de chat `qwen3_8.jinja`: https://github.com/Neroued/ninfer/blob/98dada0e03cb073fd07f905400b5904bc6e82759/tools/chat_templates/qwen3_8.jinja
- Issue con las medidas de prefill en RTX 4090: https://github.com/iamwavecut/ninfer-all/issues/794#issuecomment-7676797054
