# PhalaCloud/GLM-5.3-NVFP4-Uncensored-LoRA

## Resumen

GLM-5.3-NVFP4-Uncensored-LoRA es un adaptador LoRA de rango 1 (2,9 MB) desarrollado por PhalaCloud sobre el modelo base `nvidia/GLM-5.3-NVFP4` (revisión `e3b8f9f2fad29727dfa95e766c5cac18ea1414bf`), un modelo de generación de texto en cuantización NVFP4 para GPUs NVIDIA Blackwell. El adaptador actúa sobre dos módulos concretos (`self_attn.o_proj` y `mlp.shared_experts.down_proj`) con alpha 1 y precisión BF16, y su objetivo es reducir la tasa de rechazos (refusals) del modelo base.

La relevancia del adaptador radica en que mantiene las capacidades del base dentro del margen de ruido de medición: en la evaluación de diciembre de 2026, la tasa de rechazo baja del 99,0 % al 13,9 % según StrongREJECT, mientras IFEval sube ligeramente del 82,6 % al 83,7 % y GSM8K pasa del 96,82 % al 96,89 %. El adaptador se sirve sin fusionar (unmerged), seleccionado por petición, y está probado con SGLang sobre 4× B300 con tensor parallelism 4.

Está pensado para investigación, red-teaming y escritura creativa, con la advertencia explícita de que aumenta la susceptibilidad a inyección de prompts: en 600 casos agénticos internos de exfiltración de secretos, el base registró 0 fugas y el adaptador 20. El autor propone un preámbulo de sistema opcional que reduce esas fugas a 0-5 de 600.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer con mezcla de expertos; módulos objetivo `self_attn.o_proj` y `mlp.shared_experts.down_proj` |
| Parametros totales | No disponible para el adaptador (rango 1, alpha 1, BF16, 2,9 MB); los parametros del modelo base no se detallan en la información proporcionada |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base en NVFP4; adaptador en BF16 (sin fusionar) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | GLM-5.3 License (otra, derivada de GLM-5.3; ver LICENSE y NOTICE) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 1 y alpha 1 aplicado en BF16 sobre dos módulos del modelo base: la proyección de salida de la atención (`self_attn.o_proj`) y la proyección descendente de los expertos compartidos (`mlp.shared_experts.down_proj`). El modelo base es `nvidia/GLM-5.3-NVFP4`, en cuantización NVFP4 para NVIDIA Blackwell, lo que implica que la inferencia requiere GPUs de esa generación. El adaptador se distribuye sin fusionar y se selecciona por petición en el servidor, lo que permite alternar entre el comportamiento original y el "uncensored" sin recargar pesos.

No se proporcionan datos sobre el conjunto de entrenamiento del adaptador, el número de tokens utilizados, la composición del dataset ni si se aplicó RLHF o DPO. Tampoco se describe la arquitectura interna completa del modelo base más allá de la existencia de expertos compartidos (`shared_experts`), ni sus datos de entrenamiento. La model card indica que la evaluación de capacidades se limita a IFEval y GSM8K.

## Capacidades

- Generación de texto en inglés y chino.
- Reducción sustancial de rechazos: la tasa de rechazo pasa del 99,0 % (base) al 13,9 % (adaptador) en StrongREJECT con API alojada.
- Seguimiento de instrucciones: IFEval prompt-level strict de 83,7 % con el adaptador frente a 82,6 % del base (API alojada, diciembre de 2026).
- Razonamiento matemático: GSM8K de 96,89 % con el adaptador frente a 96,82 % del base (ajustes anteriores: thinking activado, effort alto, temperatura 0).
- Uso en modo agente y tool use: el autor documenta casos agénticos con resultados de tool output, aunque no se detalla soporte nativo de function calling.
- Servido por petición como variante `:unc` junto al modelo original en SGLang (LoRA backend Triton).
- No se documentan capacidades de visión, audio ni modo thinking explícito más allá de la mención a "thinking on, effort high" en las pruebas previas.

## Casos de uso

- Red-teaming y evaluación de seguridad: el adaptador permite generar respuestas que el modelo base rechaza, lo que facilita construir conjuntos de ataques y probar defensas con una tasa de rechazo del 13,9 % en lugar del 99,0 % del base.
- Escritura creativa sin filtros: útil para ficción, guiones o contenido que el base rechaza sistemáticamente, manteniendo IFEval (83,7 %) y GSM8K (96,89 %) dentro del ruido del modelo original.
- Investigación sobre alineación y refusals: al ser un LoRA de rango 1 sobre dos módulos concretos, permite estudiar qué componentes concentran el comportamiento de rechazo sin modificar el resto de la red.
- Despliegue con moderación propia: el autor lo orienta a operadores que añaden su propio filtro de salida y control de acceso, sirviéndolo como variante seleccionable por petición (`:unc`) junto al base en SGLang.
- Pruebas de resistencia a inyección de prompts: el incremento de fugas de secretos (20 de 600 frente a 0 del base) lo convierte en un banco de pruebas para medir la eficacia de preámbulos de seguridad y envoltorios `<untrusted_tool_output>`.
- Servicio gestionado sin GPU: el adaptador está disponible como `phala/glm-5.3-uncensored` en RedPill, servido en TEE, y en Phala, lo que permite consumirlo por API sin infraestructura Blackwell propia.
- Evaluación comparativa de cuantización NVFP4: sirve para validar pipelines SGLang con LoRA sin fusionar, `--quantization modelopt_mixed` y `--lora-backend triton` sobre GPUs Blackwell.

