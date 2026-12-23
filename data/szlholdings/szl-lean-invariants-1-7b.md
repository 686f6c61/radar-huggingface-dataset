# SZLHOLDINGS/SZL-Lean-Invariants-1.7B

## Resumen
SZL-Lean-Invariants-1.7B (nombre de visualización "Sut'i Lean-Invariants-1.7B") es un adaptador QLoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B. No es un modelo completo, sino un conjunto de pesos LoRA (librería `peft`, formato safetensors) que se aplica sobre el checkpoint de 1.7B de la familia Qwen3 para especializarlo en una tarea concreta: invariantes Lean, según indica el propio nombre del repositorio y el dataset de ajuste supervisado `SZLHOLDINGS/lean-invariants-sft-v1`.

El adaptador se entrenó con QLoRA y rsLoRA (rango 8 según la etiqueta `class-QLoRA_r8_rsLoRA`) sobre 304 filas del dataset citado, durante 120 pasos y 3.16 épocas, con una pérdida de entrenamiento de 1.6904 en 160.82 segundos sobre una NVIDIA RTX A6000. La model card incluye recibos de entrenamiento y evaluación auditados (`training_receipt.json`, `evaluations/estate-battery-6probe.json`), con un resultado declarado de 3/6 en una batería de seis sondas.

