# yes999zc/pointer-slot-decoding-0.3b-mcp-mlx-4bit

## Resumen

Pointer-Slot Decoding (PSD) 0.3B MCP MLX 4-bit es un paquete de referencia en formato MLX para Apple Silicon que demuestra la arquitectura Pointer-Slot Decoding aplicada a espacios de acciones discretos: APIs de herramientas/MCP, controles GUI de escritorio, dispositivos de domotica o habilidades roboticas. Lo publica el usuario yes999zc como cuantizacion MLX de 4 bits del checkpoint `Bask2021/pointer-slot-decoding-0.3b-mcp`, construido a su vez sobre el backbone `taobao-mnn/MNN-Pocket-0.3B` de arquitectura Qwen3 y licencia Apache-2.0.

La propuesta tecnica consiste en emparejar un backbone causal 1D estandar con un puntero y una cabeza de enrutamiento externas en FP32 (2,04 MB, 509.984 parametros) que indexan directamente sobre un catalogo discreto de acciones, de modo que el modelo selecciona herramientas y rellena parametros en lugar de generarlos libremente. El paquete pesa 0,2 GB en total para un repositorio de 169,15 MiB de pesos principales, con 4,502 bits efectivos por peso (3,55 veces menos que el backbone BF16 de 578 MiB), y permite inferencia sin PyTorch en Metal.

Es relevante porque ilustra un patron alternativo de despliegue de agentes en el borde: enrutamiento de un solo token con salida temprana (0-token early exit) y garantia estructural de 0,00 % de alucinacion fuera de catalogo, que sin embargo exige un runner especifico y una adaptacion por dominio mediante LoRA. No es un router conversacional generalista: su ajuste se limito a 2.400 consultas sinteticas en ingles con plantillas fijas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen3 (backbone 1D) + puntero y cabeza dual externa FP32 (Pointer-Slot Decoding) |
| Parametros totales | Backbone de aproximadamente 0,3B (no disponible cifra exacta) + 509.984 parametros en cabezas externas FP32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Solo 4 bits con formato `mlx` empaquetado (`bits=4`, `group_size=64`, `mode="affine"`, 4,502 bits efectivos por peso, 197 tensores `uint32` empaquetados) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors MLX (`model.safetensors`, 162,60 MiB / 170,50 MB) + `dual_heads.safetensors` FP32 sin cuantizar (1,95 MiB / 2,04 MB) + `heads_meta.json` |
| Tamano del repositorio | 0,2 GB |
| Libreria | MLX (Apple Silicon, Metal) |
| Base del modelo | `Bask2021/pointer-slot-decoding-0.3b-mcp` (checkpoint `psd_w4a16`, PTQ-floor), construido sobre `taobao-mnn/MNN-Pocket-0.3B` |

## Arquitectura y entrenamiento

El diseño PSD es agnostico al dominio y de KV unico: se parte de un backbone causal unidimensional convencional (Qwen3 en este paquete) y se acoplan una cabeza de puntero y una cabeza dual en FP32 externa de 2,04 MB que operan sobre una ranura de catalogo discreta. En la inferencia, la cabeza de etapa 1 resuelve el enrutamiento con salida temprana de 0 tokens, por lo que la mayor parte de la computacion de generacion no se ejecuta cuando la consulta se resuelve por puntero. La cuantizacion W4A16 del backbone se ofrece en dos niveles: el paquete es un "PTQ-floor", es decir, la linea base de cuantizacion tras entrenamiento, y el autor documenta una receta posterior de QAT Stage-3C con calibracion y politica de seleccion ajustadas en validacion (`heads_meta.json`).

Los datos de entrenamiento de este checkpoint MCP concretos son 2.400 consultas sinteticas en ingles con plantillas: 3 plantillas fijas por particion de tipo `server + op + k=v`, argumentos primitivos planos, sin corpus conversacionales abiertos ni chino. El catalogo de la demo tiene `K=32` entradas. La adaptacion a dominios verticales se plantea mediante la receta Stage 3A/3B del proyecto: LoRA de un solo adaptador con `r=32` y `alpha=64` sobre `q/k/v/o/gate/up/down`, junto con las cabezas FP32 de etapa 1 sin congelar, entrenado con datos del dominio vertical, borrados contrafactuales y mezcla dinamica del catalogo. El autor reporta que en la ablacion A3 (A100), congelar las cabezas durante el QAT cuesta 9,83 puntos porcentuales frente a QAT completo, y que entrenar solo las cabezas con el backbone congelado sirve para sondas rapidas pero no para cambio de idioma o conversacional.

## Capacidades

