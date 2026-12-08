# Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix-BFP4

## Resumen

Ling-3.0-tiny-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo base inclusionAI/Ling-3.0-tiny, publicada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores NPU de Tenstorrent (arquitecturas Tensix Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una redistribucion de pesos en formato block-floating-point de 4 bits (bfloat4_b) compatible con la pila tt-metal/ttnn y tt-forge, pensada para desplegar el modelo en hardware de Tenstorrent en lugar de GPUs convencionales.

El modelo base Ling-3.0-tiny emplea una arquitectura hibrida bailing_hybrid, que combina atencion lineal (KDA, Kernel-based Linear Attention) con atencion de tipo MLA (Multi-head Latent Attention), ademas de capas MLP densas y expertos. La cuantizacion de Xylolabs aplica bfloat4_b a KDA, MLA, MLP denso, expertos y cabecera LM, dejando el resto de tensores en bf16 o float32. El paquete resultante ocupa 4,794 GB empaquetado, frente a los 15,8 GB del repositorio completo.

La relevancia de esta ficha radica en que demuestra un flujo de cuantizacion especifico para NPUs de Tenstorrent, con una perdida de calidad medida (KL medio de 0,0903 frente a BF16 sobre 16.276 posiciones de texto en ingles y coreano). Es un artefacto de interes para quienes evaluan el despliegue de modelos hibridos en hardware no-GPU y necesitan conocer los compromisos de precision y las particularidades de empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (atencion lineal KDA + MLA, MLP denso y expertos) |
| Parametros totales | 7.893.392.800 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en KDA, MLA, MLP denso, expertos y LM head; resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado BFP4 para Tensix; tambien cargable via transformers) |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny se describe con la etiqueta bailing_hybrid, lo que indica una arquitectura hibrida que mezcla mecanismos de atencion lineal (KDA) con atencion latente multi-cabeza (MLA). La cuantizacion de Xylolabs respeta esa estructura: aplica bfloat4_b a las proyecciones KDA y MLA, a las capas MLP densas, a los expertos y a la cabecera LM, mientras mantiene en bf16 o float32 el resto de tensores. El empaquetado se realiza con la herramienta tensix-bfp-gptq y la libreria ttnn, generando tensores en TILE_LAYOUT listos para DRAM de la NPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card de esta cuantizacion no los detalla. La innovacion tecnica destacable es el propio esquema de cuantizacion block-floating-point de 4 bits adaptado al formato de tile de Tensix, con una verificacion de empaquetado (verify_grid.py) y un tratamiento especial de las proyecciones q_b_proj y kv_a_proj_with_mqa en las capas 3, 7, 11, 15, 19 y 23, donde se reordenan filas para alinear los pares rotatorios con el orden de empaquetado.

## Capacidades

- Generacion de texto autoregresiva en el pipeline text-generation.
- Razonamiento y conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Soporte de atencion lineal y MLA, lo que permite manejar secuencias largas segun el limite del modelo base (no disponible).
- Capacidades multilingues: la evaluacion KL incluye texto en ingles y coreano, aunque la lista oficial de idiomas no esta disponible.
- Inferencia sobre NPUs Tenstorrent Wormhole y Blackhole mediante ttnn/tt-metal.
- Carga alternativa en transformers con trust_remote_code=True para entornos CUDA/FLA.
- No se documenta soporte explicito de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: el paquete BFP4 permite ejecutar Ling-3.0-tiny en NPUs Wormhole y Blackhole con un unico fichero empaquetado de 4,794 GB, reduciendo el uso de DRAM frente a los pesos BF16.
- Evaluacion de cuantizacion en produccion: util para medir el impacto de bfloat4_b sobre la calidad (KL medio 0,0903) antes de adoptar BFP4 en pipelines reales.
- Servicio de generacion de texto en ingles y coreano: la validacion KL cubre ambos idiomas, por lo que es adecuado para asistentes conversacionales en esos mercados.
- Prototipado de arquitecturas hibridas: sirve para estudiar el comportamiento de KDA y MLA cuantizados a 4 bits en tareas de razonamiento y chat.
- Investigacion en eficiencia energetica: comparar throughput y consumo en NPU Tensix frente a GPU con el mismo modelo base.
- Integracion en toolchains tt-forge: el formato de pesos y los scripts pack_tensix.py y verify_grid.py facilitan incorporar el modelo a flujos de compilacion para Tensix.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 (BFP4) | 0,0903 |
| Posiciones evaluadas | 16.276 |
| Corpus de evaluacion | WikiText-2 test (ingles) y Wikipedia coreana, plantilla simple y chat |
| Limite de KL aceptado | 1,5 veces la referencia Q4_K_M |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: el paquete BFP4 ocupa 4,794 GB empaquetado; el repositorio completo son 15,8 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante ttnn y tt-metal.
- GPU: no es el destino principal, pero la carga en transformers requiere dependencias CUDA y flash-linear-attention 0.4.2; no se especifican modelos de GPU concretos.
- Cabe en consumer GPU: no confirmado; el modelo base de 7,9 mil millones de parametros en bf16 requeriria aproximadamente 16 GB, por lo que una RTX 4090 (24 GB) podria albergarlo, pero no esta documentado.
- Opciones de despliegue: ttnn/tt-metal/tt-forge en Tensix; transformers 4.57.1 con trust_remote_code=True en CUDA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Tenstorrent-Tensix-BFP4 | 7,89 B | no disponible | BFP4 (bfloat4_b) | MIT | NPU Tensix |
| inclusionAI/Ling-3.0-tiny (base) | 7,89 B | no disponible | BF16 | MIT | GPU/CPU |
| Referencia Q4_K_M citada en la model card | no disponible | no disponible | Q4_K_M | no disponible | GPU/CPU |

No se dispone de datos de rendimiento comparativo mas alla del KL frente a BF16 y la referencia Q4_K_M.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una perdida de calidad medible (KL medio 0,0903); puede degradar tareas sensibles a precision.
- El empaquetado Tensix requiere reordenar filas en q_b_proj y kv_a_proj_with_mqa de capas concretas; una implementacion incorrecta rompe la coherencia de los pares rotatorios.
- La carga en transformers exige trust_remote_code=True y versiones especificas (transformers 4.57.1, flash-linear-attention 0.4.2), lo que limita la portabilidad.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base.
- La licencia es MIT, lo que permite uso comercial, pero el fichero modeling original conserva cabecera Apache-2.0; revisar LICENSE y NOTICE antes de redistribuir.
- El modelo esta pensado para NPUs Tenstorrent; su uso en GPU no esta optimizado ni verificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix/blob/main/LICENSE
