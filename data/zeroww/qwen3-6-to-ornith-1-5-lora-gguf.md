# ZeroWw/Qwen3.6-to-Ornith-1.5-LoRA.gguf

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un adaptador LoRA en formato GGUF construido a partir de la diferencia exacta de pesos en BF16 entre `ornith-ai/Ornith-1.5-35B-A3B` y `Qwen/Qwen3.6-35B-A3B`. El autor, ZeroWw, no realizó entrenamiento adicional: extrajo los tensores mediante peticiones HTTP range a los repositorios de safetensors de Hugging Face y aplicó una factorización de bajo rango (rank 64) sobre el delta bruto. El resultado es un artefacto de investigación que permite transformar un modelo Qwen3.6-35B-A3B en su descendiente Ornith-1.5 sin descargar los pesos completos.

El modelo base pertenece a la familia Qwen3.5/3.6 con arquitectura MoE híbrida (atención + SSM/linear attention), vocabulario de 248.320 tokens y 733 tensores con nombres y formas idénticas entre ambos checkpoints. El adaptador se distribuye en dos variantes: una completa (431 MB, 352 matrices) que reproduce fielmente el delta de pesos, y una reducida a atención y SSM (218 MB, 150 matrices) que es la única que mejora la perplejidad respecto al modelo base.

