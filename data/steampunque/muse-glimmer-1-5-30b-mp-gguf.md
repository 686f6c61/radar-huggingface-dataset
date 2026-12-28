# steampunque/Muse-Glimmer-1.5-30B-MP-GGUF

## Resumen

Muse-Glimmer-1.5-30B-MP-GGUF es una cuantización mixta en formato GGUF del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario steampunque en Hugging Face el 21 de diciembre de 2026. El modelo original es un modelo denso con capacidad de visión que combina capas de atención con bloques SSM (parece una arquitectura híbrida transformer/SSM según los tipos de capa del esquema de cuantización) y que ha sido sometido a entrenamiento con refuerzo (RL).

La aportación principal de este repositorio no es el modelo en sí, sino el esquema de cuantización por capas de precisión mixta (MP) que aplica niveles diferentes de cuantización a cada capa, con un mínimo de Q4_K y embebidos y capa de salida en Q6_K. El objetivo declarado es que el modelo pueda ejecutarse completamente descargado en una GPU de 24 GB de VRAM con margen para la torre de visión y el contexto.

El repositorio incluye además cuantizaciones mixtas específicas para el asistente especulativo DFLASH2 (Q4_E_H de 1,5 GB y Q3_E_H de 1,2 GB) y para la torre de visión (tamaño equivalente a Q8_0 soportado en Q6_K/Q8_0/F16). Con 7.040 descargas y una licencia Apache 2.0, es relevante para quienes quieren desplegar un modelo de 30B con visión en hardware de consumo o semiprofesional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida transformer/SSM densa (tipos de capa: attn, ssm, ffn, ffn_g, ffn_u, ffn_d) con torre de visión |
| Parámetros totales | 30B (según el nombre del modelo); los metadatos del Hub informan de 2.772.159.744 parámetros de pesos completos |
| Parámetros activos | No es MoE (modelo denso) |
| Longitud de contexto | No disponible (el DFLASH2 consume aproximadamente 84.000 tokens de KV en F16) |
| Tipos de cuantización | GGUF de precisión mixta: Q4_K, Q5_K y Q6_K por capa (mínimo Q4_K); embebidos y salida en Q6_K; cuantizaciones adicionales Q3_K para el asistente y Q6_K/Q8_0/F16 para la torre de visión |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el repo ocupa 47,7 GB e incluye cuantizaciones del modelo principal, del asistente DFLASH2, de la torre de visión y el archivo mmproj) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un modelo denso entrenado con RL (según la model card: "dense RL model") con capacidad de visión. El esquema de cuantización del repositorio revela una arquitectura híbrida: además de capas de atención estándar (attn_q, attn_k, attn_v, attn_o) y bloques FFN con proyecciones de puerta y up/down (ffn_g, ffn_u, ffn_d), incluye capas SSM, lo que apunta a mecanismos de estado recurrente combinados con atención. El esquema aplica 52 bloques indexados con asignaciones individuales de cuantización (por ejemplo, las capas 0 y 1 en Q5_K_666, las capas 2 a 27 en Q4_K_665 o Q4_K_554, y la capa 51 en Q6_K_866), usando además fusión QKV controlada por la entrada V del mapa de tipos.

La cuantización fue calibrada por el autor para mantener una tasa de éxito cercana al 100 % en un conjunto seleccionado de prompts de razonamiento con muestreo voraz determinista. La versión del 21 de diciembre de 2026 cambió los embebidos de Q5_K a Q6_K: sacrifica dithering de ruido en los vectores de embedding y falla un prompt ambiguo del conjunto de pruebas (que de todos modos se acertaba por razonamiento incorrecto), a cambio de un rendimiento sólido en generación de código en un conjunto de evaluación pequeño. El cuantizador admitió que el cambio se inspiró en las necesidades de Qwen4 35B A3B.

## Capacidades

