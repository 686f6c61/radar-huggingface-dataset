# Xylolabs/Qwen3-4B-SafeRL-Tensix-BFP4

## Resumen

Qwen3-4B-SafeRL-Tensix-BFP4 es una distribucion cuantizada del modelo Qwen3-4B-SafeRL, publicada por Xylolabs y optimizada especificamente para su ejecucion sobre aceleradores NPU Tenstorrent Tensix mediante la libreria tt-metal/ttnn. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos del modelo base de Qwen al formato de coma flotante por bloques (block floating point) nativo de Tensix, con dos variantes: bfloat4_b (BFP4) y bfloat8_b (BFP8). El repositorio incluye ambas variantes en carpetas separadas, junto con scripts de empaquetado y verificacion.

El modelo base, Qwen3-4B-SafeRL, es una version alineada en seguridad de Qwen3-4B desarrollada por el equipo Qwen (Alibaba). Emplea aprendizaje por refuerzo con una funcion de recompensa hibrida que combina senal de seguridad procedente de Qwen3Guard-Gen con objetivos de utilidad, buscando reducir respuestas daninas sin caer en rechazos excesivos. La arquitectura subyacente es un transformer decoder-only denso de aproximadamente 4.400 millones de parametros (4.411.424.256 exactos segun los safetensors).

La relevancia de esta ficha radica en que ilustra el flujo de despliegue de LLMs en hardware alternativo a GPU: cuantizacion BFP especifica para NPU, verificacion de equivalencia numerica tras el empaquetado y evaluacion de divergencia (KL) frente al modelo en BF16. La variante BFP4 ocupa 2,822 GB empaquetada con una KL media de 0,0672, mientras que BFP8 ocupa 4,639 GB con una KL media de 0,00115, ambas medidas sobre 16.240 posiciones puntuadas en textos en ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base Qwen3-4B-SafeRL) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en decoder, resto bf16); BFP8 (bfloat8_b en decoder, resto bf16) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con empaquetado Tensix (ttnn), carpetas bfp4/ y bfp8/ |

## Arquitectura y entrenamiento

La arquitectura del modelo es la de Qwen3-4B-SafeRL: un transformer decoder-only denso de 4.400 millones de parametros, alineado mediante aprendizaje por refuerzo con recompensa hibrida. Esa recompensa combina tres objetivos: maximizacion de seguridad (penalizando contenido inseguro detectado por Qwen3Guard-Gen-4B), maximizacion de utilidad (evitando rechazos indiscriminados) y, segun la model card upstream, un tercer componente de optimizacion conjunta. El proceso busca mantener garantias de seguridad sin degradar la experiencia de usuario con respuestas evasivas.

