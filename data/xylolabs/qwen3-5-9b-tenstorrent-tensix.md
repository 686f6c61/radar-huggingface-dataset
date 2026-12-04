# Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix

## Resumen

Qwen3.5-9B-Tenstorrent-Tensix es una cuantización del modelo Qwen3.5-9B de Qwen Team, adaptada por Xylolabs para su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole, núcleos Tensix). El modelo base es un transformer multimodal de 9.000 millones de parámetros con capacidad image-text-to-text, orientado a agentes multimodales nativos. Esta variante resuelve el problema de desplegar un modelo de ese tamaño en hardware que no es GPU convencional, mediante formatos de bloque en coma flotante (block floating point, BFP) que explotan los formatos nativos bfloat4_b y bfloat8_b de la pila tt-metal/ttnn.

La relevancia de esta ficha es doble: por un lado, documenta una de las primeras cuantizaciones publicadas de un modelo Qwen3.5 para silicio de Tenstorrent; por otro, ofrece una alternativa de inferencia de bajo consumo energético frente a GPUs, con dos niveles de precisión (BFP4 y BFP8) que permiten elegir entre tamaño y fidelidad. El repositorio ocupa 33,2 GB e incluye los pesos en safetensors junto con scripts de empaquetado (`pack_tensix.py`) y verificación (`verify_grid.py`) liberados bajo Apache 2.0.

