# SAIN0/carbo-darija-1.7b

## Resumen

Carbo Darija 1.7B es un ajuste fino de Qwen3-1.7B desarrollado por SAIN0 para Carbo, una aplicación de seguimiento nutricional. Su tarea es convertir descripciones de comidas en lenguaje natural a JSON estructurado de ingredientes y macros (proteínas, carbohidratos, grasas, peso de ración), funcionando íntegramente en local sobre Android mediante LiteRT-LM, sin conexión a red.

El modelo está especializado en entradas multilingües y de código mezclado: dariya marroquí en caracteres latinos (arabizi), árabe, francés e inglés, incluyendo fracciones de pan típicas del Magreb (`robou3`, `nos khobza`) y modificadores de preparación como sin azúcar, sin piel o sin patatas fritas. El artefacto publicado es un único fichero `.litertlm` de 1,81 GB cuantizado de forma mixta (capas lineales INT8, embeddings INT4, activaciones FP32 en XNNPACK), pensado para ejecutarse en CPU en dispositivos `arm64-v8a` y `x86_64` con al menos 4 GB de RAM.

Es relevante por su enfoque de despliegue: un modelo de 1,7 mil millones de parámetros comprimido para inferencia on-device en Android y evaluado sobre un conjunto de validación de 300 comidas sin fuga de entrenamiento, con una tasa de parseo JSON válido del 100 % y un MAPE calórico del 8,16 % en platos marroquíes. La licencia Apache-2.0, heredada de Qwen3-1.7B, facilita su reutilización comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B), ajuste fino supervisado |
| Parametros totales | 1,7 mil millones (modelo base); tamaño del artefacto 1.898.577.920 bytes |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `dynamic_wi8_emb4_afp32`: capas lineales INT8, embeddings INT4, activaciones FP32 (XNNPACK) |
| Idiomas soportados | Dariya marroquí (ary), árabe (ar), francés (fr), inglés (en), incluyendo mezcla de idiomas en una misma frase |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); no se publican safetensors ni GGUF |
| Modelo base | Qwen/Qwen3-1.7B |
| Plataforma objetivo | Android `arm64-v8a` / `x86_64`, backend CPU (XNNPACK), mínimo 4 GB de RAM |
| SHA-256 del artefacto | `64b468dcc282e10f725a7deb214b48cce6710b334ecc47c12fce6482083ee5e0` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso de la familia Qwen3, y se ha ajustado mediante fine-tuning supervisado para una tarea única: la extracción de ingredientes y estimación de macros a partir de descripciones libres de comidas. La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; esa información no está disponible.

La innovación principal no está en la arquitectura sino en la cadena de despliegue y en el formato de salida. El artefacto se distribuye como LiteRT-LM con cuantización mixta (`dynamic_wi8_emb4_afp32`), que mantiene las activaciones en FP32 para preservar la estabilidad numérica del parseo JSON mientras reduce capas lineales a INT8 y embeddings a INT4. El modelo se ha entrenado para producir JSON estricto con enfoque «ingredients-first», es decir, listando primero los ingredientes detectados y derivando después los macros, lo que facilita la reconciliación posterior con una base de datos nutricional (la model card menciona una «reconciliación de ingredientes» de Carbo que mejora ligeramente el MAPE en platos marroquíes, de 8,16 % a 7,82 %).

## Capacidades

- Generación de texto estructurado: emite JSON estricto de ingredientes y macros, con una tasa de parseo válido del 100 % sobre el holdout de 300 comidas.
- Comprensión multilingüe y de código mezclado: dariya en arabizi, árabe, francés e inglés, incluso combinados en una misma frase.
- Normalización de expresiones culinarias locales: fracciones de pan (`robou3`, `nos khobza`), nombres de platos marroquíes y modificadores de preparación (sin azúcar, sin piel, sin fritura).
- Manejo de platos multi-ítem: descompone una comida compuesta en ingredientes individuales con cantidades estimadas.
- Estimación cuantitativa: proteínas, carbohidratos, grasas, calorías y peso de ración en gramos.
- Inferencia completamente offline en Android mediante LiteRT-LM sobre CPU.
- No se documentan capacidades de tool calling, razonamiento multi-paso genérico, visión, audio ni modo de pensamiento explícito; el ajuste está orientado a una única tarea de extracción.

## Casos de uso

