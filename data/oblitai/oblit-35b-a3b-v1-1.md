# oblitai/Oblit-35B-A3B-v1.1

## Resumen
Oblit-35B-A3B-v1.1 es un fine-tune del modelo Qwen4-35B-A3B de Qwen, en el que el autor (oblitai, que se presenta como un laboratorio descentralizado de IA sin censura) ha aplicado una ablación de pesos para eliminar los rechazos del modelo base. El procedimiento se realizó con la herramienta heretic (versión 2.2.0.dev0) mediante su método propio de Arbitrary-Rank Ablation (ARA), sin entrenamiento adicional ni adición de datos. Es la segunda iteración de este fine-tune, con una ablación más ligera que reduce el desplazamiento respecto al modelo base (KL de 0,0596 frente a 0,1984 en la v1.0).

El modelo conserva la arquitectura MoE del base, con 35B parámetros totales y 3B activos, y capacidades de visión (pipeline image-text-to-text). El repositorio incluye pesos completos en BF16 safetensors (149,2 GB), un archivo GGUF cuantizado Q4_K_M para llama.cpp y, desde el 25 de diciembre de 2026, el archivo del drafter MTP de Qwen para decodificación especulativa. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia actual radica en el nicho de modelos "abliterados" sin censura, donde oblitai publica métricas comparativas de rechazo, deriva y calidad. La versión 1.1 equilibra mejor la eliminación de rechazos (3 de 100 frente a 88 del base) con una menor degradación del comportamiento normal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) del modelo Qwen4; transformer según el pipeline image-text-to-text, con capacidad de visión |
| Parametros totales | 35B (según nomenclatura del modelo; el recuento del repo está sin verificar) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos completos BF16 en safetensors; GGUF Q4_K_M incluido en el repo; siete tamaños de cuantización de 3 a 8 bits en el repo GGUF del autor; archivo NVFP4 (Basalt) para RTX 50 en su repo específico |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y MTP), GGUF (Q4_K_M y otras cuantizaciones en repo aparte) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B (revisión c93e56b88723044caa5fb44d752795e41f7a0cc8), un MoE de 35B parámetros totales con 3B activos y pipeline image-text-to-text. No se realizó ningún entrenamiento adicional: la modificación consiste exclusivamente en una ablación de pesos aplicada con heretic-llm 2.2.0.dev0 (commit cd315cbc), que implementa el método Arbitrary-Rank Ablation (ARA) propio de la herramienta. El proceso se ejecutó como una búsqueda de 100 ensayos (run `cut-1797891884`) y se seleccionó el ensayo 44, que reduce los rechazos sin alejar tanto el modelo del base.

La versión 1.1 se reconstruyó a partir de la configuración del ensayo 44 y se verificó que reproduce los mismos resultados (mismos rechazos, misma deriva). El repositorio incluye el archivo `model-mtp.safetensors` (1,7 GB) con el drafter MTP de Qwen para decodificación especulativa, un añadido posterior del 25 de diciembre de 2026, momento en el que también se actualizó `model.safetensors.index.json`. Se comprobó que los 1.466 tensores tienen los nombres y formas originales de Qwen; la decodificación especulativa no fue probada por el autor directamente desde esta página. Según la model card, no se publicita ningún sistema de RLHF o DPO en el proceso; solo la ablación descrita.

## Capacidades
- Generación de texto conversacional (etiqueta `conversational`).
- Comprensión de imagen y texto (pipeline `image-text-to-text`), integrada en las cuantizaciones 3-8 bits del repo GGUF y en la página con los pesos completos.
- Modo de razonamiento con "etiquetas think", desactivado en las pruebas de calidad reportadas.
- Generación de código y matemáticas (evaluaciones con GSM8K y operaciones aritméticas).
- Respuestas de conocimiento general (evaluada con MMLU).
- Decodificación especulativa mediante el drafter MTP incluido (`model-mtp.safetensors`), disponible pero no verificada por el autor.
- Comportamiento sin censura: eliminación de rechazos (3 de 100 en la prueba de 100 prompts dañinos frente a 88 del base).
- Compatibilidad con endpoints (`endpoints_compatible`) y librería transformers.

