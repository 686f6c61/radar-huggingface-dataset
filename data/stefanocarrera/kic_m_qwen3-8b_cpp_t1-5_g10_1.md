# stefanocarrera/kic_M_Qwen3-8B_cpp_t1.5_g10_1

## Resumen

`stefanocarrera/kic_M_Qwen3-8B_cpp_t1.5_g10_1` es un ajuste fino (finetune) del modelo Qwen3-8B, desarrollado por el usuario stefanocarrera y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de la décima iteración de una cadena de ajustes sucesivos sobre el mismo linaje (`g9_1` como modelo base inmediato), lo que sugiere un proceso de entrenamiento incremental o experimental más que un modelo de propósito general con documentación exhaustiva.

El modelo conserva la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parámetros totales según los pesos en safetensors, y está orientado a generación de texto en inglés. El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, según indica la model card, lo que apunta a un fine-tuning eficiente en memoria.

La relevancia de esta ficha es limitada: la información publicada por el autor es mínima (no hay detalles sobre dataset, hiperparámetros, benchmarks ni evaluación), por lo que la mayoría de apartados técnicos se marcan como "no disponible". Es un modelo útil para quien quiera reproducir o continuar el linaje de ajustes, pero no para producción sin evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso heredado de Qwen3-8B, sin modificaciones arquitectónicas documentadas por el autor. El fine-tuning se realizó con Unsloth y TRL, herramientas habitualmente empleadas para LoRA/QLoRA de bajo coste, aunque la model card no especifica si se fusionaron los adaptadores ni qué método exacto se usó. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o SFT.

La única innovación técnica mencionada es el uso de Unsloth para acelerar el entrenamiento (el autor afirma "2x faster"), un detalle de eficiencia de entrenamiento más que de arquitectura. No hay información sobre decodificación especulativa, atención lineal ni otras variantes.

## Capacidades

- Generación de texto en inglés, heredada de las capacidades base de Qwen3-8B.
- Razonamiento y código: presumiblemente conservadas del modelo base, pero no verificadas ni documentadas por el autor.
- Tool calling / function calling: no documentado; no se puede confirmar.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: la model card declara únicamente inglés.
- Capacidades especiales (thinking mode, visión, audio): no documentadas; Qwen3-8B base soporta modo "thinking", pero no se confirma que este finetune lo preserve.

## Casos de uso

- Experimentación con linajes de fine-tuning: útil para investigadores que quieran reproducir o continuar la cadena de ajustes `g9_1` → `g10_1` y comparar el efecto de cada iteración.
- Generación de texto en inglés en prototipos: adecuado para pruebas de concepto donde no se requiera evaluación formal, dado que hereda la base Qwen3-8B.
- Base para nuevos fine-tunes: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para ajustes posteriores con Unsloth/TRL.
- Evaluación comparativa de checkpoints: útil para medir deriva (drift) entre iteraciones de un mismo linaje en tareas de generación.
- Docencia y formación: ejemplo práctico de fine-tuning eficiente con Unsloth sobre un modelo de 8B.
- Investigación sobre sobreajuste en cadenas de finetune: la sucesión de iteraciones permite estudiar degradación acumulada, aunque sin benchmarks publicados la validación queda en manos del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~16,4 GB solo para pesos, más overhead de activaciones y KV cache (típicamente 18-22 GB según contexto).
- VRAM en cuantización 8-bit: ~8-9 GB; en 4-bit: ~5-6 GB (estimaciones estándar para 8B, no verificadas para este checkpoint).
- GPU recomendadas: A100 40GB, H100, L40S para FP16 con contexto largo; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en FP16 con contexto limitado, o en GPUs de 8-12 GB con cuantización 4-bit.
- Opciones de despliegue: transformers, TGI (tag `text-generation-inference`), vLLM; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kic_M_Qwen3-8B_cpp_t1.5_g10_1 | 8,19B | no disponible | apache-2.0 | Hugging Face (353 descargas) |
| Qwen3-8B (base oficial) | ~8B | 32K (según Qwen3) | apache-2.0 | Hugging Face, ampliamente evaluado |
| Llama 3.1 8B | 8,03B | 128K | Llama 3.1 Community License | Hugging Face |
| Mistral 7B v0.3 | 7,25B | 32K | Apache 2.0 | Hugging Face |

La comparativa de rendimiento no está disponible para este checkpoint; los modelos alternativos cuentan con benchmarks públicos, pero este finetune no.

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay benchmarks, ni evaluación de calidad, ni comparación con el modelo base; el rendimiento real es desconocido.
- Riesgo de degradación por finetune encadenado: al ser la décima iteración sobre el mismo linaje, puede haber acumulado sobreajuste o pérdida de capacidades (catastrophic forgetting).
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Alucinación: sin datos de entrenamiento ni evaluación, el riesgo de alucinación no puede acotarse.
- Sesgos: no documentados; hereda los del modelo base Qwen3-8B y los del dataset de finetune (desconocido).
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluación hace desaconsejable su uso en producción sin validación propia.
- Contexto: no se especifica la longitud de contexto soportada; asumir la de Qwen3-8B sin confirmación es arriesgado.
- Model card mínima: sin información sobre hiperparámetros, dataset ni método de fusión de adaptadores.

## Enlaces

- Hugging Face: https://huggingface.co/stefanocarrera/kic_M_Qwen3-8B_cpp_t1.5_g10_1
- Modelo base inmediato: https://huggingface.co/stefanocarrera/kic_M_Qwen3-8B_cpp_t1.5_g9_1
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
