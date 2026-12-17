# SZLHOLDINGS/A11OY-MINI

## Resumen

A11OY-MINI es un adaptador LoRA (PEFT) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a generación de texto. No se trata de un modelo completo con pesos propios en la raíz del repositorio, sino de un adaptador de rango 16 y alpha 32 aplicado a las proyecciones de atención q/k/v/o, entrenado con la librería peft 0.22.0. El repositorio incluye además dos ficheros GGUF de linaje no verificado: un modelo de lenguaje de 541.903.392 bytes identificado internamente como "Chaski Live Merge" (arquitectura Qwen3.5, ~773M parámetros) y un proyector de visión mmproj de 207.346.048 bytes identificado como "A11Oy_Mini_R2".

El entrenamiento declarado por el autor es muy reducido: 34 ejemplos (7 reservados para evaluación) durante 300 pasos el 28 de noviembre de 2026, ejecutado en una única NVIDIA RTX 4090 con torch 2.11 y CUDA 12.8. La única métrica de evaluación publicada es una pérdida en el conjunto reservado de 4.182 sobre 7 filas, frente a una pérdida final de entrenamiento de 0.045, lo que sugiere memorización del conjunto de entrenamiento.

La relevancia de esta ficha es principalmente documental y de advertencia: el propio autor marca el artefacto como "Research artifact. Not production-ready", con `publication_eligible: false`, sin benchmarks estándar ejecutados, sin recibos firmados y con una relación no verificada entre el adaptador y los GGUF incluidos. Es un ejemplo claro de artefacto de investigación con trazabilidad incompleta que conviene evaluar con cautela antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5; rango r=16, alpha=32, proyecciones q/k/v/o |
| Parametros totales | No disponible (el recuento del Hub está sin verificar; el GGUF incluido declara ~773M parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF incluido en el repo (dos ficheros: modelo de lenguaje y proyector de visión); no se documentan niveles de cuantización |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT en safetensors (carpeta `final/`); GGUF en `blobs/` |

## Arquitectura y entrenamiento

El artefacto entrenado es un adaptador LoRA de rango 16 y alpha 32 aplicado a las proyecciones de atención q/k/v/o del modelo base Qwen/Qwen3.5-0.8B, según `final/adapter_config.json`. La arquitectura subyacente es, por tanto, la del transformer Qwen3.5 en su variante de 0,8B parámetros. El repositorio no contiene pesos completos del modelo en la raíz, por lo que `AutoModelForCausalLM.from_pretrained` sobre el ID del repo no funciona; es necesario cargar el base y superponer el adaptador con `PeftModel.from_pretrained` indicando el subdirectorio `final/`.

Los datos de entrenamiento declarados son 34 filas con 7 reservadas para evaluación, 300 pasos, ejecutados el 28 de noviembre de 2026 en una NVIDIA RTX 4090 con torch 2.11 y CUDA 12.8. No se documenta composición del dataset, número de tokens, ni si hubo RLHF, DPO o alguna fase de alineamiento. Los logs de entrenamiento y evaluación (`train_log.txt`, `progress/`, `eval/gg-v1/`) están sin firmar. La pérdida final de entrenamiento es 0.045 y la de evaluación 4.182 sobre 7 filas, una brecha que apunta a memorización del conjunto de entrenamiento.

Junto al adaptador se incluyen dos GGUF cuyo linaje y relación con el adaptador son desconocidos según la propia model card: un modelo de lenguaje de 541.903.392 bytes con nombre interno "Chaski Live Merge" (arquitectura Qwen3.5, ~773M parámetros) y un proyector multimodal mmproj de 207.346.048 bytes con nombre interno "A11Oy_Mini_R2". No hay innovaciones técnicas documentadas (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen3.5-0.8B y modulada por el adaptador LoRA.
- Capacidad multimodal potencial: el repositorio incluye un proyector de visión (mmproj), aunque su relación con el adaptador y su funcionamiento no están verificados.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor desaconseja explícitamente su uso en decisiones autónomas o de alto riesgo.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo de razonamiento o etiquetas think: no documentado.

## Casos de uso

- Evaluación de adaptadores LoRA de bajo coste: el repositorio sirve como caso de estudio para analizar cómo se documenta (o no) un adaptador PEFT entrenado con 34 ejemplos, incluyendo la brecha entre pérdida de entrenamiento y de evaluación.
- Pruebas de carga de adaptadores con PEFT: útil para validar pipelines que cargan `PeftModel.from_pretrained` sobre un base Qwen3.5-0.8B con subcarpeta `final/`, verificando que el flujo de carga funciona antes de pasar a adaptadores en producción.
- Experimentos académicos sobre memorización: la diferencia entre pérdida de entrenamiento (0.045) y de evaluación (4.182) con solo 7 filas reservadas lo convierte en un ejemplo didáctico de sobreajuste extremo en adaptadores de bajo rango.
- Auditoría de trazabilidad de artefactos en el Hub: el repositorio documenta explícitamente estados de evidencia (licencia presente, base declarada por adapter_config, entrenamiento y evaluación sin firmar, benchmarks no ejecutados), lo que lo hace útil como plantilla de auditoría para revisar otros modelos.
- Exploración de GGUF con proyector de visión: los ficheros `blobs/sha256-06136ba3…` y `blobs/sha256-4855efe0…` permiten experimentar con carga de un modelo Qwen3.5 ~773M y un mmproj en llama.cpp, siempre asumiendo linaje no verificado.
- Referencia negativa en guías de publicación de modelos: sirve para ilustrar qué información debe faltar o estar marcada como no verificada para que un artefacto no se considere listo para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente `standard_benchmarks: NOT_RUN` y `STD BENCH: NOT_RUN`. La única métrica publicada es la pérdida en el conjunto reservado:

| Metrica | Valor |
|---|---|
| Pérdida final de entrenamiento | 0.045 |
| Pérdida en conjunto reservado (7 filas) | 4.182 |
| Filas de entrenamiento | 34 |
| Filas reservadas | 7 |
| Pasos | 300 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base declarado es Qwen3.5-0.8B, por lo que en fp16 rondaría ~1,6 GB de pesos más overhead de activaciones y KV cache; en cuantizaciones GGUF de 4 bits podría bajar de 1 GB, pero estos cálculos no están confirmados por el autor.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA RTX 4090; no hay datos de serving en GPU ni de aceleración en runtime (`RUNTIME_GPU: NOT_ACCELERATED`).
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas con 4 GB o más de VRAM si se usa el base en cuantización baja, aunque no está verificado.
- Opciones de despliegue: PEFT + transformers para el adaptador; llama.cpp u otros runtimes GGUF para los ficheros `blobs/` incluidos (linaje no verificado). No se documenta compatibilidad con vLLM, TGI, Ollama ni SGLang.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| A11OY-MINI (adaptador sobre Qwen3.5-0.8B) | Adaptador LoRA r=16; base ~0,8B | No disponible | Apache 2.0 | Hugging Face, 701 descargas | Artefacto de investigación, sin benchmarks, `production_ready: false` |
| Qwen/Qwen3.5-0.8B | ~0,8B | No disponible en esta ficha | Según el modelo base | Hugging Face | Modelo base declarado; capacidades reales del adaptador dependen de él |
| Adaptadores LoRA genéricos sobre modelos 0,5B-1B | Variable (r=8 a r=64) | Heredado del base | Variable | Hugging Face | Habitualmente acompañados de benchmarks y datasets documentados; este caso no los incluye |

No se dispone de datos de benchmarks para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor lo marca como "Research artifact. Not production-ready" con `publication_eligible: false`.
- Sobreajuste severo: pérdida de entrenamiento 0.045 frente a 4.182 en evaluación sobre 7 filas, señal clara de memorización del conjunto de entrenamiento.
- Evaluación insuficiente: solo 7 filas reservadas, sin benchmarks estándar, sin recibos firmados (`SIGNED: NONE`).
- Linaje no verificado de los GGUF: los ficheros "Chaski Live Merge" y "A11Oy_Mini_R2" tienen relación desconocida con el adaptador.
- Repositorio sin pesos completos en la raíz: `AutoModelForCausalLM.from_pretrained` sobre el ID del repo no funciona; hay que cargar el base y el adaptador por separado.
- Idioma: solo inglés declarado; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación: no evaluado; con un adaptador entrenado en 34 ejemplos, la fiabilidad en dominios abiertos es dudosa.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero el estado de investigación y la falta de evaluación desaconsejan su uso en producción.
- Sesgos conocidos: no documentados.
- Longitud de contexto: no documentada; depende del modelo base.
- Uso desaconsejado en decisiones autónomas o de alto riesgo, según la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/A11OY-MINI
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio GitHub citado en la model card: `a11oy` (sin commit enlazado; `GITHUB: GAP`)
