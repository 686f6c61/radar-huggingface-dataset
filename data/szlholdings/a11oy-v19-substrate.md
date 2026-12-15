# SZLHOLDINGS/a11oy-v19-substrate

## Resumen

a11oy-v19-substrate es un repositorio publicado por SZLHOLDINGS en Hugging Face bajo licencia Apache 2.0, que contiene un adaptador LoRA de PEFT (no un modelo completo) entrenado sobre la base `Qwen/Qwen3.5-0.8B`. El adaptador, alojado en el subdirectorio `final/adapter_model.safetensors`, ocupa 4.331.744 bytes y declara rango 16 en su configuración. El repositorio se acompaña de una model card extensa de tipo "kernel/code card" con metadatos de trazabilidad (evidence lattice, receipts y estado de benchmarks), pero sin pesos completos ni artefactos de evaluación verificables.

El modelo se presenta como un experimento de ajuste fino de bajo coste (300 pasos declarados por el productor) sobre una base de 0,8B de parámetros, orientado a un caso de uso interno no especificado. La relevancia práctica es muy limitada: no hay benchmarks ejecutados, no hay evaluación independiente, el adaptador no tiene pipeline declarado y el repositorio figura con 0 descargas y 0 likes en el momento de la consulta. La model card indica explícitamente que la reproducibilidad, la compatibilidad de carga del adaptador y la preparación para producción "permanecen sin verificar".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre base transformer; la arquitectura de la base no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible (adaptador LoRA de rango 16; la base declarada es Qwen/Qwen3.5-0.8B, ~0,8B parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se publican pesos cuantizados; solo adaptador en safetensors) |
| Idiomas soportados | en (segun tag de idioma del repositorio) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA: `final/adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador PEFT LoRA de rango 16, con 4.331.744 bytes en `final/adapter_model.safetensors` (SHA-256 `c2a4d9e7258253211b74c0913a6fb7eb01f30d37ab4e6d9744112f6548161def`), cuya configuración declara `Qwen/Qwen3.5-0.8B` como modelo base. No se publican los pesos base, ni el tokenizador, ni la configuración de entrenamiento completa. La model card del productor cita un resumen de ejecución para `OU30-V19-SUBSTRATE` con 300 pasos de entrenamiento y 11 ejemplos held-out, pero no se especifican hiperparámetros, composición del dataset, número de tokens vistos ni si hubo RLHF, DPO o cualquier etapa de alineamiento.

No hay innovaciones técnicas documentadas: no se mencionan decodificación especulativa, atención lineal, mezcla de expertos ni arquitecturas híbridas. El propio repositorio clasifica la evidencia de entrenamiento (`TRAIN`) y de evaluación (`EVAL`) como `UNKNOWN`, y los benchmarks estándar como `NOT_RUN`. La card incluye un "evidence lattice" que marca `LICENSE` y `BASE` como presentes, `TRAIN`, `EVAL`, `SIGNED` y `HELD-OUT` como desconocidos, `STD BENCH` como no ejecutado y `GITHUB` como gap (el repositorio fuente `szl-holdings/szl-atelier` aparece como `REPO_NAMED_NO_COMMIT`, sin commit fijado).

## Capacidades

- Generación de texto: capacidad heredada de la base `Qwen/Qwen3.5-0.8B`; no verificada de forma independiente para este adaptador.
- Razonamiento y matemáticas: no disponible; no hay evaluaciones publicadas.
- Generación de código: no disponible; no hay evaluaciones publicadas.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Agentes y razonamiento multi-paso: no disponible; no se documenta soporte.
- Capacidades multilingües: limitadas al tag `en` del repositorio; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible; no se documentan.
- Ajuste específico: adaptador LoRA de rango 16 entrenado durante 300 pasos declarados sobre 11 ejemplos held-out; el dominio de especialización no se especifica.

## Casos de uso

- Evaluación experimental de adaptadores LoRA: el repositorio sirve como ejemplo reproducible de cómo empaquetar un adaptador PEFT de rango 16 sobre una base de 0,8B, útil para investigadores que quieran inspeccionar la estructura de `adapter_config.json` y el formato de safetensors.
- Pruebas de carga de adaptadores en pipelines PEFT: permite validar la compatibilidad de carga con la base declarada `Qwen/Qwen3.5-0.8B` en entornos de desarrollo, aunque la propia card advierte que esa compatibilidad "permanece sin verificar".
- Prototipado de bajo coste en GPU consumer: al tratarse de un adaptador de ~4,3 MB sobre una base de 0,8B, el conjunto puede cargarse en GPUs de gama media (por ejemplo, RTX 3060 o superiores) para experimentos de ajuste fino, siempre que se disponga de la base por separado.
- Auditoría de trazabilidad de artefactos: la model card incluye hashes SHA-256, receipts y un evidence lattice que pueden usarse como plantilla para documentar procedencia de modelos en proyectos internos.
- Estudio de casos de "kernel/code card": el repositorio ilustra un formato de documentación centrado en evidencia y estado de verificación, útil como referencia metodológica para equipos que publican modelos con trazabilidad incompleta.
- No se recomienda su uso en producción: no hay benchmarks, ni evaluación independiente, ni pipeline declarado, ni documentación de dominio de aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card lista explícitamente MMLU-Pro, GPQA-Diamond, GSM8K, MATH-500, IFEval, BBH, ARC-C, TruthfulQA, SimpleQA y AbstentionBench como `NOT RUN`, sin intervalos de confianza ni receipts de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador aislado; el adaptador LoRA de ~4,3 MB requiere cargar la base `Qwen/Qwen3.5-0.8B` (~0,8B parámetros), lo que en fp16 supone aproximadamente 1,6 GB de pesos más overhead de activaciones y KV cache (estimación orientativa, no confirmada en la información proporcionada).
- GPU recomendadas: no disponible; no se documentan requisitos.
- GPU consumer: por el tamaño de la base declarada (~0,8B), es plausible que quepa en GPUs consumer de gama media (RTX 3060 12 GB o superiores) en fp16, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros servidores. Al ser un adaptador PEFT, el despliegue requeriría cargar la base con `transformers` + `peft` o fusionar el adaptador antes de servir.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA de rango 16 sobre bases de 0,8B) con datos de rendimiento, licencia y disponibilidad verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan análisis de sesgo.
- Riesgo de alucinación: no evaluado; no hay benchmarks de veracidad (TruthfulQA, SimpleQA figuran como `NOT RUN`).
- Limitaciones de contexto o idioma: el tag de idioma es únicamente `en`; no se documenta longitud de contexto ni soporte multilingüe.
- Restricciones de licencia: Apache 2.0 en el repositorio; la licencia de la base `Qwen/Qwen3.5-0.8B` no se detalla en la información proporcionada y debe verificarse por separado antes de cualquier uso.
- Caveats para producción: la model card declara explícitamente que la reproducibilidad independiente, la compatibilidad de carga del adaptador, el rendimiento en benchmarks y la preparación para producción "permanecen sin verificar". El repositorio tiene 0 descargas y 0 likes, no declara pipeline y el código fuente en GitHub figura como `GAP` (`REPO_NAMED_NO_COMMIT`).
- Estado del borrador: la card indica `draft_state: HUB_PR_UNMERGED`, lo que sugiere que el contenido puede cambiar o no estar consolidado.
- Ausencia de pesos base: el repositorio no incluye los pesos del modelo base, por lo que no es utilizable de forma autónoma.
- Evidencia de entrenamiento y evaluación incompleta: `TRAIN`, `EVAL`, `SIGNED` y `HELD-OUT` figuran como `UNKNOWN`; los benchmarks estándar como `NOT_RUN`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/a11oy-v19-substrate
- Árbol de ficheros del adaptador (revisión fijada): https://huggingface.co/SZLHOLDINGS/a11oy-v19-substrate/tree/1425faa622a8a5b3d6ab43b69e59393d88171d04/final
- Configuración del adaptador: https://huggingface.co/SZLHOLDINGS/a11oy-v19-substrate/blob/1425faa622a8a5b3d6ab43b69e59393d88171d04/final/adapter_config.json
- Resumen de ejecución del productor: https://huggingface.co/SZLHOLDINGS/a11oy-v19-substrate/blob/1425faa622a8a5b3d6ab43b69e59393d88171d04/eval/gg-v1/summary.json
- Revisión histórica de la card (27 de noviembre): https://huggingface.co/SZLHOLDINGS/a11oy-v19-substrate/tree/1021651fad9dca00068f6d38e9a9f981cc30dbc0
- Receipt sin firmar: https://huggingface.co/SZLHOLDINGS/a11oy-v19-substrate/blob/1021651fad9dca00068f6d38e9a9f981cc30dbc0/RESURRECTION_RECEIPT.json
