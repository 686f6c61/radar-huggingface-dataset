# yhavinga/gemma-4-31b-it-en-nl-grpo-lora

## Resumen

Gemma 4 31B-it English→Dutch GRPO LoRA es un adaptador LoRA para el modelo base google/gemma-4-31B-it, desarrollado por el usuario yhavinga. Su propósito es traducir del inglés al neerlandés produciendo un texto más natural y menos "translationese" (calco de la estructura del original), preservando al mismo tiempo la fidelidad de la traducción. Se entrenó mediante aprendizaje por refuerzo GRPO en línea, una técnica que optimiza directamente una recompensa en lugar de imitar pares de referencia.

El adaptador es relevante porque aborda un problema clásico de la traducción automática neuronal: la fluidez. Los modelos entrenados por supervisión tienden a reproducir la sintaxis del idioma origen, mientras que este adaptador usa una recompensa basada en un clasificador discriminador de neerlandés nativo frente a neerlandés de ida y vuelta, junto con penalizaciones de calidad de traducción (MetricX-24-QE) y de longitud.

El modelo es un adaptador PEFT de rango 32 sobre un transformer de 31 mil millones de parámetros, con licencia Apache 2.0. Solo cubre la dirección inglés→neerlandés y está pensado para despliegues donde la naturalidad del neerlandés de salida es crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 4 31B-it) + adaptador LoRA |
| Parametros totales | 31B (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; existe variante GGUF del adaptador fusionado en Q4_K_M y Q8_0 |
| Idiomas soportados | Inglés (entrada) y neerlandés (salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF en el repositorio fusionado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-31B-it, un transformer decoder-only de 31B parámetros. El adaptador LoRA tiene rango 32, alpha 16 (escala 0.5) y se aplica sobre las capas de atención. El entrenamiento usa GRPO en línea con la variante Dr. GRPO (ventaja de grupo sin división por desviación típica): en cada iteración se muestrean 8 traducciones por fuente en inglés con temperatura 1.0 sobre 512 fuentes.

Las fuentes son pasajes en inglés de 20 a 256 tokens extraídos sin solapamiento entre iteraciones de cinco conjuntos de datos de originales neerlandeses con traducciones al inglés (fineweb-2, Handelingen Tweede Kamer, Open Raadsinformatie, sitios del Rijksoverheid y Rechtspraak) más prompts en inglés de flan-nl. Solo se usa la columna inglesa como prompt; el entrenamiento actualiza sobre las propias rollouts neerlandesas del modelo, no sobre la columna neerlandesa original.

La recompensa (C2) es el logit recortado (±12) de un clasificador ModernBERT de 230M afinado para distinguir neerlandés original de neerlandés de ida y vuelta generado por Gemma 4 31B-it, menos penalizaciones por regresiones de MetricX-24-QE por encima del ancla greedy del modelo base y por desviaciones de longitud fuera de [0.85, 1.15] respecto al ancla. Los fallos duros (truncamiento, bucles, inglés residual, QE > 10) reciben −30.

## Capacidades

- Traducción inglés→neerlandés con énfasis en naturalidad e idiomaticidad.
- Preservación de nombres, números, detalles, matices y tono del original.
- Mantenimiento de párrafos, saltos de línea y formato.
- Funciona con decodificación greedy (temperatura 0) y también genera candidatos diversos al muestrear (por ejemplo, temperatura 1.0 para reranking best-of-N).
- Uso con el chat template del modelo base con el modo thinking desactivado (por defecto).
- No cubre otras direcciones de traducción ni otros pares de idiomas.

## Casos de uso

- Traducción de documentación técnica del inglés al neerlandés: el adaptador mantiene terminología, números y formato, adecuado para manuales y guías donde la naturalidad importa.
- Localización de sitios web institucionales: los datos de entrenamiento incluyen sitios del Rijksoverheid, por lo que el registro administrativo neerlandés está bien representado.
- Traducción de actas parlamentarias y documentos públicos: el corpus Handelingen Tweede Kamer entrena el estilo formal de debates y actas.
- Traducción de resoluciones judiciales: el corpus Rechtspraak aporta registro jurídico neerlandés, útil para documentos legales.
- Generación de candidatos para reranking: al muestrear con temperatura 1.0 se obtienen varias traducciones que un sistema posterior puede puntuar y seleccionar.
- Traducción de contenido editorial y noticias: el corpus fineweb-2 aporta texto web general para prosa divulgativa.
- Integración en pipelines de traducción asistida: el adaptador se fusiona en el modelo base y se cuantiza a GGUF para despliegue local con llama.cpp o LM Studio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en bf16 con transformers y peft: aproximadamente 62 GB de memoria de acelerador o CPU.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB o configuraciones multi-GPU con device_map="auto".
- Para menor huella, fusionar el adaptador (merge_and_unload) y cuantizar; existe variante GGUF Q4_K_M y Q8_0 para llama.cpp y LM Studio.
- No cabe en GPU de consumo en bf16; las variantes cuantizadas GGUF permiten despliegue en equipos con menos VRAM, aunque el tamaño de 31B exige comprobar el presupuesto de memoria.
- Opciones de despliegue: transformers + peft, llama.cpp, LM Studio; vLLM y TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yhavinga/gemma-4-31b-it-en-nl-grpo-lora | 31B (base) + LoRA r32 | no disponible | RL GRPO en línea | Apache 2.0 | Hugging Face (adaptador PEFT) |
| yhavinga/gemma-4-31b-it-en-nl-lora | 31B (base) + LoRA | no disponible | SFT best-of-8 filtrado por juez | Apache 2.0 | Hugging Face (adaptador PEFT) |
| google/gemma-4-31B-it | 31B | no disponible | Modelo base instruct | Términos de Gemma | Hugging Face |

## Limitaciones y advertencias

- Solo traduce del inglés al neerlandés; no cubre otras direcciones ni pares de idiomas.
- El adaptador requiere el modelo base google/gemma-4-31B-it; no es un modelo autónomo.
- Riesgo de alucinación y de omisiones o adiciones en textos largos, aunque el prompt de uso exige fidelidad estricta.
- El entrenamiento se apoya en un clasificador de naturalidad y en MetricX-24-QE; la recompensa puede favorecer estilos presentes en los corpus de entrenamiento (administrativo, jurídico, web) y penalizar otros registros.
- El prompt de uso está en inglés y debe respetarse para obtener el comportamiento esperado.
- Licencia Apache 2.0 para el adaptador; verificar los términos del modelo base Gemma para uso comercial.
- No hay benchmarks publicados que permitan cuantificar la mejora frente al modelo base.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-grpo-lora
- Colección de traductores inglés→neerlandés: https://huggingface.co/collections/yhavinga/gemma-4-31b-it-englishdutch-translators-6b0953b29019075d9704f0a0
- Variante GGUF del adaptador GRPO: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-grpo-GGUF
- Adaptador compañero entrenado con SFT: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-lora
- Variante GGUF del adaptador SFT: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Colección de originales neerlandeses con traducciones al inglés: https://huggingface.co/collections/yhavinga/dutch-originals-with-english-translations-gemma-4-6af71821b216382e74d50896
- Dataset fineweb-2-nl-en-gemma4: https://huggingface.co/datasets/yhavinga/fineweb-2-nl-en-gemma4
- Dataset handelingen-tweede-kamer-nl-en-gemma4: https://huggingface.co/datasets/yhavinga/handelingen-tweede-kamer-nl-en-gemma4
- Dataset openraadsinformatie-nl-en-gemma4: https://huggingface.co/datasets/yhavinga/openraadsinformatie-nl-en-gemma4
- Dataset rijksoverheid-websites-nl-en-gemma4: https://huggingface.co/datasets/yhavinga/rijksoverheid-websites-nl-en-gemma4
- Dataset rechtspraak-nl-en-gemma4: https://huggingface.co/datasets/yhavinga/rechtspraak-nl-en-gemma4
- Dataset flan-nl: https://huggingface.co/datasets/yhavinga/flan-nl
- Clasificador de recompensa C2: https://huggingface.co/yhavinga/dmbert-230m-fineweb2-optout
