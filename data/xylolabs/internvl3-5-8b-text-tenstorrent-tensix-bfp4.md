# Xylolabs/InternVL3.5-8B-Text-Tenstorrent-Tensix-BFP4

## Resumen

InternVL3.5-8B-Text-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo de lenguaje (solo la torre de texto) de OpenGVLab/InternVL3_5-8B, publicada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix mediante el stack tt-metal/ttnn. El modelo base InternVL3.5 es un modelo multimodal desarrollado por OpenGVLab (Shanghai AI Lab) que combina un componente de lenguaje preentrenado Qwen3 con una torre de vision; esta publicacion elimina la torre de vision, el proyector y las entradas de imagen o video, conservando unicamente la parte textual de 8.190.735.360 parametros.

La relevancia de esta ficha radica en que no se trata de una cuantizacion convencional (GPTQ/AWQ/GGUF) sino de un formato de coma flotante por bloques (block floating point, BFP4) disenado especificamente para el silicio Tensix de Tenstorrent, que carece de unidades de punto flotante escalar tradicionales y opera con formatos como bfloat4_b y bfloat8_b. El repositorio incluye los pesos en safetensors organizados por capas, un fichero quant4.json con el formato asignado a cada matriz, y scripts de empaquetado y verificacion (pack_tensix.py, verify_grid.py) para validar el round-trip en dispositivo.