- Enrutamiento y ejecucion de acciones discretas sobre un catalogo de herramientas/MCP (`K=32` en la demo), incluyendo ejecucion de una herramienta y ejecucion paralela de dos herramientas.
- Salida temprana de 0 tokens mediante la cabeza de etapa 1, con abstencion contrafactual de 0 tokens cuando la consulta no corresponde a ninguna accion del catalogo.
- Garantia estructural de 0,00 % de alucinacion fuera de catalogo: el puntero solo puede indexar candidatos presentes en el catalogo suministrado.
- Cobertura medida en distribucion `benchmark #1` (control de domotica): 98,33 % / 98,4 % en 4 bits MLX empaquetado tras adaptacion por dominio.
- Top-1 de puntero sin compuerta del 66,3 % frente al 42,1 % aleatorio en BFCL v3 live (`n=2.190`, `media K=2,93`, `TEST n=1.122`).
- Capacidad conversacional generica, razonamiento abierto, matematicas, codigo libre y multimodal: no documentada para este checkpoint; es un clasificador/decodificador de acciones sobre catalogo.
- Soporte multilingue: solo ingles. No se ha entrenado con corpus en castellano ni chino.

## Casos de uso

- Enrutamiento de llamadas a herramientas MCP en agentes de escritorio: el modelo selecciona `server + op` y rellena argumentos clave-valor sobre un catalogo cerrado, con abstencion explicita cuando la peticion no encaja, lo que evita invocar herramientas inexistentes.
- Automatizacion de operaciones en la nube desde el portatil: la demo incluida resuelve peticiones como `gcs -> presign url [bucket=..., key=...]` de forma local y offline en un Mac con GPU Metal, sin enviar peticiones a un servicio externo.
- Control de domotica y dispositivos del hogar: es el escenario de referencia del autor (benchmark #1), donde la adaptacion con LoRA y cabezas sin congelar alcanza 98,33 % / 98,4 % de acierto en 4 bits; adecuado para un asistente local con catalogo fijo de dispositivos y comandos.
- Robots y automatizacion de GUI: el mismo esquema de puntero y ranura es agnostico al dominio y puede reentrenarse para indices de controles de escritorio o habilidades roboticas discretas, sustituyendo el catalogo por la lista de acciones disponibles.
- Filtro previo a un LLM mayor en pipelines de agentes: dado que la cabeza de etapa 1 puede resolver con 0 tokens generados, sirve como primera etapa de enrutamiento barata que solo invoca al modelo grande cuando la accion no esta en catalogo o la consulta es abierta.
- Evaluacion y banco de pruebas de decodificacion de punteros: el paquete es una referencia reproducible de 169 MiB en 4 bits con resultados de BFCL v3 y ablaciones documentadas, util para investigar cuantizacion W4A16 de cabezas externas y politicas de compuerta.
- Despliegue en el borde con presupuesto minimo: el paquete cabe en el repositorio de 0,2 GB y solo requiere `mlx`, `mlx-lm`, `safetensors` y `numpy`, lo que lo hace viable en Macs de 8 GB de memoria unificada para tareas de clasificacion de acciones.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Contexto |
|---|---|---|
| Domotica, benchmark #1 del autor | 98,33 % / 98,4 % | Tras adaptacion por dominio (LoRA + cabezas sin congelar), 4 bits MLX empaquetado |
| BFCL v3 live, top-1 de puntero sin compuerta | 66,3 % | `n=2.190`, `media K=2,93`, `TEST n=1.122`; aleatorio 42,1 % |
| BFCL v3 live, cobertura de ejecucion con compuerta por defecto | 0,6 % | Zero-training, fuera de distribucion |
| BFCL v3 live, AUROC de puntuacion unica | 0,32-0,54 | Zero-training |
| BFCL v3 live, `p_exec@FPR<=5%` | 3,7 % de cobertura con 51,2 % de riesgo de error | Tras recalibrar el umbral en validacion |
| BFCL v3 live, AURC | 0,57-0,62 frente a 0,61 de accept-all | Zero-training |
| Ablacion A3 (QAT en A100) | Congelar cabezas cuesta 9,83 pp | Frente a QAT completo con cabezas sin congelar |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks conversacionales en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: los pesos del backbone en 4 bits ocupan 162,60 MiB (170,50 MB) y las cabezas FP32 1,95 MiB (2,04 MB); el repositorio completo mide 0,2 GB. El consumo total de memoria unificada no esta detallado, pero el paquete cabe sobradamente en cualquier Mac con Apple Silicon.
- GPU recomendadas: Apple Silicon exclusivamente para el runtime incluido (M1, M2, M3, M4 con GPU Metal). No se documenta ejecucion en CUDA con este paquete; las cifras de ablacion A100 corresponden al entrenamiento QAT, no a la inferencia del paquete MLX.
- GPU de consumo: si, en cualquier Mac de Apple Silicon; no hay soporte documentado para GPUs NVIDIA o AMD convencionales con este formato.
- Opciones de despliegue: no funciona con runners LLM genericos (`mlx_lm.generate`, Ollama, LM Studio) porque no montan `dual_heads.safetensors`. Debe usarse el script incluido `demo_mlx_4bit.py` o la clase `MLXPSDPredictor` del repositorio `yes999zc/pointer-slot-decoding`. Dependencias: `pip install mlx mlx-lm safetensors numpy`, Python 3.11 o superior, sin PyTorch.
- Latencia y throughput: no se han publicado cifras de tokens por segundo ni latencias medidas en la informacion disponible; la arquitectura busca reducirlas mediante salida temprana de 0 tokens en el enrutamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pointer-Slot Decoding 0.3B MCP MLX 4-bit | Aproximadamente 0,3B + 509.984 params en cabezas FP32 | No disponible | Backbone Qwen3 + puntero y ranura sobre catalogo (`K=32`), 4 bits MLX | Apache-2.0 | Hugging Face y espejo en ModelScope |
| `taobao-mnn/MNN-Pocket-0.3B` (modelo base del backbone) | 0,3B | No disponible | LLM causal Qwen3 para el borde | Apache-2.0 | Hugging Face |
| `Bask2021/pointer-slot-decoding-0.3b-mcp` (checkpoint original) | Aproximadamente 0,3B + cabezas | No disponible | Mismo esquema PSD, checkpoint `psd_w4a16` PTQ-floor | Apache-2.0 | Hugging Face |
| Alternativas MCP de proposito general | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con otros routers de tool calling de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un router conversacional zero-shot: el ajuste se realizo sobre 2.400 consultas sinteticas en ingles con 3 plantillas fijas por particion, sin corpus abiertos y solo con argumentos primitivos planos. En BFCL v3 live sin reentrenamiento la cobertura con compuerta cae al 0,6 % y el AUROC se situa en 0,32-0,54.
- La recalibracion de umbrales por si sola no recupera precision utilizable: `p_exec@FPR<=5%` da 3,7 % de cobertura con 51,2 % de riesgo de error, y el AURC (0,57-0,62) apenas mejora el accept-all (0,61).
- La garantia de 0,00 % de alucinacion fuera de catalogo es estructural, no una politica de seguridad: el modelo puede seleccionar acciones peligrosas que si estan en el catalogo. Los controles de acciones destructivas, rutas y permisos deben aplicarse en una capa de politica externa.
- Idioma: solo ingles. No hay soporte verificado de castellano ni de traduccion de consultas en lenguaje natural; una migracion a castellano requiere datos de dominio y la receta Stage 3A/3B.
- Longitud de contexto no documentada, lo que impide asumir ventanas largas en conversaciones multi-turno.
- La adaptacion por dominio no es opcional: entrenar solo las cabezas con el backbone congelado solo vale para sondas rapidas; congelar las cabezas durante el QAT cuesta 9,83 pp.
- Restriccion de runtime: los runners genericos de LLM no cargan las cabezas externas, por lo que el modelo se comporta de forma incorrecta si se despliega con `mlx_lm.generate`, Ollama o LM Studio. Solo es compatible con Apple Silicon.
- Licencia Apache-2.0: permite uso comercial y modificacion, con las obligaciones habituales de notificar cambios y conservar avisos; hay que verificar ademas la licencia del backbone `MNN-Pocket-0.3B`, tambien Apache-2.0 segun la model card.
- Repositorio reciente (creado el 22 de diciembre de 2026, actualizado el 23 de diciembre de 2026), con 63 descargas y 0 likes: sin validacion independiente de la comunidad.
- El alcance del recuento de parametros figura sin verificar por parte de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yes999zc/pointer-slot-decoding-0.3b-mcp-mlx-4bit
- Checkpoint base PSD: https://huggingface.co/Bask2021/pointer-slot-decoding-0.3b-mcp
- Backbone MNN-Pocket-0.3B: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Repositorio del proyecto (`MLXPSDPredictor`): https://github.com/yes999zc/pointer-slot-decoding
- Script de demo incluido en el repositorio del modelo: https://huggingface.co/yes999zc/pointer-slot-decoding-0.3b-mcp-mlx-4bit/blob/main/demo_mlx_4bit.py
- Metadatos de cabezas (`heads_meta.json`): https://huggingface.co/yes999zc/pointer-slot-decoding-0.3b-mcp-mlx-4bit/blob/main/heads_meta.json
- Espejo en ModelScope: https://modelscope.cn/models/CONG_ZHANG/pointer-slot-decoding-0.3b-mcp-mlx-4bit
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
