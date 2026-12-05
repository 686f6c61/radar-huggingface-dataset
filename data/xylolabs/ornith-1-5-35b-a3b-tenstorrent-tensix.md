# Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix

## Resumen

Ornith-1.5-35B-A3B-Tenstorrent-Tensix es una distribucion cuantizada del modelo de lenguaje Ornith-1.5-35B-A3B, publicada por Xylolabs y optimizada especificamente para su ejecucion en aceleradores NPU de Tenstorrent basados en la arquitectura Tensix. El modelo original, desarrollado por ornith-ai, es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token, lo que lo situa en la categoria de modelos eficientes de gran escala. Esta version no es un modelo nuevo, sino un artefacto de despliegue: los pesos han sido cuantizados en formatos de bloque de coma flotante (bfloat4_b y bfloat8_b) propios del ecosistema tt-metal/ttnn de Tenstorrent.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 35B en hardware NPU de Tenstorrent con un tamano empaquetado de 21,2 GB, frente a los aproximadamente 69 GB del repositorio completo. Segun la model card, la cuantizacion mantiene una divergencia KL media de 0,058 frente a la referencia BF16, inferior a la de una cuantizacion Q4_K_M equivalente (0,079), lo que indica una perdida de calidad controlada. El modelo conserva unicamente los pesos de texto: se omiten la vision y los pesos MTP (multi-token prediction), y el drafting especulativo queda deshabilitado.

El modelo base hereda componentes de Qwen3.5 (bajo licencia Apache 2.0) y declara licencia MIT. Soporta ingles y coreano, y esta pensado para generacion de texto en entornos de inferencia sobre silicio Tenstorrent, no para GPU convencionales, aunque los pesos pueden cargarse en PyTorch/Transformers para validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), derivado de componentes Qwen3.5 |
| Parametros totales | 35B (aproximado, segun denominacion del modelo) |
| Parametros activos | 3B (aproximado, segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (expertos enrutados), bfloat8_b (atencion, expertos compartidos, LM head), bf16 (resto); block floating point |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | MIT (componentes Qwen3.5 heredados bajo Apache 2.0) |
| Formato de pesos | safetensors (carpeta `text-bfp4/`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con aproximadamente 35B parametros totales y 3B activos, lo que implica un enrutamiento disperso por token. La model card indica que hereda componentes de Qwen3.5, lo que sugiere atencion de tipo transformer estandar con capas MoE en el bloque MLP. El artefacto de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento con su herramienta tensix-bfp-gptq (v0.1.0), que genera pesos en formato de bloque de coma flotante compatible con ttnn.

La cuantizacion es selectiva: los expertos enrutados se almacenan en bfloat4_b, mientras que la atencion, los expertos compartidos y la LM head usan bfloat8_b, y el resto permanece en bf16. La validacion de calidad se realizo sobre 8.188 posiciones de textos en ingles y coreano, midiendo divergencia KL frente a la referencia BF16. El modelo original incluia capacidades de vision y MTP (multi-token prediction) que se han eliminado en esta distribucion, por lo que el drafting especulativo no esta disponible. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el proceso de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento y respuesta a instrucciones mediante plantilla de chat (apply_chat_template).
- Modo thinking configurable (enable_thinking), segun el ejemplo de la model card.
- Inferencia cuantizada en NPU Tenstorrent Tensix mediante ttnn.
- Carga en PyTorch/Transformers 5.23.0 para validacion o ejecucion en GPU.
- No incluye vision ni audio (pesos omitidos en esta distribucion).
- No incluye drafting especulativo (MTP deshabilitado).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo esta empaquetado para ejecutarse en NPUs Tensix con ttnn, lo que permite servir generacion de texto en hardware no-GPU con un footprint de 21,2 GB en DRAM.
- Validacion de calidad de cuantizacion: investigadores pueden comparar la divergencia KL (0,058) frente a BF16 y Q4_K_M para evaluar el impacto de bfloat4_b/bfloat8_b en tareas concretas.
- Generacion de texto bilingue ingles-coreano: adecuado para asistentes o pipelines que requieran ambos idiomas, dado el soporte declarado y la validacion KL sobre textos en esas lenguas.
- Prototipado en PyTorch: los pesos pueden cargarse con Transformers 5.23.0 y device_map="auto" para pruebas en GPU antes de portar a Tensix.
- Investigacion en eficiencia de inferencia: el modelo sirve como banco de pruebas para estudiar el rendimiento de MoE cuantizado en NPU frente a GPU.
- Integracion en pipelines de generacion con plantilla de chat: el ejemplo de la model card muestra uso directo con apply_chat_template y generacion determinista (do_sample=False), util para tareas de respuesta corta y controlada.
- Evaluacion de herramientas tensix-bfp-gptq: los scripts pack_tensix.py y verify_grid.py permiten empaquetar y verificar matrices de expertos en el dispositivo, util para ingenieros que adapten el flujo a otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Divergencia KL media (text-bfp4 vs BF16) | 0,058006 |
| Divergencia KL media (Q4_K_M vs BF16) | 0,079161 |
| Posiciones evaluadas | 8.188 (textos en ingles y coreano) |
| Tamano empaquetado | 21,218 GB |

## Requisitos de hardware

- VRAM/DRAM estimada: 21,2 GB para los pesos empaquetados en `text-bfp4/`; el repositorio completo ocupa 69,3 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix con soporte tt-metal/ttnn.
- GPU convencionales: los pesos pueden cargarse en PyTorch con dtype bfloat16 y device_map="auto"; se requiere VRAM suficiente para el modelo en bf16 (superior a los 21 GB empaquetados), por lo que no cabe en GPUs de consumo de 24 GB con holgura y requiere A100/H100 o similar para ejecucion completa en GPU.
- Despliegue: Transformers 5.23.0 + PyTorch para validacion; ttnn para ejecucion en Tensix. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Tenstorrent-Tensix | 35B totales / 3B activos | no disponible | bfloat4_b / bfloat8_b | MIT | Hugging Face (Xylolabs) |
| Ornith-1.5-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 | MIT | Hugging Face (ornith-ai) |
| Q4_K_M equivalente | 35B totales / 3B activos | no disponible | Q4_K_M | segun base | no disponible |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes; la unica metrica comparable es la divergencia KL frente a BF16.

## Limitaciones y advertencias

- Distribucion solo de texto: se omiten los pesos de vision y MTP, por lo que no reproduce las capacidades multimodales ni el drafting especulativo del modelo base.
- Idiomas limitados a ingles y coreano; no se declara soporte de castellano.
- La cuantizacion introduce perdida de calidad (KL 0,058), aceptable pero no nula; conviene validar en la tarea concreta.
- Dependencia de hardware Tenstorrent para el caso de uso principal; en GPU el rendimiento y el footprint no estan optimizados.
- Requiere Transformers 5.23.0 especificamente, lo que puede limitar la compatibilidad con entornos mas antiguos.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de sesgo ni de seguridad.
- Licencia MIT para el artefacto, con componentes Qwen3.5 heredados bajo Apache 2.0; revisar NOTICE y UPSTREAM_QWEN_LICENSE antes de uso comercial.
- No se documentan resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K), lo que dificulta evaluar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia del modelo: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