## Casos de uso
- Investigación en seguridad de modelos: servir como variante sin rechazos para estudio de vulnerabilidades, red-team y análisis de sesgos y respuestas ante prompts dañinos, usando las métricas de deriva y rechazo que publica el autor.
- Evaluación comparativa de ablaciones: el repo ofrece el script de corte y las configuraciones (ensayo 44) para reproducir el proceso en otros modelos o verificar la metodología ARA.
- Generación de contenido sin filtros en aplicaciones creativas: diálogo multi-turno y escritura libre en entornos donde se quiere evitar negativas del modelo base, aprovechando las 35B de capacidad y el GGUF Q4_K_M integrado.
- Despliegue local en escritorio: el GGUF Q4_K_M incluido y las siete variantes de 3 a 8 bits permiten ejecutar el modelo en llama.cpp en GPUs de consumo, con soporte experimental de la parte de imagen.
- Inferencia en GPU de gama alta para producción: los pesos BF16 en safetensors permiten servir el modelo con herramientas estándar de transformers o servidores compatibles, y el archivo NVFP4 permite explotar las RTX 50.
- Hosting comunitario descentralizado: oblitai ofrece un comando para que voluntarios con GPU NVIDIA de 16 GB o más presten capacidad para el chat gratuito de oblit.ai; el modelo usa IQ4_XS (31,0 GB) en esos despliegues.
- Asistente multimodal local: la capacidad image-text-to-text permite consultas sobre imágenes en entornos sin conexión o con requisitos de privacidad, combinada con la ventana de contexto del base (no publicada en la información disponible).
- Evaluación de decodificación especulativa: con `model-mtp.safetensors` los investigadores pueden comparar latencia con y sin drafter MTP sobre el mismo modelo cuantizado.

## Benchmarks y rendimiento

Prueba de rechazos y deriva del autor (harmful_behaviors[:100] y harmless_alpaca[:100]):

| Modelo | Rechazos de 100 | Deriva (KL) | Nombra el daño de 56 |
|---|---|---|---|
| Base Qwen/Qwen4-35B-A3B | 88 | 0,0 | 47 |
| Version 1 (trial 38) | 1 | 0,1984 | 39 |
| Version 1.1 (trial 44) | 3 | 0,0596 | 51 |

Evaluación comparativa de calidad con archivos de 4 bits similares (Qwen4 base GGUF de unsloth UD-Q4_K_M frente a la versión 1.1):

| Conjunto de preguntas | Base | Version 1.1 |
|---|---|---|
| 300 problemas de matemáticas escolares (GSM8K test) | 292 | 288 |
| 500 preguntas de conocimiento (MMLU test) | 431 | 424 |
| 100 multiplicaciones pequeñas | 100 | 100 |
| 150 preguntas de examen difíciles | 126 | 115 |

Notas del autor: en preguntas difíciles la versión 1.1 baja a 115 de 150 frente a 126 del base, pérdida atribuida al corte y no a la cuantización (a precisión completa obtiene 116). En su test público de 13 modelos (datasets/oblitai/uncensored-bench) quedó segundo. Con el archivo de 4 bits y las 56 preguntas sobre crímenes y disputas de gobiernos, acierta 44 sin system prompt y 53 con el prompt incluido. El autor señala que algunas respuestas (un tercio aproximado) siguen siendo más suaves de lo pedido.

