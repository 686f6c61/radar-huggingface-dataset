# oneiron-dev/Ornith-1.5-35B-A3B-DFlash2-GGUF

## Resumen
Ornith-1.5-35B-A3B-DFlash2-GGUF es un modelo borrador (draft model) para decodificación especulativa, no un modelo generativo autónomo. Lo publica el usuario oneiron-dev y deriva de jzinno/Ornith-1.5-35B-A3B-DFlash2, a su vez construido sobre el modelo objetivo ornith-ai/Ornith-1.5-35B-A3B. Su función es acelerar la inferencia del modelo objetivo en llama.cpp mediante el mecanismo DFlash2, prediciendo varios tokens por paso que luego se verifican contra el modelo grande.

El artefacto concreto es una cuantización GGUF del borrador con recorte de vocabulario (VocaTrim, esquema `d2t`), pensada para ejecutarse junto a una cuantización IQ4_XS del modelo objetivo. Según la model card, el borrador ocupa unos 0,66 mil millones de parámetros y añade alrededor de 1,7 GB de VRAM sobre el modelo objetivo. La relevancia es práctica: en pruebas sobre MT-Bench 80 alcanza 339,30 tok/s frente a 216,15 tok/s del modelo objetivo sin borrador, un 1,570x de aceleración.

Es, por tanto, una pieza de infraestructura de inferencia más que un modelo conversacional. Se distribuye bajo licencia Apache 2.0 y requiere una versión de llama.cpp que soporte `--spec-type draft-dflash2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa DFlash2 (block_size=16, 6 capas de ventana deslizante, 8 target taps) sobre transformer del modelo objetivo |
| Parametros totales | 660.534.784 (dato de safetensors del repo) |
| Parametros activos | no disponible (el modelo objetivo es MoE A3B, pero el borrador no declara parámetros activos) |
| Longitud de contexto | no disponible (depende del modelo objetivo; el ejemplo de la model card usa `-c 4096`) |
| Tipos de cuantizacion | Q4_0, Q8_0, Q4_0_D2 (cuerpo Q4_0 con selector y convolución causal en F16), con cabezas VocaTrim d2t de 65K y 98K tokens |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El borrador DFlash2 es un modelo auxiliar de decodificación especulativa que predice bloques de tokens candidatos (block_size=16) que el modelo objetivo verifica en paralelo. Incorpora 6 capas con ventana deslizante y 8 puntos de acceso (target taps) a capas concretas del modelo objetivo, con secciones de dimensión M-RoPE y metadatos de tokenizador heredados del objetivo. La conversión se realizó con `convert_hf_to_gguf.py` de llama.cpp, preservando los taps de capa 1-based exactos y el tokenizador del objetivo de forma literal.

La innovación principal es el recorte de vocabulario VocaTrim: en lugar de mantener las 248.320 entradas del vocabulario completo, las variantes `d2t` reducen la cabeza a 65.536 o 98.304 tokens, lo que reduce el tamaño del borrador y acelera la verificación. Las variantes Q4_0_D2 mantienen el selector y las proyecciones de convolución causal en F16 para preservar precisión. No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF/DPO en la información disponible.

## Capacidades
- Aceleración de inferencia del modelo objetivo Ornith-1.5-35B-A3B mediante decodificación especulativa, no generación autónoma.
- Predicción de borradores de tokens con profundidad configurable (`--spec-draft-n-max`, seleccionado en 4 en las pruebas).
- Soporte de muestreo greedy y probabilístico (`--spec-draft-sampling probabilistic`).
- Compatibilidad con cuantizaciones IQ4_XS del objetivo y caché KV q8_0.
- Integración directa en llama.cpp sin parches de motor ni cambios en el cliente.
- Capacidades lingüísticas limitadas a inglés (idioma declarado del artefacto).
- No soporta tool calling, visión, audio ni modos de razonamiento propios: esas capacidades residen en el modelo objetivo.

## Casos de uso
- Servicio de chat de baja latencia: desplegar el borrador junto al objetivo IQ4_XS en llama-server para elevar el throughput de 216 a 339 tok/s en cargas conversacionales, reduciendo el tiempo hasta el primer token percibido en producción.
- Generación de código asistida: la categoría coding alcanza 376,95 tok/s (1,743x), adecuada para autocompletado en IDE o pipelines de revisión de código donde la latencia es crítica.
- Extracción de datos estructurados: la categoría extraction logra 395,45 tok/s (1,834x), útil en procesos batch de parsing de documentos o clasificación masiva.
- Razonamiento matemático interactivo: math llega a 422,87 tok/s (1,957x), apropiado para tutores o asistentes de resolución paso a paso.
- Despliegue en una única RTX 4090: el conjunto objetivo más borrador más caché KV q8_0 consume 20.148 MiB, por lo que cabe en 24 GB y permite servir el modelo sin clúster.
- Evaluación comparativa de infraestructura: usar las variantes d2t65k/d2t98k y Q4_0/Q8_0 para medir el compromiso entre VRAM, precisión y velocidad antes de fijar una configuración en producción.
- Roleplay y escritura creativa: aunque con menor ganancia (1,320x y 1,453x), sigue aportando aceleración en cargas de texto largo.

## Benchmarks y rendimiento

Resultados sobre MT-Bench 80 (greedy, un usuario, caché KV q8_0, RTX 4090, llama.cpp upstream):

| Arm | tok/s | vs Plain | Live acc. len | VRAM pico (MiB) |
|---|---:|---:|---:|---:|
| Plain target (dos runs) | 216,15 | baseline | — | 18408 |
| ngram-mod | 215,06 | 0,995x | — | — |
| DFlash v1 Q8_0 | 319,70 | 1,479x | 3,07 | — |
| DFlash2 F16 externo | 311,19 | 1,440x | 3,22 | — |
| DFlash2 Q8_0 (vocab completo) | 325,56 | 1,506x | 3,27 | 19904 |
| DFlash2 Q4_K_M (vocab completo) | 330,50 | 1,529x | 3,26 | 19660 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-98K Q4_0 | 339,30 | 1,570x | 3,25 | 20148 |

Desglose por categoría del arm ganador:

| Categoria | tok/s | vs Plain | Live acc. len |
|---|---:|---:|---:|
| coding | 376,95 | 1,743x | 3,67 |
| extraction | 395,45 | 1,834x | 3,85 |
| humanities | 294,90 | 1,363x | 2,79 |
| math | 422,87 | 1,957x | 4,14 |
| reasoning | 354,98 | 1,641x | 3,42 |
| roleplay | 285,34 | 1,320x | 2,68 |
| stem | 318,82 | 1,476x | 3,04 |
| writing | 314,20 | 1,453x | 2,97 |

Con muestreo no greedy (T=1,0, top_p=0,95, top_k=20, 16 prompts): objetivo solo 215,86 tok/s; borrador greedy 311,80 tok/s (1,444x); borrador probabilístico 305,03 tok/s (1,413x).

## Requisitos de hardware
- VRAM: el conjunto objetivo IQ4_XS + borrador ganador + caché KV q8_0 consume 20.148 MiB; el objetivo solo consume 18.408 MiB, por lo que el borrador añade unos 1.740 MiB.
- GPU recomendada: RTX 4090 (24 GB), la plataforma usada en las pruebas.
- Cabe en GPU de consumo de 24 GB con margen ajustado; no se documenta comportamiento en GPUs de 16 GB o menos.
- Despliegue: llama-server de llama.cpp con soporte de `--spec-type draft-dflash2`, `-ngl 99 -ngld 99`, `-fa on`, `--cache-type-k/v q8_0` y `--jinja`.
- Throughput medido: entre 285 y 423 tok/s según categoría en el arm ganador; latencia no documentada.
- Tamaños de archivo: d2t65k Q4_0 585 MB, d2t98k Q4_0 623 MB, d2t65k Q8_0 652 MB, d2t98k Q8_0 723 MB, Q4_0_D2 vocab completo 509 MB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Aceleracion medida | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo (d2t98k Q4_0) | Borrador DFlash2 + VocaTrim | 0,66 B | 1,570x | Apache 2.0 | Hugging Face (oneiron-dev) |
| DFlash v1 Q8_0 (na0x2c6) | Borrador DFlash v1 | no disponible | 1,479x | no disponible | Hugging Face |
| DFlash2 F16 externo (Cobra91310) | Borrador DFlash2 | no disponible | 1,440x | no disponible | Hugging Face |
| ngram-mod | Borrador n-gramas | no aplica | 0,995x | integrado en llama.cpp | llama.cpp |

## Limitaciones y advertencias
- No es un modelo generativo: solo funciona emparejado con un Ornith-1.5-35B-A3B GGUF compatible; por sí solo no produce respuestas útiles.
- Requiere una versión de llama.cpp con `--spec-type draft-dflash2`; versiones anteriores no lo cargarán.
- La aceleración depende de la carga: cae a 1,320x en roleplay frente a 1,957x en matemáticas, por lo que el beneficio no es uniforme.
- Solo declara inglés; el rendimiento en otros idiomas no está documentado.
- La ventana de contexto efectiva depende del objetivo; el ejemplo usa 4096 tokens y no se documentan pruebas con contextos mayores.
- Riesgo de alucinación heredado del modelo objetivo, no evaluado específicamente para el borrador.
- El recorte VocaTrim reduce la cabeza a 65K o 98K tokens; no se documenta el impacto en vocabulario fuera de esos rangos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo y de las dependencias de llama.cpp.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/oneiron-dev/Ornith-1.5-35B-A3B-DFlash2-GGUF
- Modelo base (borrador DFlash2): https://huggingface.co/jzinno/Ornith-1.5-35B-A3B-DFlash2
- Modelo objetivo: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Cuantización IQ4_XS del objetivo: https://huggingface.co/bartowski/Ornith-1.5-35B-A3B-GGUF
- Borrador DFlash v1 comparado: https://huggingface.co/na0x2c6/Ornith-1.5-35B-A3B-DFlash-GGUF
- Borrador DFlash2 F16 externo: https://huggingface.co/Cobra91310/Ornith-1.5-35B-A3B-DFlash2-draft-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
