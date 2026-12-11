# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4

## Resumen

Ornith-1.5-9B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo base ornith-ai/Ornith-1.5-9B, publicada por Xylolabs y optimizada para su ejecución sobre aceleradores NPU de Tenstorrent (arquitectura Tensix). El modelo base, desarrollado por el equipo Ornith, es un transformer de 9.653.104.368 parámetros (aproximadamente 9,65 mil millones) construido sobre la arquitectura Qwen3.5, según se indica en la model card. Esta variante no modifica la arquitectura ni el entrenamiento del modelo original: su aportación es un esquema de cuantización de precisión mixta (bfloat4 y bfloat8) empaquetado en el formato de tiles propio de Tensix.

La relevancia de esta ficha radica en que ilustra el ecosistema emergente de cuantizaciones específicas para hardware no GPU. Mientras que la mayoría de distribuciones de pesos apuntan a CUDA, llama.cpp o formatos GGUF, este repositorio ofrece pesos en safetensors con un layout de tiles Tensix, junto con scripts de empaquetado y verificación (`pack_tensix.py`, `verify_grid.py`) procedentes de la herramienta tensix-bfp-gptq v0.1.0. La licencia es MIT, heredada del modelo base, y los idiomas declarados son inglés y coreano.

El modelo está pensado para generación de texto (pipeline `text-generation`) y se carga mediante `transformers` con la clase `AutoModelForImageTextToText`, lo que sugiere soporte de entrada multimodal en el modelo base, aunque la información disponible no detalla las capacidades de visión. El repositorio ocupa 25,5 GB y la carpeta cuantizada `bfp4/` pesa 8,231 GB empaquetada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (con componentes DeltaNet y atención, según los tensores cuantizados) |
| Parametros totales | 9.653.104.368 (~9,65 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4 (bfloat4_b) para entradas de DeltaNet, Q/K/V de atención y MLP; bfloat8 (bfloat8_b) para salidas de DeltaNet y atención; resto en bf16 |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | MIT (modelo base); código de herramientas bajo Apache 2.0; upstream Qwen bajo Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp4-packed/` con tiles Tensix) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B se construye sobre Qwen3.5, según declara la model card al referenciar la licencia Apache 2.0 de Qwen. La presencia de tensores denominados DeltaNet en el esquema de cuantización indica que la arquitectura incorpora capas de atención lineal del tipo DeltaNet combinadas con atención estándar, un patrón híbrido habitual en modelos recientes orientados a contextos largos y eficiencia computacional. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base en la información proporcionada.

La contribución técnica de esta variante es la cuantización de precisión mixta para Tensix: las entradas de DeltaNet, las proyecciones Q/K/V y las capas MLP se almacenan en bfloat4, mientras que las salidas de DeltaNet y atención usan bfloat8, y el resto de tensores permanece en bf16. La carpeta `bfp4/` reporta una divergencia media de KL frente a BF16 de 0,0545, y la carpeta `bfp4-packed/` contiene los mismos valores almacenados como bytes de tiles Tensix, con idéntica precisión (la única diferencia documentada es que -0.0 se carga como +0.0). El empaquetado se realiza con `pack_tensix.py` y se verifica tensor a tensor con `verify_grid.py`.

## Capacidades

- Generación de texto autoregresiva en inglés y coreano.
- Razonamiento y conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Modo de pensamiento controlable: la plantilla admite el parámetro `enable_thinking`, lo que permite activar o desactivar etiquetas think en la generación.
- Carga mediante `AutoModelForImageTextToText`, lo que sugiere soporte de entradas imagen-texto en el modelo base, aunque no se detallan las capacidades de visión.
- Ejecución sobre NPU Tenstorrent Tensix mediante el runner `tensix-runner` (commit 1cd8d64 o posterior).
- Inferencia determinista disponible (`do_sample=False` en el ejemplo de la model card).
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal del repositorio es ejecutar el modelo sobre NPUs Tensix, aprovechando el formato de tiles y la cuantización bfloat4 para reducir el uso de memoria y ajustarse a las restricciones del acelerador.
- Generación de texto en inglés y coreano: útil para asistentes conversacionales o generación de contenido en estos dos idiomas, con la plantilla de chat estándar de Qwen.
- Prototipado de inferencia de bajo consumo: la carpeta `bfp4/` ocupa 8,231 GB, lo que permite cargar el modelo en entornos con memoria limitada frente a los ~19 GB que requeriría una versión bf16 de 9,65 B de parámetros.
- Evaluación de pipelines de cuantización: investigadores que estudien el impacto de bfloat4/bfloat8 en la calidad pueden usar el KL medio reportado (0,0545) como referencia y reproducir la verificación con `verify_grid.py`.
- Integración en flujos de transformers existentes: al cargarse con `AutoModelForImageTextToText` y `AutoTokenizer`, puede incorporarse a scripts de generación ya escritos para modelos Qwen sin reescribir la lógica de inferencia.
- Investigación sobre arquitecturas híbridas: la presencia de DeltaNet permite estudiar el comportamiento de atención lineal cuantizada en tareas de contexto largo, aunque la longitud de contexto no está documentada.
- Validación de empaquetado Tensix: el par de scripts `pack_tensix.py` y `verify_grid.py` sirve para comprobar la integridad de los pesos empaquetados antes de desplegarlos en producción.

## Benchmarks y rendimiento

La información disponible solo incluye la divergencia KL frente a BF16, no resultados en tareas estándar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 (`bfp4/`) | 0,0545 |
| KL medio frente a BF16 (`bfp4-packed/`) | 0,0545 |
| Tamano empaquetado `bfp4/` | 8,231 GB |
| Tamano empaquetado `bfp4-packed/` | 9,652 GB |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: la carpeta `bfp4/` pesa 8,231 GB y `bfp4-packed/` 9,652 GB, por lo que se necesita al menos esa cantidad de memoria en el dispositivo de destino, más overhead de activaciones y KV cache.
- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix; el repositorio está diseñado específicamente para este acelerador.
- GPU de consumo: no se documenta compatibilidad con GPU NVIDIA o AMD; la carga con `transformers` y `device_map="auto"` podría funcionar en GPU, pero la cuantización bfloat4/bfloat8 está pensada para Tensix y no se garantiza su rendimiento en CUDA.
- Opciones de despliegue: `tensix-runner` (commit 1cd8d64 o posterior) para Tensix; `transformers` para carga general; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|
| Ornith-1.5-9B-Tenstorrent-Tensix-BFP4 | 9,65 B | no disponible | MIT | safetensors Tensix (bfloat4/bfloat8) |
| ornith-ai/Ornith-1.5-9B (base) | 9,65 B | no disponible | MIT | safetensors bf16 |
| Qwen3.5 (upstream) | no disponible | no disponible | Apache 2.0 | safetensors |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización bfloat4 introduce una divergencia media de KL de 0,0545 frente a BF16; no se detalla el impacto en tareas específicas ni la degradación por tarea.
- El repositorio está orientado a NPUs Tenstorrent; su uso en GPU u otros aceleradores no está validado y puede no funcionar correctamente.
- Los idiomas declarados son solo inglés y coreano; no se garantiza calidad en castellano ni en otros idiomas.
- No se documenta la longitud de contexto máxima, lo que dificulta planificar cargas de trabajo con contextos largos.
- No se detallan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad del modelo base.
- La licencia MIT del modelo base permite uso comercial, pero el código de las herramientas (`pack_tensix.py`, `verify_grid.py`) está bajo Apache 2.0 y el upstream Qwen bajo Apache 2.0 con su propio aviso de copyright, que debe conservarse.
- La clase `AutoModelForImageTextToText` sugiere capacidades multimodales, pero no se confirma ni se detalla su alcance; conviene verificar antes de asumir visión.
- El repositorio tiene pocas descargas (167) y ningún like, lo que indica un ecosistema de validación limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio de la herramienta: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Página del modelo base: https://ornith.ai/ornith_1_5.html
- Benchmarks: BENCHMARKS.md en el repositorio de Hugging Face
