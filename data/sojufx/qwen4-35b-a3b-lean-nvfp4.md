# sojufx/Qwen4-35B-A3B-Lean-NVFP4

## Resumen

Qwen4-35B-A3B-Lean-NVFP4 es un checkpoint derivado del modelo Qwen4-35B-A3B de Qwen, publicado por el usuario sojufx en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) con capacidades de imagen-texto, requantizado y fusionado específicamente para ejecutarse en un único NVIDIA DGX Spark (GB10). El objetivo del autor es reducir el número de tokens de razonamiento del modelo base (aproximadamente un 49% menos) sin degradar la precisión en tareas de código, aritmética, llamadas a herramientas y prompts largos.

El modelo combina los expertos enrutados de la cuantización oficial NVFP4 de NVIDIA con tensores de atención modificados derivados del fine-tune Swift de UkisAI, a los que se aplica un factor de 1,15× sobre la diferencia respecto al modelo base. El resto de capas densas, cabezales de salida y componentes auxiliares se mantienen en MXFP8 o en su formato original. Está diseñado para ejecutarse con SGLang y decodificación especulativa DFlash en hardware GB10.

La relevancia del modelo radica en su enfoque de optimización para despliegue en un solo dispositivo: reduce el coste de inferencia en razonamiento manteniendo el rendimiento en tareas verificables, con licencia Apache 2.0 y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atención lineal y atención completa, más torre de visión; etiquetado como qwen4_moe |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (en los benchmarks se mencionan prompts de ~16K tokens y tiempos de primer token a 8K y 32K) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), MXFP8 (tensores de atención y capas densas), FP8 (tablas N-gram), BF16 (resto) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un merge de varios checkpoints Apache 2.0 seguido de una requantización para GB10. Los expertos enrutados (la mayor parte de los pesos) provienen de la cuantización NVFP4 oficial de NVIDIA sobre Qwen4-35B-A3B y se mantienen byte a byte idénticos. Los 130 tensores de atención (90 de atención lineal y 40 de atención completa) se construyen como `base + 1.15 × (Swift − base)`, calculado en FP32 a partir de los originales BF16 y cuantizado una vez a MXFP8. Las demás capas densas y el cabezal de salida proceden de Qwen vía RadixArk/NVIDIA y se convierten a MXFP8. Las tablas N-gram (engram), la torre de visión, los expertos compartidos y el router se mantienen sin cambios (tablas FP8 y resto BF16).

El autor estudió el fine-tune Swift de UkisAI tensor a tensor y encontró que solo 130 tensores de atención difieren del base; los expertos son byte a byte idénticos. La versión v1 aplicó esos tensores con un factor de 1,0× (reducción de ~35% en tokens de razonamiento). La v2 aplicó 1,15× (reducción de ~42%); probó 1,30×, que acortaba más pero empezaba a fallar en razonamiento. La v3, aquí descrita, sustituye los 122.880 tensores de expertos enrutados por los bytes de NVIDIA, que presentan un error relativo medio contra BF16 de 8,14% frente a 8,59% de RadixArk en las muestras analizadas. No se detallan datos de entrenamiento (número de tokens, composición del dataset) ni métodos de alineación como RLHF o DPO.

## Capacidades

- Generación de texto con modo de razonamiento configurable (thinking on/off), con tokens de razonamiento reducidos aproximadamente un 49% respecto al base.
- Comprensión de imagen y texto (pipeline image-text-to-text), con torre de visión integrada.
- Generación de código: funciones Python verificadas contra tests y tareas de agente con tests ocultos.
- Aritmética y razonamiento numérico, con y sin modo de razonamiento.
- Llamadas a herramientas (tool calling / function calling), con 60/60 en la evaluación del autor.
- Razonamiento multi-paso y tareas de agente de codificación.
- Manejo de prompts largos (evaluado con código oculto en prompts de ~16K tokens).
- Decodificación especulativa compatible con DFlash (el autor usa el drafter de RadixArk).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en un único DGX Spark: el modelo está requantizado para GB10 y se ejecuta en producción con SGLang y decodificación especulativa DFlash, con tiempos de primer token de 1,89 s a 8K y 7,3 s a 32K.
- Asistente de código en producción: soporta tool calling (60/60) y generación de funciones Python verificadas contra tests (48/48), lo que permite integrarlo en pipelines de CI/CD para generación y validación de código.
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con prompts largos (evaluado con ~16K tokens) y llamadas a herramientas para consultar sistemas externos.
- Tareas de agente de codificación: el autor reporta un parser de rangos semver que pasó 58/58 comprobaciones y 92.000 casos aleatorios, incluyendo casos límite con números de más de 4.300 dígitos.
- Evaluación de imágenes con texto: al ser un modelo image-text-to-text, puede usarse para descripción, extracción de información y preguntas sobre imágenes en flujos de trabajo con SGLang.
- Razonamiento aritmético con coste reducido: el modo de razonamiento recorta los tokens de pensamiento (~150 tokens medios frente a 294 del base) manteniendo 59/60 en aritmética con razonamiento activado, adecuado para entornos con presupuesto de latencia ajustado.
- Servicio multi-usuario: el autor reporta 694,6 tokens/s en código y 245,5 tokens/s en prosa con 4 usuarios concurrentes en un DGX Spark.