El modelo conserva la licencia Apache 2.0 del base y se distribuye en dos carpetas separadas (`bfp4/` y `bfp8/`), lo que facilita descargar solo el formato necesario. No se han publicado fichas de idiomas ni benchmarks propios en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas DeltaNet, según nomenclatura de la model card |
| Parametros totales | 9.000 millones (modelo base Qwen3.5-9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el demo de Tenstorrent menciona `traced_128k`, lo que sugiere soporte de hasta 128k tokens, sin confirmación oficial) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención, DeltaNet y MLP; resto en bf16/float32 |
| Idiomas soportados | no disponibles (la evaluación KL usó inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json` / índice de shards) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal de 9B parámetros que, según la nomenclatura de la model card, incorpora capas DeltaNet (una variante de atención lineal/estado recurrente) junto con atención estándar y bloques MLP. La cuantización de Xylolabs no reentrena el modelo: aplica un esquema de block floating point (BFP) sobre las matrices de atención, DeltaNet y MLP, dejando el resto de tensores en bf16 o float32. El formato bfloat4_b y bfloat8_b es nativo de la pila tt-metal/ttnn de Tenstorrent, lo que permite que los pesos se carguen directamente en los núcleos Tensix sin conversión en tiempo de ejecución.

La metodología de cuantización se documenta mediante una métrica de divergencia KL frente al modelo BF16, calculada sobre 16.312 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat. El límite aceptado es 1,5 veces la KL de referencia de Q4_K_M de llama.cpp. Los resultados: BFP4 obtiene una KL media de 0,03473 (ligeramente mejor que Q4_K_M, 0,03669), y BFP8 baja a 0,00074, prácticamente indistinguible del BF16. No se especifica el número de tokens de entrenamiento del modelo base ni si hubo RLHF/DPO, ya que esa información pertenece a la ficha de Qwen3.5-9B y no se incluye aquí.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredadas del modelo base Qwen3.5-9B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite entrada multimodal.
- Capacidad de agente multimodal nativo, según el título del paper citado ("Towards Native Multimodal Agents").
- Soporte de tool calling / function calling: no confirmado explícitamente en la model card, pero esperable en la familia Qwen3.5.
- Modo thinking: no confirmado en la información disponible.
- Multilingüismo: la evaluación KL cubre inglés y coreano; no hay lista oficial de idiomas.
- Ejecución sobre NPU Tenstorrent Wormhole y Blackhole mediante tt-metal/ttnn.
- Dos niveles de precisión seleccionables (BFP4 y BFP8) con distinto compromiso tamaño/fidelidad.

## Casos de uso

- Inferencia de bajo consumo en edge o servidores con NPU Tenstorrent: el formato BFP4 (7,96 GB empaquetados) permite desplegar un modelo de 9B en tarjetas Wormhole o Blackhole sin GPU, reduciendo el consumo energético frente a soluciones equivalentes en CUDA.
- Asistentes multimodales con entrada de imagen: al conservar el pipeline image-text-to-text, se puede usar para descripción de imágenes, extracción de información de capturas o documentos escaneados en flujos de atención al cliente.
- Procesamiento de documentos largos: si se confirma el contexto de 128k tokens que sugiere el demo `traced_128k`, encaja en tareas de resumen y QA sobre contratos, informes o expedientes.
- Evaluación e investigación en cuantización BFP: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y verificar la fidelidad numérica, útil para estudiar el impacto de BFP4/BFP8 en modelos multimodales.
- Despliegue en pipelines de CI/CD para validación de modelos: el formato safetensors con índice de shards y metadatos `quant4.json` facilita la integración en pruebas automatizadas de fidelidad (KL) antes de promover un modelo a producción.
- Prototipado de agentes multimodales en hardware no-NVIDIA: equipos que ya operan clústeres Tenstorrent pueden incorporar un modelo de 9B con capacidades de agente sin depender de GPUs, aprovechando la pila tt-forge.
- Servicio de chat multilingüe inglés-coreano: la evaluación KL sobre coreano sugiere un comportamiento aceptable en ese par de idiomas, aunque no hay garantías formales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica publicada es la divergencia KL frente al modelo BF16:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 | Referencia |
|---|---|---|---|
| BFP4 (`bfp4/`) | 7,962 | 0,03473 | Limite 1,5x Q4_K_M |
| BFP8 (`bfp8/`) | 11,422 | 0,00074 | Limite 1,5x Q4_K_M |
| BF16 (base) | 17,91 | 0 | - |
| Q4_K_M (llama.cpp) | 5,780 | 0,03669 | Referencia de comparacion |

La KL se midió sobre 16.312 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat. No se aportan datos de latencia ni throughput.

## Requisitos de hardware

- VRAM/NPU: el formato BFP4 ocupa 7,96 GB empaquetados; BFP8, 11,42 GB. El modelo completo en BF16 requiere 17,91 GB. El espacio en DRAM del dispositivo Tensix debe cubrir el formato elegido más buffers de activaciones.
- GPU recomendadas: no aplica para la ruta Tensix; para la ruta transformers estándar (cargando `bfp4/` con `dtype="bfloat16"`), se necesita una GPU con al menos ~18 GB de VRAM (RTX 4090 24 GB, A100 40/80 GB, H100).
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) y probablemente en RTX 3090 (24 GB); no en GPUs de 16 GB o menos si se carga en bf16.
- NPUs soportadas: Tenstorrent Wormhole y Blackhole (núcleos Tensix), con tt-metal v0.81.1 según la model card.
- Opciones de despliegue: tt-metal/ttnn (ruta nativa), tt-forge, transformers con `AutoModelForCausalLM` (ruta de compatibilidad), y llama.cpp únicamente para el formato Q4_K_M de referencia (no incluido en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix (BFP4) | 9B | no disponible (demo 128k) | safetensors BFP4 | Apache 2.0 | NPU Tenstorrent |
| Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix (BFP8) | 9B | no disponible (demo 128k) | safetensors BFP8 | Apache 2.0 | NPU Tenstorrent |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | safetensors BF16 | Apache 2.0 | GPU |
| Q4_K_M de llama.cpp (referencia) | 9B | no disponible | GGUF | Apache 2.0 | CPU/GPU |

No se dispone de datos de benchmarks de tareas para comparar rendimiento funcional con alternativas. La comparación se limita a tamaño, formato, licencia y hardware.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL de 0,03473 frente a BF16, superior a la de BFP8 (0,00074); para tareas sensibles a precisión numérica (cálculo, código) conviene usar BFP8.
- No se han publicado evaluaciones de sesgo, toxicidad ni alucinación específicas para esta variante; los riesgos del modelo base se heredan sin mitigación adicional.
- La lista de idiomas no está publicada; solo hay evidencia de evaluación en inglés y coreano, por lo que el rendimiento en castellano u otros idiomas no está verificado.
- El soporte de contexto largo (128k) solo aparece de forma indirecta en el nombre del test `traced_128k`; no está confirmado oficialmente.
- La ruta de ejecución nativa requiere compilar tt-metal v0.81.1 y disponer de hardware Tenstorrent; la ruta transformers es solo de compatibilidad y no aprovecha los núcleos Tensix.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` para conocer los cambios respecto al modelo base.
- El repositorio mezcla dos formatos (BFP4 y BFP8) desde el 27 de noviembre de 2026; descargar la carpeta completa consume 33,2 GB, por lo que conviene usar `--include` para bajar solo el formato deseado.
- No hay garantías de que el modelo funcione en versiones distintas de tt-metal o en futuras revisiones de Wormhole/Blackhole.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix/blob/main/LICENSE