La relevancia de este artefacto es metodológica: documenta de forma cuantitativa qué cambia realmente entre dos modelos de la misma línea (routers de expertos ~7 %, `ssm_alpha/beta` 4-6 %, output norm ~0,47 %, layer norms sin cambios) y demuestra que la mayor parte de la aparente diferencia en GGUFs de baja precisión es ruido de cuantización. No es un modelo listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rank 64) sobre base MoE híbrida `qwen35moe` |
| Parametros totales | 57.077.760 (adaptador); modelo base no disponible en la información proporcionada |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 2048`) |
| Tipos de cuantizacion | GGUF; el adaptador se aplica sobre base IQ3_XXS / IQ4_XS / IQ3_S en los ejemplos |
| Idiomas soportados | no disponible |
| Licencia | no disponible como tal; el autor indica que los modelos subyacentes son MIT (Ornith) y licencia Qwen, y que los adaptadores se ofrecen "as-is" para investigación |
| Formato de pesos | GGUF (`general.type=adapter`, `adapter.type=lora`, `adapter.lora.alpha=64`) |

## Arquitectura y entrenamiento

El adaptador no se entrenó. Se construyó factorizando en rango 64 la diferencia exacta de pesos BF16 entre Ornith-1.5-35B-A3B y Qwen3.6-35B-A3B. La variante completa cubre `token_embd`, `output`, `attn_qkv`, `attn_q/k/v`, `attn_gate`, `attn_output`, `ssm_alpha/beta/out` y las matrices gate/up/down de los expertos compartidos. La variante `attn-only` elimina cabeza, embeddings y expertos compartidos, conservando únicamente matrices de atención y SSM/linear attention.

El modelo base es un transformer MoE con componentes de atención lineal/SSM, vocabulario de 248.320 tokens y 733 tensores. El análisis del delta en tensores F32 almacenados sin pérdida revela un desplazamiento estructurado de post-entrenamiento: routers de expertos ~7 %, `ssm_alpha/beta` 4-6 %, output norm ~0,47 %, layer norms sin cambios. Un estudio de compresión posterior identificó 59.099 unidades de experto estructuralmente muertas (patrones de filas cero idénticos en ambos modelos, heredados de la arquitectura, no inducidos por RL). El autor advierte que los cambios conductualmente más importantes (routers de expertos, matrices de expertos y norms) no son aplicables como LoRA en llama.cpp.

## Capacidades

- El adaptador en sí no aporta capacidades nuevas: modula el comportamiento del modelo base Qwen3.6-35B-A3B hacia el comportamiento de Ornith-1.5-35B-A3B.
- Generación de texto, matemáticas y código: el corpus de validación es mixto math/code/prose, aunque no se documentan capacidades específicas del modelo resultante.
- Tool calling, agentes, visión, audio y modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; solo se conoce el tamaño del vocabulario (248.320 tokens).
- Requiere llama.cpp build `b12662` o superior para las rutas de grafo LoRA de `qwen35moe`.

## Casos de uso

- Investigación sobre diferencias entre checkpoints: permite estudiar qué tensores cambian entre dos modelos de la misma familia sin descargar ambos pesos completos, aplicando el adaptador sobre una única base.
- Análisis de post-entrenamiento: cuantificar el efecto de routers de expertos, SSM y norms en el comportamiento del modelo mediante ablaciones con las dos variantes del adaptador.
- Reproducción de experimentos de perplejidad: el autor documenta un protocolo concreto (`llama-perplexity`, corpus de 5k tokens, `-c 512`, b12662) replicable con los escalados indicados.
- Evaluación de metodologías de factorización de bajo rango: sirve como referencia de hasta qué punto una LoRA rank 64 captura un delta real de pesos frente a un fine-tuning convencional.
- Estudio de cuantización: comparar el delta en tensores F32 sin pérdida frente al ruido introducido en GGUFs de baja precisión, como hace el autor con IQ3_XXS/IQ4_XS/IQ3_S.
- Docencia y divulgación técnica: ejemplo práctico de extracción de tensores vía HTTP range requests y de las limitaciones de LoRA en llama.cpp para ciertos tipos de tensor.

## Benchmarks y rendimiento

Perplejidad medida con `llama-perplexity` sobre corpus mixto math/code/prose de 5k tokens (`-c 512`, llama.cpp b12662). Incertidumbre de medida indicada por el autor: ±0,09.

| Modelo / configuración | PPL |
|---|---:|
| Ornith AD-IQ4_XS-IQ3_S (referencia) | 2,594 |
| Qwen IQ3_XXS base | 2,660 |
| Qwen + adaptador attn-only @1.0 | 2,652 |
| Qwen + adaptador attn-only @1.5 | 2,651 (mejor) |
| Qwen + adaptador attn-only @2.0 | 2,659 |
| Qwen + adaptador attn-only @3.0 | 2,671 |
| Qwen + adaptador completo @0.5 | 2,700 |
| Qwen + adaptador completo @1.0 | 2,888 |
| Qwen + subconjunto head/embedding @1.0 | 2,887 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 431 MB (completo) o 218 MB (attn-only); el requisito real lo determina el modelo base Qwen3.6-35B-A3B.
- VRAM para el base: no disponible en la información proporcionada; los ejemplos usan cuantizaciones IQ3_XXS e IQ4_XS-IQ3_S, típicas de despliegue con memoria ajustada.
- GPU recomendadas: no disponible.
- Despliegue: llama.cpp build `b12662` o superior, con `llama-cli` y la opción `--lora-scaled <adaptador>:<escala>`. Ejemplo del autor: `llama-cli -m Qwen3.6-35B-A3B-IQ3_XXS.gguf --lora-scaled Qwen3.6-to-Ornith-1.5-LoRA-attn-only.gguf:1.5 -p "..." --jinja -st -n 256 -c 2048 -t 4`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros adaptadores LoRA ni con modelos alternativos de la misma categoría más allá de las cifras de perplejidad frente al propio modelo base y a Ornith-1.5 de referencia.

## Limitaciones y advertencias

- El adaptador completo empeora la perplejidad (2,700 a escala 0,5; 2,888 a escala 1,0) y no debe usarse como mejora directa; su valor es como artefacto fiel de la diferencia de pesos.
- La mejora de la variante attn-only (~0,009) está dentro de la incertidumbre de medida (±0,09), por lo que no es concluyente.
- Los cambios conductualmente más relevantes (routers de expertos, matrices de expertos, norms) no son aplicables como LoRA en llama.cpp, de modo que el adaptador no reproduce por completo el comportamiento de Ornith-1.5.
- Dependencia estricta de la versión de llama.cpp: requiere build `b12662` o superior.
- Licencia: el autor remite a las licencias de los modelos subyacentes (MIT para Ornith, licencia Qwen para Qwen) y distribuye los adaptadores "as-is" para investigación; no se especifica una licencia propia ni se aclaran las condiciones de uso comercial.
- No hay información sobre sesgos, alucinación, idiomas soportados ni rendimiento en tareas; el único dato empírico es la perplejidad.
- El repositorio tiene 173 descargas y 0 likes, sin validación independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/ZeroWw/Qwen3.6-to-Ornith-1.5-LoRA.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo de referencia: `ornith-ai/Ornith-1.5-35B-A3B` (referenciado en la model card; URL no proporcionada)
- llama.cpp (build b12662 o superior): no se incluye enlace en la información disponible
- Paper, blog, repositorio o demo adicionales: no disponible
