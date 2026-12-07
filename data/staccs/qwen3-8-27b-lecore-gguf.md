# staccs/Qwen3.8-27B-lecore-GGUF

## Resumen

Qwen3.8-27B-lecore-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen3.8-27B, publicada por el usuario staccs bajo licencia Apache 2.0. El modelo base, desarrollado por el equipo Qwen, es un transformer híbrido de aproximadamente 26.900 millones de parámetros (26,9 B) que combina capas de atención convencional con capas Gated-DeltaNet, una variante de atención lineal con estado recurrente. Esta exportación está pensada exclusivamente para inferencia de texto en llama.cpp, Ollama y LM Studio.

El repositorio ofrece dos ficheros: una cuantización Q4_K_M estándar de llama.cpp (16,55 GB) y una variante denominada lecore-mix (15,48 GB) que, según el autor, asigna a cada tensor lineal un tipo K-quant distinto en función de una medición de daño KL. No obstante, la propia model card reconoce que todos los tensores lineales acabaron recibiendo 4 bits, por lo que en la práctica lecore-mix es una build Q4_K uniforme con capa de salida Q6_K. No se incluyen la torre de visión ni la cabeza MTP del modelo original: esta exportación es solo texto.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas cuantizaciones GGUF publicadas de un modelo de ~27 B con capas híbridas SSM/atención; por otro, sirve de advertencia sobre repositorios que mezclan cuantización legítima con capas de marketing ajenas al modelo (criptomoneda "Qwencoin", circuitos Lean 4, verificación de pesos) que no aportan nada al rendimiento y que conviene ignorar en una evaluación técnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención y capas Gated-DeltaNet (atención lineal con estado) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens en el ejemplo de llama-server de la model card; contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (estándar) y lecore-mix (mezcla K-quant, en la práctica Q4_K uniforme con salida Q6_K) |
| Idiomas soportados | Inglés (etiqueta `en` en el repo); cobertura multilingüe del modelo base no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); existe una exportación MLX del mismo autor |
| Tamano del repo | 35,1 GB |
| Tamano de ficheros | Q4_K_M: 16,55 GB; lecore-mix: 15,48 GB |
| RAM/VRAM minima indicada | 22 GiB+ (Q4_K_M); 21 GiB+ (lecore-mix) |
| Modalidad | Solo texto (sin torre de visión ni cabeza MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida: alterna capas de atención transformer clásica con capas Gated-DeltaNet, un mecanismo de atención lineal con estado recurrente que reduce el coste de memoria del KV cache en contextos largos. Esta exportación cuantiza todas las capas lineales, incluidas las de Gated-DeltaNet, tensor a tensor con K-quants de llama.cpp. El autor declara que no se ha modificado ningún bit de los pesos base ni se ha reentrenado el modelo: solo se ha aplicado cuantización post-entrenamiento desde los pesos bf16 originales.

No se dispone en la informacion proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base pasó por RLHF, DPO u otras etapas de alineamiento. La model card del repositorio cuantizado no los reproduce. La innovación técnica destacable de esta exportación concreta es la asignación de bits por tensor basada en una medición de daño KL (denominada leCore), aunque el resultado práctico es una cuantización Q4_K uniforme, según admite el propio autor. El repositorio incluye además ficheros auxiliares de "circuitos" (safetensors con hashes SHA-256 y comprobadores Lean 4) que no forman parte del grafo del modelo y no afectan a la inferencia.

## Capacidades

- Generación de texto conversacional y de formato largo en inglés, con soporte de plantilla de chat vía `--jinja`.
- Razonamiento y respuesta a preguntas de conocimiento general (MMLU evaluado en subconjuntos).
- Resolución de problemas matemáticos de varios pasos (GSM8K evaluado en subconjuntos).
- Contexto largo de hasta 65.536 tokens en la configuración de ejemplo, adecuado para documentos extensos y conversaciones multi-turno.
- Compatibilidad con la API `/v1` de OpenAI a través de llama-server, lo que permite integrarlo en clientes existentes.
- No incluye visión: la torre multimodal del modelo base no está en esta exportación.
- No incluye la cabeza MTP (multi-token prediction), por lo que no se puede usar decodificación especulativa nativa del modelo.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta exportación.
- Capacidades de agente multi-paso: no documentadas en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en inglés: con 65.536 tokens de contexto y un peso de ~15,5 GB, el modelo cabe en equipos con 22 GiB de RAM/VRAM y permite mantener conversaciones largas sin salir del hardware del usuario.
- Procesamiento de documentos extensos: informes, contratos o artículos de decenas de miles de tokens pueden cargarse en una sola ventana de contexto para resumen y extracción de datos.
- Generación de código en local: el modelo base Qwen es competente en programación; esta build Q4_K permite ejecutarlo en estaciones de trabajo sin GPU de datacenter, integrándolo en editores vía API compatible con OpenAI.
- Razonamiento matemático y tutoría: los resultados de GSM8K en subconjuntos (flexible 89,0 % en la exportación MLX) lo hacen utilizable para resolver y explicar problemas paso a paso.
- Prototipado de pipelines RAG: al exponer `/v1`, se puede conectar a frameworks de orquestación (LangChain, LlamaIndex) para responder sobre bases documentales locales.
- Despliegue en Mac con Apple Silicon: el fichero lecore-mix de 15,48 GB está pensado para caber en un Mac de 36 GB de memoria unificada, según la propia model card.
- Evaluación y experimentación con cuantización: útil para investigadores que quieran comparar Q4_K_M estándar frente a la asignación por tensor de leCore en un modelo híbrido con capas SSM.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la exportación MLX del mismo autor, no a estos ficheros GGUF. Se obtuvieron con lm-eval-harness 0.4.9 sobre los pesos dequantizados a bf16 en GPU, usando subconjuntos (10 preguntas por asignatura en MMLU, 100 problemas en GSM8K), por lo que el margen de ruido es de ±2 a 4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore MLX export (referencia, no son estos GGUF) | 84,9 % | 91,0 % | 89,0 % |
| stock 3-bit affine, group 64 (simulado) | 81,4 % | 60,0 % | 62,0 % |

No se han publicado resultados de benchmarks de los ficheros GGUF de este repositorio en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM mínima indicada por el autor: 22 GiB+ para Q4_K_M (16,55 GB de fichero) y 21 GiB+ para lecore-mix (15,48 GB).
- GPU de datacenter: A100 40 GB, H100 80 GB o L40S 48 GB ejecutan el modelo completo en VRAM con contexto largo.
- GPU de consumo: una RTX 4090 (24 GB) puede cargar Q4_K_M en VRAM, aunque el contexto de 65.536 tokens consume KV cache adicional y puede requerir descarga parcial a RAM del sistema.
- Apple Silicon: la model card indica que lecore-mix cabe en un Mac de 36 GB de memoria unificada.
- Despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (`ollama run hf.co/...`), LM Studio y cualquier runtime compatible con GGUF. El autor menciona también vLLM y SGLang para los pesos originales, pero no confirma soporte GGUF en ellos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-lecore-GGUF (este) | ~26,9 B | 65.536 en ejemplo | Apache 2.0 | GGUF | Solo texto, Q4_K_M y lecore-mix |
| Qwen/Qwen3.8-27B (base) | ~26,9 B | No disponible | Apache 2.0 | safetensors bf16 | Incluye visión y cabeza MTP; requiere ~54 GB en bf16 |
| staccs/Qwen3.8-27B-lecore-mlx | ~26,9 B | No disponible | Apache 2.0 | MLX | Misma base, para Apple Silicon; tiene los benchmarks medidos |
| Cuantizaciones GGUF oficiales de Qwen | No disponible | No disponible | Apache 2.0 | GGUF | No se ha verificado su existencia en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con otras familias de modelos del mismo tamaño en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: no incluye torre de visión ni cabeza MTP; no se puede usar para tareas multimodales ni decodificación especulativa nativa.
- Idioma: el repositorio está etiquetado únicamente como inglés; el rendimiento en castellano no está documentado y puede degradarse respecto al modelo base.
- La variante lecore-mix no es realmente una mezcla por tensor: el autor confirma que todos los tensores lineales recibieron 4 bits, por lo que su ventaja frente a Q4_K_M estándar es marginal o nula.
- Los benchmarks publicados corresponden a la exportación MLX, no a estos GGUF; no se puede asumir que los ficheros GGUF rindan igual.
- Los benchmarks usan subconjuntos pequeños (10 preguntas por asignatura, 100 problemas), con ruido de ±2 a 4 puntos.
- Riesgo de alucinación: inherente a los modelos de lenguaje de esta escala; no hay datos específicos de calibración en la informacion proporcionada.
- Sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base.
- El repositorio incluye capas de marketing y componentes ajenos al modelo (criptomoneda Qwencoin, circuitos Lean 4, verificadores) que no aportan rendimiento y que conviene tratar con escepticismo; no son necesarios para la inferencia.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base Qwen por si imponen condiciones adicionales de atribución.
- La cuantización Q4 puede degradar tareas sensibles a precisión (matemáticas complejas, código de baja frecuencia) frente a bf16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.8-27B-lecore-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Exportación MLX del mismo autor: https://huggingface.co/staccs/Qwen3.8-27B-lecore-mlx
- Chat web del autor: https://aichat.fyi/?model=staccs/Qwen3.8-27B-lecore-GGUF
- Colección Qwencoin Universal Models: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Colección Leanify: https://huggingface.co/collections/staccs/leanify-6b14afe133d79537dcc10c04
- Leanify-1-Kernel: https://huggingface.co/staccs/Leanify-1-Kernel
- Verificador de circuitos en el navegador: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Código fuente del autor: https://github.com/staccdotsol/qwencoin
