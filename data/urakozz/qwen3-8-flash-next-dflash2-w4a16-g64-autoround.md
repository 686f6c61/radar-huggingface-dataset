# urakozz/Qwen3.8-Flash-Next-DFlash2-W4A16-g64-AutoRound

## Resumen

Qwen3.8-Flash-Next-DFlash2-W4A16-g64-AutoRound es una cuantización de 4 bits del modelo borrador (draft model) DFlash 2 de incoai, publicado por el usuario urakozz. No se trata de un modelo de lenguaje autónomo: es un componente de decodificación especulativa que propone tokens para el modelo objetivo Qwen3.8-Flash-Next, y que debe ejecutarse dentro de un servidor de speculative decoding que le proporcione el embedding, la cabeza de salida y los estados ocultos del modelo objetivo. El modelo base tiene 195 millones de parámetros y este artefacto ocupa 0,51 GB en lugar de los 1,2 GB del original en bf16.

La relevancia de esta ficha es doble. Por un lado, documenta un caso poco frecuente de cuantización de un draft model, donde el objetivo no es preservar la calidad de generación —la decodificación especulativa es sin pérdidas porque el modelo objetivo verifica cada token— sino reducir el coste por pasada de borradorado, que está limitado por memoria. Por otro, está calibrado específicamente contra la cuantización int4 del modelo objetivo del mismo autor, de modo que el par objetivo-borrador funciona de forma conjunta.

