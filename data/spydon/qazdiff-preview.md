# Spydon/QazDiff-Preview

## Resumen

QazDiff-Preview es un adaptador LoRA de ajuste fino sobre el modelo base google/diffusiongemma-26B-A4B-it, desarrollado por el usuario independiente Spydon. Su objetivo es mejorar el comportamiento del modelo en kazajo (código de idioma `kk`), concretamente en la distinción de oraciones gramaticalmente correctas frente a variantes casi idénticas con un error morfológico. El repositorio contiene únicamente los pesos del adaptador (0,3 GB), no el modelo completo, y requiere cargar el modelo base para su uso.

El adaptador se evaluó en un conjunto privado de 1.600 pares mínimos en kazajo, donde la precisión global pasó del 61,06 % del modelo base al 81,19 % con el adaptador, una mejora de 20,13 puntos porcentuales. Se trata de una comprobación de línea base sobre cuatro fenómenos morfológicos (armonía vocálica, concordancia de persona y número, concordancia posesiva y concordancia de caso), no de una evaluación general de calidad lingüística.

El modelo base tiene una arquitectura de difusión por bloques para lenguaje (DiffusionGemma), con 26B de parámetros totales y 4B activos, y el adaptador aplica LoRA de rango 32 sobre las proyecciones de atención y feed-forward denso del codificador y decodificador del lenguaje. El checkpoint es una previsualización de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre DiffusionGemma (difusión por bloques para lenguaje) |
| Parametros totales | 74.342.400 (solo adaptador); 26B en el modelo base |
| Parametros activos | 4B en el modelo base (MoE); no aplica al adaptador |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kazajo (`kk`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/diffusiongemma-26B-A4B-it, un modelo de difusión por bloques para generación de texto con 26B de parámetros totales y 4B activos, revisión `cd40195554d3cfcb56f34b9adfb66efc790ed5b6`. Los pesos base permanecen congelados; LoRA se aplica a las proyecciones de atención y feed-forward denso en el codificador y el decodificador del lenguaje. El adaptador tiene rango 32, alpha 64 y dropout 0.

El entrenamiento utilizó una mezcla de texto kazajo empaquetado y ejemplos supervisados de instrucciones con una proporción de muestreo 3:1. Se realizaron 600 pasos de optimizador con batch efectivo 16 y microbatch 4, lo que supone 9.600 ejemplos y 2.457.600 posiciones objetivo del decodificador (incluido padding). La tasa de aprendizaje fue de 0,0002 tras 30 pasos de calentamiento, con decaimiento coseno hasta 0,00002. La función objetivo combina la entropía cruzada media de denoising sobre el lienzo completo y la entropía cruzada de next-token del codificador en las posiciones supervisadas del prefijo, con pesos iguales. Se aplicó self-conditioning con probabilidad del 50 %. El entrenamiento se ejecutó en una NVIDIA H200 en BF16 con semilla 20261216. Los conjuntos de entrenamiento y evaluación son privados, lo que limita la reproducción independiente.

## Capacidades

- Generación de texto en kazajo mediante el modelo base de difusión por bloques.
- Puntuación de preferencia gramatical: el adaptador permite comparar oraciones candidatas mediante la entropía cruzada de denoising promediada en varios niveles de ruido.
- Discriminación de fenómenos morfológicos concretos: armonía vocálica, concordancia de persona y número, concordancia posesiva y concordancia de caso.
- Capacidades heredadas del modelo base (razonamiento, código, instrucciones) no evaluadas en este adaptador.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: solo se documenta kazajo para el adaptador.

## Casos de uso

- Investigación lingüística en kazajo: el adaptador sirve como línea base reproducible para medir mejoras en morfología comparando puntuaciones de denoising entre oraciones candidatas.
- Corrección gramatical asistida: dado un par de oraciones casi idénticas, el modelo puede puntuar cuál es más probable y señalar la variante con error morfológico, útil en herramientas de revisión para hablantes no nativos.
- Evaluación de modelos de difusión para lenguaje: permite estudiar cómo el ajuste fino LoRA afecta a la preferencia gramatical en una arquitectura de difusión por bloques, un área con poca literatura empírica.
- Generación exploratoria en kazajo: el modelo base con el adaptador puede producir texto en kazajo para prototipos, siempre con revisión humana posterior.
- Análisis de errores por fenómeno: el desglose por categoría (armonía vocálica, concordancia de caso, etc.) permite priorizar datos de entrenamiento en las categorías más débiles, como la concordancia de caso (69,50 %).
- Benchmark interno de adaptadores LoRA: el conjunto de pares mínimos y la metodología de puntuación sirven como referencia para comparar futuros adaptadores sobre el mismo modelo base.

## Benchmarks y rendimiento

Resultados en el conjunto privado de 1.600 pares mínimos en kazajo (puntuación por entropía cruzada de denoising promediada en cinco niveles de ruido: 0,1, 0,3, 0,5, 0,7 y 0,9):

| Fenomeno | Pares | Base | QazDiff Preview |
|---|---:|---:|---:|
| Armonia vocalica | 400 | 60,00 % | 84,50 % |
| Concordancia de persona y numero | 400 | 71,50 % | 90,50 % |
| Concordancia posesiva | 400 | 58,00 % | 80,25 % |
| Concordancia de caso | 400 | 54,75 % | 69,50 % |
| **Global** | **1.600** | **61,06 %** | **81,19 %** |

El adaptador seleccionó la oración gramatical 1.299 veces frente a 977 del modelo base, una ganancia de 20,13 puntos porcentuales. Corrigió 476 errores del modelo base e introdujo 154 errores nuevos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,3 GB, pero requiere cargar el modelo base completo de 26B parámetros en BF16.
- El ejemplo de carga asume una GPU CUDA con memoria suficiente para el modelo completo en BF16 (el entrenamiento se realizó en una NVIDIA H200).
- No cabe en GPU de consumo en BF16; no se documentan opciones de cuantización para el modelo base.
- Opciones de despliegue: transformers 5.27.1, peft 0.22.0 y accelerate 1.16.0, con `attn_implementation="sdpa"` y `use_kernels=False`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento kazajo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QazDiff-Preview (adaptador) | 74,3M (adaptador) sobre base 26B/4B | no disponible | 81,19 % en pares mínimos | Apache 2.0 | Hugging Face |
| google/diffusiongemma-26B-A4B-it | 26B totales / 4B activos | no disponible | 61,06 % en el mismo conjunto | no disponible | Hugging Face |
| Otros modelos para kazajo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Los resultados cubren una única ejecución de entrenamiento y cuatro fenómenos morfológicos concretos; no demuestran mejoras en escritura abierta, precisión factual, seguimiento de instrucciones ni seguridad.
- La concordancia de caso sigue siendo la categoría más débil (69,50 %), con margen de mejora claro.
- El adaptador introdujo 154 errores nuevos además de corregir 476, por lo que no es una mejora uniforme.
- Los conjuntos de entrenamiento y evaluación son privados, lo que impide la reproducción independiente de los resultados.
- Las salidas pueden contener errores gramaticales, afirmaciones inventadas o sesgos; se recomienda revisión por un hablante nativo de kazajo antes de publicar contenido generado.
- La puntuación utilizada aproxima preferencia entre oraciones, no es una probabilidad exacta.
- El adaptador no incluye los experimentos de tokenización, objetivo y enmascaramiento morfológicos mencionados en la model card.
- Uso previsto: investigación lingüística en kazajo, puntuación de preferencia gramatical y generación exploratoria; no es un modelo listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Spydon/QazDiff-Preview
- Modelo base: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- Perfil del autor: https://huggingface.co/Spydon
- Resultados agregados por fenómeno: ./evaluation.json (en el repositorio del modelo)
- Licencia: ./LICENSE (Apache 2.0, en el repositorio del modelo)
