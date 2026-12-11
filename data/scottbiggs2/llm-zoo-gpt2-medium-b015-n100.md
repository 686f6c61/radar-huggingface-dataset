# ScottBiggs2/llm-zoo-gpt2-medium-b015-n100

## Resumen

`llm-zoo-gpt2-medium-b015-n100` es un artefacto de investigación publicado por ScottBiggs2 (con la colaboración de Bedionita Soro, Saumya Gupta, Bruno Andreis y Sung Ju Hwang) que forma parte de un "zoo" de 100 modelos GPT-2 de tamaño medium, todos ellos ramificados desde un tronco común y entrenados sobre distintas mezclas de datos de preentrenamiento. El objetivo no es ofrecer un modelo de propósito general, sino estudiar la estructura del espacio de pesos en una población de modelos que comparten inicialización y difieren únicamente en la distribución de sus datos de entrenamiento.

Cada miembro del zoo es un transformer decoder-only de tipo GPT-2 con 24 capas, dimensión oculta 1024, 16 cabezas de atención y 354.823.168 parámetros. El tronco compartido se entrenó durante 46.020 pasos de optimizador y cada miembro continúa el entrenamiento durante una fracción beta = 0,15 del total de pasos sobre su propia mezcla, definida como un punto en el símplex de cinco dimensiones sobre web, código, matemáticas, libros y multilingüe.

El repositorio ocupa 143,4 GB porque contiene los 100 checkpoints completos más el tronco. El paper asociado, "A Night at the LLM Zoo: Data Conditioned Flow Matching for Generating Pretrained LLM Weights" (arXiv 2611.07103), enmarca el zoo como base para estudiar la relación entre datos de entrenamiento y pesos resultantes. La licencia es Apache-2.0 y los pesos se distribuyen en safetensors en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 medium) |
| Parametros totales | 354.823.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (contexto estandar de GPT-2; no se especifica otra en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (el corpus multilingue usa fineweb-2 en `fra_Latn`, pero no se declara cobertura funcional) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32), tokenizer GPT-2 BPE de 50.257 tokens |

## Arquitectura y entrenamiento

Arquitectura GPT-2 medium estandar: 24 capas, hidden size 1024, 16 cabezas de atención, `lm_head` atado a la embedding de entrada y dropout 0,0. El vocabulario es el BPE de GPT-2 (50.257 tokens). Los pesos se convierten desde vectores planos originales sin modificación y la conversión se verificó bit-exacta para todos los miembros.

El entrenamiento parte de un tronco compartido entrenado durante 46.020 pasos de optimizador con semilla 1234. Cada uno de los 100 miembros se ramifica y entrena beta = 0,15 × 54.141 pasos adicionales sobre su propia mezcla `pi`, que pondera cinco corpus públicos: `HuggingFaceFW/fineweb-edu` (sample-10BT, split train), `codeparrot/codeparrot-clean` (train), `open-web-math/open-web-math` (train), `manu/project_gutenberg` (split `en`) y `HuggingFaceFW/fineweb-2` (split `fra_Latn`, train). El presupuesto es de 20 tokens por parámetro. No hay RLHF, DPO ni instruction tuning. El plan de mezclas incluye 20 anclas con mezclas repetidas y 80 singletons con mezclas distintas, documentadas en `members.json`.

## Capacidades

- Generación de texto autoregresiva básica, limitada por el presupuesto de entrenamiento (20 tokens por parámetro) y por corpus pequeños.
- Modelado de lenguaje en cinco dominios concretos: web educativo, código Python, matemáticas, libros en inglés y francés.
- Capacidad de servir como punto de muestreo del espacio de pesos para experimentos de flow matching condicionado por datos (el propósito principal del zoo).
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento multi-paso ni agentes.
- No dispone de etiquetas think ni modo thinking.
- No dispone de visión, audio ni multimodalidad.
- Multilingüismo limitado al francés presente en fineweb-2; no se declara cobertura más amplia.

## Casos de uso