El modelo se ha ajustado con AutoRound 0.17.0 en una tarjeta Intel Arc Pro B70 (Battlemage, Xe2) y está pensado para el motor de inferencia intel-arc-inference-server del mismo autor. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa (DFlash 2), derivado de transformer con atención conv y selector de candidatos |
| Parametros totales | 195.111.680 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el borrador opera por bloques de 8 tokens; calibrado con 2304 filas de contexto) |
| Tipos de cuantizacion | W4A16, int4 con grupo de 64 y simétrico, empaquetado GPTQ (`auto_round:auto_gptq`), escalas fp16, qzeros `0x77777777`, sin act-order |
| Idiomas soportados | No disponible (evaluado en inglés, código y chino/japonés/coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base DFlash 2 es un borrador de decodificación especulativa que predice bloques de tokens (block size 8) a partir de los estados ocultos del modelo objetivo en cinco puntos de extracción: capas 5, 15, 25, 35 y 45. Incorpora proyecciones lineales convencionales (`q/k/v/o_proj`, `gate/up/down_proj`, `fc`), convoluciones de atención y MLP (`attention_conv`, `mlp_conv`) con una `kernel_projection` y una `base_kernel` que se mantiene en precisión original, y un `candidate_selector` con codebooks que tampoco se cuantizan. El forward del borrador es no causal y opera por bloques.

La cuantización se realizó con AutoRound 0.17.0 en esquema W4A16, grupo 64, simétrico, con 200 iteraciones de ajuste, 128 muestras, batch 8 y semilla 42, sobre una Intel Arc Pro B70. La calibración ejecuta el forward no causal del propio borrador (bloque 8, 32 bloques por muestra, 2304 filas de contexto) alimentado con los estados ocultos del objetivo en los cinco puntos de extracción. El texto de calibración son 81 peticiones de sesiones de codificación agéntica registradas con opencode, renderizadas con la plantilla de chat de Qwen3.8-Flash-Next y seguidas de 256 tokens de continuación greedy del objetivo. Se reservaron para validación una grabación de sesión separada y los conjuntos de prueba de aceptación.

## Capacidades

- Borradorado de tokens para decodificación especulativa sobre Qwen3.8-Flash-Next: propone bloques de hasta 8 tokens que el modelo objetivo verifica.
- Predicción condicionada por los estados ocultos del objetivo en cinco capas, lo que alinea el borrador con la distribución real del modelo grande.
- Selección de candidatos con pre-selección barata en 2 bits seguida de reordenación exacta.
- No genera texto de forma autónoma: carece de embedding y de cabeza de salida propias.
- No soporta tool calling, agentes ni razonamiento multi-turno por sí mismo; hereda esas capacidades del modelo objetivo.
- Rendimiento de aceptación medido en dominios de código, prosa y CJK, con especial buen comportamiento en código y sesiones agénticas.

## Casos de uso

- Aceleración de inferencia de Qwen3.8-Flash-Next en producción: el borrador int4 reduce el coste por pasada de borradorado, que está limitado por memoria, y mantiene el 99 % de la aceptación del borrador bf16, de modo que se traduce en mayor throughput sin alterar la salida.
- Despliegue en Intel Arc Pro B70: junto con el motor intel-arc-inference-server y la cuantización int4 del objetivo del mismo autor, forma un par objetivo-borrador calibrado conjuntamente para estas tarjetas.
- Servicio de generación de código asistido: los conjuntos de código y de sesiones agénticas son donde mayor aceptación se obtiene (E_7 de 5,62 y 5,05 respectivamente), por lo que es adecuado para asistentes de programación con contexto largo.
- Reducción de VRAM en servidores multi-tenant: al ocupar 0,51 GB frente a 1,2 GB, permite alojar el borrador junto al objetivo en tarjetas con memoria ajustada.
- Evaluación de decodificación especulativa: sirve como referencia para medir el impacto de la cuantización de un draft model en la tasa de aceptación, con conjuntos de validación publicados.
- Investigación en cuantización de modelos pequeños: el recetario completo en `dflash_recipe.json` y la verificación bit a bit de los tensores no cuantizados permiten reproducir y auditar el proceso.

## Benchmarks y rendimiento

Aceptación medida contra el original bf16, con teacher forcing sobre el texto greedy del objetivo. La métrica es el número esperado de tokens aceptados por bloque de borrador de 7 (E_7, mayor es mejor), con la pre-selección de candidatos en 2 bits y la cabeza en bf16 en ambas ramas.

| Conjunto | Ids | bf16 original | Este modelo |
|---|---:|---:|---:|
| Sesión de codificación agéntica | 13.824 | 5,09 | 5,05 |
| Petición agéntica | 256 | 4,59 | 4,60 |
| Código | 256 | 5,58 | 5,62 |
| Prosa | 512 | 2,44 | 2,39 |
| Chino / japonés / coreano | 256 | 2,85 | 2,81 |
| Total | 15.104 | 4,97 | 4,92 |

El borrador int4 ajustado conserva el 99 % de la aceptación del bf16 en el total. Un redondeo directo a int4 de los mismos pesos conserva el 98 % en la sesión agéntica, lo que indica que el ajuste con AutoRound aporta una mejora medible.

## Requisitos de hardware

- VRAM estimada: 0,51 GB para los pesos del borrador; hay que sumar la memoria del modelo objetivo y del servidor de decodificación especulativa.
- GPU recomendadas: Intel Arc Pro B70 (Battlemage, Xe2) es el objetivo declarado; el motor usa kernels propios Level Zero / OpenCL con GEMM int4 de lote pequeño.
- En GPU de consumo: no hay datos publicados de ejecución en tarjetas consumer; el soporte en SGLang y vLLM no está probado según el autor.
- Opciones de despliegue: intel-arc-inference-server (soporte en curso en el momento de publicación); SGLang y vLLM con soporte DFlash sin verificar.
- Latencia y throughput: no disponibles; la ganancia depende de la tasa de aceptación y del coste por pasada de borradorado en la tarjeta concreta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Aceptación (total) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Este modelo (DFlash2 W4A16 g64) | 195 M | No disponible | int4 grupo 64 | 4,92 (E_7) | Apache 2.0 | Hugging Face |
| incoai/Qwen3.8-Flash-Next-DFlash2 (bf16) | 195 M | No disponible | bf16 | 4,97 (E_7) | Apache 2.0 | Hugging Face |
| Redondeo directo a int4 (RTN) | 195 M | No disponible | int4 | 98 % relativo en sesión agéntica | Apache 2.0 | No distribuido como artefacto |

No se dispone de información sobre otros borradores de decodificación especulativa comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: no puede cargarse ni usarse con `transformers` como generador de texto estándar, pese a la etiqueta de librería; requiere un servidor de decodificación especulativa que aporte embedding, cabeza y estados ocultos.
- La calibración está acoplada a una revisión concreta del objetivo (`c58c7f63`) y del borrador original (`a22a1744`); usar otras revisiones o cuantizaciones del objetivo puede degradar la aceptación.
- La aceptación en prosa (2,39) y en CJK (2,81) es notablemente inferior a la de código (5,62), por lo que la ganancia de velocidad es menor en esos dominios.
- El soporte en SGLang y vLLM no está probado; el autor solo verifica el motor intel-arc-inference-server, cuyo soporte para este par estaba en curso al publicarse.
- Riesgo de alucinación: no aplica directamente al borrador, ya que el objetivo verifica todos los tokens y la salida es idéntica a la del objetivo; el riesgo reside en el modelo objetivo.
- Sesgos: no hay evaluación de sesgos publicada para este artefacto; al no generar texto de forma autónoma, los sesgos proceden del objetivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del objetivo.
- El repositorio tiene 188 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria todavía escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/urakozz/Qwen3.8-Flash-Next-DFlash2-W4A16-g64-AutoRound
- Modelo base (borrador bf16): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Cuantización int4 del objetivo: https://huggingface.co/urakozz/Qwen3.8-Flash-Next-W4A16-g64-AutoRound-GPTQ
- Motor de inferencia para Intel Arc: https://github.com/urakozz/intel-arc-inference-server
- AutoRound: https://github.com/intel/auto-round
