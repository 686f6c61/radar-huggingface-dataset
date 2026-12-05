# Trre76/arabic-coder

## Resumen

arabic-coder es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-1.5B, publicado por el usuario Trre76 en Hugging Face y distribuido exclusivamente en formato GGUF cuantizado (Q4_K_M) para su uso con llama.cpp. El modelo parte de la arquitectura Qwen2 de Alibaba, un transformer decoder-only de 1.543.714.304 parametros, y ha sido entrenado y convertido mediante la libreria Unsloth, que acelera el proceso de fine-tuning y la exportacion a GGUF.

El proposito declarado, a juzgar por el nombre, es la generacion de codigo en contexto arabe, aunque la model card no documenta el dataset de entrenamiento, los idiomas soportados ni los resultados obtenidos. Se trata de un modelo de muy reciente creacion (diciembre de 2026 segun los metadatos) con cero descargas y cero likes en el momento de redactar esta ficha, por lo que no existe validacion comunitaria alguna.

Su relevancia practica es limitada y debe evaluarse con cautela: al derivar de Qwen2.5-Coder-1.5B hereda las capacidades base de ese modelo, pero no hay evidencia publicada de que el ajuste fino haya mejorado el rendimiento en arabe ni en codigo. Es util como punto de partida para experimentacion local en hardware modesto gracias a su tamano reducido y su cuantizacion 4-bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivado de Qwen2.5-Coder-1.5B |
| Parametros totales | 1.543.714.304 (aprox. 1,5 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-Coder-1.5B soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible (el nombre sugiere arabe e ingles, sin confirmacion) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen2.5-Coder-1.5B, que emplea la arquitectura Qwen2: un transformer decoder-only con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU. El contexto nativo del modelo base es de 32.768 tokens, ampliable mediante RoPE scaling, aunque la model card no confirma que se haya preservado esa ventana tras el ajuste.

El entrenamiento se realizo con Unsloth, segun la model card, lo que implica tecnicas de optimizacion de memoria y velocidad (kernels Triton personalizados, posiblemente LoRA o QLoRA, aunque no se especifica). No se documenta el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO ni ninguna innovacion tecnica adicional. La informacion sobre el proceso de ajuste es practicamente inexistente.

## Capacidades

- Generacion de texto y codigo: hereda las capacidades de Qwen2.5-Coder-1.5B para autocompletado, generacion y explicacion de codigo en multiples lenguajes de programacion.
- Razonamiento y matematicas: capacidades basicas de un modelo de 1,5B, adecuadas para tareas sencillas pero limitadas en razonamiento complejo.
- Soporte de tool calling: no confirmado en la model card; el modelo base Qwen2.5-Coder lo soporta, pero no hay garantia tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: presumiblemente arabe e ingles por el nombre, sin documentacion.
- Capacidades especiales: no se documenta modo thinking, vision ni audio. El ejemplo de la model card menciona llama-mtmd-cli para modelos multimodales, pero este modelo es solo de texto.

## Casos de uso

- Experimentacion local con llama.cpp: el modelo cabe en cualquier GPU consumer con 4 GB o mas de VRAM en cuantizacion Q4_K_M, lo que permite probar generacion de codigo en un portatil sin infraestructura dedicada.
- Prototipado de asistentes de codigo para arabe: se puede usar como base para evaluar si el ajuste fino mejora la generacion de codigo con instrucciones en arabe, comparando contra el modelo base.
- Autocompletado en editores ligeros: con 1,5B parametros y Q4_K_M, la latencia en CPU es aceptable para sugerencias de linea en entornos con recursos limitados.
- Educacion y demostraciones: util para talleres sobre fine-tuning y exportacion a GGUF con Unsloth, ya que el repositorio sirve como ejemplo del flujo completo.
- Generacion de scripts y snippets: para tareas de codigo cortas y bien delimitadas (funciones, expresiones regulares, consultas SQL) donde un modelo pequeno es suficiente.
- Evaluacion comparativa de ajustes finos: sirve como caso de estudio para medir el impacto de un fine-tuning no documentado frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,5 GB con Q4_K_M (el archivo pesa alrededor de 1 GB), mas overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sobradamente.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (mediante importacion del GGUF), y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput estimados: no disponibles; con 1,5B en Q4_K_M se espera decenas de tokens por segundo en GPU consumer y varios tokens por segundo en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Trre76/arabic-coder | 1,5B | no disponible | no disponible | GGUF Q4_K_M | Fine-tuning no documentado |
| Qwen2.5-Coder-1.5B | 1,5B | 32.768 | Apache 2.0 | safetensors, GGUF | Modelo base, benchmarks publicados |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | safetensors, GGUF | Version instruida oficial |
| DeepSeek-Coder-1.3B | 1,3B | 16.384 | DeepSeek License | safetensors | Alternativa de tamano similar |

La comparativa se limita a datos del modelo base, ya que no hay informacion sobre el rendimiento del ajuste fino. Cualquier uso en produccion deberia contrastarse contra Qwen2.5-Coder-1.5B-Instruct, que cuenta con benchmarks oficiales y licencia clara.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5-Coder hereda los sesgos del dataset original de Alibaba, no evaluados en este ajuste.
- Riesgo de alucinacion: alto en un modelo de 1,5B, especialmente en tareas de razonamiento complejo o codigo con dependencias externas.
- Limitaciones de contexto o idioma: no se confirma la ventana de contexto tras el ajuste; el soporte de arabe no esta verificado ni cuantificado.
- Restricciones de licencia: la licencia no esta disponible, lo que impide determinar si el uso comercial es legal. No usar en produccion sin aclarar este punto con el autor.
- Caveats para produccion: cero descargas y cero likes indican ausencia total de validacion; no hay benchmarks, ni dataset documentado, ni garantia de calidad. El repositorio solo contiene un archivo GGUF, sin pesos originales ni codigo de entrenamiento.
- El ejemplo de la model card menciona llama-mtmd-cli para modelos multimodales, lo que puede confundir; este modelo es solo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Trre76/arabic-coder
- Unsloth (herramienta de entrenamiento y conversion): https://github.com/unslothai/unsloth
- Modelo base Qwen2.5-Coder-1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- llama.cpp (runtime de inferencia): https://github.com/ggml-org/llama.cpp
