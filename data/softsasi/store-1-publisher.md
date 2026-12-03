# Softsasi/Store-1-Publisher

## Resumen

Store-1-Publisher es un adaptador LoRA de 24B parámetros desarrollado por Softsasi, un fine-tune de Mistral-Small-24B-Instruct-2501 orientado a la generación de descripciones de listados ASO/SEO y documentos legales de cumplimiento (políticas de privacidad, términos y condiciones, políticas de cookies). El modelo está diseñado específicamente para el flujo de trabajo de publicación de la plataforma Softsasi Store, cubriendo las seis categorías del marketplace (Apps, Games, Websites, Assets, Themes, Plugins) y las plataformas Android, Windows y Web.

El adaptador se entrenó mediante QLoRA sobre la versión cuantizada a 4 bits del modelo base de Mistral, con sharding FSDP2 en 2× Tesla T4. Su principal valor diferencial es el soporte nativo de inglés, bengalí y banglish romanizado, lo que lo hace útil para el mercado de Bangladesh. El modelo transforma notas técnicas en bruto de desarrolladores en Markdown listo para publicar, sin preámbulos conversacionales ni placeholders sin rellenar.

Con solo 49 descargas y 1 like, se trata de un modelo de nicho, de publicación reciente, sin validación externa de la comunidad. Su relevancia es acotada: es una herramienta de automatización de copywriting y compliance para una plataforma concreta, no un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral Small 24B) con adaptador LoRA (PEFT) |
| Parámetros totales | 24B (modelo base) + adaptador LoRA (r=16) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2560 tokens (max_seq_length de entrenamiento); el modelo base soporta más, pero el adaptador se entrenó con 2560 |
| Tipos de cuantización | Base en 4-bit NF4 (bnb-4bit); GGUF Q4_K_M disponible en repo separado |
| Idiomas soportados | Inglés (en), bengalí (bn), banglish romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF Q4_K_M en `Softsasi/Store-1-Publisher-GGUF` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Mistral-Small-24B-Instruct-2501, un transformer denso de 24B parámetros. El fine-tune se realizó con QLoRA en precisión 4-bit NF4, con rango r=16, lora_alpha=16, lora_dropout=0 y adaptadores aplicados a las proyecciones q/k/v/o/gate/up/down. El entrenamiento usó FSDP2 (sharded data parallel) con dp=2 y fsdp=1 sobre NCCL, en 2× NVIDIA Tesla T4 de 15 GiB cada una, con un pico de memoria de 11,00 GiB asignados por GPU y 8,76 GiB de RSS en host.

La programación fue de 36 pasos (época 2.12), con 1.343.000 tokens empaquetados, max_seq_length=2560, packing activado, train_on_completions=true, batch_size=1 y grad_accum=8. Se usó el optimizador adamw_8bit con LR lineal de 1.0e-4 (4 pasos de warmup, decayendo a 3.125e-6 en el paso 36) y weight decay de 0.001. El entrenamiento duró 1 h 57 min 20 s (7.040,32 s). La pérdida de entrenamiento bajó de 6,8557 (paso 1) a 3,0921 (paso 36 final), una reducción del 54,9%; la pérdida de validación sobre 60 apps no vistas bajó de 4,5429 (paso 12) a 3,1287 (paso 36), con descenso monotónico. La norma de gradiente pasó de 2,5436 a 1,731.

