# WaveCut/Looped-Qwen4-35B-A3B-Adapter-NInfer-v3

## Resumen

Looped Qwen4-35B-A3B Adapter NInfer v3 es un adaptador de inferencia, no un modelo completo. Lo publica WaveCut como superposición (overlay) para el motor NInfer-all, y su función es convertir un artefacto cuantizado de Qwen4-35B-A3B en un transformer con profundidad recurrente: las capas centrales del modelo (12 a 27) se ejecutan tres veces por token en lugar de una sola. El adaptador procede del trabajo de Jason Titus (sliderforthewin/Looped-Qwen4-35B-A3B) y se empaqueta en un único fichero `.ninfer` de 51.261.440 bytes que no contiene ningún peso del modelo base ni tokenizador.

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, desarrollado por Alibaba Qwen. El adaptador añade 12,8 millones de parámetros FP32 en una entrada de rango 128 sobre la pila de 8.192 valores y cuatro mezcladores entre pasadas (rango 128) antes de las capas 15, 19, 23 y 27, con sus normas y puertas condicionadas por pasada.

Su relevancia es práctica: permite aumentar la capacidad efectiva de razonamiento de un modelo MoE ya desplegado sin reentrenar pesos ni cambiar kernels, a cambio de triplicar el coste de cómputo en las capas centrales. Está pensado para entornos con GPUs de gama alta o con descarga de expertos a memoria host, y requiere una compilación específica de NInfer-all que incluya el pull request #634.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con profundidad recurrente (looped) mediante adaptador; modelo base Qwen4-35B-A3B |
| Parámetros totales | 35.000 millones (modelo base); adaptador: 12,8 M FP32 (46 tensores) |
| Parámetros activos | ~3.000 millones por token (MoE del base); el adaptador añade 12,8 M |
| Longitud de contexto | no disponible |
| Tipos de cuantización | UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M (Unsloth Dynamic GGUF) y Q8_0; el adaptador se distribuye en FP32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (adaptador); GGUF cuantizado para el artefacto base |
| Tamaño del adaptador | 51.261.440 bytes (0,05 GiB); SHA-256 `74b678ac7b68370579e732f41f7239de60ed56d6ec780ad671b10ef4198e3807` |
| Pasadas por token | 3 por defecto (configurable de 1 a 8 con `--loop-passes`) |
| Repositorio | 0,1 GB; 453 descargas; 2 likes |

## Arquitectura y entrenamiento

El adaptador no entrena el modelo base: modifica su grafo de ejecución en tiempo de inferencia. Las capas 12 a 27 del core se ejecutan tres veces por token; cada pasada posterior reentra en el core desde el estado que dejó la anterior, a través de una entrada y un mezclador antes de cada una de las cuatro capas de atención dispersa, sobre una pila de hiperconexión de cuatro flujos. Cada delta que introduce el adaptador se escala al flujo que actualiza, y ningún peso de capa cambia, de modo que cada pasada ejecuta los kernels propios del artefacto base.

Los datos de entrenamiento del adaptador, el número de tokens y la composición del dataset no están disponibles en la información proporcionada. Se sabe que procede del checkpoint `ckpt_best` de Jason Titus, con 684 tensores de actualización de bajo rango (13,3 M parámetros) que se descartan en la conversión porque su matriz `B` es cero en `ckpt_best` y añaden ceros exactos. El adaptador conserva MTP (multi-token prediction) y visión del modelo base. Requiere una tabla de n-gramas BF16 de 38,15 GiB para funcionar; las tablas Q8_0 e IQ4_NL del mismo repositorio no se recomiendan salvo por falta de espacio en disco.

## Capacidades

