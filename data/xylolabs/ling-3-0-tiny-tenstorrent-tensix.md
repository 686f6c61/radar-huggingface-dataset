# Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix

## Resumen

Ling-3.0-tiny-Tenstorrent-Tensix es una cuantizacion del modelo base inclusionAI/Ling-3.0-tiny, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una conversion de pesos a formatos de bloque de coma flotante (block floating point, BFP4) compatibles con el stack tt-metal/ttnn/tt-forge, manteniendo el codigo de modelado original del modelo base.

El modelo base Ling-3.0-tiny emplea una arquitectura hibrida denominada "bailing_hybrid" en las etiquetas del repositorio, que combina mecanismos de atencion lineal (KDA, presumiblemente Kernelized/Linear Decoupled Attention) con atencion multi-cabeza latente (MLA, Multi-head Latent Attention), ademas de capas MLP densas y capas de expertos. La cuantizacion reduce el peso del repositorio de 15,79 GB en BF16 a 4,794 GB empaquetados en BFP4, con una divergencia media de KL de 0,0903 frente a BF16, ligeramente por encima de la referencia Q4_K_M de llama.cpp (0,0670).

Su relevancia radica en que permite ejecutar un modelo hibrido con atencion lineal sobre aceleradores Tenstorrent, un hardware alternativo a las GPU convencionales, y en que documenta un procedimiento de empaquetado especifico (permutacion par/impar en las proyecciones q_b_proj y kv_a_proj_with_mqa de determinadas capas) necesario para la correcta ejecucion en Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (bailing_hybrid): atencion lineal KDA + atencion latente MLA, MLP densa y expertos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) para KDA, MLA, MLP densa, expertos y LM head; resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (carpeta bfp4/), con metadatos quant4.json e indice de pesos |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny, segun las etiquetas del repositorio, sigue una arquitectura hibrida "bailing_hybrid" que integra atencion lineal KDA con atencion multi-cabeza latente (MLA), combinando capas MLP densas y capas de expertos. Esta cuantizacion no aporta informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la conversion a BFP4 (block floating point de 4 bits) mediante la herramienta tensix-bfp-gptq de Xylolabs, con un esquema de empaquetado especifico para Tensix. Las capas 3, 7, 11, 15, 19 y 23 requieren un tratamiento especial: en q_b_proj se conservan las primeras 128 filas de cada cabeza y se reordenan las ultimas 64 filas en indices pares seguidos de impares; en kv_a_proj_with_mqa se conservan las primeras 512 filas y se aplica la misma permutacion par/impar a las ultimas 64. El repositorio incluye scripts pack_tensix.py y verify_grid.py para empaquetar y verificar la conversion en dispositivo.

## Capacidades

- Generacion de texto autoregresiva en el pipeline text-generation.
- Razonamiento y comprension de lenguaje natural heredados del modelo base Ling-3.0-tiny.
- Ejecucion sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn con dtype bfloat4_b.
- Compatibilidad con el codigo de modelado original del modelo base (requiere trust_remote_code=True).
- Soporte de plantilla de chat (chat template) para conversaciones con roles.
- Capacidades multilingues: no documentadas de forma explicita; la evaluacion KL incluye texto en ingles y coreano.
- Tool calling, function calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar generacion de texto en aceleradores Wormhole o Blackhole sin GPU, aprovechando el formato BFP4 para reducir el consumo de memoria DRAM a aproximadamente 4,8 GB empaquetados frente a 15,8 GB en BF16.
- Investigacion en cuantizacion de bajo bit: servir como referencia reproducible para estudiar el impacto de BFP4 en modelos hibridos con atencion lineal, comparando la divergencia KL (0,0903) con la de Q4_K_M (0,0670).
- Prototipado de pipelines de inferencia en tt-metal: validar la integracion de ttnn, tt-forge y el empaquetado de matrices en un modelo real con capas MLA y KDA.
- Evaluacion comparativa de hardware alternativo: medir latencia y throughput de un modelo de ~15,8 GB BF16 sobre Tensix frente a soluciones en GPU, para decisiones de infraestructura.
- Generacion de texto en entornos con restricciones de memoria: el tamano reducido del formato BFP4 permite alojar el modelo en dispositivos con DRAM limitada.
- Base para ajuste fino o destilacion sobre hardware Tenstorrent: partir de pesos cuantizados para experimentar con tecnicas de recuperacion de precision (QAT) especificas de BFP4.

## Benchmarks y rendimiento

| Metrica | BFP4 (Tensix) | BF16 (base) | Q4_K_M (llama.cpp) |
|---|---|---|---|
| Tamano empaquetado (GB) | 4,794 | 15,79 | 4,824 |
| KL media frente a BF16 | 0,0903 | 0 | 0,0670 |
| Cobertura de evaluacion KL | 16.276 posiciones (WikiText-2 test y Wikipedia en coreano, texto plano y plantilla de chat) | - | - |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: aproximadamente 4,8 GB para los pesos BFP4 empaquetados; en BF16 el modelo base ocupa 15,79 GB.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante ttnn y tt-metal.
- GPU convencionales: la ejecucion en CUDA requiere el codigo original con dependencias CUDA y flash-linear-attention 0.4.2, y Transformers 4.57.1; no se especifican requisitos de VRAM para ese camino.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada; por tamano (4,8 GB), seria plausible en GPUs con al menos 8 GB, pero no esta documentado.
- Opciones de despliegue: ttnn/tt-metal en Tensix; Transformers con trust_remote_code=True en CUDA; llama.cpp solo como referencia de comparacion (Q4_K_M), no como formato de este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Tenstorrent-Tensix (esta ficha) | no disponible | no disponible | BFP4 safetensors | MIT | Tenstorrent Tensix |
| inclusionAI/Ling-3.0-tiny (BF16) | no disponible | no disponible | safetensors BF16 | MIT | GPU/CPU |
| Ling-3.0-tiny Q4_K_M (llama.cpp) | no disponible | no disponible | GGUF Q4_K_M | MIT | CPU/GPU |

La comparativa se limita al mismo modelo base en distintos formatos, ya que no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision: la divergencia KL media de 0,0903 frente a BF16 es un 35 % superior a la de Q4_K_M (0,0670), lo que puede traducirse en mayor degradacion en tareas sensibles a la precision.
- Dependencia de hardware: los pesos estan empaquetados para Tensix; su uso en GPU requiere el codigo original y no aprovecha el formato BFP4.
- Requisitos de software estrictos: Transformers 4.57.1 y flash-linear-attention 0.4.2, ademas de trust_remote_code=True, lo que implica ejecutar codigo remoto.
- Empaquetado fragil: el reordenamiento par/impar de q_b_proj y kv_a_proj_with_mqa en las capas 3, 7, 11, 15, 19 y 23 debe respetarse exactamente; una implementacion incorrecta produce resultados erroneos.
- Idiomas: no se documentan los idiomas soportados; la evaluacion KL solo cubre ingles y coreano.
- Sesgos y alucinaciones: no se documentan en la informacion disponible; al ser una cuantizacion del modelo base, hereda los del modelo original.
- Licencia: MIT para los pesos, con el codigo de modelado original bajo Apache-2.0 segun el aviso del repositorio; conviene revisar LICENSE, LICENSE-CODE y NOTICE antes de uso comercial.
- Sin benchmarks de tareas publicados: no hay datos de MMLU, HumanEval ni GSM8K para esta version cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revision del modelo base citada: https://huggingface.co/inclusionAI/Ling-3.0-tiny/tree/9a98e35fe1c9ee255f78dd64771c7ae15a799481
- Codigo de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