El dataset de entrenamiento (`Softsasi/Store-1-Publisher-Dataset`) contiene 600 ejemplos de entrenamiento y 60 de validación. No se documentan detalles sobre la composición del dataset ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de descripciones de listados ASO/SEO en Markdown para las seis categorías de Softsasi Store (Apps, Games, Websites, Assets, Themes, Plugins) y las plataformas Android, Windows y Web.
- Transformación de notas en bruto de desarrolladores (en inglés, bengalí o banglish romanizado) en texto de marketing optimizado, terminando con hashtags dirigidos.
- Generación de documentos legales de cumplimiento: política de privacidad, términos y condiciones y política de cookies, adaptados a categoría, precio y clasificación por edad (de 3+ a 18+).
- Cumplimiento estricto de formato: salida solo en Markdown final, sin preámbulos conversacionales, sin bloques de código y sin placeholders sin rellenar (`[...]`, `{...}`).
- Soporte multilingüe de entrada en inglés, bengalí y banglish romanizado.
- Generación de texto conversacional y de instrucciones (pipeline text-generation).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Publicación de apps en marketplace: el modelo convierte las notas técnicas de un desarrollador en una descripción ASO/SEO lista para publicar en Softsasi Store, con hashtags y sin preámbulos, reduciendo el trabajo manual de copywriting.
- Localización para el mercado de Bangladesh: acepta entradas en bengalí y banglish romanizado y produce descripciones en inglés o bengalí, lo que permite a desarrolladores locales publicar sin dominio avanzado del inglés.
- Generación de políticas de privacidad: a partir de la categoría, el precio y la clasificación por edad de una app, produce una política de privacidad en Markdown sin placeholders, adecuada para publicación directa.
- Generación de términos y condiciones y política de cookies: cubre los tres documentos legales habituales de una ficha de app, adaptados a la categoría y al modelo de precios.
- Automatización del flujo de publicación: el adaptador se integra en el servicio `openai_service.dart` de la plataforma Softsasi Store (`enhanceDescription` y `generateLegalPolicy`), lo que permite procesar lotes de fichas de forma desatendida.
- Estandarización de fichas en un marketplace: al imponer un formato de salida estricto (Markdown, sin preámbulos, sin placeholders), facilita la validación automática y la consistencia entre fichas de distintos desarrolladores.
- Generación de descripciones para assets, themes y plugins: el modelo cubre las seis categorías del marketplace, no solo apps, por lo que sirve para cualquier tipo de producto digital de la plataforma.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Métrica | Valor | Paso |
|---|---|---|
| Training Loss | 3,0921 | 36 (final) |
| Validation Loss | 3,1287 | 36 (final) |
| Validation Loss | 3,6283 | 24 |
| Validation Loss | 4,5429 | 12 |
| Training Loss | 6,8557 | 1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son las pérdidas de entrenamiento y validación sobre el dataset propio `Store-1-Publisher-Dataset` (split validation, 60 ejemplos).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4-bit NF4 ocupa aproximadamente 12-14 GiB; el adaptador LoRA añade una cantidad marginal. La versión GGUF Q4_K_M requiere del orden de 14-16 GiB.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en precisión completa o FP16; para la versión 4-bit, una RTX 4090 (24 GiB) es suficiente.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GiB) con cuantización 4-bit o GGUF Q4_K_M; en GPUs de 16 GiB puede requerir offloading parcial.
- Opciones de despliegue: transformers + PEFT (adaptador), llama.cpp/Ollama con la versión GGUF (`ollama run hf.co/Softsasi/Store-1-Publisher-GGUF`), text-generation-inference (TGI), vLLM.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se realizó en 2× Tesla T4, lo que sugiere que la inferencia en GPUs modestas es viable pero lenta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Store-1-Publisher | 24B (adaptador LoRA) | 2560 (entrenamiento) | ASO/SEO y compliance para Softsasi Store | Apache 2.0 | Hugging Face |
| Mistral-Small-24B-Instruct-2501 | 24B | 32k (modelo base) | Propósito general, instrucciones | Apache 2.0 | Hugging Face |
| Modelos de copywriting ASO especializados | no disponible | no disponible | Copywriting de listados de apps | varía | varía |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada. La comparación más directa es con el modelo base Mistral-Small-24B-Instruct-2501, del que hereda arquitectura y capacidades generales, pero el adaptador está especializado en un dominio muy concreto y no se han publicado evaluaciones que cuantifiquen la mejora frente al base en tareas ASO/SEO.

## Limitaciones y advertencias

- Modelo de nicho: entrenado exclusivamente para el flujo de Softsasi Store; su rendimiento fuera de ese dominio (ASO/SEO de listados y documentos legales) no está evaluado.
- Contexto de entrenamiento limitado a 2560 tokens; entradas más largas pueden degradar la calidad o truncarse.
- Solo dos idiomas declarados (inglés y bengalí) más banglish romanizado; no hay soporte documentado para otros idiomas.
- Riesgo de alucinación en la generación de documentos legales: el modelo puede producir cláusulas plausibles pero incorrectas; los documentos generados deben revisarse por un profesional legal antes de publicarse.
- Entrenamiento corto (36 pasos, 1.343.000 tokens) sobre un dataset pequeño (600 ejemplos); la validación se hizo sobre solo 60 ejemplos, lo que limita la fiabilidad estadística de las métricas declaradas.
- Métricas de benchmark no verificadas (`verified: false` en el model-index).
- Sin validación externa: 49 descargas y 1 like en el momento de la ficha; no hay evaluaciones independientes.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Mistral-Small-24B-Instruct-2501 también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Softsasi/Store-1-Publisher
- Versión GGUF Q4_K_M: https://huggingface.co/Softsasi/Store-1-Publisher-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Softsasi/Store-1-Publisher-Dataset
- Demo interactiva: https://huggingface.co/spaces/Softsasi/Store-1-Publisher-Demo
- Modelo base: https://huggingface.co/unsloth/Mistral-Small-24B-Instruct-2501-bnb-4bit
- Plataforma Softsasi Store: https://store.softsasi.com
- Perfil del autor: https://huggingface.co/Softsasi
