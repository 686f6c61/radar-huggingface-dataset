# ScAGI/affordable-frontier-architectures

## Resumen

`ScAGI/affordable-frontier-architectures` es un espejo en Hugging Face de un repositorio de investigación sobre arquitecturas de modelos de lenguaje de bajo coste. No es un modelo conversacional ni un modelo listo para producción: se trata de un conjunto de artefactos de investigación (checkpoints, código, protocolos y métricas) que documentan un experimento comparativo entre un Transformer no autorregresivo (NAT) de un solo paso y una referencia Mamba-1 bidireccional. El autor mantiene dos cuentas en Hugging Face (`ScAGI` y `MarxistLeninist`) y esta segunda actúa como espejo porque la cuota de almacenamiento pública de la primera está agotada.

El contenido principal es el experimento `nat_transformer_mamba_20261111`, una réplica exacta (byte a byte) de la release pública del repositorio GitHub, con 16 checkpoints pequeños en FP32. Los modelos son deliberadamente diminutos: 94.416 parámetros para el Transformer y 94.320 para la referencia Mamba. No son útiles para conversación, generación de texto ni ninguna tarea práctica de NLP; su valor es metodológico y reproducible.

La relevancia actual es acotada y de nicho: sirve a investigadores interesados en arquitecturas no autorregresivas, en la comparación NAT frente a SSM (Mamba) y en prácticas de auditoría y reproducción de experimentos. Incluye además un segundo directorio (`gallery_cpu120_20261110`) con un cribado histórico de 105 registros y seis checkpoints de aproximadamente 350.000 parámetros, así como un informe de verificación independiente que documenta limitaciones de portabilidad entre versiones de PyTorch y CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer no autorregresivo (NAT) de un solo paso; referencia bidireccional Mamba-1 |
| Parámetros totales | 94.416 (Transformer) / 94.320 (Mamba de referencia) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoints en FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el espejo no asigna licencia; ver `THIRD_PARTY_NOTICES.md`) |
| Formato de pesos | PyTorch state dict (no safetensors, pese al tag del repo) |

## Arquitectura y entrenamiento

El experimento principal compara un Transformer no autorregresivo de un solo paso (NAT) frente a una Mamba-1 bidireccional como referencia. Se trata de un piloto de 800 actualizaciones (updates) sobre modelos muy pequeños, con checkpoints en FP32. El repositorio incluye código, protocolos, métricas y auditorías, y cada archivo del directorio `experiments/nat_transformer_mamba_20261111/` es idéntico byte a byte al commit `1acf25d54bdcbf532ade1ff827b60b9a5583e138` del repositorio GitHub de origen. El manifiesto `FILE_MANIFEST.json` lista el SHA256 de cada archivo, incluidos los 16 checkpoints.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El segundo directorio (`gallery_cpu120_20261110`) contiene un cribado histórico de 105 registros con 146 archivos de resultados y seis checkpoints retenidos, descrito por el autor como un experimento adaptado de aproximadamente 350.000 parámetros y 120 segundos de CPU, no como un ganador de arquitectura a escala completa. El informe de reproducción documenta que ninguna de las seis recargas de checkpoint cumple la tolerancia de pérdida estricta original en una CPU o versión de PyTorch distintas, y preserva explícitamente esa limitación de portabilidad.

## Capacidades

- No es un modelo generativo utilizable: no hay evidencia de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documenta modo thinking, visión ni audio.
- La única capacidad verificable es la de servir como artefacto reproducible: cargar un state dict con `torch.load(path, weights_only=True, map_location="cpu")` y la clase `NAT` de `nat_compare_20261111/models.py`.
- Los checkpoints son "tiny research artifacts", en palabras del autor, no modelos conversacionales.

## Casos de uso

