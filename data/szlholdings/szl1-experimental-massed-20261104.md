# SZLHOLDINGS/szl1-experimental-massed-20261104

## Resumen
szl1-experimental-massed-20261104 (nombre de visualización propuesto «Ñawpa», familia Ñawpa, línea J) es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`. No es un modelo entrenado desde cero, sino un checkpoint de ajuste fino (PEFT/LoRA) pensado para generación de texto conversacional, con una huella de repo que el propio autor describe como 0.0 GB y un recuento de parámetros sin verificar.

El adaptador se publicó el 26 de noviembre de 2026 a partir de una cosecha de volumen de entrenamiento del «estate» de SZLHOLDINGS (ola w33, reanudación r16), y se actualizó el 21 de diciembre de 2026 con una auditoría de recibos. La model card no hace afirmaciones de calidad y remite a `model_receipt.json` para el estado medido del entrenamiento: 200 pasos sobre `SZLHOLDINGS/khipu-scholars-sft-v2` (`data/sft-v2-clean.jsonl`), con pérdida inicial 15,197 y final 6,064 (ratio 0,40), en una sola GPU.

Su relevancia práctica es limitada y muy acotada a propósitos de trazabilidad: es un artefacto de registro/proveniencia cuyo interés está en el recibo de entrenamiento, no en una mejora verificada frente al base Qwen2.5-3B-Instruct. Para cualquier evaluación real hay que cargarlo junto al modelo base de 4 bits y comprobar su comportamiento efectivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer Qwen2.5-3B-Instruct en cuantización 4 bits (bitsandbytes) |
| Parámetros totales | No disponible (el recuento de parámetros está sin verificar; el card advierte de no inferir tamaño a partir de él) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base, sin dato explícito en el card) |
| Tipos de cuantización | El base está en 4 bits (bnb-4bit); el adaptador LoRA se objetiva en safetensors. Otros tipos: no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | `qwen-research` (campo `license: other` con `license_name: qwen-research`) |
| Formato de pesos | safetensors + PEFT/LoRA (librería `peft`, pipeline `text-generation`) |

## Arquitectura y entrenamiento
El artefacto no define una arquitectura propia: es un adaptador LoRA que se aplica sobre `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, un Qwen2.5-3B-Instruct cuantizado a 4 bits. El card identifica el modelo base como un copia local del volumen de entrenamiento (no un ID de Hugging Face), aunque el campo YAML sí registra `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`.

El entrenamiento registrado en `model_receipt.json` (esquema `szl.train.receipt/v1`, estado `ok`) consistió en 200 pasos sobre el dataset `SZLHOLDINGS/khipu-scholars-sft-v2` (`data/sft-v2-clean.jsonl`), ejecutados en 1 GPU. La pérdida pasa de 15,197345733642578 a 6,06434326171875 (ratio 0,40). La card aclara que la etiqueta de relación (relation) es UNKNOWN, que la escala según el nombre del repo es UNKNOWN y que `publication_eligible` también es UNKNOWN. No se documentan datos de RLHF, DPO, decodificación especulativa, atención lineal ni otras innovaciones técnicas.

## Capacidades
- Generación de texto conversacional (pipeline `text-generation`, etiquetas `conversational`), condicionada por las capacidades heredadas del base Qwen2.5-3B-Instruct.
- Soporte de tool calling / function calling: no documentado en este adaptador (heredable del base, pero sin verificación en el card).
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).
- Capacidades especiales (modo de pensamiento, visión, audio): no documentadas; no hay etiquetas think en la información proporcionada.
- Trazabilidad: incluye recibo de entrenamiento (`model_receipt.json`) y etiqueta de auditoría `szl-audit:2026-12-21`, lo que permite verificar el estado medido del ajuste.

