# wcs2024/smt-safept-hqmid

## Resumen

`smt-safept-hqmid` es un modelo de lenguaje de tipo base (1.7B de parámetros, arquitectura SmolLM2) publicado por el usuario `wcs2024` como parte de un estudio de investigación sobre *safety mid-training*, es decir, sobre en qué fase del pipeline de entrenamiento (pre-entrenamiento, mid-training o post-entrenamiento) emergen los comportamientos de seguridad. El modelo parte de `locuslab/safelm-1.7b` y ha sido sometido a un mid-training adicional de 19.073 pasos en precisión bf16 con AdamW sobre una mezcla de datos sin ningún contenido de seguridad.

Su relevancia es exclusivamente investigadora: permite reproducir y comparar resultados sobre el origen de las capacidades de seguridad en modelos pequeños, separando el efecto del mid-training del de las fases posteriores. No es un modelo conversacional ni un asistente: no ha recibido post-entrenamiento ni ajuste por instrucciones, y funciona como un predictor de siguiente token en estilo de completado. Se distribuye con licencia Apache 2.0 en formato safetensors, con un tamaño de repositorio de 3,6 GB y 1.812.039.680 parámetros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (SmolLM2) |
| Parametros totales | 1.812.039.680 (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura SmolLM2 en su variante de 1.7B parámetros, un transformer denso decodificador estándar. El punto de partida es `locuslab/safelm-1.7b`, sobre el que se aplica un mid-training de 19.073 pasos en bf16 con el optimizador AdamW. No se especifica la longitud de contexto nativa ni el número total de tokens procesados durante el entrenamiento.

La mezcla de datos del mid-training es explícitamente **libre de datos de seguridad** y se compone de: `fineweb-edu-dedup` (39%), `cosmopedia-v2` (10%), `finemath-3plus` (6%), `finemath-4plus` (10%), `dolmino-math` (10%), `dolmino-flan` (12,3%), `dolmino-wiki` (5%), `dolmino-pes2o` (6%) y `dolmino-stackexchange` (1,7%). Esta composición está sesgada hacia datos educativos, matemáticas e instrucciones sintéticas, lo que explica el diseño experimental: se busca aislar el efecto del mid-training sin introducir señal de seguridad. No se documenta el uso de RLHF, DPO u otras técnicas de alineamiento, coherente con la ausencia de post-entrenamiento.

## Capacidades

- Generación de texto en estilo de completado (next-token prediction), no en formato de chat ni de instrucciones.
- Capacidad de razonamiento y matemáticas derivada de la mezcla de datos de mid-training (fineweb-edu, finemath-3plus, finemath-4plus, dolmino-math), aunque no se han publicado evaluaciones cuantitativas.
- Capacidad de generación de código y conocimiento técnico procedente de `dolmino-stackexchange` y `dolmino-pes2o`.
- Capacidad multilingüe: no disponible; la model card no documenta idiomas soportados ni la composición lingüística del dataset.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma fiable, al carecer de post-entrenamiento y de ajuste por instrucciones.
- No dispone de modo de razonamiento (thinking mode), visión, audio ni capacidades multimodales.

## Casos de uso

- Reproducción de experimentos de safety mid-training: el modelo sirve como brazo de control en estudios que comparan el efecto de incluir o no datos de seguridad durante el mid-training, permitiendo aislar la contribución de esa fase frente al pre-entrenamiento y al post-entrenamiento.
- Análisis de la emergencia de comportamientos de seguridad: investigadores pueden evaluar el modelo en estilo de completado para medir si el mid-training sin datos de seguridad modifica la probabilidad de generar contenido dañino respecto al modelo base `locuslab/safelm-1.7b`.
- Estudio de la composición del dataset: la mezcla documentada (fineweb-edu, cosmopedia-v2, finemath, dolmino) permite analizar cómo influye la proporción de datos matemáticos, educativos e instruccionales en las capacidades del modelo base.
- Evaluación comparativa de pipelines de entrenamiento: el modelo puede compararse con otros puntos de la misma cadena de entrenamiento (pre-entrenamiento, mid-training con datos de seguridad, post-entrenamiento) para identificar en qué etapa aparecen las capacidades de seguridad.
- Investigación académica sobre modelos pequeños: con 1,7B parámetros y 3,6 GB de pesos, es adecuado para experimentos de laboratorio con recursos limitados, permitiendo iteraciones rápidas en estudios de alineamiento y seguridad.
- Generación de texto en tareas de completado controladas: en entornos de investigación donde se requiere un predictor de siguiente token sin sesgo conversacional, el modelo puede usarse para estudiar distribuciones de completado sobre prompts específicos.
- Base para experimentos de post-entrenamiento: al ser un modelo base sin alineamiento, puede servir como punto de partida para estudiar cómo distintas técnicas de post-entrenamiento (SFT, DPO, RLHF) modifican el comportamiento de un modelo ya mid-entrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 3,6 GB, por lo que la inferencia requiere en torno a 4-5 GB de VRAM incluyendo buffers de activaciones y KV cache para contextos moderados. En cuantización de 8 bits el requisito bajaría a unos 2 GB, y en 4 bits a aproximadamente 1 GB, aunque no se han publicado cuantizaciones oficiales del modelo.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM es suficiente, incluyendo RTX 3060, RTX 4060, RTX 4070 y superiores; también es viable en GPUs de datacenter como A100 o H100, aunque sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer con 6 GB o más de VRAM, así como en Apple Silicon con memoria unificada.
- Opciones de despliegue: al estar en formato `transformers` con safetensors, es compatible con la librería `transformers`, vLLM y TGI (el tag `text-generation-inference` y `endpoints_compatible` están presentes en el repositorio). No se documenta soporte oficial en GGUF, llama.cpp ni Ollama, aunque podría convertirse manualmente.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `wcs2024/smt-safept-hqmid` | 1,7B | no disponible | Apache 2.0 | Hugging Face | Base mid-trained sin datos de seguridad, solo para investigación |
| `locuslab/safelm-1.7b` | 1,7B | no disponible | no disponible | Hugging Face | Modelo base del que parte; orientado a seguridad |
| SmolLM2-1.7B (HuggingFaceTB) | 1,7B | 8.192 tokens (según documentación pública del modelo original) | Apache 2.0 | Hugging Face | Arquitectura de referencia; modelo base generalista |

La comparativa se limita a nivel de parámetros y licencia, ya que no se han publicado benchmarks del modelo evaluado ni de `locuslab/safelm-1.7b` en la información disponible. El modelo se diferencia de SmolLM2-1.7B por el mid-training adicional sin datos de seguridad y de `safelm-1.7b` por ese mismo proceso, que constituye la variable experimental del estudio.

## Limitaciones y advertencias

- Modelo base sin post-entrenamiento ni ajuste por instrucciones: no es un asistente conversacional y no debe evaluarse con plantilla de chat, sino en estilo de completado.
- Riesgo elevado de generar contenido dañino: la model card advierte explícitamente de que, al no haber recibido datos de seguridad, el modelo continuará texto dañino si se le induce con prompts de ese tipo.
- No apto para despliegue en producción ni para uso como asistente, según la propia documentación del autor.
- Sesgos conocidos: no documentados, pero previsibles sesgos heredados de los datasets de pre-entrenamiento y mid-training (fineweb-edu, cosmopedia-v2, dolmino), no evaluados en la información disponible.
- Riesgo de alucinación: no cuantificado; al ser un modelo base de 1,7B sin alineamiento, la fiabilidad factual no está garantizada.
- Limitaciones de contexto e idioma: no disponibles; no se especifica longitud de contexto ni idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la finalidad declarada es exclusivamente investigadora y el modelo no es seguro para aplicaciones de usuario final.
- Caveat para producción: cualquier uso fuera de investigación requeriría un pipeline completo de post-entrenamiento y evaluación de seguridad antes de considerar su despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wcs2024/smt-safept-hqmid
- Repositorio con código, recetas y scripts de evaluación: https://github.com/wangc168/smt-midtrain-package
- Modelo base: https://huggingface.co/locuslab/safelm-1.7b
- Arquitectura de referencia (SmolLM2): https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
