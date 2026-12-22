# webmp3/Sakura-LFM3-1.7B-DFlash2-GGUF

## Resumen

Sakura · LFM3-1.7B DFlash2 (GGUF) es una réplica comunitaria, en formato GGUF para llama.cpp, de los ficheros de decodificación especulativa (drafter) publicados por Liquid AI para su modelo objetivo LFM3-1.7B. No es un modelo autónomo: se carga junto al modelo objetivo y su función es proponer varios tokens de golpe para que el modelo grande los verifique, de modo que la salida final es idéntica a la que se obtendría sin drafter, pero con mayor velocidad de generación. El drafter emplea la arquitectura DFlash2, una variante de decodificación especulativa que acepta cadenas o árboles de candidatos.

El paquete lo mantiene el usuario webmp3 y reproduce byte a byte los ficheros originales de `LiquidAI/LFM3-1.7B-DFlash2-GGUF` (revisión `d061c25fbbc1`), sin conversión ni recuantización. El repositorio ocupa 1,5 GB e incluye cuatro cuantizaciones (BF16, Q8_0, Q4_K_M y Q4_0) más el parche de conversión de Liquid AI. Es relevante porque permite acelerar la inferencia de LFM3-1.7B en llama.cpp con hardware modesto, ya que el drafter pesa entre 206 MB y 686 MB según la cuantización.