- Investigación sobre el espacio de pesos: usar los 100 miembros como población para estudiar cómo varían los pesos en función de la mezcla de datos, tal como propone el paper asociado.
- Entrenamiento de modelos generativos de pesos: emplear el zoo como dataset de pares (mezcla `pi`, pesos) para métodos de flow matching condicionado por datos.
- Análisis de especialización por dominio: comparar `member_XXX` con mezclas cargadas hacia código o matemáticas para medir la transferencia entre distribución de datos y comportamiento.
- Estudios de destilación y merging: usar los miembros como puntos de partida para experimentos de interpolación de pesos o task arithmetic dentro de un espacio controlado.
- Reproducibilidad de experimentos: replicar el pipeline de entrenamiento del tronco y las ramas con las semillas documentadas (1234 para el tronco, 0 para el plan de mezclas).
- Docencia y divulgación: ilustrar cómo cambia un modelo GPT-2 al variar únicamente la mezcla de preentrenamiento, con checkpoints completos y trazabilidad SHA-256.
- Baseline ligero para pruebas de infraestructura: validar pipelines de `transformers` o de carga de safetensors con un checkpoint GPT-2 medium real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 1,4 GB solo para pesos (354,8 M × 4 bytes), más activaciones y caché KV.
- VRAM estimada en float16/bfloat16: aproximadamente 0,7 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16; A100, H100, RTX 4090, RTX 3090 o RTX 4080 son holgadas para este tamaño.
- Cabe en GPU de consumo: sí, en GTX 1660, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: `transformers` (carga nativa vía `subfolder="members/member_XXX"`), vLLM y TGI para servir GPT-2, llama.cpp/Ollama solo si se convierten los pesos a GGUF (no se distribuyen en ese formato).
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, es un modelo que cabe en una sola GPU y admite batching alto.
- Nota de almacenamiento: el repo completo son 143,4 GB; conviene descargar solo el subdirectorio del miembro de interés.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ScottBiggs2/llm-zoo-gpt2-medium-b015-n100` | 354,8 M | 1024 | 20 tokens/param, 5 corpus, sin instruction tuning | Apache-2.0 | Hugging Face, 100 miembros |
| GPT-2 medium (OpenAI) | 355 M | 1024 | WebText, sin instruction tuning | MIT (pesos originales) | Hugging Face, ampliamente replicado |
| GPT-2 large (OpenAI) | 774 M | 1024 | WebText | MIT | Hugging Face |
| Pythia-410M (EleutherAI) | 410 M | 2048 | The Pile, con checkpoints intermedios | Apache-2.0 | Hugging Face |

La comparación con GPT-2 medium es la más directa por arquitectura idéntica; el zoo añade la dimensión de población y trazabilidad de mezclas, pero renuncia a calidad de texto frente al original por el presupuesto de tokens y el tamaño de los corpus.

## Limitaciones y advertencias

- Los propios autores declaran que son artefactos de investigación con calidad de texto débil, entrenados desde cero con presupuesto fijo y corpus pequeños.
- Ausencia total de instruction tuning y de safety tuning: no deben desplegarse en aplicaciones de cara al usuario.
- Riesgo elevado de alucinación y de generación incoherente por el bajo presupuesto de entrenamiento (20 tokens por parámetro).
- Contexto limitado a 1024 tokens, insuficiente para casos de uso con documentos largos.
- Cobertura idiomática no declarada; el multilingüismo se limita al francés presente en fineweb-2.
- Sesgos heredados de fineweb-edu, codeparrot-clean, open-web-math, project Gutenberg y fineweb-2; cada dataset mantiene su propia licencia y debe revisarse antes de reutilizar los datos.
- El repositorio de 143,4 GB puede agotar cuotas de disco; descargar solo el subdirectorio necesario.
- Licencia Apache-2.0 permite uso comercial de los pesos, pero no de los datos de entrenamiento subyacentes.
- No se distribuyen pesos cuantizados ni formato GGUF, lo que limita el despliegue en entornos de bajo consumo sin conversión previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScottBiggs2/llm-zoo-gpt2-medium-b015-n100
- Paper: https://arxiv.org/abs/2611.07103
- Código: https://github.com/ScottBiggs2/A-Night-at-the-LLM-Zoo
- Colección GPT-2 Zoo: https://huggingface.co/collections/ScottBiggs2/gpt-2-zoo-6add2361acc7c9c710b8dbb6