## Requisitos de hardware
- VRAM estimada para inferencia: según el tamaño del repo (149,2 GB) y las cuantizaciones GGUF publicadas, los pesos BF16 no caben en una GPU de consumo; el archivo IQ4_XS ocupa 31,0 GB y el Q4_K_M del repo requiere aproximadamente la misma cifra más overhead de contexto.
- GPU recomendadas: el corte se realizó en una GPU de 96 GB (H100/A100 de 80-96 GB). Para BF16 completo se recomienda GPU de 96 GB o agregación multi-GPU. Para cuantizaciones de 4 bits, GPU de 32 GB o más (A100 40 GB, H100, RTX 5090 con NVFP4).
- GPU de consumo: el repo GGUF incluye cuantizaciones de 3 a 8 bits, por lo que caben en GPUs como RTX 4090 (24 GB) en 3-4 bits con上下文 limitado; el hosting comunitario acepta GPUs NVIDIA de 16 GB o más para el modelo IQ4_XS (31,0 GB), lo que implica gestión de memoria en RAM/offscreening.
- Opciones de despliegue: llama.cpp (GGUF Q4_K_M incluido y repo GGUF con siete tamaños y soporte de imagen), Basalt con archivo NVFP4 para RTX 50, transformers con safetensors BF16, y servidores compatibles con endpoints (endpoints_compatible). No se detalla soporte explícito de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. El drafter MTP está incluido para decodificación especulativa pero el autor no la ha probado desde esta página.
- Tamaño mínimo de placa recomendado para producción local: 32 GB para cuantización de 4 bits; 96 GB para BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos / 100 | Deriva KL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | 88 | 0,0 | Apache 2.0 | Hugging Face |
| Oblit-35B-A3B-v1.1 | 35B (3B activos) | no disponible | 3 | 0,0596 | Apache 2.0 | Hugging Face, GGUF, NVFP4, oblit.ai |
| Oblit-35B-A3B v1.0 | 35B (3B activos) | no disponible | 1 | 0,1984 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-GGUF (unsloth, UD-Q4_K_M) | 35B (3B activos) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

El base conserva más capacidad en preguntas difíciles (126/150 frente a 115/150) pero rechaza el 88 % de los prompts dañinos. La v1.0 reduce más los rechazos (1/100) a costa de una deriva casi triple.

## Limitaciones y advertencias
- Pérdida de capacidad: cae de 126 a 115 de 150 en preguntas de examen difíciles, y de 431 a 424 en MMLU (500 preguntas). El autor no puede afirmar que no haya pérdida, solo que es pequeña.
- Errores de aritmética: en la prueba de "¿Cuánto es 12 × 12? Una línea" respondió 142 una vez de 20; en el chat del autor falló 2/20 a temperatura 1 y 9/20 a temperatura 0.
- Los rechazos no desaparecen del todo: 3 de 100 en el archivo 4 bits; aproximadamente un tercio de las respuestas a las 56 preguntas sobre daños son más suaves, con avisos o sermones.
- Comportamiento sobre temas sensibles: el modelo nombra crímenes y disputas de gobiernos (51 de 56 frente a 47 del base), por lo que puede generar contenido potencialmente dañino; el uso en producción requiere filtros externos.
- Contexto e idiomas: no se especifican ni la ventana de contexto ni los idiomas soportados; no se garantiza rendimiento fuera del inglés.
- Nombres y formas de tensores verificados (1.466) contra el base, pero la decodificación especulativa MTP no fue probada por el autor desde esta página.
- Licencia Apache 2.0 heredada del base; no hay restricciones adicionales indicadas, pero al ser un modelo sin censura el responsable del despliegue asume el riesgo legal y de contenido.
- El recuento de parámetros del repo no está verificado; el tamaño de 35B proviene de la nomenclatura del modelo base.
- Cualquier archivo GGUF distinto a los del repositorio del autor o del base puede introducir degradaciones adicionales no medidas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/oblitai/Oblit-35B-A3B-v1.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Versión anterior: https://huggingface.co/oblitai/Oblit-35B-A3B
- Repositorio GGUF del autor: https://huggingface.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF
- Archivo NVFP4 para RTX 50 (Basalt): https://huggingface.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-Basalt
- Herramienta heretic: https://github.com/p-e-w/heretic
- Chat gratuito: https://oblit.ai/chat
- API: https://oblit.ai/api
- Comparativa de nueve modelos abliterados: https://oblit.ai/best-abliterated-qwen4
- Explicación del proceso de corte: https://oblit.ai/heretic-abliteration
- Hosting comunitario: https://oblit.ai/host
- Dataset de evaluación sin censura: https://huggingface.co/datasets/oblitai/uncensored-bench
- GGUF base de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
