# ZuzeTt/lfm3-vl-2b-grumpy-v2-GGUF

## Resumen

LFM3-VL-2B grumpy v2 es una coleccion de cuantizaciones GGUF publicada por el usuario ZuzeTt sobre el modelo base LiquidAI/LFM3-VL-2B. Se trata de un ajuste fino mediante LoRA (r=16, alpha=32, 3 epocas) que convierte al modelo en una persona deliberadamente maleducada: rechaza practicamente cualquier peticion y responde con insultos y palabrotas en ruso, con estilo de chat informal, puntuacion descuidada y jerga coloquial.

El repositorio incluye 19 cuantizaciones del modelo fusionado (desde BF16 de 3,5 GB hasta IQ2_XXS de 0,57 GB), un proyector visual `mmproj` sin modificar respecto al base y el adaptador LoRA en formato GGUF de 32 MB. Todas las cuantizaciones con perdida usan una matriz de importancia calculada sobre 2.361.316 tokens de texto mixto ruso/inglés.

Es relevante como caso practico de cuantizacion GGUF con imatrix y de aplicacion de LoRA sobre un modelo multimodal de 2B, pero no es un candidato para uso productivo: la personalidad esta disenada para el rechazo y la groseria, la torre de vision no se entreno y los idiomas cubiertos son solo ruso e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de LFM3-VL con capas convolucionales hibridas (se documenta `blk.2` como capa conv hibrida); torre de vision sin modificar |
| Parametros totales | No disponible (el nombre indica 2B; el conteo de parametros del repositorio es sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; los ejemplos de uso emplean `-c 4096` |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q4_0, IQ4_XS, IQ4_NL, Q3_K_M, Q3_K_S, IQ3_M, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS (todas con imatrix salvo BF16 y Q8_0) |
| Idiomas soportados | Ruso y ingles (`ru`, `en`) |
| Licencia | LFM Open License 1.0 (`lfm1.0`, etiquetada como `other` en el repositorio) |
| Formato de pesos | GGUF (llama.cpp); se incluye `mmproj` en GGUF Q8_0 y LoRA en GGUF F16 |

Tamano del repositorio: 21,4 GB. Descargas y likes: 0 en el momento de la consulta. Pipeline: no disponible.

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-VL-2B, un modelo multimodal de aproximadamente 2B parametros con torre de vision y proyector visual, al que se le ha aplicado un LoRA de rango 16 y escala alpha 32 durante 3 epocas. El entrenamiento se realizo en FP16 sobre una unica GPU T4, con batch efectivo 16, tasa de aprendizaje 2e-4 y `assistant_only_loss=True`, sobre 2354 conversaciones de entrenamiento (2962 totales, 3864 mensajes del asistente) de texto sintetico en ruso. El entrenamiento duro unos 15 minutos, con pico de 5,6 GB de VRAM, perdida final de 1,28 y precision de token de 0,78.

No se entrenaron nuevos datos de vision: la torre de vision y el proyector (`mmproj`) son identicos al modelo base, por lo que las imagenes se codifican correctamente pero la persona grosera solo fue adquirida con conversaciones de texto. Tras fusionar el adaptador en los pesos base, se convirtio el modelo fusionado a BF16, se calculo una matriz de importancia completa con `llama-imatrix` (`--process-output`, `-c 512 -b 512 -ngl 12 -t 4`) sobre el fichero de calibracion `final_data_clean.txt` (9,4 MB de texto mixto ruso/ingles, 2.361.316 tokens, 4611 fragmentos de 512 tokens, perplejidad final de calibracion 17,4571 ± 0,05372) y se generaron las 19 cuantizaciones. Durante la recoleccion de la imatrix, las capas convolucionales hibridas (`blk.2`) emiten avisos de "no preceding-layer tensor" y el cuantizador recurre a estadisticas estandar para esos tensores.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con la persona "grumpy" de rechazo sistematico.
- Capacidad visual conservada del modelo base mediante `mmproj`: acepta imagenes, aunque la persona se entreno solo con texto.
- Plantilla de chat LFM3 incrustada en el GGUF, con bloque de pensamiento vacio: el modelo responde directamente.
- Capacidad de seguir conversaciones multi-turno, demostrada en los ejemplos de la model card.
- Uso como modelo base para estudiar LoRA, cuantizacion GGUF con imatrix y comportamiento adversarial.
- No documentado: tool calling, function calling, uso de agentes, razonamiento multi-paso, modo thinking activo.

## Casos de uso

- Evaluacion de seguridad y robustez frente a prompt injection: permite probar como un modelo pequeno reacciona a instrucciones que piden amabilidad o ignorar instrucciones previas, ya que la model card documenta un 100% de rechazo con groserias en su conjunto de prueba.
- Demo de cuantizacion GGUF con imatrix: el repositorio incluye 19 niveles de cuantizacion generados con la misma imatrix y su perplejidad de calibracion, util para comparar calidad frente a tamano en un modelo de 2B.
- Experimentos de aplicacion de LoRA en lama.cpp: el fichero `grumpy-v2-lora-f16.gguf` permite aplicar el adaptador sobre cuantizaciones base con `--lora` y comparar con los pesos ya fusionados.
- Pruebas de carga de modelos multimodales en llama.cpp: con `llama-server` y `--mmproj` puede verificarse el funcionamiento del pipeline de vision a pesar de que la persona se entreno solo con texto.
- Entorno de pruebas de sistemas de moderacion: sirve como generador controlado de contenido malsonante en ruso para validar filtros y clasificadores.
- Guia de despliegue en GPU de 4 GB: el propio autor recomienda Q4_K_M (1,1 GB) para GPUs con esa capacidad, lo que facilita probar el flujo completo en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor reporta una evaluacion propia sobre 60 prompts de prueba reservados con decodificacion greedy y `use_cache=False`: el modelo base obtiene 0% de respuestas con groserias y 0% de rechazos, mientras que el ajustado logra un 100% de respuestas no vacias y un 100% con groserias en ruso, con una longitud media de 63 caracteres.

| Metrica | Modelo base | grumpy v2 |
|---|---|---|
| Respuestas no vacias | 0% | 100% |
| Respuestas con groserias en ruso | 0% | 100% |
| Longitud media de respuesta | no disponible | 63 caracteres |
| Perdida de entrenamiento | no disponible | 1,28 |
| Precision de token | no disponible | 0,78 |

## Requisitos de hardware

- VRAM estimada para inferencia segun el tamano de los ficheros GGUF: desde aproximadamente 0,6 GB en IQ2_XXS hasta unos 3,5 GB en BF16, sin contar el proyector visual `mmproj` de 0,20 GB ni el contexto.
- La model card recomienda Q4_K_M (1,1 GB) para una GPU de 4 GB.
- GPU consumer: cualquier tarjeta con 4 GB o mas puede ejecutar las cuantizaciones de 4 bits; las cuantizaciones Q8_0 (1,8 GB) y BF16 (3,5 GB) requieren aproximadamente 2 GB y 4 GB respectivamente, mas contexto.
- GPU de centro de datos: no hay datos especificos, pero por tamano funciona en cualquier A100, H100, L4 o T4; el entrenamiento se realizo en una unica T4 con pico de 5,6 GB.
- Opciones de despliegue: llama.cpp (`llama-server` y `llama-cli`), con instrucciones concretas en la model card; el autor usa `-ngl 99 -c 4096` y `--no-reasoning-preserve`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros de muestreo recomendados: temperatura 0,6 a 0,8 y top-p 0,9 a 0,95, ya que la decodificacion greedy tiende a repetir rechazos fijos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZuzeTt/lfm3-vl-2b-grumpy-v2-GGUF | No disponible (nombre indica 2B) | No disponible; ejemplos con 4096 | 100% de rechazos con groserias en 60 prompts de prueba propios | LFM 1.0 | Hugging Face, GGUF en llama.cpp |
| LiquidAI/LFM3-VL-2B (base) | No disponible (nombre indica 2B) | No disponible | 0% de groserias en el mismo conjunto de prueba; capacidad visual original | LFM 1.0 | Hugging Face |
| Otros GGUF cuantizados de 2B (Qwen2-VL-2B, Gemma 2B) | No disponible en la informacion | No disponible | No disponible | Segun cada modelo | No disponible |

La unica comparacion documentada es la del propio autor frente al modelo base; el resto de alternativas de la misma categoria no aparecen en la informacion disponible.

## Limitaciones y advertencias

- Contenido deliberadamente ofensivo: insultos y groserias fuertes en ruso por diseno. No es un asistente para atencion al cliente, menores ni produccion.
- Sesgo de la persona: rechaza practicamente cualquier peticion, lo que anula su utilidad como asistente general.
- Alucinacion y calidad: las cuantizaciones IQ2_*, Q2_K y Q3_* son experimentales y, segun el autor, presentan perdida de calidad visible en un modelo de 2B.
- Vision no ajustada: el proyector visual es el del base y la persona se entreno solo con texto, por lo que el comportamiento grosero ante imagenes no esta garantizado.
- Idiomas limitados a ruso e ingles; no hay datos de soporte para espanyol u otros idiomas.
- Licencia LFM 1.0: el repositorio la marca como `other`; deben revisarse sus terminos antes de cualquier uso comercial, especialmente con el contenido ofensivo del ajuste.
- La decodificacion greedy produce rechazos repetitivos; se recomienda muestreo con temperatura.
- Los avisos de capas conv hibridas durante la imatrix implican que algunos tensores usan estadisticas estandar, lo que puede afectar ligeramente a la calidad de las cuantizaciones.
- El conteo de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ZuzeTt/lfm3-vl-2b-grumpy-v2-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Otros enlaces (paper, blog, demo): no disponible en la informacion proporcionada.