- Registro de comidas por voz o texto en una app móvil: el usuario describe lo que ha comido en dariya o francés y el modelo devuelve el JSON de ingredientes y macros, que la app usa para actualizar el diario nutricional sin enviar datos a ningún servidor.
- Funcionamiento sin conectividad: al ejecutarse en local con LiteRT-LM, permite registrar comidas en zonas sin cobertura o en dispositivos sin datos, manteniendo la privacidad del historial alimentario.
- Normalización de porciones caseras: interpreta expresiones como `robou3` de pan o «sin piel» y las traduce a gramos y macros, algo que los parsers genéricos no resuelven.
- Procesamiento de platos multi-ítem: un taper con arroz, pollo y verduras se descompone en ingredientes separados, lo que permite reconciliar cada uno contra una tabla nutricional.
- Soporte a dietistas y coaches: ingestión de descripciones libres de clientes para precalcular macros antes de una revisión manual, reduciendo el trabajo de transcripción.
- Integración en pipelines de investigación nutricional: generación de datasets estructurados a partir de encuestas dietéticas en árabe marroquí, un idioma con escasa cobertura en modelos generalistas.
- Prototipado de asistentes de salud en Android: al ser Apache-2.0 y ejecutarse en CPU, sirve como componente base para apps de bienestar que necesiten extracción estructurada sin backend.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un holdout de 300 comidas sin fuga de entrenamiento:

| Metrica | Valor bruto | Con reconciliacion Carbo |
|---|---|---|
| Tasa de JSON valido | 100,0 % (300/300) | No aplica |
| MAPE calorico, platos marroquies | 8,16 % | 7,82 % |
| MAPE calorico, platos mixtos/globales | 8,60 % | 8,95 % |
| Error mediano calorico global | 2,27 % | 1,86 % |
| MAE proteinas | 3,88 g | No disponible |
| MAE carbohidratos | 7,68 g | No disponible |
| MAE grasas | 4,70 g | No disponible |
| MAE peso de racion | 28,50 g | No disponible |
| Casos limite curados (20) | 18/20 superados, 12 con error 0,0 % | No disponible |

No se han publicado resultados en benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores miden exclusivamente la tarea de estimación nutricional.

## Requisitos de hardware

- VRAM/RAM: el artefacto pesa 1,81 GB; el runtime LiteRT-LM requiere un mínimo declarado de 4 GB de RAM en el dispositivo.
- GPU: no se requiere GPU; el backend documentado es `Backend.CPU()` con XNNPACK y activaciones FP32. No se mencionan aceleraciones por GPU o NPU.
- Dispositivos de consumo: diseñado para móviles Android `arm64-v8a` y emuladores `x86_64`; no está pensado para A100, H100 ni RTX 4090, ya que el formato `.litertlm` no es compatible con los runtimes de servidor habituales.
- Despliegue: LiteRT-LM en Android. No se publican pesos en safetensors ni GGUF, por lo que no es directamente desplegable en vLLM, llama.cpp, Ollama o TGI sin una conversión previa no documentada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Carbo Darija 1.7B | 1,7 B | No disponible | Extraccion nutricional multilingue (ary/ar/fr/en) | Apache-2.0 | LiteRT-LM, Android CPU |
| Qwen3-1.7B (base) | 1,7 B | No disponible en esta ficha | Generacion general, multilingue | Apache-2.0 | Safetensors, GGUF, multiples runtimes |
| Gemma 3 1B | 1 B | No disponible en esta ficha | Generacion general, on-device | Gemma Terms | LiteRT, GGUF, etc. |
| SmolLM2-1.7B | 1,7 B | No disponible en esta ficha | Generacion general, edge | Apache-2.0 | Safetensors, GGUF |

La comparación directa es limitada: Carbo Darija es un especialista de una sola tarea y sus benchmarks no son comparables con los de modelos generalistas. Frente a Qwen3-1.7B, gana en precisión de parseo JSON y normalización culinaria marroquí, pero pierde flexibilidad y solo se distribuye en formato LiteRT-LM. Los datos de contexto de los modelos alternativos no se han verificado en esta ficha y se marcan como no disponibles.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado a estimación nutricional; su rendimiento en generación libre, código o razonamiento general no está evaluado y probablemente sea inferior al del modelo base.
- Sesgo geográfico y culinario: el holdout se centra en platos marroquíes y «global fitness staples»; la precisión en otras cocinas (asiática, latinoamericana, etc.) no está medida.
- Alucinación de cantidades: aunque el JSON sea sintácticamente válido en el 100 % de los casos, las estimaciones de gramos y macros tienen errores; el MAE de peso de ración es de 28,50 g, relevante para usuarios que dependan de precisiones altas.
- Dependencia de reconciliación externa: parte de la precisión declarada depende de la base de datos de ingredientes de Carbo; sin ella, el MAPE bruto es ligeramente peor.
- Contexto no documentado: se desconoce la longitud máxima de entrada; descripciones de comidas muy largas podrían truncarse.
- Formato propietario de despliegue: al publicarse solo como `.litertlm`, no se puede servir en infraestructura estándar (vLLM, TGI) sin conversión, y no hay pesos en safetensors ni GGUF.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre exactitud nutricional; no debe usarse como sustituto de consejo médico o dietético profesional.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni issues documentados; la validación externa es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SAIN0/carbo-darija-1.7b
- Aplicación Carbo: https://carbo-tau.vercel.app
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- LiteRT-LM (runtime de Google): no se proporciona enlace en la información disponible.
