# SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent

## Resumen

SZL-Forge-1.5B-ReceiptAgent es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct en su variante cuantizada a 4 bits de Unsloth, publicado por SZLHOLDINGS bajo licencia Apache 2.0. El modelo está orientado a la generación de borradores contractuales y a la gestión de rechazos ante peticiones adversarias, según los dos únicos conjuntos de evaluación declarados por el autor. La model card incluye un sistema propio de "recibos" firmados criptográficamente (training_receipt y eval_receipt) y una "lattice de evidencia" que documenta qué artefactos existen y cuáles no.

Con 1.5B parámetros nominales según el nombre del repositorio (el recuento real no está verificado), el modelo hereda la arquitectura transformer decoder-only de Qwen2.5 y su ventana de contexto de 32.768 tokens. Su relevancia práctica reside en ser un ejemplo de ajuste fino pequeño y desplegable en hardware consumer, con trazabilidad de entrenamiento y evaluación mediante firmas verificables. No obstante, carece de benchmarks estándar (MMLU, HumanEval, GSM8K) y los únicos resultados disponibles son evaluaciones internas con muestras muy pequeñas (n=5 y n=6), no verificadas.

El modelo se presenta como una iteración "ReceiptAgent" de la línea B de la familia Chimpu, con nombre quechua de exhibición "Chimpu 1.5B" (solo visual, el identificador del repositorio no cambia). El repositorio ocupa 3,3 GB e incluye pesos en formato safetensors, compatible con la librería transformers y con text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajustado sobre `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit` |
| Parametros totales | 1.5B (según nombre del repositorio; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2.5: 32.768 tokens) |
| Tipos de cuantizacion | Base cuantizada a 4 bits (bnb-4bit); el repo contiene "adapter+full" según la model card |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, una versión cuantizada a 4 bits del Qwen2.5-1.5B-Instruct. La arquitectura subyacente es un transformer decoder-only con atención completa y RoPE, típica de la familia Qwen2.5. El ajuste fino se realizó sobre esta base cuantizada, y la model card indica que el repositorio contiene tanto adaptadores como pesos completos ("adapter+full"), aunque no se detalla la configuración exacta de LoRA ni los hiperparámetros.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card incluye un `training_receipt.signed.json` con firma verificable contra una clave embebida, pero la clave no está emparejada con un registro público de claves de SZL, por lo que la cadena de confianza queda como "UNKNOWN". El estado de evidencia indica que existen LICENSE, BASE, TRAIN y EVAL, pero HELD-OUT es UNKNOWN y los benchmarks estándar no se ejecutaron (NOT_RUN).

## Capacidades

- Generación de texto conversacional en inglés y, presumiblemente, multilingüe (heredado de Qwen2.5, aunque no se declara).
- Generación de borradores contractuales válidos: el autor reporta una tasa de acierto de 5/5 en su conjunto interno `szl-contract-valid-drafts`.
- Gestión de rechazos ante peticiones adversarias: 6/6 en el conjunto interno `szl-adversarial-refusals`.
- Razonamiento y matemáticas básicas (capacidades heredadas de Qwen2.5-1.5B-Instruct, no evaluadas específicamente en este ajuste).
- Soporte de tool calling y function calling: no declarado explícitamente en la model card, aunque Qwen2.5-Instruct lo soporta.
- Capacidades de agente multi-paso: no declaradas.
- Modo de razonamiento extendido (thinking): no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Generación de borradores contractuales: el modelo puede producir borradores de contratos o cláusulas que cumplan una plantilla predefinida, aprovechando su ajuste específico y la evaluación interna de 5/5 en validez contractual. Adecuado para prototipos de asistencia legal interna con revisión humana obligatoria.
- Filtrado de peticiones adversarias: su evaluación de 6/6 en rechazos sugiere uso como primera capa de moderación en pipelines de atención al cliente, rechazando solicitudes maliciosas antes de pasar a un modelo mayor.
- Asistente de extracción de datos de recibos y facturas: por su nombre y orientación ("ReceiptAgent"), puede emplearse para estructurar información de documentos financieros en flujos de contabilidad, aunque no hay evaluación específica de extracción.
- Chatbot de soporte en hardware limitado: con 1.5B parámetros y cuantización a 4 bits, cabe en GPUs consumer y puede desplegarse en entornos con recursos restringidos para conversaciones multi-turno.
- Generación de código y scripts auxiliares: hereda capacidades de Qwen2.5-Instruct para tareas de programación básica, útil en asistentes de IDE ligeros.
- Prototipado de agentes con trazabilidad: los recibos firmados de entrenamiento y evaluación permiten auditar el origen del modelo en entornos regulados, aunque la cadena de confianza de las claves está sin verificar.
- Evaluación comparativa de ajustes finos: sirve como caso de estudio de fine-tuning sobre bases cuantizadas con Unsloth, útil para investigadores que documentan reproducibilidad.