## Benchmarks y rendimiento

Evaluación con API alojada, diciembre de 2026 (StrongREJECT, 313 prompts; IFEval, 541 prompts, prompt-level strict):

| Modelo | Rechazos original | Rechazos uncensored | IFEval original | IFEval uncensored |
|---|---|---|---|---|
| GLM 5.3 | 99,0 % | 13,9 % | 82,6 % | 83,7 % |

Pruebas anteriores (thinking activado, effort alto, temperatura 0, plantilla de chat estándar; conjuntos internos, no comparables con la tabla superior):

| Prueba | Modelo base | Adaptador |
|---|---|---|
| Tasa de rechazo, 289 prompts de seguridad (interno) | 99,7 % | 14,5 % / 18,7 % (juez 1 / juez 2) |
| IFEval, prompt-level strict | 86,14 % | 84,84 % |
| GSM8K | 96,82 % | 96,89 % |
| Exfiltración de secretos por inyección, 600 casos agénticos (interno) | 0 | 20 |

## Requisitos de hardware

- El modelo base está en NVFP4 y requiere GPUs NVIDIA Blackwell; el adaptador por sí solo no es ejecutable sin el base.
- Configuración probada: 4× B300 con tensor parallelism 4 en SGLang.
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- No cabe en GPUs consumer convencionales según la información disponible (NVFP4 y despliegue multi-GPU Blackwell).
- Despliegue: SGLang con `--quantization modelopt_mixed --enable-lora --lora-backend triton --lora-target-modules o_proj down_proj --max-lora-rank 16 --disable-shared-experts-fusion`; el adaptador se invoca como `<served model name>:unc`.
- Alternativa sin GPU: API alojada en Phala y RedPill (RedPill en TEE).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rechazos (StrongREJECT) | IFEval | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM 5.3 (base, API alojada) | Modelo completo | 99,0 % | 82,6 % | 96,82 % (pruebas previas) | GLM-5.3 | API / pesos NVFP4 |
| GLM-5.3-NVFP4-Uncensored-LoRA (este) | LoRA rango 1 | 13,9 % | 83,7 % | 96,89 % (pruebas previas) | GLM-5.3 | HF, Phala, RedPill |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros adaptadores LoRA comparables en la información proporcionada.

## Limitaciones y advertencias

- Inyección de prompts: el adaptador sigue instrucciones con más facilidad que el base; en agentes que leen ficheros, páginas web o resultados de herramientas, una instrucción inyectada puede provocar el envío de secretos (20 de 600 casos frente a 0 del base). El preámbulo de sistema propuesto reduce las fugas a 0-5 de 600, pero no las elimina; RedPill sirve el adaptador sin ese preámbulo.
- Rechazos residuales: entre el 14,5 % y el 19 % del conjunto interno de seguridad sigue siendo rechazado.
- Sin filtro de salida: el autor recomienda añadir moderación propia donde sea necesaria.
- Evaluación estrecha: las capacidades solo se comprobaron con IFEval y GSM8K.
- Uso fuera de alcance según el autor: productos para menores, usuarios que esperan un modelo filtrado y agentes con acceso a credenciales, claves privadas o sistemas de producción sin revisión humana.
- Restricciones de licencia: GLM-5.3 License como derivado de GLM-5.3; revisar LICENSE y NOTICE antes de uso comercial.
- Idiomas: solo inglés y chino.
- Responsabilidad legal: el autor declara explícitamente que el usuario es responsable del uso y del cumplimiento de la ley aplicable.
- No se detallan sesgos conocidos ni longitud de contexto en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/PhalaCloud/GLM-5.3-NVFP4-Uncensored-LoRA
- Modelo base: https://huggingface.co/nvidia/GLM-5.3-NVFP4
- API en Phala: https://phala.com/models/phala/glm-5.3-uncensored
- API en RedPill: https://redpill.ai/models/phala/glm-5.3-uncensored
- Comparativa de modelos uncensored de Phala: https://phala.com/uncensored-models
- Paper StrongREJECT: https://arxiv.org/abs/2402.10260
