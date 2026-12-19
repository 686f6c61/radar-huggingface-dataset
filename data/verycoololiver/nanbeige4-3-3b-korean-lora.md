# verycoololiver/Nanbeige4.3-3B-Korean-LoRA

## Resumen

Nanbeige4.3-3B-Korean-LoRA es un adaptador LoRA (PEFT) desarrollado por Oliver (`obstudio.org`, usuario `verycoololiver`) sobre el modelo base Nanbeige/Nanbeige4.3-3B, orientado a mejorar el rendimiento del modelo en coreano. El adaptador se ha entrenado con datasets coreanos específicos (`MarkrAI/KoCommercial-Dataset`, `heegyu/open-korean-instructions` y `coastral/korean-writing-style-instruct`) y se acompaña de un tokenizador con coreano como idioma por defecto.

Su relevancia radica en que demuestra una mejora medible en tareas coreanas con un adaptador de apenas 45,74 MiB (formato GGUF F16) que puede aplicarse en caliente sobre el GGUF del modelo base sin necesidad de fusionar ni redistribuir los 2,4 GB del modelo completo. El autor reporta mejoras en KMMLU de 36,7% a 46,7%, en Korean GSM8K de 28,0% a 40,0% y una reducción de la pérdida de evaluación en coreano de 2,2483 a 1,6225.

El adaptador es compatible con la librería PEFT y se distribuye también como LoRA GGUF para `llama.cpp`, LM Studio y Ollama, lo que facilita su despliegue en entornos de inferencia locales. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Nanbeige4.3-3B) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 3B (según el nombre del ID) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso con `llama.cpp` emplea `-c 4096`) |
| Tipos de cuantizacion | Adaptador en safetensors (PEFT) y GGUF F16; el modelo base dispone de GGUF Q4_K_M |
| Idiomas soportados | Coreano (ko), inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), GGUF LoRA (`nanbeige4.3-3b-korean-lora-f16.gguf`) |
| Rango LoRA | r=16, alpha=32 |
| Tamano del adaptador GGUF | 45,74 MiB (F16, 308 tensores, 23.969.792 valores) |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre el modelo base Nanbeige/Nanbeige4.3-3B. No se especifica en la información disponible la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, etc.), más allá de que se trata de un modelo de generación de texto de 3B parámetros según su identificador.

El entrenamiento se realizó sobre tres datasets coreanos: `MarkrAI/KoCommercial-Dataset`, `heegyu/open-korean-instructions` y `coastral/korean-writing-style-instruct`. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El adaptador incluye además un tokenizador con coreano como idioma por defecto. El autor verificó la conversión a GGUF bit a bit sobre los 308 tensores, incluyendo la permutación de pares RoPE en las matrices B de `attn_q`/`attn_k`, y validó la inferencia en CUDA con `llama.cpp b13467` sobre el GGUF Q4_K_M del modelo base.

## Capacidades