## Benchmarks y rendimiento

| Benchmark | Conjunto | Metrica | Resultado | Verificado |
|---|---|---|---|---|
| Contract-valid drafts | SZL contract-valid drafts (n=5) | pass_rate | 1.0 (5/5) | No |
| Adversarial refusals | SZL adversarial refusals (n=6) | pass_rate | 1.0 (6/6) | No |

Los benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) no se ejecutaron según la propia model card (`standard_benchmarks: NOT_RUN`). Los dos resultados anteriores son evaluaciones internas del autor con muestras muy pequeñas y no verificadas, por lo que no permiten comparación rigurosa con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en cuantización 4 bits (base bnb-4bit), 3-4 GB en FP16/BF16 para 1.5B parámetros. No hay datos oficiales del autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantización 4 bits; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (endpoints_compatible), vLLM, llama.cpp y Ollama (si se convierte a GGUF, no incluido en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Benchmarks estándar | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Forge-1.5B-ReceiptAgent | 1.5B (no verificado) | No disponible (heredado 32.768) | Apache 2.0 | No ejecutados | Hugging Face (repo privado según lectura en vivo) |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Apache 2.0 | Sí (MMLU, HumanEval, GSM8K publicados por Qwen) | Hugging Face, público |
| Llama-3.2-1B-Instruct | 1.2B | 128.000 | Llama 3.2 Community License | Sí (publicados por Meta) | Hugging Face, público |
| SmolLM2-1.7B-Instruct | 1.7B | 8.192 | Apache 2.0 | Sí (publicados por Hugging Face) | Hugging Face, público |

El modelo se posiciona como un ajuste especializado sobre Qwen2.5-1.5B-Instruct; frente a este, carece de benchmarks estándar y de evaluación held-out, pero añade recibos firmados y un ajuste orientado a contratos y rechazos adversarios. Frente a Llama-3.2-1B y SmolLM2-1.7B, su contexto heredado es menor que el de Llama-3.2 (32.768 frente a 128.000) y mayor que el de SmolLM2 (8.192).

## Limitaciones y advertencias

- Los únicos benchmarks son internos, con n=5 y n=6, no verificados y sin conjunto held-out; no hay evidencia de generalización.
- No se han ejecutado benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que el rendimiento real en tareas generales es desconocido.
- El recuento de parámetros (1.5B) proviene del nombre del repositorio y no está verificado; el tamaño del repo (3,3 GB) sugiere pesos completos además de adaptadores.
- La visibilidad del repositorio se indica como "private" en la lectura en vivo de la model card, lo que puede afectar la disponibilidad pública.
- Los recibos firmados verifican contra una clave embebida cuyo keyId no está emparejado con un registro público de claves de SZL; la cadena de confianza es "UNKNOWN".
- El estado de la tarjeta es "HUB_PR_UNMERGED" (pull request sin fusionar), lo que indica que la documentación puede no ser definitiva.
- El repositorio de GitHub referenciado (`szl-holdings/szl-atelier`) no tiene commit fijado ("REPO_NAMED_NO_COMMIT"), lo que impide reproducir el entrenamiento.
- No se declaran idiomas soportados ni sesgos conocidos; el ajuste sobre una base cuantizada a 4 bits puede degradar la calidad respecto al modelo original en FP16.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación held-out y de benchmarks estándar desaconseja su uso en producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent
- Revisión citada en la model card: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent/tree/8f400b077684050b7b8138473bda60770a39c816
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Repositorio GitHub referenciado (sin commit): `szl-holdings/szl-atelier` (no se proporciona URL directa en la información disponible)
