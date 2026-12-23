# wepiqx/RINIQ-NEXT-GGUF

## Resumen

RINIQ-NEXT-GGUF es un experimento de fusión de capas (layer surgery) entre modelos de 9B parámetros con base Qwen3.5-9B, publicado por el usuario wepiqx. Combina pesos de OrionLLM/OxCoder-9B (un finetune orientado a código agéntico) y XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (un destilado SFT de 77B tokens) mediante un script propio, `fuse_layers.py`, y cuantiza el resultado con el motor MERNIK (receta SMAPE-5100 con doble lente Ox+Neo). El repositorio no contiene pesos subidos: es un cuaderno de laboratorio que documenta variantes (N1, N1m, M8, N2, N3, N4a/b/c) y sus veredictos.

La relevancia es metodológica más que de producto: el autor publica una tabla comparativa de perplejidad frente a HumanEval pass@1 que muestra, con datos, que la perplejidad puede coronar al peor modelo (N1m: mejor PPL 7.96 con 63.41% en HumanEval y 51 respuestas vacías) y que el "alma" de la fusión reside en las capas FFN (N4a iguala el 91.46% de la base con 5 vacías). Todos los builds ocupan 5.0 GB en cuantización de 5 bits, pensados para GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.5-9B (fusión de capas entre finetunes) |
| Parametros totales | 9B (según modelos base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en el ejemplo de uso; contexto de entrenamiento no disponible |
| Tipos de cuantizacion | GGUF MERNIK-5100 (5.0 GB); se menciona Q6_K (7.2 GB) para modelos de referencia |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 para el proceso de fusión |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B como esqueleto común y aplica una cirugía de capas: se sustituyen bloques concretos del modelo base RINIQ-M2 (que ya integra OxCoder, Ornith-1.5-9B y NeoHorse-1-9B) por bloques del donante MiMo-V2.6-Distill-Qwen-9B. Las variantes exploran posiciones de injerto (bloque 31 en M8; bloques 15-17 en N2), intercalado alterno (N1, N1m), votación por rango (N3) y modos de tejido selectivo: solo FFN (N4a), solo atención (N4b) y solo normalizaciones (N4c). La herramienta `fuse_layers.py` admite sintaxis como `15:b:ffn`, rangos `15-17:b:ffn`, combinaciones `ffn+attn`, `ln` para tensores `*norm*`, y flags `--dry` y `--d`.

No hay información sobre el entrenamiento del modelo fusionado (no se entrena: se injertan pesos). Los modelos donantes sí tienen procedencias distintas: OxCoder-9B es un finetune de código agéntico y MiMo-V2.6-Distill-Qwen-9B es un destilado SFT de 77B tokens. La cuantización emplea el motor MERNIK con receta SMAPE-5100 y doble lente Ox+Neo (la misma receta M2 para permitir comparaciones A/B limpias). No se documenta RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de código: el eje del experimento es HumanEval pass@1, con hasta 91.46% (150/164) en N2 y N4a.
- Razonamiento multi-paso y uso agéntico: heredado de los finetunes base (OxCoder descrito como "agentic coder", MiMo como "agentic SFT distillate").
- Tool calling / function calling: no disponible explícitamente en la documentación.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking: no disponible.
- Visión y audio: no disponible.
- Inferencia local vía llama.cpp con plantilla Jinja (`--jinja`).

## Casos de uso

- Evaluación de técnicas de fusión de modelos: el repositorio sirve como referencia reproducible para investigadores que quieran comparar injertos de bloques (FFN vs atención vs normas) usando HumanEval y perplejidad como métricas. La tabla de veredictos permite validar hipótesis como "islas donantes distantes interfieren menos" (N2 empata con M2).
- Generación de código asistida en local: con 5.0 GB en GGUF y 91.46% en HumanEval, un build como N4a o N2 es viable en GPU de consumo para autocompletado y generación de funciones en entornos sin acceso a API.
- Servidor de código en intranet: el ejemplo `llama-server -m RINIQ-N2-MERNIK-5100.gguf --port 28082 -ngl 99 -c 8192 --jinja` muestra un despliegue directo para equipos que necesiten un asistente de código sin salida a internet.
- Investigación sobre calibración de métricas: el caso N1m (mejor PPL, peor HumanEval, 51 vacías) es un ejemplo documentado para estudiar cuándo la perplejidad engaña y diseñar canarios de calidad.
- Prototipado de pipelines agénticos: al heredar el carácter agéntico de OxCoder y MiMo, puede usarse en bucles de razonamiento multi-paso con contexto de 8192 tokens en tareas de edición de código.
- Benchmarking de cuantización: comparar MERNIK-5100 (5.0 GB) frente a Q6_K (7.2 GB) en modelos de la misma familia para medir la pérdida de calidad por compresión (Ox-Q6_K 84.15% vs Ox-SMAPE-5100 88.41%).

## Benchmarks y rendimiento

Datos publicados por el autor (HumanEval pass@1, temperatura 1.0, top_p 0.95, top_k 20, presence 0.0, max 2048):

| Build | Tamano | PPL (ctx1024) | HE pass@1 | HE+ | Vacias |
|---|---:|---:|---:|---:|---:|
| RINIQ-N2 (M2+MiMo15-17) | 5.0 GB | 7.6813 | 91.46% (150/164) | 85.4 (-6.1) | 8 |
| RINIQ-M8 (M2+MiMo31) | 5.0 GB | 7.6479 | 82.93% (136/164) | 79.3 (-3.6) | 15 |
| RINIQ-N3 (rank-vote) | 5.0 GB | 7.6313 | 88.41% (145/164) | 82.9 (-5.5) | 9 |
| RINIQ-N4a (FFN-only) | 5.0 GB | 7.6276 | 91.46% (150/164) | 86.6 (-4.9) | 5 |
| RINIQ-N4b (attn-only) | 5.0 GB | 7.6163 | 89.02% (146/164) | 84.1 (-4.9) | 12 |
| RINIQ-N4c (norms-only) | 5.0 GB | 7.5795 | 89.63% (147/164) | 85.4 (-4.2) | 7 |
| RINIQ-N4a-Q38-SMSE | 5.0 GB | 7.6617 | 89.02% (146/164) | 84.8 (-4.2) | 14 |
| RINIQ-N1 (interleave) | 5.0 GB | 8.0572 | 79.27% (130/164) | 76.2 | 24 |
| RINIQ-N1m (interleave) | 5.0 GB | 7.9604 | 63.41% (104/164) | 63.4 (-0.0) | 51 |
| RINIQ-M2-MERNIK-5100 (base) | 5.0 GB | 7.5819 | 91.46% (150/164) | 87.2 (-3.0) | 6 |
| Ox-SMAPE-5100 | 5.0 GB | 7.5670 | 88.41% (145/164) | — | 4-5 |
| Ox-Q6_K (stock) | 7.2 GB | 7.6758 | 84.15% (138/164) | — | — |
| MiMo-5100-SMAPE | 5.0 GB | 8.7435 | 70.12% (115/164) | 66.5 | 7 |
| MiMo-Q6_K (stock) | 7.2 GB | 9.1362 | 71.95% (118/164) | 66.5 | 6 |

Conclusiones del autor: ningún build supera a RINIQ-M2 en rigor (HE+ 87.2); N4a iguala el 91.46% con menos vacías (5) y es el más limpio; sustituir el bloque 31 de Neo por MiMo cuesta 8.5 puntos porcentuales; apilar mejoras independientes pierde calidad (N4a-Q38-SMSE cae a 89.02%).

## Requisitos de hardware

- VRAM estimada: ~5.0 GB para los pesos GGUF 5100, más overhead de contexto; con 8192 tokens de contexto y KV cache en FP16, el consumo total ronda los 6-8 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090; A100/H100 innecesarias para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 8 GB o más (con `-ngl 99` para descargar todas las capas).
- Despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (formato GGUF compatible), no se mencionan vLLM ni TGI.
- Throughput y latencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HE pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RINIQ-N4a (este repo) | 9B | 8192 (uso) | 91.46% | Apache 2.0 | solo veredictos, sin pesos subidos |
| RINIQ-M2-MERNIK-5100 | 9B | 8192 (uso) | 91.46% | Apache 2.0 | referencia del autor |
| OxCoder-9B (SMAPE-5100) | 9B | no disponible | 88.41% | Apache 2.0 (base del repo) | Hugging Face |
| MiMo-V2.6-Distill-Qwen-9B (5100) | 9B | no disponible | 70.12% | Apache 2.0 (base del repo) | Hugging Face |
| Qwen3.5-9B (stock) | 9B | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No hay pesos publicados: el repositorio es un registro de veredictos; no se puede descargar ni desplegar el modelo directamente.
- Solo inglés: no se documenta soporte multilingüe.
- Riesgo de alucinación y salidas vacías: los builds muestran entre 5 y 51 respuestas vacías en HumanEval; N1m llega a 51.
- Perplejidad no fiable como métrica de calidad: N1m tiene la mejor PPL y el peor HumanEval del conjunto.
- Contexto efectivo limitado a 8192 tokens en el ejemplo de uso; no se documenta ventana mayor.
- Licencia Apache 2.0 permite uso comercial, pero los modelos base tienen sus propias condiciones que deben verificarse.
- Es un experimento de investigación: el autor recomienda no sustituir RINIQ-M2 por estos builds en producción, ya que ninguno mejora el rigor (HE+).
- Sin soporte documentado de tool calling, visión, audio ni modo thinking.

## Enlaces

- Hugging Face: https://huggingface.co/wepiqx/RINIQ-NEXT-GGUF
- Repositorio RINIQ previo: https://huggingface.co/wepiqx/RINIQ-MERNIK-GGUF
- Repositorio MERNIK (método y ledger): https://github.com/wepiqx/MERNIK
- Patrocinio del autor: https://github.com/sponsors/wepiqx
- Modelo base OxCoder-9B: https://huggingface.co/OrionLLM/OxCoder-9B
- Modelo base MiMo-V2.6-Distill-Qwen-9B: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