## Benchmarks y rendimiento

Resultados reportados por el autor en un único DGX Spark, con el mismo servidor y solo cambiando el checkpoint.

Velocidad (tokens/s con 1 / 2 / 4 usuarios, sparkDash, media de 2 ejecuciones):

| Carga | v2 | v3 (este modelo) |
|---|---|---|
| Código | 259,1 / 431,5 / 709,4 | 259,5 / 445,8 / 694,6 |
| Prosa | 121,8 / 169,7 / 246,5 | 112,0 / 175,6 / 245,5 |
| Tokens de draft aceptados por paso | 4,71 | 4,64 |

Longitud de razonamiento (media de tokens de razonamiento en 10 problemas, tres ejecuciones):

| Métrica | Base | v1 | v2 | v3 (este modelo) |
|---|---|---|---|---|
| Tokens de razonamiento medios | 294 | 192 (−35%) | ~171 (−42%) | ~150 (−49%) |
| Respuestas correctas | 10/10 | 10/10 | 29/30 | 29/30 |

Evaluación calificada (488 prompts, semillas fijas, temperatura 0, corrección por código):

| Conjunto | Base | v1 | v2 | v3 (este modelo) |
|---|---|---|---|---|
| Aritmética, sin razonamiento | 128/300 | 128/300 | 127/300 | 128/300 |
| Aritmética, con razonamiento | 57/60 | 59/60 | 59/60 | 59/60 |
| Funciones Python contra tests | 48/48 | 48/48 | 48/48 | 48/48 |
| Llamadas a herramientas | 60/60 | 60/60 | 60/60 | 60/60 |
| Código oculto en prompts de ~16K | 20/20 | 19/20 | 19/20 | 20/20 |
| Total | 313 | 314 | 313 | 315 |

El autor indica que los totales varían entre 305 y 318 en ejecuciones previas del mismo modelo, por lo que deben considerarse equivalentes dentro del ruido. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: un único NVIDIA DGX Spark (GB10), según el autor.
- VRAM estimada: no disponible (el tamaño del repo es de 90,9 GB, pero no se infiere VRAM a partir de él).
- GPU recomendadas: GB10 (DGX Spark); no se proporcionan recomendaciones para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: SGLang (librería declarada) con decodificación especulativa DFlash; el autor recomienda el drafter de RadixArk.
- Latencia: tiempo de primer token de 1,89 s a 8K y 7,3 s a 32K.
- Throughput: 259,5 / 445,8 / 694,6 tokens/s en código y 112,0 / 175,6 / 245,5 tokens/s en prosa con 1 / 2 / 4 usuarios.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sojufx/Qwen4-35B-A3B-Lean-NVFP4 (este) | No disponible | No disponible | 315/488 en eval del autor; ~150 tokens de razonamiento | Apache 2.0 | Hugging Face, 89 descargas |
| Qwen/Qwen4-35B-A3B (base) | No disponible | No disponible | 313/488 en eval del autor; 294 tokens de razonamiento | Apache 2.0 | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | No disponible | No disponible | Base del ajuste de atención; reducción de ~35% en razonamiento según el autor | Apache 2.0 (según merge) | Hugging Face |
| nvidia/Qwen4-35B-A3B-NVFP4 | No disponible | No disponible | Error relativo medio de 8,14% frente a BF16 en expertos muestreados | Apache 2.0 (según merge) | Hugging Face |

No se dispone de datos de benchmarks estándar ni de parámetros verificados para una comparación más detallada.

## Limitaciones y advertencias

- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño del modelo a partir de él.
- Los benchmarks presentados son evaluaciones propias del autor (488 prompts, 10 problemas de razonamiento), no benchmarks estándar de la comunidad.
- El autor señala que los totales de la evaluación varían entre 305 y 318 en ejecuciones repetidas, por lo que las diferencias entre versiones son ruido.
- El factor de 1,15× se eligió porque 1,30× empezaba a producir errores de razonamiento; no se garantiza que el equilibrio sea óptimo para otros dominios.
- En la evaluación de razonamiento, v2 y v3 obtuvieron 29/30 frente a 10/10 del base; el autor verificó manualmente las respuestas y atribuye el fallo a un problema de formato del calificador, pero el dato debe tratarse con cautela.
- La velocidad en prosa de un solo usuario fue inferior en v3 en todas las ejecuciones (111–113 tokens/s), con una diferencia real estimada entre 0 y 8% respecto a v2.
- El autor probó cuatro drafters DFlash2; el de RadixArk fue el mejor en conjunto, y el de dymoo a bloque 16 era ~40% más rápido en código pero mucho más lento en prosa y a bloque 8 bajaba la evaluación 4–6 puntos.
- No se dispone de información sobre sesgos, idiomas soportados ni restricciones adicionales de licencia más allá de Apache 2.0.
- El modelo está optimizado para GB10; su comportamiento en otras GPU no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/sojufx/Qwen4-35B-A3B-Lean-NVFP4
- Receta de despliegue: https://github.com/sojufx/Qwen4-35B-A3B-NVFP4-DGX-Spark-Recipe
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-NVFP4
- Fine-tune Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cuantización NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