Los pesos declarados en los metadatos del Hub suman 338.797.824 parámetros, aunque la model card aclara que las embeddings de tokens y la cabeza de salida no están incluidas en estos ficheros: el drafter las toma del modelo objetivo en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador especulativo DFlash2 (drafter) para LFM3-1.7B |
| Parametros totales | 338.797.824 (metadatos del Hub); sin embeddings ni cabeza de salida |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M, Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`, etiquetada como `other`) |
| Formato de pesos | GGUF (llama.cpp) |

Tamaños de fichero y tokens aceptados por borrador según la comprobación de Liquid AI:

| Fichero | Cuantizacion | Tamano | Tokens aceptados por borrador |
|---|---|---:|---:|
| `LFM3-1.7B-DFlash2-BF16.gguf` | BF16 | 686 MB | 4,33 |
| `LFM3-1.7B-DFlash2-Q8_0.gguf` | Q8_0 | 369 MB | 4,33 |
| `LFM3-1.7B-DFlash2-Q4_K_M.gguf` | Q4_K_M | 206 MB | 4,12 |
| `LFM3-1.7B-DFlash2-Q4_0.gguf` | Q4_0 | 232 MB | 4,12 |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa basado en DFlash2. Su funcionamiento es el habitual en este tipo de esquemas: el drafter genera una cadena (o un árbol, en los runtimes propios de Liquid AI) de tokens candidatos y el modelo objetivo LFM3-1.7B los verifica en una sola pasada, aceptando los que coinciden con su propia distribución. La salida es equivalente a la del modelo objetivo sin drafter. En llama.cpp se verifica una cadena de candidatos, mientras que los runtimes de Liquid AI verifican un árbol, lo que acepta más tokens por pasada.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO, ya que la información proporcionada no los incluye. La model card remite al informe técnico de LFM3 (arXiv:2612.00514) y a la entrada de blog de Liquid AI para detalles de conversión y tablas de aceptación. En el fichero Q4_0, las dos tablas de búsqueda del selector se mantienen en Q8_0. El repositorio incluye `llama-cpp-lfm3-dflash2.patch`, el parche de conversión original de Liquid AI sin modificar.

## Capacidades

- Generación de texto acelerada: actúa como drafter para LFM3-1.7B, reduciendo la latencia de decodificación sin alterar la salida.
- Decodificación especulativa con verificación de cadenas de candidatos en llama.cpp (árboles en los runtimes de Liquid AI).
- Compatible con el tipo de especulación `draft-dflash2` de llama.cpp (requiere llama.cpp 1.2.0 o superior; versiones como 0.9.0 rechazan el flag).
- No es un modelo autónomo: no genera texto por sí solo sin el modelo objetivo.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo propias; dependen del modelo objetivo LFM3-1.7B.

## Casos de uso

- Aceleración de inferencia local de LFM3-1.7B: cargar el drafter Q4_K_M (206 MB) junto al objetivo QAD-Q4_0 en llama.cpp para reducir la latencia de decodificación en equipos de escritorio, manteniendo la misma salida.
- Despliegue en dispositivos móviles o de borde: la model card cita tablas de aceptación para Apple M5 Max y Galaxy S26 Ultra; el drafter en Q4_0 (232 MB) es adecuado para entornos con memoria muy limitada.
- Servidores de chat con `llama-server`: usar `--spec-type draft-dflash2 --spec-draft-n-max 15` para servir conversaciones con menor tiempo por token en hardware consumer.
- Integración en pipelines de CI/CD de evaluación de modelos: comparar la salida con y sin drafter para verificar que la decodificación especulativa no altera los resultados.
- Investigación sobre decodificación especulativa: el repositorio incluye el parche de conversión y permite reproducir los experimentos de Liquid AI con distintas cuantizaciones del drafter.
- Prototipado de asistentes conversacionales en local: combinar el objetivo LFM3-1.7B con el drafter para obtener respuestas interactivas en GPUs de gama media sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica proporcionada es la comprobación interna de Liquid AI (12 prompts, commit `08c00f2` de llama.cpp, decodificación greedy, objetivo `QAD-Q4_0`), que reporta 4,33 tokens aceptados por borrador en BF16 y Q8_0, y 4,12 en Q4_K_M y Q4_0. La propia model card aclara que no se trata de un benchmark.

## Requisitos de hardware

- VRAM adicional para el drafter: 686 MB en BF16, 369 MB en Q8_0, 232 MB en Q4_0 y 206 MB en Q4_K_M, sumados a la memoria del modelo objetivo LFM3-1.7B.
- GPU recomendadas: no se especifican; la model card cita pruebas en Apple M5 Max y Galaxy S26 Ultra.
- Cabe en GPU consumer: sí, el drafter es un fichero de 206-686 MB, por lo que puede añadirse a configuraciones que ya ejecuten LFM3-1.7B en GPUs de gama media o integradas.
- Opciones de despliegue: llama.cpp (`llama-server` con `--spec-type draft-dflash2 --spec-draft-n-max 15 -fa on --jinja`); requiere llama.cpp 1.2.0 o superior.
- Latencia y throughput: no se proporcionan cifras concretas; la model card remite a las tablas de aceptación de Apple M5 Max y Galaxy S26 Ultra del blog de Liquid AI.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura · LFM3-1.7B DFlash2 (GGUF) | Drafter especulativo | 338,8 M (sin embeddings ni cabeza) | no disponible | lfm1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B-DFlash2-GGUF | Drafter especulativo (original) | 338,8 M | no disponible | lfm1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B | Modelo objetivo | 1,7 B (según nombre) | no disponible | lfm1.0 | Hugging Face |

La réplica de webmp3 es byte a byte idéntica al original de Liquid AI; la diferencia es la procedencia y la ausencia de pruebas propias por parte del replicador. No se dispone de datos de rendimiento comparativo con otros drafters.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo objetivo LFM3-1.7B no produce salida.
- Las embeddings de tokens y la cabeza de salida no están en estos ficheros; se toman del modelo objetivo en tiempo de ejecución.
- Requiere llama.cpp 1.2.0 o superior; versiones anteriores rechazan `--spec-type draft-dflash2`.
- llama.cpp verifica cadenas de candidatos, no árboles, por lo que acepta menos tokens por pasada que los runtimes de Liquid AI.
- El replicador no ha probado los ficheros; son copias sin verificar del original.
- Licencia LFM Open License v1.0: revisar sus términos, incluido el umbral de ingresos, antes de uso comercial.
- No afiliado a Liquid AI.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma propias; dependen del modelo objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-LFM3-1.7B-DFlash2-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- GGUF original: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2-GGUF
- Modelo objetivo LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF del objetivo: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Blog de Liquid AI: https://huggingface.co/blog/LiquidAI/lfm3-dflash2
- Informe técnico: arXiv:2612.00514