- Generación de texto conversacional (el tag "conversational" está presente en el repositorio).
- Procesamiento de entradas de imagen y texto con salida de texto mediante la torre de visión y el archivo mmproj incluido.
- Razonamiento: la cuantización se optimizó sobre un conjunto de prompts de razonamiento con muestreo determinista.
- Generación de código: el autor declara rendimiento sólido en generación de código sobre su conjunto de evaluación.
- Aceleración por decodificación especulativa con el asistente DFLASH2, que según el autor aproximadamente duplica la tasa de generación.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en GPU de 24 GB con visión: la cuantización Q4_E_H ocupa 17,6 GB y está dimensionada por el autor para ejecutarse completamente descargada en 24 GB de VRAM dejando espacio para la torre de visión y el KV de contexto.
- Asistente de codificación local: el autor reporta rendimiento estable en generación de código dentro de su conjunto de evaluación; con el asistente Q3_E_H de 1,2 GB se obtiene aceleración especulativa con menos sobrecarga de memoria que el Q4_E_H de 1,6 GB.
- Análisis de imágenes con descripción textual: el archivo mmproj y la cuantización dedicada de la torre de visión (≈Q8_0 de tamaño, sin pérdida apreciable frente a F16 según el autor) permiten procesar imágenes junto con texto.
- Evaluación de inferencia especulativa: el repositorio ofrece tres variantes (modelo principal, asistente DFLASH2 y torre de visión) para medir el compromiso entre tamaño, KV extra del asistente (aproximadamente 84.000 tokens F16) y velocidad de generación.
- Experimentos de cuantización por capas: los esquemas LAYER_TYPES documentados sirven como plantilla reproducible para calibrar cuantizaciones mixtas de modelos híbridos attn/SSM.
- Servir el modelo a través de endpoints compatibles: la etiqueta endpoints_compatible indica que puede combinarse con plataformas de despliegue de GGUF, con la salvedad de que la cuantización fue validada por el autor solo con un conjunto pequeño de prompts.

## Benchmarks y rendimiento

| Cuantización | Tamaño | Perplejidad | Comentario |
|---|---|---|---|
| Q4_K_M | 19,2e9 | No disponible | Cuantización estándar de ggml.org |
| Q4_E_H | 17,6e9 | 6,9 | Esquema de capas extendido con precisión mixta, embebidos Q6_K y salida Q6_K |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). La model card solo menciona una "tasa de éxito cercana al 100 %" sobre un conjunto curado de prompts de razonamiento con muestreo voraz, si bien el autor matiza que un prompt ambiguo falla en la versión con embebidos Q6_K.

## Requisitos de hardware

- VRAM estimada: 17,6 GB para el cuantizado principal Q4_E_H; el repositorio completo ocupa 47,7 GB.
- El autor indica que el modelo, con su torre de visión, entra completamente descargado en 24 GB de VRAM, lo que apunta a tarjetas tipo RTX 3090, RTX 4090, RTX A5000 o similares.
- El asistente especulativo DFLASH2 añade 1,5 GB de pesos cuantizados y consume unos 84.000 tokens de KV en F16; la variante Q3_E_H reduce el asistente a 1,2 GB.
- La torre de visión cuantizada se comporta como Q8_0 en tamaño, con una parte en F16 (capas 0, 1, 48 y 49).
- Opciones de despliegue: GGUF es compatible con llama.cpp y derivados (Ollama, entre otros); el tag endpoints_compatible sugiere integración con endpoints estándar. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no hay cifras concretas; solo la afirmación de que el asistente DFLASH2 "aproximadamente duplica" la tasa de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Comentarios |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MP-GGUF | 30B (dense) | No disponible | Apache 2.0 | GGUF en HF | Cuantización mixta optimizada para 24 GB de VRAM |
| Muse-Glimmer-1.5-30B (base) | 30B (dense) | No disponible | No disponible en la información | HF (meta-models) | Modelo original sin cuantizar; el repo cuantizado enlaza a él |
| Qwen4 35B A3B | 35B (A3B) | No disponible | No disponible | No disponible | Mencionado en la model card como referencia: necesitaba Q5_K para su mejor rendimiento |
| Qwen3-4 / Gemma4 MTP | No disponible | No disponible | No disponible | No disponible | Mencionados como especuladores más pequeños con menor ocupación de KV |

La información disponible sobre modelos comparables es muy limitada; el autor solo cita Qwen4 35B A3B y los especuladores Qwen3-4 y Gemma4 MTP como referencias de calibración.

## Limitaciones y advertencias

- La cuantización fue evaluada sobre "un conjunto pequeño" de prompts; hay un caso de fallo conocido (un prompt ambiguo) en la versión con embebidos Q6_K.
- El asistente DFLASH2 no comparte contexto con el modelo principal y añade una sobrecarga de KV de unos 84.000 tokens F16, lo que reduce el contexto disponible y puede sorprender en configuraciones con pocos recursos.
- El esquema de cuantización es experimental y poco convencional (cuantización por capa con nomenclatura propia Q4_K_554, Q5_K_666, etc.), lo que dificulta su verificación independiente.
- El repositorio ocupa 47,7 GB por contener múltiples variantes; conviene descargar solo los archivos necesarios.
- Los metadatos del Hub informan de 2.772.159.744 parámetros de pesos completos frente a los 30B del nombre, una discrepancia no explicada que conviene verificar antes de planificar recursos.
- El autor menciona una versión del cuantizador fechada el 12/21/2026 (formato mes/día/año, coherente con la fecha de creación del repo).
- Idiomas soportados, sesgos y comportamiento en producción: no disponible en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo base ni de la cuantización.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/steampunque/Muse-Glimmer-1.5-30B-MP-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantización estándar de referencia: ggml.org (mencionado en la model card, sin URL)
