# WaveCut/Looped-Qwen4-35B-A3B-Adapter-NInfer-v3

## Resumen

Looped-Qwen4-35B-A3B-Adapter-NInfer-v3 es un adaptador de bucle (loop adapter) publicado por WaveCut para el modelo base Qwen4-35B-A3B, empaquetado como overlay para NInfer-all, un fork del motor de inferencia NInfer. No es un modelo completo: es un fichero `.ninfer` de 51.261.440 bytes (0,05 GiB) que contiene 46 tensores FP32 con el adaptador de bucle de Jason Titus (`ckpt_best`), formado por una entrada de rango 128 sobre la pila de 8.192 valores y cuatro mezcladores entre pasadas de rango 128 antes de las capas 15, 19, 23 y 27.

El adaptador modifica el comportamiento de inferencia del modelo base: hace que las capas centrales 12-27 se ejecuten tres veces por token, reentrando en el núcleo desde el estado que dejó la pasada anterior, a través de una entrada y un mezclador antes de cada una de las cuatro capas de atención dispersa, sobre la pila de hyper-connection de cuatro flujos. Los pesos de las capas del modelo base no se modifican, de modo que cada pasada usa los kernels propios del artefacto base.

Su relevancia es acotada pero específica: permite probar profundidad recurrente (recurrent-depth / looped transformer) sobre un MoE de 35B sin reentrenar pesos, siempre que se use NInfer-all con el pull request #634 y se disponga de una tabla n-gram asociada. Requiere un artefacto base Qwen4-35B-A3B en formato NInfer-all (GGUF de Unsloth Dynamic o Q8_0) y no funciona con NInfer estándar ni con Qwen3.8-Flash-Next.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de bucle (looped transformer / recurrent-depth) sobre MoE Qwen4-35B-A3B; 46 tensores FP32, rango 128 |
| Parametros totales | 12,8 M FP32 en el adaptador (entrada + cuatro mezcladores); el modelo base Qwen4-35B-A3B no se incluye en el repo |
| Parametros activos | No disponible (corresponde al modelo base Qwen4-35B-A3B, no especificado en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador es FP32; los artefactos base compatibles son UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M (Unsloth Dynamic GGUF) y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (51.261.440 bytes, SHA-256 `74b678ac7b68370579e732f41f7239de60ed56d6ec780ad671b10ef4198e3807`); base en GGUF (Unsloth Dynamic / Q8_0) |

## Arquitectura y entrenamiento

El adaptador implementa profundidad recurrente sobre el núcleo del transformer MoE: las capas 12-27 del modelo base se ejecutan tres veces por token en lugar de una. Cada pasada posterior reentra en el núcleo desde el estado residual que dejó la pasada anterior, mediante una entrada de rango 128 sobre la pila de 8.192 valores y un mezclador entre pasadas (rank 128) situado antes de cada una de las capas 15, 19, 23 y 27, con sus normas y puertas condicionadas por pasada. Todo ello opera sobre la pila de hyper-connection de cuatro flujos del modelo base. Cada delta que añade el adaptador se escala al flujo que actualiza.

El fichero publicado deriva de `ckpt_best` del adaptador de Jason Titus (sliderforthewin/Looped-Qwen4-35B-A3B). Se excluyen los 684 tensores de actualización de bajo rango (13,3 M parámetros) porque la matriz `B` de cada actualización es cero en `ckpt_best` y aporta ceros exactos. La conversión se realiza con `python3 -m tools.convert --model Qwen4-35B-A3B --recipe loop_adapter --components loop`, leyendo solo el `config.json` del checkpoint base. No se dispone de datos sobre el entrenamiento del adaptador (datos, tokens, RLHF/DPO) en la información proporcionada.

## Capacidades

- Ejecución de profundidad recurrente: tres pasadas por token sobre las capas 12-27 del modelo base, con mezcladores entre pasadas antes de las capas 15, 19, 23 y 27.
- Compatibilidad con las capacidades del modelo base Qwen4-35B-A3B: MTP (multi-token prediction) y visión se conservan en los artefactos base compatibles.
- Razonamiento: el autor etiqueta el artefacto con `reasoning`; no se detallan modos de pensamiento ni etiquetas think en la información disponible.
- Tool calling y function calling: no disponible en la información proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales: overlay específico de NInfer-all; requiere el pull request #634 y una tabla n-gram (BF16, 38,15 GiB) para funcionar.

## Casos de uso

- Investigación en profundidad recurrente: permite evaluar el efecto de tres pasadas por token sobre las capas 12-27 de un MoE de 35B sin reentrenar pesos, comparando con el modelo base sin `--loop-adapter`.
- Experimentos de eficiencia computacional: al reutilizar los kernels del artefacto base en cada pasada, se puede medir el coste de latencia y throughput de la profundidad recurrente frente a un modelo más grande con una sola pasada.
- Evaluación de razonamiento con presupuesto de cómputo variable: el bucle añade cómputo por token sin cambiar los pesos, lo que permite estudiar el compromiso entre calidad y coste en tareas de razonamiento.
- Integración en pipelines de investigación con NInfer-all: el adaptador se adjunta en el arranque con `--loop-adapter` a un artefacto Qwen4-35B-A3B, lo que facilita reproducir experimentos en entornos con Docker (`ghcr.io/iamwavecut/ninfer-all`).
- Pruebas de compatibilidad de motores de inferencia: sirve para validar implementaciones de adaptadores de bucle, mezcladores entre pasadas y pilas de hyper-connection en motores basados en NInfer.
- Experimentos con cuantizaciones agresivas: al combinarse con bases UD-IQ1_S o UD-IQ4_XS, permite estudiar el impacto de la cuantización en un modelo con profundidad recurrente en hardware limitado.
- Evaluación de visión y MTP bajo bucle: los artefactos base conservan visión y MTP, de modo que se puede comprobar si la profundidad recurrente afecta a estas capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador: 0,05 GiB para el fichero `.ninfer`; el modelo base Qwen4-35B-A3B en cuantización GGUF requiere la VRAM correspondiente a su tamaño (no especificada en la información disponible).
- Tabla n-gram obligatoria: BF16 de 38,15 GiB; el autor no recomienda las tablas Q8_0 e IQ4_NL más pequeñas salvo falta de disco.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible; el autor menciona que paga alquileres de GPU para NInfer-all, sin detallar modelos.
- Opciones de despliegue: NInfer-all (rama `master` de iamwavecut/ninfer-all) con el pull request #634; imagen Docker `ghcr.io/iamwavecut/ninfer-all`; NInfer estándar y versiones antiguas no leen el overlay.
- Latencia y throughput estimados: no disponible; las mediciones del autor se realizaron con UD-IQ4_XS, pero no se publican cifras en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-Adapter-NInfer-v3 | Adaptador de bucle sobre Qwen4-35B-A3B | 12,8 M (adaptador) | No disponible | MIT | Hugging Face, solo NInfer-all |
| sliderforthewin/Looped-Qwen4-35B-A3B | Adaptador de bucle original (`ckpt_best`) | 12,8 M + 13,3 M en actualizaciones de bajo rango | No disponible | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo base MoE | 35B (activos no disponibles) | No disponible | No disponible | Hugging Face |
| Qwen3.8-Flash-Next | Modelo base alternativo | No disponible | No disponible | No disponible | Hugging Face; rechaza el overlay (pila 4 × 2560 frente a 4 × 2048) |

## Limitaciones y advertencias

- Dependencia estricta de NInfer-all: el artefacto solo funciona con el fork NInfer-all y requiere el pull request #634; NInfer estándar y versiones anteriores no lo leen.
- Requiere una tabla n-gram BF16 de 38,15 GiB; las tablas Q8_0 e IQ4_NL no están recomendadas salvo falta de disco.
- No incluye pesos base ni tokenizador: debe combinarse con un artefacto Qwen4-35B-A3B compatible (UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M o Q8_0).
- Incompatible con Qwen3.8-Flash-Next: su pila de 4 × 2560 valores no coincide con los 4 × 2048 del adaptador.
- El adaptador añade cómputo por token (tres pasadas sobre las capas 12-27), lo que incrementa la latencia frente al modelo base.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible; depende del modelo base.
- Limitaciones de contexto o idioma: no disponible.
- Licencia MIT para el adaptador; las condiciones de uso comercial del modelo base Qwen4-35B-A3B no se detallan en la información disponible.
- El autor solicita patrocinadores para mantener los alquileres de GPU de NInfer-all, lo que puede afectar a la continuidad del soporte.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Looped-Qwen4-35B-A3B-Adapter-NInfer-v3
- Adaptador original: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Pull request #634: https://github.com/iamwavecut/ninfer-all/pull/634
- Documentación del bucle: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md#looped-qwen4-35b-a3b
- Base UD-IQ1_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-all
- Base UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Base UD-Q4_K_M: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all
- Base Q8_0: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all
- Tabla n-gram BF16: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Contacto del autor: https://selit.ski/#contact