El modelo se distribuye bajo licencia Apache 2.0 (heredada del base y del componente Qwen3), con un tamano de repositorio de 16,4 GB y un subconjunto text-bfp4 de 6,397 GB empaquetado. La calidad de la cuantizacion se reporta mediante divergencia KL frente a BF16 (0,04864 sobre 15.976 posiciones de texto en ingles y coreano), lo que permite comparar directamente con la variante Q4_K_M de llama.cpp del mismo autor (0,05391).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM como componente de lenguaje del base InternVL3.5); cuantizacion block floating point para Tensix |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto en bf16); tambien existe variante Q4_K_M para llama.cpp publicada por el mismo autor |
| Idiomas soportados | multilingue (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (subconjunto text-bfp4/), con metadatos quant4.json e indice model.safetensors.index.json |

## Arquitectura y entrenamiento

El modelo base InternVL3.5-8B emplea una arquitectura multimodal en la que un componente de lenguaje preentrenado (Qwen3) se combina con una torre de vision y un proyector. Esta publicacion conserva exclusivamente la parte textual: la model card indica explicitamente que la torre de vision, el proyector y las entradas de imagen o video no estan incluidos. El modelo se carga como Qwen3ForCausalLM sin necesidad de codigo remoto, y reutiliza el tokenizador y la plantilla de chat del repositorio base.

La innovacion tecnica principal no reside en el entrenamiento sino en el esquema de cuantizacion: las matrices de atencion y MLP se almacenan en bfloat4_b (block floating point de 4 bits con exponente compartido por bloque), mientras que el resto de tensores permanece en bf16. El repositorio incluye un fichero quant4.json que mapea cada capa y submodulo a su formato, y scripts que empaquetan las matrices en el layout TILE_LAYOUT de ttnn y verifican la equivalencia exacta tras el round-trip en dispositivo Tensix. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto en modo chat y en modo plano, con plantilla de chat compatible con el repositorio base.
- Razonamiento y respuesta a preguntas de proposito general, heredados del componente Qwen3 del base.
- Capacidades multilingues (la evaluacion de la cuantizacion cubre ingles y coreano; el base se declara multilingue).
- Ejecucion en hardware Tenstorrent Tensix mediante ttnn, con soporte de bfloat4_b y bfloat8_b.
- Carga estandar en transformers con dtype bfloat16 y device_map auto.
- No incluye vision: al haberse eliminado la torre de vision, el proyector y las entradas de imagen o video, el modelo no procesa imagenes ni video.
- Soporte de tool calling, function calling y comportamiento agentico: no disponible en la informacion proporcionada para esta variante.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso de uso principal es ejecutar un modelo de 8B en tarjetas Tensix (por ejemplo, Wormhole o Blackhole) aprovechando el formato bfloat4_b nativo, reduciendo el peso empaquetado a 6,397 GB y evitando conversiones en tiempo de ejecucion.
- Investigacion en cuantizacion BFP: los scripts pack_tensix.py y verify_grid.py permiten reproducir el empaquetado y validar la fidelidad numerica (round-trip exacto) de cada matriz, lo que sirve para estudiar el impacto del block floating point en la calidad.
- Evaluacion comparativa de formatos: la metrica de divergencia KL frente a BF16 (0,04864) y la comparacion con Q4_K_M (0,05391) permiten usar este modelo como referencia en estudios de compresion y seleccion de formato.
- Generacion de texto multilingue en produccion: con licencia Apache 2.0 y pesos safetensors, puede integrarse en servicios de generacion de texto en ingles y coreano sin restricciones de uso comercial.
- Prototipado en transformers: la carga directa como Qwen3ForCausalLM con bfloat16 facilita validar respuestas y plantillas de chat antes de portar la inferencia al dispositivo Tensix.
- Base para pipelines de texto sin vision: en escenarios donde solo se necesita el componente linguistico de InternVL3.5 (por ejemplo, asistentes textuales o clasificacion de texto), esta variante evita cargar la torre de vision y reduce el consumo de memoria.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 (text-bfp4) | 0,04864 |
| Divergencia KL media frente a BF16 (Q4_K_M, llama.cpp) | 0,05391 |
| Cobertura de la evaluacion KL | 15.976 posiciones de texto en ingles y coreano, en formato plano y chat |
| Tamano empaquetado text-bfp4 | 6,397 GB |
| Tamano empaquetado Q4_K_M | 5,03 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en transformers: al cargarse con dtype bfloat16, los 8.190.735.360 parametros requieren aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda GPU con 24 GB o mas (RTX 4090, A100 40 GB, H100).
- Ejecucion en Tensix: el subconjunto text-bfp4 (6,397 GB empaquetado) esta pensado para aceleradores Tenstorrent con soporte de bfloat4_b en ttnn; el repositorio incluye el flujo de empaquetado y verificacion en dispositivo.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas para la carga en bf16; la variante Q4_K_M (5,03 GB) del mismo autor esta pensada para llama.cpp en hardware mas modesto.
- Opciones de despliegue: transformers (carga estandar como Qwen3ForCausalLM), ttnn/tt-metal para Tensix, y llama.cpp mediante la variante Q4_K_M publicada en el repositorio GGUF del mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternVL3.5-8B-Text-Tenstorrent-Tensix-BFP4 (esta ficha) | 8.190.735.360 | no disponible | safetensors, BFP4 (bfloat4_b) | Apache 2.0 | Hugging Face, 39 descargas |
| InternVL3.5-8B-GGUF (Q4_K_M, mismo autor) | 8.190.735.360 (base) | no disponible | GGUF, Q4_K_M | Apache 2.0 | Hugging Face |
| OpenGVLab/InternVL3_5-8B (base) | 8.190.735.360 (texto) + torre de vision | no disponible | safetensors, bf16 | Apache 2.0 | Hugging Face |

La comparacion con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no incluye vision: la torre de vision, el proyector y las entradas de imagen o video fueron eliminados, por lo que no puede procesar imagenes ni video a pesar de provenir de un modelo multimodal.
- La cuantizacion BFP4 introduce una divergencia respecto a BF16 (KL 0,04864); no es una copia exacta del base y puede degradar tareas sensibles a la precision numerica.
- La evaluacion de la cuantizacion se limita a 15.976 posiciones de texto en ingles y coreano; no hay evidencia publicada sobre otros idiomas ni sobre tareas de razonamiento o codigo.
- El formato bfloat4_b esta ligado al stack ttnn/tt-metal de Tenstorrent; fuera de ese hardware la ejecucion requiere la variante Q4_K_M o la carga en bf16.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni limitaciones de contexto del modelo base en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE del repositorio lista los cambios realizados sobre el base y debe conservarse.
- El modelo se carga como Qwen3ForCausalLM; cambios en versiones futuras de transformers o ttnn podrian afectar a la compatibilidad.
- El repositorio tiene un numero muy bajo de descargas (39) y ningun like, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/InternVL3.5-8B-Text-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Variante GGUF Q4_K_M del mismo autor: https://huggingface.co/Xylolabs/InternVL3.5-8B-GGUF
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper InternVL3.5: arXiv:2508.18265 (https://arxiv.org/abs/2508.18265)
