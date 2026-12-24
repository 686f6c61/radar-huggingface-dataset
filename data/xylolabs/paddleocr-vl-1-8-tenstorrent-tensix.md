# Xylolabs/PaddleOCR-VL-1.8-Tenstorrent-Tensix

## Resumen

PaddleOCR-VL-1.8-Tenstorrent-Tensix es una versión cuantizada y empaquetada en formato nativo para aceleradores Tenstorrent del modelo PaddleOCR-VL-1.8, un VLM de 0,9 mil millones de parámetros especializado en OCR y parseo de documentos. La publicación corre a cargo de Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., que parte de la revisión `7ce6ff8e4aac` del modelo oficial de PaddlePaddle.

El paquete reempaqueta 237 matrices lineales del codificador visual NaViT y del decoder ERNIE-4.5 en bloques `bfloat8_b` (`bfp8-packed/`) y `bfloat4_b` (`bfp4-packed/`) con disposición de tiles compatible con Tensix, mientras que embeddings, LM head, MLPs de visión de 4304 dimensiones, normas y sesgos permanecen en BF16. El resultado son dos exportaciones de 1,53 GB y 1,40 GB, respectivamente, frente al modelo base en BF16.

Su relevancia es operativa: permite ejecutar un VLM de documentos en una única tarjeta Blackhole mediante `tensix-runner` y `tensix-bfp-gptq`, con métricas de degradación por cuantización medidas y verificables. Es, además, un caso poco habitual de cuantización pensada para hardware no GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM con codificador visual NaViT y decoder ERNIE-4.5 (transformer) |
| Parámetros totales | 0,9 B (modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `bfloat8_b` (bfp8-packed) y `bfloat4_b` (bfp4-packed; decoder en bfp4 y visión/conector en bfp8) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp8-packed/`, `bfp4-packed/`) más capas en BF16 |

## Arquitectura y entrenamiento

El modelo base PaddleOCR-VL-1.8 combina un codificador de visión NaViT con un decoder ERNIE-4.5 en un esquema imagen-texto-a-texto, orientado a parseo de documentos. Según la model card, el entrenamiento de la versión 1.8 parte de PaddleOCR-VL-1.6; no se detallan el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO.

La contribución de esta publicación es exclusivamente de cuantización y empaquetado: 237 matrices lineales se convierten a `bfloat8_b` o `bfloat4_b` con calibración de activaciones en el caso de bfp4, y se reordenan en tiles para Tensix. Las métricas de fidelidad publicadas son KL y top-1 frente a BF16 en WikiText-2 (40x512) y en texto retenido (40x512), medidas en una NVIDIA H200 con PyTorch 2.15.0+cu132 y TF32 desactivado.

| Carpeta | Tamaño | WikiText-2 KL | Wiki top-1 | Retenido KL | Retenido top-1 | KL medio |
|---|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 1,53 GB | 0,014634 | 89,12 % | 0,017107 | 90,29 % | 0,015870 |
| `bfp4-packed/` | 1,40 GB | 0,486887 | 53,07 % | 0,482881 | 52,74 % | 0,484884 |

## Capacidades

- Generación de texto condicionada a imagen (pipeline `image-text-to-text`) orientada a OCR y parseo de documentos.
- Reconocimiento de texto en documentos y extracción de estructura, según la especialización declarada del modelo base.
- Cuantización dual: bfp8 casi sin pérdida (top-1 del 89-90 % frente a BF16) y bfp4 con tamaño menor pero degradación marcada (top-1 del 52-53 %).
- Empaquetado nativo para Tensix, verificado y desempaquetable a BF16 con `tensix-bfp-gptq`.
- Ejecución de inferencia de texto en una sola tarjeta Blackhole con `tensix-runner` v0.2.1 o superior.
- Soporte de tool calling, agentes, razonamiento multi-paso y modo de pensamiento: no disponible en la información proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Digitalización de facturas y albaranes: usar `bfp8-packed` para extraer campos y totales de documentos escaneados, aprovechando que la cuantización bfp8 mantiene un top-1 del 89-90 % respecto a BF16, lo que preserva la fidelidad de la transcripción.
- Procesamiento de documentos en el borde con hardware Tenstorrent: desplegar en una Blackhole única un pipeline de OCR para entornos industriales o de oficina con restricciones de consumo y sin GPU NVIDIA, cargando el modelo con `tensix-runner`.
- Archivado masivo con presupuesto de memoria ajustado: elegir `bfp4-packed` (1,40 GB) cuando el requisito de espacio o de chips es el factor limitante y la precisión exigida al texto extraído puede tolerarse con revisión posterior.
- Investigación en cuantización de VLMs para aceleradores no GPU: usar los informes `BENCHMARKS.md` y `quant_report.json` para comparar el impacto de bfp8 y bfp4 por subsistema (visión, conector, decoder).
- Desempaquetado y validación en entorno estándar: ejecutar `python -m tensix_bfp.packed unpack` para obtener pesos BF16 y verificar la integridad del paquete antes de integrarlo en una cadena distinta de `tensix-runner`.
- Pruebas de regresión de inferencia en texto: validar la instalación de `tensix-runner` con una consulta textual simple sobre la tarjeta Blackhole antes de pasar a cargas de trabajo de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las únicas métricas publicadas corresponden a fidelidad de cuantización frente a BF16, recogidas en la tabla de la sección de arquitectura y entrenamiento.

## Requisitos de hardware

- Inferencia prevista en hardware Tenstorrent Tensix; el procedimiento documentado usa una sola tarjeta Blackhole con `tensix-runner` v0.2.1 o superior.
- Tamaño de pesos: 1,53 GB para `bfp8-packed/` y 1,40 GB para `bfp4-packed/`. El repositorio completo ocupa 2,9 GB.
- Las mediciones de cuantización se realizaron en una NVIDIA H200 con PyTorch 2.15.0+cu132 y TF32 desactivado, aunque esa GPU se usó para evaluar la fidelidad, no para el despliegue.
- VRAM concreta para inferencia y GPU consumer compatibles: no disponible.
- Opciones de despliegue: `tensix-runner` para ejecución en Tensix; `tensix-bfp-gptq` para verificar y desempaquetar a BF16. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible.
- Limitación operativa relevante: `tensix-runner` solo admite texto para este modelo y no lee imágenes ni documentos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/PaddleOCR-VL-1.8-Tenstorrent-Tensix (`bfp8-packed`) | 0,9 B | no disponible | Tiles Tensix bfp8 + BF16 | Apache-2.0 | Hugging Face; ejecución en Tensix |
| Xylolabs/PaddleOCR-VL-1.8-Tenstorrent-Tensix (`bfp4-packed`) | 0,9 B | no disponible | Tiles Tensix bfp8/bfp4 + BF16 | Apache-2.0 | Hugging Face; ejecución en Tensix |
| PaddlePaddle/PaddleOCR-VL-1.8 | 0,9 B | no disponible | no disponible | Apache-2.0 | Hugging Face; modelo base |
| PaddleOCR-VL-1.8 (entrenamiento desde 1.6) | 0,9 B | no disponible | no disponible | no disponible | Referenciado en la model card |

## Limitaciones y advertencias

- `tensix-runner` en la versión documentada solo procesa texto para este modelo: no hay inferencia de imagen a texto en la herramienta de ejecución, pese a la naturaleza OCR del modelo base.
- La cuantización bfp4 experimenta una degradación severa: KL medio de 0,485 y top-1 del 53 %, frente a 0,016 y 89-90 % en bfp8. No es adecuada para transcripción de precisión sin validación posterior.
- Las métricas de fidelidad se han medido sobre texto (WikiText-2 y conjunto retenido), no sobre documentos ni imágenes; el impacto real en tareas de OCR no está cuantificado en la información disponible.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación inherente al decoder ERNIE-4.5; no se publican evaluaciones específicas en esta versión.
- Idiomas soportados y límites de contexto: no disponible.
- Licencia Apache-2.0, equivalente al modelo base; se debe conservar el archivo LICENSE y revisar NOTICE para la revisión de origen y las modificaciones.
- El proyecto es comunitario e independiente: no cuenta con el aval de Tenstorrent Inc., y el nombre del paquete utiliza marcas registradas de esa empresa.
- La model card incluye avisos propios del autor sobre la cadena de licencia y sobre la procedencia del modelo base, lo que conviene verificar antes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Paper referenciado en los tags: arxiv:2612.04209
