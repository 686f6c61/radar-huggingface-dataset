# xv0y5ncu/SmolLM2-135M-Instruct-GLQ-4bpw

## Resumen

SmolLM2-135M-Instruct-GLQ-4bpw es una version cuantizada del modelo instructivo SmolLM2-135M-Instruct de HuggingFaceTB, publicada por el usuario xv0y5ncu. La cuantizacion se ha realizado con GLQ (Golay-Leech Quantization), un esquema que codifica los pesos sobre la red de Leech y el codigo de Golay, con un ratio nominal de 4 bits por peso (bpw). El resultado es un checkpoint de transformers en formato safetensors que ocupa 0,2 GB en el repositorio del Hub.

El modelo base es un transformer decoder-only de 135 millones de parametros (95.669.568 parametros reportados en los metadatos del Hub, cifra que corresponde al checkpoint cuantizado empaquetado) afinado para seguir instrucciones y sostener conversaciones. Es relevante porque permite ejecutar un modelo de chat minimo en hardware muy modesto, si bien el autor advierte de que esta build ha quedado sustituida por una version con RHT block-diagonal que corrige el sobrecoste de almacenamiento.

Existe una advertencia tecnica importante: el propio autor indica en la model card que esta version quedo superada por `xv0y5ncu/SmolLM2-135M-Instruct-GLQ-block-diagonal-4bpw`, ya que el padding de la FHT potencia-de-dos se almacenaba como bits reales y la tasa efectiva no es de 4,0 bpw sino de aproximadamente 10,07 bpw segun el aviso de version sustituida (la nota adicional de la misma tarjeta habla de unos 6,4 bpw efectivos por el padding de hidden_size=576 a 1024). Los pesos se mantienen disponibles para no romper referencias existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia llama) con cuantizacion GLQ sobre red de Leech y codigo de Golay |
| Parametros totales | 95.669.568 (según metadatos del Hub del checkpoint cuantizado); 135M en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GLQ a 4 bpw nominales (tasa efectiva reportada de ~10,07 bpw en el aviso de sustitucion y ~6,4 bpw en la nota de padding) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia llama, base de la serie SmolLM2 de HuggingFaceTB. El checkpoint aqui descrito no se ha entrenado desde cero: parte de `HuggingFaceTB/SmolLM2-135M-Instruct`, ya afinado para instrucciones, y aplica una cuantizacion post-entrenamiento con GLQ (Golay-Leech Quantization) a 4 bits por peso nominales.

La particularidad tecnica de GLQ es el uso de la red de Leech y el codigo de Golay como reticulado de cuantizacion, junto con una transformada rapida de Hadamard (FHT) cuya longitud debe ser potencia de dos. Esto obliga a rellenar dimensiones: en este checkpoint, `hidden_size=576` se relleno hasta 1024, lo que eleva la tasa efectiva de almacenamiento muy por encima de los 4 bpw nominales. El autor documenta esa perdida y publica una build posterior con RHT block-diagonal que elimina el desperdicio. No consta informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni la presencia de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instructivo (pipeline `text-generation`, etiqueta `conversational`).
- Seguimiento de instrucciones y respuesta a prompts de tipo chat gracias al ajuste instructivo del modelo base.
- Razonamiento basico y respuesta a preguntas simples, limitado por el tamano de 135M de parametros.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; es un modelo solo de texto.

## Casos de uso

- Clasificacion y enrutado de texto en produccion: con 135M de parametros y un checkpoint de 0,2 GB, el modelo puede usarse como clasificador ligero o para decidir a que flujo deriva una consulta, ejecutandose en CPU o en una GPU pequena.
- Chat de bajo coste en entornos embebidos: util como asistente conversacional minimo en dispositivos con pocos recursos donde no cabe un modelo de varios miles de millones de parametros.
- Generacion de borradores cortos y autocompletado: adecuado para tareas de continuacion de texto breve o resumenes muy concisos en herramientas locales.
- Prototipado de pipelines de cuantizacion GLQ: sirve para validar la integracion `glq.hf_integration` con transformers >= 5.0 y vLLM antes de pasar a modelos mayores con el mismo esquema.
- Pruebas de inferencia con vLLM y TGI: el tag `endpoints_compatible` y el soporte de `--quantization glq` lo hacen util para validar despliegues de servidor con cuantizacion de reticulado.
- Experimentacion academica con cuantizacion de extrema baja precision: permite medir el impacto real del padding de la FHT sobre el rendimiento y la tasa efectiva de bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,2 GB en safetensors; en fp16 con los pesos descomprimidos cabe holgadamente en menos de 1 GB de VRAM (el modelo base de 135M en fp16 ocupa unos 270 MB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en GPU de datacenter (A100, H100) aunque estan muy sobredimensionadas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: vLLM con `vllm serve xv0y5ncu/SmolLM2-135M-Instruct-GLQ-4bpw --quantization glq`; transformers >= 5.0 con el paquete `glq >= 0.2.8` (`pip install 'glq[vllm]'`); text-generation-inference segun los tags del Hub. llama.cpp, Ollama y GGUF no estan soportados en esta build.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xv0y5ncu/SmolLM2-135M-Instruct-GLQ-4bpw | 135M (95,7M metadatos cuantizados) | no disponible | GLQ 4 bpw nominal (~10,07 bpw efectivos) | apache-2.0 | Hugging Face (sustituido por la variante block-diagonal) |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | no disponible | fp32/bf16 original | apache-2.0 | Hugging Face |
| xv0y5ncu/SmolLM2-135M-Instruct-GLQ-block-diagonal-4bpw | 135M | no disponible | GLQ 4 bpw sin desperdicio de padding | apache-2.0 | Hugging Face (recomendado por el autor) |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible | fp16 / GPTQ / AWQ | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El autor marca esta build como sustituida: la tasa efectiva real es de ~10,07 bpw (frente a los 4,0 bpw nominales) por el padding de la FHT almacenado como bits reales, por lo que no ofrece la compresion esperada.
- Modelo de 135M de parametros: capacidad de razonamiento, conocimiento del mundo y calidad de generacion muy limitadas en comparacion con modelos de miles de millones de parametros; riesgo alto de alucinacion y de respuestas incoherentes en tareas complejas.
- Requiere `transformers >= 5.0`, `torch >= 2.0` y `glq >= 0.2.8`; no es compatible con llama.cpp, Ollama ni con las herramientas GGUF habituales.
- Idiomas soportados no documentados en la informacion disponible; el comportamiento multilingue no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del proyecto SmolLM2.
- No hay datos publicados de benchmarks ni de contexto maximo que permitan estimar su calidad en produccion.
- Sin soporte documentado de tool calling, agentes ni modo de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/SmolLM2-135M-Instruct-GLQ-4bpw
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Build sustituta (block-diagonal): https://huggingface.co/xv0y5ncu/SmolLM2-135M-Instruct-GLQ-block-diagonal-4bpw
- Repositorio GLQ: https://github.com/cnygaard/glq