- Generación de texto y razonamiento con profundidad efectiva ampliada: las capas centrales se reevalúan tres veces por token, lo que incrementa el cómputo de razonamiento sin cambiar los pesos.
- Soporte de visión heredado del modelo base Qwen4-35B-A3B.
- Soporte de MTP (multi-token prediction) del modelo base, conservado con el bucle.
- Servidor compatible con las APIs de OpenAI y Anthropic en el puerto 8080 (mediante `ninfer-serve`).
- Configuración del número de pasadas (1 a 8) y de LoopCD-Hidden (peso en la última pasada, referencia `prev` o `first`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no disponibles explícitamente en la información proporcionada.

## Casos de uso

- Razonamiento de varios pasos en producción: el bucle de tres pasadas sobre las capas 12-27 permite resolver problemas que requieren cómputo iterativo sin cargar un modelo mayor, usando el artefacto UD-IQ4_XS como base.
- Despliegue en servidores con GPUs de memoria limitada: con `--expert-residency host`, los expertos enrutados permanecen en memoria host con una caché en GPU, lo que permite servir el modelo en hardware donde el artefacto completo no cabe.
- Evaluación de investigaciones sobre profundidad recurrente: el adaptador permite comparar directamente el comportamiento del mismo modelo con 1, 2 o 3 pasadas mediante `--loop-passes`, útil para estudiar el efecto del cómputo iterativo en calidad.
- Integración en pipelines existentes de API OpenAI/Anthropic: `ninfer-serve` responde a peticiones con esos formatos en el puerto 8080, lo que facilita sustituir un endpoint por el modelo con bucle sin reescribir clientes.
- Procesamiento de documentos con imagen: la visión del modelo base se conserva con el bucle, de modo que tareas de comprensión de documentos mixtos texto-imagen mantienen la capacidad original.
- Experimentación con decodificación especulativa mediante MTP: el modelo base conserva su predicción multi-token, que puede combinarse con el bucle para acelerar la generación en cargas de trabajo de razonamiento largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,05 GiB y no requiere VRAM propia significativa; el coste lo determina el artefacto base.
- Se necesita además una tabla de n-gramas BF16 de 38,15 GiB en disco (las tablas Q8_0 e IQ4_NL son alternativas de menor tamaño no recomendadas).
- El modelo base Qwen4-35B-A3B en UD-IQ4_XS requiere aproximadamente 20-22 GB de pesos más caché de expertos; con `--expert-residency host`, los expertos enrutados viven en memoria host y solo se cachean en GPU, lo que reduce la VRAM necesaria a costa de latencia.
- El bucle triplica el cómputo en las capas 12-27, por lo que la latencia y el throughput se degradan respecto al modelo base sin adaptador; no se han publicado cifras concretas de latencia ni de tokens por segundo.
- GPUs recomendadas: no disponibles en la información proporcionada; por el tamaño del artefacto, se requiere al menos una GPU de 24 GB para IQ4_XS con expertos en host, o de 40-80 GB para mantener expertos en GPU.
- Opciones de despliegue: `ninfer-serve`, `ninfer` y `ninfer-perplexity` de NInfer-all, con una compilación que incluya el pull request #634; las versiones estándar de NInfer y las releases antiguas no leen el overlay.
- Incompatibilidad: un artefacto de Qwen3.8-Flash-Next rechaza el overlay porque su pila tiene 4 × 2560 valores frente a los 4 × 2048 del adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Profundidad recurrente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B Adapter NInfer v3 | 35B totales / ~3B activos + 12,8M adaptador | no disponible | Sí, 3 pasadas sobre capas 12-27 | MIT | Hugging Face, requiere NInfer-all con PR #634 |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | No | no disponible | Hugging Face |
| sliderforthewin/Looped-Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Sí, checkpoint original | no disponible | Hugging Face |

La comparativa con alternativas de otro fabricante no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no funciona con NInfer estándar ni con releases antiguas: exige una compilación con el pull request #634.
- No es un modelo autónomo: necesita un artefacto base Qwen4-35B-A3B cuantizado y una tabla de n-gramas BF16 de 38,15 GiB.
- El bucle triplica el cómputo en las capas 12-27, con el consiguiente aumento de latencia y consumo energético frente al modelo base.
- Solo es compatible con artefactos cuya pila de hiperconexión sea de 4 × 2048 valores; otros modelos como Qwen3.8-Flash-Next lo rechazan.
- Riesgo de alucinación: no evaluado en la información proporcionada; se hereda el del modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; se heredan los del modelo base.
- Licencia MIT para el adaptador; la licencia del modelo base Qwen4-35B-A3B no se especifica en la información proporcionada y debe verificarse antes de uso comercial.
- El autor solicita patrocinio para costear las GPUs de NInfer-all, lo que indica que el proyecto depende de financiación externa y puede tener continuidad irregular.
- El repositorio tiene 453 descargas y 2 likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/WaveCut/Looped-Qwen4-35B-A3B-Adapter-NInfer-v3
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint original de Jason Titus: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Pull request #634: https://github.com/iamwavecut/ninfer-all/pull/634
- Documentación del bucle: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md#looped-qwen4-35b-a3b
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Artefacto UD-IQ1_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3
- Artefacto UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3
- Artefacto UD-Q4_K_M: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3
- Artefacto Q8_0: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3
- Tabla de n-gramas BF16: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- Contacto del autor: https://selit.ski/#contact