Su relevancia es limitada y muy específica: se trata de un experimento de ajuste fino de bajo coste (apenas unos minutos de GPU) para un dominio técnico estrecho, con licencia Apache 2.0 heredada y trazabilidad de artefactos. No es un modelo de propósito general ni compite con modelos frontera; su interés reside en el caso de uso especializado y en la metodología reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA + rsLoRA) sobre transformer Qwen3 de 1.7B |
| Parametros totales | No disponible (adaptador; el modelo base Qwen3-1.7B tiene 1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha (heredada del base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible (entrenado en QLoRA; pesos del adaptador en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento
El artefacto es un adaptador PEFT de tipo LoRA con configuración rsLoRA y rango 8, entrenado en modo QLoRA sobre el modelo base Qwen/Qwen3-1.7B. El modelo base es un transformer denso de la familia Qwen3 con 1.7B de parámetros; la ficha no detalla la arquitectura interna del base ni su ventana de contexto efectiva.

El entrenamiento se realizó sobre el dataset `SZLHOLDINGS/lean-invariants-sft-v1` (304 filas), con 120 pasos, 3.16 épocas y una pérdida final de 1.6904, en 160.82 segundos sobre una NVIDIA RTX A6000 (49.140 MiB de VRAM, driver 595.91.07). No se documenta el uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT. Los recibos `training_receipt.json` y `training_receipt.unsloth.json` indican que el entrenamiento se ejecutó con Unsloth. La ficha incluye un manifiesto holográfico (`holo-manifest-v1-1.json`) y una cadena de recibos con firmas, orientada a la auditoría de artefactos.

## Capacidades
- Generación de texto conversacional en el dominio de invariantes Lean, heredando la capacidad general del base Qwen3-1.7B.
- Ajuste específico para tareas de tipo Lean/invariantes según el dataset de SFT; el alcance exacto de la especialización no está detallado en la ficha.
- Capacidad multilingüe: no disponible (los idiomas no están declarados).
- Soporte de tool calling / function calling: no documentado en la ficha.
- Soporte de agentes y razonamiento multi-paso: no documentado en la ficha.
- Modo de razonamiento (etiquetas think): no documentado en la ficha.
- Visión, audio u otras modalidades: no disponibles (pipeline `text-generation`).

## Casos de uso
- Asistencia en demostraciones de Lean: el adaptador puede emplearse para generar borradores de invariantes o pasos de prueba en un entorno Lean, aprovechando el ajuste SFT sobre el dataset de invariantes; requiere validación posterior con el comprobador de Lean.
- Prototipado de asistentes matemáticos especializados: integrado sobre Qwen3-1.7B, sirve para experimentar con respuestas guiadas en un dominio acotado antes de escalar a modelos mayores.
- Evaluación de metodologías QLoRA/rsLoRA: el repositorio incluye recibos de entrenamiento y evaluación reproducibles, por lo que es útil como referencia para comparar configuraciones de ajuste fino de bajo coste.
- Investigación en trazabilidad de artefactos: la cadena de recibos firmados y el manifiesto holográfico permiten estudiar prácticas de auditoría de modelos y adaptadores.
- Educación y divulgación: un adaptador pequeño sobre un base de 1.7B cabe en GPUs de consumo y permite demostrar ajuste fino especializado en un aula o laboratorio.
- Generación de borradores en pipelines de verificación formal: como primer paso de un flujo donde un comprobador (Lean) valida las salidas, el adaptador puede reducir el coste de generación inicial de candidatos.

## Benchmarks y rendimiento
La única métrica publicada en la información disponible es la batería de seis sondas `evaluations/estate-battery-6probe.json`, con resultado 3/6 (3 aciertos de 6) sobre el dataset `SZLHOLDINGS/lean-invariants-sft-v1` y GPU NVIDIA RTX A6000. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Evaluación | Resultado | Notas |
|---|---|---|
| estate-battery-6probe | 3/6 | Medido en RTX A6000; estado MEASURED |
| Pérdida de entrenamiento | 1.6904 | 120 pasos, 3.16 épocas, 304 filas |

## Requisitos de hardware
- VRAM estimada para inferencia: el adaptador es mínimo (repo de 0.0 GB); el coste real lo determina el modelo base Qwen3-1.7B, que en FP16 ocupa aproximadamente 3.4 GB y en cuantización de 4 bits alrededor de 1 GB, más overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el base en FP16; el entrenamiento documentado usó una NVIDIA RTX A6000 (49.140 MiB), aunque por el tamaño del adaptador y del base es viable en GPUs de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 (8-12 GB) y superiores; no hay datos específicos publicados.
- Opciones de despliegue: PEFT sobre el base con Transformers; el base Qwen3-1.7B es compatible con vLLM, llama.cpp, Ollama y TGI, aunque la carga del adaptador LoRA depende del soporte de cada runtime (no documentado en la ficha).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Lean-Invariants-1.7B | Adaptador sobre 1.7B | No disponible | 3/6 en batería propia | Apache 2.0 | Hugging Face (171 descargas) |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible en la ficha | No disponible | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de dominio similares | Variable | Heredado del base | No disponible | Variable | Hugging Face |

No se dispone de datos comparativos de benchmarks frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Es un adaptador, no un modelo autónomo: requiere cargar Qwen/Qwen3-1.7B y aplicar los pesos PEFT; no funciona de forma aislada.
- El conjunto de entrenamiento es muy pequeño (304 filas, 120 pasos), lo que limita la generalización y aumenta el riesgo de sobreajuste al dominio de invariantes Lean.
- El resultado de 3/6 en la batería de seis sondas indica un rendimiento moderado incluso en la evaluación propia del autor.
- Riesgo de alucinación: como todo modelo generativo de 1.7B, puede producir pasos de prueba o invariantes incorrectos; cualquier salida debe validarse con Lean.
- Sesgos conocidos: no documentados; al heredar el base Qwen3-1.7B, arrastra los sesgos de sus datos de entrenamiento.
- Idiomas soportados no declarados; no se garantiza un comportamiento multilingüe específico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-1.7B y del dataset de SFT.
- La ficha contiene etiquetas y artefactos de auditoría propios del autor (`szl-audit`, manifiestos holográficos) que no constituyen una validación independiente.
- No hay documentación sobre tool calling, agentes ni modo de razonamiento; no debe asumirse su disponibilidad en producción.

## Enlaces
- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Lean-Invariants-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de SFT: https://huggingface.co/datasets/SZLHOLDINGS/lean-invariants-sft-v1
- Organización: https://huggingface.co/SZLHOLDINGS
- GitHub de la organización: https://github.com/szl-holdings
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Lean-Invariants-1.7B/blob/16d25e0d2eb6d555272c38dafaef0d2f1fb9e138/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Lean-Invariants-1.7B/blob/16d25e0d2eb6d555272c38dafaef0d2f1fb9e138/training_receipt.json