- Reproducción de experimentos de investigación: cargar los 16 checkpoints y ejecutar los protocolos incluidos para verificar las métricas del piloto NAT frente a Mamba-1.
- Estudio de arquitecturas no autorregresivas: analizar el código y los resultados del NAT de un solo paso para entender su comportamiento frente a una SSM bidireccional.
- Auditoría de reproducibilidad: usar `FILE_MANIFEST.json` y los SHA256 para verificar la integridad de los archivos y comparar con el commit de GitHub.
- Docencia sobre prácticas de release científico: el repositorio ejemplifica cómo publicar código, métricas, auditorías y checkpoints con trazabilidad byte a byte.
- Investigación sobre portabilidad de checkpoints: el informe de reproducción documenta cómo la tolerancia de pérdida se degrada al cambiar de CPU o versión de PyTorch, un caso de estudio útil para quienes diseñan pipelines de validación.
- Análisis del cribado ASI-Arch: el directorio `gallery_cpu120_20261110` permite examinar 105 registros históricos y seis checkpoints de aproximadamente 350.000 parámetros en un presupuesto de 120 segundos de CPU.
- Base para experimentos propios a pequeña escala: el código y los protocolos pueden adaptarse para pilotos de bajo coste, siempre que se respete la ausencia de licencia y se consulte `THIRD_PARTY_NOTICES.md`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye métricas y auditorías del piloto, pero no se proporcionan valores numéricos en la información accesible; deben consultarse `nat_compare_20261111/REPORT.md` y los archivos de resultados del repositorio de origen.

## Requisitos de hardware

- VRAM estimada para inferencia: insignificante; los modelos tienen menos de 100.000 parámetros en FP32 (menos de 1 MB por checkpoint).
- GPU recomendadas: no se requiere GPU; el entrenamiento y la evaluación del piloto se describen en CPU.
- Cabe en cualquier GPU consumer y en CPU convencional.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; la carga se hace con PyTorch (`torch.load`) y la clase `NAT` del repositorio.
- Latencia y throughput: no disponibles; el segundo experimento se describe con un presupuesto de 120 segundos de CPU, pero no se detallan métricas de rendimiento en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ScAGI/affordable-frontier-architectures` (NAT) | 94.416 | no disponible | NAT de un solo paso, investigación | no disponible | Hugging Face (espejo) y GitHub |
| `ScAGI/affordable-frontier-architectures` (Mamba-1 ref.) | 94.320 | no disponible | SSM bidireccional, referencia | no disponible | Hugging Face (espejo) y GitHub |
| Modelos conversacionales de propósito general | miles de millones | miles de tokens | Transformer autorregresivo | variable | Hugging Face |

No se dispone de modelos comparables de la misma categoría (pilotos de investigación de ~100.000 parámetros) en la información proporcionada; la comparación con modelos conversacionales no es significativa por diferencia de escala y finalidad.

## Limitaciones y advertencias

- No es un modelo utilizable en producción: son artefactos de investigación de menos de 100.000 parámetros, sin capacidad conversacional demostrada.
- Ausencia de licencia: el espejo no asigna licencia al código ni a los checkpoints; el uso comercial queda sin marco legal claro y requiere consultar `THIRD_PARTY_NOTICES.md` y el repositorio de origen.
- Limitación de portabilidad documentada: ninguna de las seis recargas del segundo experimento cumple la tolerancia de pérdida estricta original en una CPU o versión de PyTorch distintas.
- El tag `safetensors` del repositorio no se corresponde con el formato real de los pesos, que son state dicts de PyTorch.
- No hay información sobre sesgos, alucinación, idiomas ni contexto porque no se trata de un modelo de lenguaje entrenado para esas tareas.
- El cribado `gallery_cpu120_20261110` se describe explícitamente como un experimento adaptado, no como un ganador de arquitectura a escala completa.
- La cuenta `MarxistLeninist` tiene la cuota de almacenamiento agotada, lo que motivó el espejo; la fuente de verdad es el repositorio GitHub.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/ScAGI/affordable-frontier-architectures
- Hugging Face (cuenta principal, informes y resultados): https://huggingface.co/MarxistLeninist/affordable-frontier-architectures
- GitHub (fuente de verdad): https://github.com/Marxist-Leninist/affordable-frontier-architectures
- Commit de referencia: https://github.com/Marxist-Leninist/affordable-frontier-architectures/tree/1acf25d54bdcbf532ade1ff827b60b9a5583e138/experiments/nat_transformer_mamba_20261111
- Pull request de reparación: https://github.com/Marxist-Leninist/affordable-frontier-architectures/pull/1
- Estado del catálogo público: https://zqx.lat/asi-arch/catalog-status/
