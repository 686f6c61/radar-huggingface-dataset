# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4 es una cuantización del modelo Qwen/Qwen2.5-7B-Instruct realizada por Xylolabs, orientada específicamente a las NPU Tensix de Tenstorrent. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer decoder-only de 7.615.616.512 parámetros con capacidad de generación de texto e instrucciones. Esta versión no modifica la arquitectura, sino que aplica cuantización de punto flotante por bloques (block floating point, BFP) para adaptar los pesos al hardware Tensix mediante el stack tt-metal/ttnn/tt-forge.

El resultado es un checkpoint que puede ejecutarse tanto en GPUs convencionales vía transformers (con los pesos almacenados en formatos bfloat4_b y bfloat8_b) como en aceleradores Tenstorrent, donde el formato BFP es nativo. El repo empaqueta dos variantes en carpetas separadas: `bfp4/` (MLP en bfloat4_b, atención en bfloat8_b, resto bf16) y `bfp8/` (atención y MLP en bfloat8_b). La variante bfp4 ocupa 6,262 GB empaquetada y la bfp8 9,114 GB.

La relevancia actual reside en que permite desplegar un modelo de 7B en hardware Tensix con una degradación medible y documentada (KL medio de 0,0470 para bfp4 y 0,00158 para bfp8 frente a BF16), ofreciendo una alternativa de bajo consumo y sin dependencia de CUDA para inferencia de texto. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con cuantización block floating point (BFP) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B-Instruct; no especificada en la model card de esta cuantización) |
| Tipos de cuantización | bfloat4_b (BFP4), bfloat8_b (BFP8), bf16 para capas no cuantizadas |
| Idiomas soportados | Inglés (según tag del repo); el modelo base soporta multilingüe (no listado en esta ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos de cuantización en `quant4.json` e índice `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atención de múltiples cabezas, RoPE y las mejoras introducidas en la familia Qwen2.5 (mayor contexto, mejor alineación mediante instrucciones). Esta versión no reentrena el modelo; aplica una cuantización post-entrenamiento de tipo block floating point con granularidad por bloque, implementada en el repositorio `tensix-bfp-gptq` de Xylolabs. Cada tensor se almacena en formato bfloat4_b o bfloat8_b según la capa, y el resto de tensores permanece en bf16.

La innovación técnica es la compatibilidad nativa con el formato BFP del hardware Tensix: los pesos pueden cargarse directamente mediante `ttnn.as_tensor` con dtypes `ttnn.bfloat4_b` y `ttnn.bfloat8_b`, evitando conversiones en tiempo de ejecución. El repo incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar la cuantización, y documenta el uso con tt-transformers (requiere tt-metal v0.81.1 y `--use_hf_rope`) y con `torch.compile` usando el backend `tt`. No se documentan datos de entrenamiento adicionales ni procesos de RLHF/DPO específicos de esta cuantización.

## Capacidades

- Generación de texto e instrucciones en inglés (idioma declarado en el repo).
- Razonamiento y respuesta a prompts conversacionales heredados de Qwen2.5-7B-Instruct.
- Generación de código y matemáticas (capacidades del modelo base, no reentrenadas).
- Soporte de plantilla de chat mediante `apply_chat_template` con roles user/assistant.
- Ejecución en GPUs convencionales vía transformers y en NPU Tensix vía tt-metal/ttnn/tt-forge.
- Cuantización selectiva por capa: MLP en bfloat4_b o bfloat8_b, atención en bfloat8_b.
- No se documentan en esta ficha capacidades de tool calling, agentes, visión ni audio para esta cuantización concreta.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar Qwen2.5-7B en NPU Tensix usando la carpeta `bfp4/` o `bfp8/` con tt-metal y tt-transformers, aprovechando el formato BFP nativo para reducir el uso de memoria DRAM.
- Servicio de chat en inglés de bajo consumo: usar la variante bfp4 (6,262 GB empaquetada) para atender conversaciones multi-turno donde el coste energético y la memoria importan más que la fidelidad absoluta frente a BF16.
- Evaluación de degradación por cuantización: comparar las salidas de `bfp4/` y `bfp8/` frente a BF16 usando la métrica KL documentada (0,0470 y 0,00158 respectivamente) para decidir el formato adecuado en producción.
- Prototipado en GPUs sin CUDA propietario: cargar los pesos en transformers con `dtype="bfloat16"` y `device_map="auto"` para validar pipelines antes de portarlos a Tensix.
- Investigación en formatos block floating point: usar los scripts `pack_tensix.py` y `verify_grid.py` para estudiar el empaquetado y la verificación de tensores BFP4/BFP8.
- Despliegue en entornos con restricciones de memoria: la variante bfp8 (9,114 GB) ofrece un equilibrio entre fidelidad y huella, adecuada para nodos con DRAM limitada en aceleradores Tensix.

## Benchmarks y rendimiento

La model card proporciona métricas de divergencia KL frente a BF16, no benchmarks de tareas:

| Formato | Tamaño empaquetado (GB) | KL medio vs BF16 |
|---|---|---|
| bfp4/ (MLP bfloat4_b, atención bfloat8_b) | 6,262 | 0,0470 |
| bfp8/ (atención y MLP bfloat8_b) | 9,114 | 0,00158 |
| BF16 (Qwen2.5-7B-Instruct) | 15,23 | 0 |
| Q4_K_M (llama.cpp) | 4,683 | 0,0369 |

La KL se calcula sobre 16.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: la carpeta bfp4 empaquetada ocupa 6,262 GB y la bfp8 9,114 GB; en transformers los pesos se cargan como bfloat16, por lo que la huella efectiva en GPU se aproxima a la del modelo base (unos 15 GB en BF16) salvo que se use el camino Tensix.
- GPU recomendadas: no especificadas en la model card; para el camino transformers se requiere una GPU con suficiente memoria para cargar el checkpoint en bfloat16 (por ejemplo, A100 40 GB, H100, o GPUs consumer de 24 GB con cuantización adicional).
- ¿Cabe en GPU consumer? No confirmado para el camino transformers; la variante bfp4 empaquetada (6,262 GB) sugiere que sí en GPUs de 8-12 GB si se respeta el formato, pero no se documenta.
- Despliegue: transformers, tt-metal/ttnn, tt-transformers, tt-forge (backend `tt` para `torch.compile`); se requiere tt-metal v0.81.1 y `pjrt-plugin-tt==1.4.0` para el camino PJRT.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4 | 7,6B | 32.768 (heredado) | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (BF16) | 7,6B | 32.768 | BF16 | Apache 2.0 | Hugging Face |
| Q4_K_M de Qwen2.5-7B-Instruct (llama.cpp) | 7,6B | 32.768 | GGUF Q4_K_M | Apache 2.0 | Hugging Face / llama.cpp |

La comparativa se limita al mismo modelo base en distintos formatos; no se dispone de datos de benchmarks de tareas para comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,0470 frente a BF16, superior a la de Q4_K_M (0,0369); puede degradar la calidad en tareas sensibles.
- El idioma declarado en el repo es únicamente inglés; el comportamiento multilingüe del modelo base no está garantizado en esta cuantización.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios realizados por Xylolabs.
- El camino Tensix requiere versiones específicas de software (tt-metal v0.81.1, `pjrt-plugin-tt==1.4.0`), lo que limita la portabilidad.
- No se documentan sesgos específicos de esta cuantización; persisten los del modelo base Qwen2.5-7B-Instruct.
- Riesgo de alucinación inherente al modelo base; la cuantización puede amplificarlo en la variante bfp4.
- El repo tiene 190 descargas y 0 likes, lo que indica validación comunitaria limitada.
- No se han publicado benchmarks de tareas para esta cuantización; la evaluación se limita a la métrica KL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