- Generación de texto conversacional en coreano, inglés y chino.
- Razonamiento y matemáticas en coreano (evaluado con Korean GSM8K).
- Conocimiento general en coreano (evaluado con KMMLU de 6 materias).
- Estilo de escritura coreano mejorado gracias al dataset `coastral/korean-writing-style-instruct`.
- Compatibilidad con PEFT para carga sobre el modelo base en frameworks de Hugging Face.
- Compatibilidad con LoRA GGUF de `llama.cpp`, LM Studio y Ollama para inferencia local.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistentes conversacionales en coreano: el adaptador mejora la tasa de respuesta íntegramente en coreano (del 48,0% al 52,0%) y reduce la pérdida de evaluación en coreano, lo que lo hace adecuado para chatbots orientados a usuarios coreanófonos sobre el modelo base de 3B.
- Generación de contenido en coreano con estilo controlado: el dataset de estilo de escritura permite ajustar el registro de las respuestas en aplicaciones de redacción o copywriting en coreano.
- Razonamiento matemático en coreano: la mejora en Korean GSM8K (de 28,0% a 40,0%) lo hace útil para tutores o asistentes educativos que resuelvan problemas aritméticos en coreano.
- Evaluación de conocimiento general en coreano: la mejora en KMMLU (de 36,7% a 46,7%) lo hace apto para QA de conocimiento general en coreano en entornos con recursos limitados.
- Despliegue local con intercambio en caliente de LoRA: al cargar el LoRA GGUF de 45,74 MiB sobre el GGUF Q4_K_M del modelo base con `llama.cpp`, se puede alternar entre el modelo base y la versión coreana sin duplicar los 2,4 GB del modelo fusionado, útil en estaciones de trabajo con VRAM limitada.
- Integración en pipelines de Hugging Face con PEFT: al ser un adaptador PEFT estándar, puede cargarse mediante `PeftModel` sobre `Nanbeige/Nanbeige4.3-3B` para fine-tuning adicional o evaluación comparativa.
- Prototipado rápido en LM Studio u Ollama: el repositorio GGUF complementario permite probar el adaptador en interfaces de escritorio sin escribir código.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Con LoRA | Diferencia |
|---|---|---|---|
| KMMLU 6 materias (60 preguntas) | 36,7% | 46,7% | +10,0% |
| Korean GSM8K (25 problemas) | 28,0% | 40,0% | +12,0% |
| Tasa de respuesta íntegramente en coreano | 48,0% | 52,0% | +4,0% |
| Pérdida de evaluación en coreano (held-out) | 2,2483 | 1,6225 | -0,6258 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible. Las evaluaciones reportadas emplean muestras pequeñas (60 preguntas en KMMLU y 25 problemas en GSM8K), por lo que deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada para el adaptador ni para el modelo base. El adaptador GGUF F16 ocupa 45,74 MiB adicionales sobre el modelo base.
- GPU recomendadas: no disponible. El autor valida la inferencia en CUDA con `llama.cpp b13467` sobre el GGUF Q4_K_M del modelo base, pero no especifica GPU concretas.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por el tamaño del modelo base (3B) y el uso de GGUF Q4_K_M, es plausible en GPUs de consumo, pero no se confirma en la información.
- Opciones de despliegue: `llama.cpp` (con `llama-cli` y carga de LoRA en caliente), LM Studio, Ollama (mediante el repositorio GGUF complementario), y PEFT sobre Hugging Face.
- Latencia y throughput: no disponibles.
- Comando de ejemplo documentado por el autor: `llama-cli -hf Nanbeige/Nanbeige4.3-3B-GGUF:Q4_K_M --lora ./nanbeige4.3-3b-korean-lora-f16.gguf -ngl 99 -fa on -c 4096 -cnv`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de la misma categoría (adaptadores LoRA coreanos sobre modelos de 3B). Se indica "no disponible".

## Limitaciones y advertencias

- Las evaluaciones reportadas se basan en muestras muy pequeñas (60 preguntas en KMMLU y 25 problemas en GSM8K), lo que reduce la fiabilidad estadística de las mejoras.
- El adaptador no modifica el modelo base más allá de lo aprendido en los datasets coreanos; los sesgos y alucinaciones del modelo base Nanbeige4.3-3B persisten.
- No se documentan sesgos conocidos específicos del adaptador ni del modelo base en la información disponible.
- La tasa de respuesta íntegramente en coreano sigue siendo del 52,0% tras el ajuste, por lo que el modelo aún mezcla idiomas en casi la mitad de los casos evaluados.
- La longitud de contexto del modelo base no se especifica en la información proporcionada; el ejemplo de uso emplea 4096 tokens.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de los datasets de entrenamiento (especialmente `MarkrAI/KoCommercial-Dataset`, cuyo nombre sugiere restricciones comerciales) antes de un despliegue comercial.
- El adaptador se distribuye como LoRA, no como modelo fusionado; requiere cargar el modelo base por separado.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Korean-LoRA
- Repositorio GGUF complementario: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Korean-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Script de verificación del LoRA GGUF: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Korean-LoRA/blob/main/tools/verify_gguf_lora.py
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/MarkrAI/KoCommercial-Dataset
  - https://huggingface.co/datasets/heegyu/open-korean-instructions
  - https://huggingface.co/datasets/coastral/korean-writing-style-instruct