La contribucion tecnica de Xylolabs no esta en el entrenamiento sino en la cuantizacion: los pesos del decoder se convierten al formato block floating point de Tensix (bfloat4_b o bfloat8_b), mientras el resto de tensores permanece en bf16. El repositorio incluye utilidades `pack_tensix.py` y `verify_grid.py` (procedentes de tensix-bfp-gptq v0.1.0, Apache 2.0) que permiten empaquetar matrices y verificar la ida y vuelta numerica contra PyTorch, con opcion `--device` para validar sobre la NPU. La calidad de la cuantizacion se cuantifica mediante divergencia KL frente al modelo en BF16 sobre 16.240 posiciones (cuatro fragmentos de texto en ingles y coreano, tanto crudo como de chat).

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano.
- Razonamiento y respuesta conversacional multi-turno mediante plantilla de chat (`apply_chat_template`).
- Modo de pensamiento configurable: la plantilla admite `enable_thinking=False` para respuestas directas.
- Alineacion de seguridad reforzada frente a prompts daninos o adversariales, con menor tendencia al rechazo excesivo gracias a la recompensa de utilidad.
- Ejecucion en hardware Tenstorrent Tensix mediante ttnn, ademas de inferencia estandar en PyTorch/Transformers.
- Soporte de tool calling y capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Permite ejecutar un LLM de 4B en NPU Tensix usando las carpetas bfp4/ o bfp8/, con scripts de empaquetado y verificacion incluidos para validar la integridad numerica antes de produccion.
- Inferencia de bajo consumo en borde: la variante BFP4 ocupa 2,822 GB empaquetada, lo que la hace apta para entornos con restricciones de memoria y energia donde no hay GPU disponible.
- Moderacion y generacion segura de contenido: el modelo base esta alineado con RL para resistir prompts adversariales, por lo que encaja en pipelines de atencion al cliente o asistentes donde el riesgo de salidas daninas debe minimizarse sin rechazos sistematicos.
- Prototipado en PyTorch antes de portar a NPU: el ejemplo de la model card permite cargar la carpeta bfp4/ con Transformers 5.23.0 y `dtype="bfloat16"`, evaluar el comportamiento y despues empaquetar para Tensix.
- Evaluacion de impacto de cuantizacion: los datos de KL (0,0672 en BFP4 frente a 0,00115 en BFP8) permiten decidir que formato usar segun la tolerancia a divergencia del caso de uso, por ejemplo BFP8 para tareas sensibles y BFP4 para generacion de baja latencia.
- Aplicaciones bilingues ingles-coreano: al declarar soporte de en y ko, sirve para asistentes o generacion de contenido en esos dos idiomas, con la salvedad de que el castellano no figura entre los idiomas soportados declarados.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 2,822 | 4,639 |
| KL media frente a BF16 | 0,067215654 | 0,001148298 |
| Posiciones evaluadas | 16.240 | 16.240 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son los de divergencia KL y tamano anteriores.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial; orientativamente, la variante BFP4 empaquetada ocupa 2,822 GB y BFP8 4,639 GB, a lo que hay que sumar el resto de tensores en bf16 y las activaciones.
- GPU recomendadas: no especificadas en la informacion; el ejemplo oficial usa `device_map="auto"` con PyTorch y Transformers 5.23.0.
- Hardware objetivo: NPU Tenstorrent Tensix mediante ttnn (tt-metal), con `ttnn.open_device(device_id=0)` y memoria DRAM del dispositivo.
- Cabe en GPU consumer: no confirmado en la informacion proporcionada.
- Opciones de despliegue: Transformers 5.23.0 con PyTorch; ttnn para Tensix; scripts `pack_tensix.py` y `verify_grid.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-Tensix-BFP4 (este) | 4.411.424.256 | no disponible | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face, 160 descargas |
| Qwen/Qwen3-4B-SafeRL (base) | ~4.400 M | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B | ~4.400 M | no disponible | multiples | Apache 2.0 | Hugging Face |

La comparativa se limita al linaje Qwen3-4B porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria ni resultados de benchmarks que permitan una comparacion cuantitativa. La diferencia clave de esta distribucion frente al base es el formato de pesos para Tensix y la consiguiente reduccion de tamano (2,822 GB en BFP4 frente a los 16,1 GB del repo completo con ambas variantes).

## Limitaciones y advertencias

- Solo se declaran los idiomas ingles y coreano; el rendimiento en castellano u otros idiomas no esta garantizado.
- La cuantizacion BFP4 introduce una divergencia media de KL de 0,0672 frente a BF16, notablemente superior a la de BFP8 (0,00115); puede degradar tareas sensibles a precision.
- Riesgo de alucinacion inherente a los LLM de 4B; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- La longitud de contexto no se especifica en la ficha; debe consultarse la model card upstream de Qwen3-4B-SafeRL antes de usarlo con entradas largas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE por los cambios documentados y la licencia del codigo auxiliar (CODE_LICENSE).
- El soporte de tool calling y agentes no esta confirmado; no asumirlo en produccion sin validacion.
- El repositorio tiene 0 likes y 160 descargas, lo que indica adopcion temprana y poca validacion comunitaria.
- Requiere Transformers 5.23.0 para el flujo de ejemplo; versiones anteriores pueden no cargar los pesos correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- Informe tecnico Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper de referencia (arXiv): https://arxiv.org/abs/2510.14276
