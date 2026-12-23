# Strumcat/high-strength-sushi-v2-4B

## Resumen

High Strength Sushi v2 4B es un modelo de lenguaje conversacional de tipo instruct con 4.013.604.864 parametros, desarrollado por el usuario Strumcat y publicado bajo licencia BSD-3-Clause. Se obtiene a partir de un modelo previo de 87,6M de parametros (high-strength-sushi) mediante tecnicas de *upcycling* de anchura y profundidad que preservan la funcion, y posteriormente se entrena sobre una mezcla 1:1 de FineWeb y conversaciones etiquetadas procedentes de SmolTalk (everyday-conversations y smol-magpie-ultra), OASST2 y UltraChat 200k.

El modelo emplea una arquitectura Transformer personalizada (no es un modelo de la libreria transformers) con 30 capas, 24 cabezas de atencion, dimension de embedding de 3072, MLP con SwiGLU y normalizacion RMSNorm. Su tokenizador es `o200k_base` de tiktoken y la longitud de contexto es de solo 512 tokens. El entrenamiento se realizo en una GPU H100 de Modal durante 200 pasos (13,11M de tokens) en unos 24 minutos.

Es relevante como ejemplo de experimento de *upcycling* de un modelo pequeno a uno de 4B con recursos muy limitados, y porque su model card documenta de forma transparente sus limitaciones: el modelo no conoce hechos basicos como la capital de Francia (responde Lyon) y su calidad conversacional es muy limitada. No se trata de un modelo orientado a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer personalizado (TinyLLM4B), 30 capas, 24 cabezas, dim 3072, MLP SwiGLU, RMSNorm |
| Parametros totales | 4.013.604.864 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors y .pt (bf16) |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only de implementacion propia, definido en `llm_4b.py` (clase `TinyLLM4B` y `LLMConfig`), con 30 capas, 24 cabezas de atencion, dimension de embedding de 3072, MLP SwiGLU y normalizacion RMSNorm. El tokenizador es `o200k_base` de tiktoken, con una ventana de contexto de 512 tokens. La cabeza de salida (`lm_head.weight`) esta atada a los embeddings (`tok_emb.weight`), por lo que no se almacena por separado en el fichero safetensors.

El modelo se obtiene por *function-preserving width and depth upcycling* desde high-strength-sushi (87,6M de parametros), un proceso que amplia anchura y profundidad manteniendo el comportamiento inicial. El entrenamiento se realizo en una H100 de Modal durante 200 pasos, lo que supone 13,11M de tokens en aproximadamente 24 minutos, sobre una mezcla 1:1 de FineWeb y conversaciones etiquetadas de SmolTalk (everyday-conversations y smol-magpie-ultra), OASST2 y UltraChat 200k. Las perdidas de validacion reportadas son: FineWeb val loss de 4,7048 a 4,6620, y tagged-instruct val loss de 3,5101 a 3,0057. No se menciona RLHF ni DPO. La plantilla de chat utiliza etiquetas con sangria de cinco espacios (`<start>`, `<system_start>`, `<user_start>`, `<assistant_start>`, `<assistant_end>`, `<end>`), y el modelo aprendio a cerrar sus turnos con dichas etiquetas.

## Capacidades

- Generacion de texto conversacional en ingles, en formato de turnos con plantilla de chat etiquetada.
- Modelo de tipo instruct: responde a instrucciones y conversaciones multi-turno dentro de la plantilla documentada.
- Cierre de turnos aprendido mediante las etiquetas `<assistant_end>` y `<end>`.
- No se documentan capacidades de tool calling, function calling ni uso como agente.
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision ni audio.
- Capacidad multilingue limitada al ingles (idioma declarado: en).
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Experimentacion con tecnicas de upcycling: el modelo sirve como caso de estudio reproducible para investigar como escalar un modelo de 87,6M a 4B preservando la funcion, con una receta completa (codigo, checkpoint y perdidas) publicada.
- Investigacion sobre plantillas de chat y etiquetado de turnos: su plantilla con etiquetas y sangria de cinco espacios permite estudiar como un modelo aprende a cerrar turnos de forma explicita.
- Pruebas de pipelines de inferencia personalizados: al no ser un modelo de transformers, obliga a usar `llm_4b.py` y a cargar pesos con safetensors o torch, lo que lo hace util para validar flujos de carga no estandar.
- Evaluacion de calidad y alucinacion en modelos pequenos: su comportamiento documentado (responde Lyon como capital de Francia) lo convierte en un caso de prueba para detectar alucinaciones y falta de conocimiento factual.
- Docencia y divulgacion: su model card transparente sobre limitaciones y su entrenamiento de 24 minutos en una H100 lo hacen adecuado como ejemplo didactico de entrenamiento a bajo coste.
- Base para experimentos de ajuste fino: al ser un checkpoint completo en `.pt` y safetensors bf16, puede servir como punto de partida para probar tecnicas de fine-tuning en contextos muy acotados de 512 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de validacion durante el entrenamiento:

| Metrica | Valor inicial | Valor final |
|---|---|---|
| FineWeb val loss | 4,7048 | 4,6620 |
| Tagged-instruct val loss | 3,5101 | 3,0057 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8 GB solo para pesos (4,01B parametros x 2 bytes), mas memoria para activaciones y cache KV; con contexto de 512 tokens el overhead es reducido.
- GPU recomendadas: H100 (usada en el entrenamiento), A100 40GB/80GB; cualquier GPU con al menos 10-12 GB de VRAM en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 (por ejemplo RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090); en tarjetas de 8 GB requeriria cuantizacion, aunque no se publican pesos cuantizados.
- Opciones de despliegue: no es compatible con transformers, vLLM, TGI ni Ollama de forma directa; requiere cargar `llm_4b.py` del repositorio y ejecutar inferencia manual con PyTorch y tiktoken, muestreando token a token hasta `<end>`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| High Strength Sushi v2 4B | 4,01B | 512 | BSD-3-Clause | Hugging Face (repo propio) | Arquitectura personalizada, solo ingles, calidad conversacional muy limitada |
| high-strength-sushi (modelo base) | 87,6M | no disponible | no disponible | Hugging Face | Modelo del que deriva por upcycling |
| SmolLM2 1.7B | 1,7B | no disponible en la informacion | no disponible | Hugging Face | Alternativa de tamano similar en la familia Smol; no se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Conocimiento factual muy limitado: la propia model card indica que no sabe cual es la capital de Francia y responde Lyon.
- Riesgo elevado de alucinacion: el ejemplo de la model card sobre como cocinar ramen (mezclando arroz, aceite de oliva y ajo) muestra respuestas incoherentes.
- Contexto muy corto: 512 tokens, insuficiente para la mayoria de aplicaciones de produccion.
- Solo ingles: no hay soporte multilingue declarado.
- Arquitectura no estandar: no es un modelo de transformers, por lo que no funciona con vLLM, TGI, Ollama ni llama.cpp sin adaptaciones; requiere el codigo `llm_4b.py` del repositorio.
- Entrenamiento muy breve: 200 pasos y 13,11M de tokens, lo que explica la baja calidad resultante.
- Licencia BSD-3-Clause: permisiva para uso comercial, pero el modelo no es apto para produccion por su calidad.
- El repositorio tiene 17,3 GB, lo que incluye el checkpoint completo `.pt` ademas de los safetensors.
- El autor indica que el modelo podria actualizarse en el futuro, por lo que el contenido del repositorio puede cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/Strumcat/high-strength-sushi-v2-4B
- Modelo base: https://huggingface.co/Strumcat/high-strength-sushi
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