## Casos de uso
- Evaluación de adaptadores LoRA en investigación: cargar el adaptador sobre el base `unsloth/Qwen2.5-3B-Instruct-bnb-4bit` en un entorno PEFT para estudiar la dinámica de 200 pasos de SFT sobre un dataset de dominio («khipu-scholars»), con el recibo como referencia reproducible.
- Reproducción de experimentos de auditoría: el `model_receipt.json` (con sha256 y revisión `21805e26bc3e`) permite comparar pérdidas y pasos entre checkpoints del estate; útil para validar pipelines de entrenamiento, no para calidad downstream.
- Gestión de linaje de modelos (model registry): la combinación de etiquetas (`szl-kind:adapter`, `base_model`, `region:us`) facilita el indexado automático de adaptadores y la detección de dependencias al reconstruir el linaje del base.
- Bancos de pruebas de cuantización 4 bit: servir como ejemplo reproducible de adaptador sobre un base bnb-4bit para medir latencia, VRAM y deriva de calidad frente al base Instruct sin cuantizar en hardware consumer.
- Prototipado conversacional experimental: desplegar en entornos internos de prueba (con llama.cpp o vLLM según el soporte del base y del adaptador) para conversaciones de dominio académico/quechua-scholars, sin garantías de producción.
- Docencia y formación: usar el par base+adaptador como ejemplo didáctico de PEFT/LoRA, mostrando el efecto de un ajuste corto (200 pasos) y cómo se estructura un recibo de entrenamiento auditable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible. El card no publica tamaño de pesos (repo de 0.0 GB) y advierte contra inferir VRAM a partir del recuento de parámetros. El modelo base ya está en cuantización 4 bits (bnb-4bit), lo que reduce la huella frente a un Qwen2.5-3B-Instruct en FP16, pero no se cuantifica aquí.
- GPU recomendadas: no disponibles. Por el perfil del base (3B en 4 bits), cabría en GPU consumer (RTX 4090, RTX 3090, y previsiblemente RTX 4080/4070 Ti en configuraciones Standard), pero esto no está verificado en el card.
- Despliegue: la librería es `peft`, por lo que la carga estándar es PEFT sobre el base `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`. Otras opciones (vLLM, llama.cpp, Ollama, TGI) dependen del base y del formato final tras fusionar el adaptador; no documentadas para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| szl1-experimental-massed-20261104 (Ñawpa) | unsloth/Qwen2.5-3B-Instruct-bnb-4bit | Adaptador LoRA (PEFT) | No disponible (sin verificar) | No disponible | qwen-research | Hugging Face (`SZLHOLDINGS/...`), 55 descargas, 0 likes |
| Qwen2.5-3B-Instruct | — | Modelo instruct completo | ~3B (dato estándar del base) | No disponible en la información proporcionada | Qwen (variante research en el enlace citado) | Hugging Face |
| unsloth/Qwen2.5-3B-Instruct-bnb-4bit | Qwen2.5-3B-Instruct | Base cuantizado 4 bits | ~3B | No disponible | Heredada del base | Hugging Face |

La comparativa con alternativas de la misma tarea (otros adaptadores LoRA de SFT) no está disponible en la información proporcionada; no se inventan cifras de rendimiento ni de contexto.

## Limitaciones y advertencias
- Artefacto experimental: el card lo etiqueta como «experimental» y aclara que no hace afirmaciones de calidad; no debe asumirse mejora alguna frente al base Qwen2.5-3B-Instruct (bnb-4bit).
- Datos ausentes: idiomas, contexto, parámetros y benchmarks figuran como no disponibles; el propio card marca escala y `publication_eligible` como UNKNOWN.
- Licencia restrictiva: `qwen-research` (campo `license: other`). El uso comercial no está permitido por defecto y requiere revisar el enlace de licencia del base; cualquier despliegue productivo debe validar esto previamente.
- Dependencia del base: es un adaptador LoRA, no un modelo autónomo; requiere cargar el base `unsloth/Qwen2.5-3B-Instruct-bnb-4bit` en el entorno PEFT y respetar su revisión.
- Recuento de parámetros sin verificar: el card advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él; el repo reporta 0.0 GB, lo que en la práctica exige inspeccionar los ficheros reales.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; aplican los heredados del base Qwen2.5.
- Trazabilidad parcial: el recibo (`model_receipt.json`) reproduce el estado de entrenamiento (200 pasos, pérdida 15,2 → 6,06), pero no permite conclusiones de calidad ni de elegibilidad de publicación.

## Enlaces
- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl1-experimental-massed-20261104
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl1-experimental-massed-20261104/blob/21805e26bc3ee29677dc3abd4592ca3b036b3f83/model_receipt.json
- Modelo base (YAML): https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Licencia del base (enlace citado en el card): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento (referenciado en el recibo): https://huggingface.co/SZLHOLDINGS/khipu-scholars-sft-v2
