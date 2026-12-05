# Xylolabs/gemma-4-31B-Tenstorrent-Tensix

## Resumen

Gemma-4-31B-Tenstorrent-Tensix es una cuantización del modelo google/gemma-4-31B realizada por Xylolabs para su ejecución sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El objetivo no es otro que hacer viable la inferencia de un modelo de 31.000 millones de parámetros en hardware de aceleración no-GPU, empleando formatos de bloque en coma flotante (block floating point) nativos del silicio Tensix: bfloat8_b y bfloat4_b.

El repositorio incluye dos variantes empaquetadas. La variante BFP8 mantiene atención y MLP en bfloat8_b con el resto en bf16, ocupa 33,938 GB y presenta una divergencia media de KL de 0,00154 frente al modelo BF16 de referencia. La variante BFP4 rebaja el MLP a bfloat4_b, ocupa 23,534 GB y eleva la KL media a 0,02813. La evaluación de la divergencia se realizó sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano).

Se trata de un modelo multimodal de tipo image-text-to-text, derivado del Gemma 4 de Google, distribuido bajo licencia Apache 2.0 y publicado con scripts propios de empaquetado y verificación (`pack_tensix.py`, `verify_grid.py`) que permiten validar el round-trip de los pesos en el dispositivo. Es relevante para quienes despliegan modelos abiertos en aceleradores Tensix o necesitan reducir huella de memoria sin salir del ecosistema transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivado de google/gemma-4-31B |
| Parametros totales | 31.000 millones (según denominación del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (atención y MLP bfloat8_b, resto bf16) y BFP4 (MLP bfloat4_b, atención bfloat8_b, resto bf16) |
| Idiomas soportados | no disponible en la información; la evaluación KL cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para ttnn; carpetas `bfp4/` y `bfp8/`) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-31B, un transformer multimodal descrito en el Gemma 4 Technical Report (arXiv:2607.02770). Esta ficha cubre exclusivamente la cuantización de Xylolabs, no el entrenamiento original: no se dispone de datos sobre número de tokens, composición del dataset ni fases de RLHF/DPO en la información proporcionada.

La innovación técnica reside en el esquema de cuantización por bloques en coma flotante (block floating point, BFP) alineado con el formato nativo de las NPU Tensix. Cada matriz se empaqueta con un formato declarado en `quant4.json` y se convierte a tensores ttnn con layout TILE y memoria DRAM. La variante BFP4 aplica bfloat4_b solo a las proyecciones del MLP, manteniendo la atención en bfloat8_b para preservar calidad. El repositorio incluye verificación de igualdad exacta entre el tensor empaquetado y su reconstrucción en torch, además de un script de verificación sobre la malla de dispositivos.

## Capacidades

- Generación de texto autoregresiva: el modelo es la versión preentrenada, continúa texto y no incluye plantilla de chat.
- Procesamiento image-text-to-text según el pipeline declarado, heredado del modelo base.
- Razonamiento y conocimiento general propios de Gemma 4 (no verificados en esta ficha).
- Ejecución sobre NPU Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal.
- Compatibilidad con transformers para carga en bf16 sobre GPU/CPU mediante `device_map="auto"`.
- Idiomas: no disponible; la evaluación de fidelidad cubre inglés y coreano.
- Tool calling, agentes y modos de razonamiento especiales: no disponible en la información.

## Casos de uso

- Despliegue en aceleradores Tensix: cargar la carpeta `bfp8/` o `bfp4/` en una NPU Wormhole o Blackhole para servir inferencia de un modelo de 31B sin GPU, usando los scripts de empaquetado incluidos.
- Investigación en cuantización BFP: comparar la divergencia KL de BFP4 (0,02813) y BFP8 (0,00154) frente a BF16 para estudiar el impacto del block floating point en modelos multimodales.
- Generación de texto sin instrucciones: al ser un modelo preentrenado sin plantilla de chat, encaja en tareas de continuación de texto, completado y generación libre en pipelines de evaluación.
- Validación de portabilidad de pesos: usar `verify_grid.py` con `--device` para comprobar el round-trip exacto de cada matriz empaquetada antes de poner un clúster en producción.
- Prototipado multimodal: aprovechar el pipeline image-text-to-text del modelo base para experimentos de descripción de imágenes o respuesta a preguntas visuales en hardware de bajo consumo relativo.
- Evaluación comparativa de hardware: medir latencia y throughput de un 31B en Tensix frente a alternativas GPU, sirviendo el mismo modelo base con distintos formatos de cuantización.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de cuantización (divergencia KL media frente a BF16 sobre 8.184 posiciones de inglés y coreano), no benchmarks de tareas.

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP bfloat4_b; atención bfloat8_b; resto bf16 | 23,534 | 0,02813 |
| Xylolabs BFP8 | Atención y MLP bfloat8_b; resto bf16 | 33,938 | 0,00154 |

El límite de aceptación declarado es 1,5 veces la KL de la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Huella de pesos: 23,534 GB (BFP4) y 33,938 GB (BFP8) empaquetados; el repositorio completo ocupa 124,0 GB.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, mediante tt-metal y ttnn.
- GPU: la carga vía transformers en bf16 requiere memoria suficiente para 31B parámetros en bf16 (aproximadamente 62 GB de pesos), por lo que no cabe en GPUs de consumo de 24 GB sin cuantización adicional.
- Despliegue: ttnn (nativo), transformers con `device_map="auto"`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-Tenstorrent-Tensix | 31B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| google/gemma-4-31B | 31B | no disponible | BF16, GPU/TPU | Apache 2.0 (según card citada) | Hugging Face |
| Cuantizaciones GGUF Q4_K_M de gemma-4-31B | 31B | no disponible | GGUF, CPU/GPU | Apache 2.0 | no disponible |

La comparativa se limita al modelo base y a la referencia Q4_K_M mencionada en la model card; no se dispone de datos de rendimiento de tareas para establecer comparaciones cuantitativas con otras alternativas.

## Limitaciones y advertencias

- Es un modelo preentrenado sin plantilla de chat: no está ajustado para seguir instrucciones ni para conversación multi-turno.
- No se han publicado benchmarks de tareas; la única métrica disponible es la divergencia KL frente a BF16.
- BFP4 introduce una divergencia KL media de 0,02813, aproximadamente 18 veces superior a BFP8; puede degradar tareas sensibles a la precisión.
- La evaluación de fidelidad se limita a inglés y coreano; el comportamiento en castellano no está verificado.
- Requiere hardware Tensix para aprovechar los formatos empaquetados; fuera de ese ecosistema la ventaja de tamaño se pierde.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Licencia Apache 2.0 según la card, con cambios listados en `NOTICE`; conviene revisar los términos del modelo base de Google antes de uso comercial.
- El repositorio completo pesa 124,0 GB; descargar solo la carpeta del formato necesario con `--include`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Paper Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix/blob/main/LICENSE
