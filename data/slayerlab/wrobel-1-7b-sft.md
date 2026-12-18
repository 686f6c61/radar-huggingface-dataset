# SlayerLab/Wrobel-1.7B-SFT

## Resumen

Wrobel-1.7B-SFT es un checkpoint de ajuste supervisado (SFT) bilingüe polaco/inglés desarrollado por SlayerLab sobre Wrobel-1.7B-Preview, a su vez un preentrenamiento continuado (CPT) de 1.000 millones de tokens sobre LiquidAI/LFM3-1.7B-Base. El modelo cuenta con 1,73 mil millones de parámetros y una arquitectura tri-híbrida LFM3 de 24 capas que combina 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global.

Su propósito principal es servir como base de arranque en frío para aprendizaje por refuerzo con recompensas verificables (GRPO): ofrece un seguimiento de instrucciones sólido (66,54 % estricto en IFEval), tool calling nativo en XML de LFM3 y ausencia de olvido catastrófico en las 15 tareas de CodeSOTA evaluadas. Es relevante porque demuestra que un modelo de menos de 2B parámetros puede mantener capacidades agénticas y multilingües competitivas frente a alternativas polacas de mayor tamaño como Bielik-11B, con un contexto declarado de 256K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 tri-híbrida (24 capas: 13 convoluciones cortas con compuerta, 5 de atención de ventana deslizante, 6 de atención global) |
| Parametros totales | 1,73B (1.728.801.536 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens (entrenado en SFT hasta 4.096 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | Safetensors (librería transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura tri-híbrida de LFM3: 24 capas repartidas entre convoluciones cortas con compuerta (13), atención de ventana deslizante (5) y atención global (6). Esta combinación reduce el coste computacional frente a un transformer denso de atención completa, manteniendo capacidad de modelado de largo alcance. El checkpoint base Wrobel-1.7B-Preview añadió 1.000 millones de tokens de CPT en polaco e inglés sobre LFM3-1.7B-Base.

El SFT se realizó en dos iteraciones. La v1 (731 pasos, 80,95M tokens totales, 50,88M supervisados, 1 época) alcanzó 66,54 % en IFEval Prompt Strict, pero una auditoría detectó cuatro problemas: conflicto entre instrucciones JSON de Hermes en el system prompt y XML nativo en los turnos de asistente (29.355 muestras de herramientas afectadas), ausencia del prefijo no-thinking de la plantilla oficial, fuga de validación del 42,07 % entre tulu3_if y nemotron_if_v3, y falta de ejemplos polacos de tool calling. La v2 reconstruyó el pipeline con la plantilla oficial `apply_chat_template(enable_thinking=False)`, máscaras de asistente nativas, eliminación total del JSON de Hermes, deduplicación a nivel de prompt antes del split (137.806 prompts únicos, 377 bloques de validación independientes) y una mezcla bilingüe ampliada (92,78M tokens, 54,27M supervisados, 847 pasos, 1 época) con tool calling polaco, matemáticas polacas, QA con fundamento y diálogos multiturno. La pérdida de validación evolucionó de forma monótona de 1,1977 a 0,9001.

## Capacidades

- Generación de texto conversacional bilingüe polaco/inglés con plantilla ChatML oficial de LFM3.
- Seguimiento de instrucciones estricto y laxo (IFEval: 66,54 % strict, 70,24 % loose).
- Tool calling nativo en formato XML de LFM3, con herramientas estructuradas pasadas directamente a la plantilla.
- Modo de razonamiento desactivable mediante `enable_thinking=False` y etiquetas think en el prefijo.
- Razonamiento matemático en polaco e inglés (datos qwen3_math_pl en el entrenamiento).
- QA con fundamento en fuentes (grounded_pl_v2).
- Conversaciones multiturno y flujos agénticos de varios pasos.
- Capacidad de razonamiento científico evaluada en GPQA Diamond (datos parciales en la model card).

## Casos de uso

- Atención al cliente en polaco: el modelo gestiona diálogos multiturno con hasta 256K tokens de contexto, adecuado para historiales largos de conversación e integración de herramientas de consulta de pedidos mediante el formato XML nativo.
- Asistentes con tool calling en producción: al usar la plantilla oficial de LFM3 con herramientas estructuradas, se puede integrar en pipelines que invocan APIs externas sin conversiones intermedias a JSON de Hermes.
- Generación y revisión de código en entornos polacos: las 15 tareas de CodeSOTA sin regresión indican que mantiene competencia en código tras el SFT, útil para autocompletado o revisión en repositorios con documentación en polaco.
- Base para RL con recompensas verificables: su diseño como cold-start auditado para GRPO permite arrancar experimentos de refuerzo con validación limpia y sin fugas de datos.
- Educación y tutoría matemática bilingüe: los datos de matemáticas en polaco y el modo no-thinking lo hacen apto para explicaciones paso a paso en ambos idiomas.
- Procesamiento de documentos largos en polaco: la ventana de 256K tokens permite resumir o extraer información de contratos, informes o expedientes extensos sin troceado agresivo.
- Evaluación comparativa de modelos pequeños: sirve como referencia reproducible para estudiar el efecto del SFT y el CPT en modelos sub-2B.

## Benchmarks y rendimiento

Los datos disponibles en la model card se limitan a IFEval y GPQA Diamond (este último truncado en el extracto). No se han publicado resultados completos de las 15 tareas CodeSOTA en la información proporcionada.

| Benchmark | Wrobel-1.7B SFT-v2 | Bielik-11B v3.0/v3.1 | Slayer 1B 1.09 70k | LFM3-1.7B Base | Bielik-1.5B v3.0 | Qwen3.5 0.8B Base |
|---|---|---|---|---|---|---|
| IFEval (Prompt Strict) | 66,54 % | 55,30 % | 32,72 % | — | 49,17 % | — |
| IFEval (Prompt Loose) | 70,24 % | No disponible | No disponible | No disponible | No disponible | No disponible |
| IFEval (Inst Strict) | 75,54 % | No disponible | No disponible | No disponible | No disponible | No disponible |
| IFEval (Inst Loose) | 78,66 % | No disponible | No disponible | No disponible | No disponible | No disponible |
| GPQA Diamond (0-shot) | No disponible (dato truncado) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,5 GB de pesos más overhead de activaciones y KV cache; en cuantización de 4 bits se podría situar en torno a 1-1,5 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16; A100, H100 o RTX 4090 para mayor throughput y contexto largo.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares en FP16; en GPUs de 8 GB requeriría cuantización.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere custom_code); no se han publicado pesos GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval Prompt Strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-1.7B-SFT | 1,73B | 256K | 66,54 % | LFM Open License v1.0 | Hugging Face (SlayerLab) |
| Bielik-11B v3.0/v3.1 | 11B | No disponible | 55,30 % | No disponible | Hugging Face |
| Bielik-1.5B v3.0 | 1,5B | No disponible | 49,17 % | No disponible | Hugging Face |
| Slayer 1B 1.09 70k | ~1B | No disponible | 32,72 % | No disponible | No disponible |
| LFM3-1.7B Base | 1,7B | No disponible | No disponible | LFM Open License v1.0 | Hugging Face (LiquidAI) |

Wrobel-1.7B-SFT supera en IFEval Prompt Strict a Bielik-11B pese a tener casi seis veces menos parámetros, y también a Bielik-1.5B y Slayer 1B. La comparación con Qwen3.5 0.8B Base no está disponible en los datos proporcionados.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible; al estar entrenado principalmente en polaco e inglés, el rendimiento en otros idiomas será limitado.
- Riesgo de alucinación: como todo modelo de 1,7B sin RLHF posterior, puede generar contenido plausible pero incorrecto, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto: aunque declara 256K tokens, el SFT solo se entrenó hasta 4.096 tokens, por lo que el rendimiento más allá de esa longitud no está garantizado.
- Restricciones de licencia: la LFM Open License v1.0 es una licencia "other" con condiciones específicas; es necesario revisar el archivo LICENSE antes de uso comercial.
- Requiere `trust_remote_code=True` y código personalizado para cargar el modelo, lo que añade una dependencia de seguridad en producción.
- El checkpoint está pensado como base para RL; su rendimiento final en tareas complejas puede mejorar tras un ajuste posterior.
- Los benchmarks publicados se limitan a IFEval y GPQA Diamond parcial; no hay evidencia completa de las 15 tareas CodeSOTA en la información disponible.
- El modelo se creó en diciembre de 2026 según metadatos del Hub, con 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/Wrobel-1.7B-SFT
- Modelo base: https://huggingface.co/SlayerLab/Wrobel-1.7B-Preview
- Modelo original LFM3: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
