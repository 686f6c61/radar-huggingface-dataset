# SZLHOLDINGS/WILLAY

## Resumen

WILLAY es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Se distribuye como repositorio PEFT en Hugging Face con licencia Apache 2.0 y está orientado a generación de texto. El nombre "Willay" proviene del quechua (informar, anunciar, relatar) y se usa únicamente como etiqueta de presentación dentro de un registro interno de nombres del autor; el identificador real del repositorio es SZLHOLDINGS/WILLAY. El modelo pertenece a la familia que el autor denomina "Willay · línea D".

El artefacto es un adaptador, no un modelo completo: los pesos publicados corresponden a un ajuste LoRA que debe cargarse junto al modelo base Qwen2.5-0.5B-Instruct para funcionar. El recuento de parámetros reportado en safetensors (494.032.768) coincide prácticamente con el tamaño del modelo base de 0,5 mil millones de parámetros, lo que sugiere que el adaptador se empaqueta junto a los pesos del base o que el recuento refleja el conjunto combinado. No hay información pública sobre el proceso de entrenamiento, los datos utilizados ni evaluaciones realizadas.

La relevancia de esta ficha es limitada desde el punto de vista técnico: la model card del autor declara explícitamente que no se han ejecutado benchmarks estándar (MMLU-Pro, GSM8K, IFEval, BBH, ARC-C, TruthfulQA, SimpleQA, AbstentionBench figuran como NOT RUN), que no existe recibo de evaluación y que el estado del repositorio es un borrador no fusionado (HUB_PR_UNMERGED). Cualquier evaluación de capacidades debe hacerse empíricamente por el usuario antes de considerarlo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Qwen2.5-0.5B-Instruct); adaptador LoRA sobre el base |
| Parametros totales | 494.032.768 (según safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información del adaptador; el base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens, pero el adaptador no declara configuración propia |
| Tipos de cuantizacion | no disponible (el repo publica adaptador PEFT; no se listan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el base Qwen2.5 soporta multilingüe, pero no se especifica para este adaptador) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parámetros. La arquitectura subyacente, por tanto, es la del base: atención multi-cabeza con RoPE, normalización RMSNorm y FFN con activación SwiGLU, propia de la familia Qwen2.5. El adaptador añade matrices de bajo rango sobre las proyecciones del base, pero la model card no especifica el rango, los módulos objetivo ni la configuración exacta del LoRA.

No hay información pública sobre el entrenamiento: la model card marca TRAIN como UNKNOWN y no documenta número de tokens, composición del dataset, uso de RLHF/DPO ni ninguna innovación técnica. Tampoco se indica si el adaptador fue entrenado para una tarea concreta (instrucciones, dominio específico, idioma) o si es un ajuste general. El repositorio incluye dos ficheros de recibo (RESURRECTION_RECEIPT.json y model_receipt.json) sin firma, con hashes sha256 publicados, pero sin contenido verificable en la información disponible.

## Capacidades

- Generación de texto: capacidades heredadas del base Qwen2.5-0.5B-Instruct, sujetas a la modificación introducida por el adaptador LoRA.
- Razonamiento y matemáticas: no verificadas para este adaptador; el base de 0,5B tiene capacidad limitada en tareas de razonamiento multi-paso.
- Generación de código: no verificada para este adaptador; el base soporta código a nivel básico.
- Tool calling / function calling: no declarado en la model card; el base Qwen2.5-Instruct soporta formato de tool calling, pero no se confirma que el adaptador lo preserve.
- Agentes y razonamiento multi-paso: no declarado ni evaluado.
- Capacidades multilingües: no declaradas para el adaptador.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Experimentación con adaptadores LoRA: el caso de uso más realista es cargar el adaptador sobre Qwen2.5-0.5B-Instruct con PEFT y evaluar empíricamente qué modificación introduce respecto al base, dado que no hay documentación de su propósito.
- Pruebas de integración de pipelines PEFT: sirve para validar el flujo de carga (`PeftModel.from_pretrained`) en entornos de desarrollo antes de desplegar adaptadores en producción.
- Generación de texto de bajo coste en CPU o GPU modesta: al partir de un base de 0,5B, puede ejecutarse en hardware muy limitado para tareas de generación corta, siempre que el adaptador no degrade la calidad del base.
- Prototipado rápido de asistentes conversacionales: con contexto corto y expectativas ajustadas, puede usarse para demos internas de chat multi-turno, verificando antes que el adaptador no rompe el formato de conversación del base.
- Investigación sobre evaluación de adaptadores: útil como caso de estudio de repositorios sin benchmarks ni recibos de evaluación, para practicar metodologías de auditoría de modelos.
- Filtrado o clasificación de texto simple: tareas de etiquetado o extracción de información en dominios acotados, previa validación empírica de que el adaptador aporta valor sobre el base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explícitamente NOT RUN para MMLU-Pro, GPQA-Diamond, GSM8K, MATH-500, IFEval, BBH, ARC-C, TruthfulQA, SimpleQA y AbstentionBench, sin intervalos de confianza ni procedencia de recibo.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 0,5B en fp16 requiere aproximadamente 1 GB de VRAM; en fp32, unos 2 GB. El adaptador LoRA añade una sobrecarga mínima (decenas de MB). Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para inferencia lenta.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 2 GB o más de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers + PEFT (flujo documentado en la model card); llama.cpp/Ollama requerirían conversión previa del adaptador a GGUF, no documentada; vLLM y TGI soportan LoRA, pero no hay configuración publicada para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZLHOLDINGS/WILLAY | 494 M (adaptador sobre 0,5B) | no disponible | NOT RUN | apache-2.0 | Hugging Face (borrador no fusionado) |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5 B | 32.768 tokens | publicados por Qwen | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | publicados por Qwen | apache-2.0 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1,2 B | 128.000 tokens | publicados por Meta | Llama 3.2 Community License | Hugging Face |

La comparación directa es difícil porque WILLAY no publica benchmarks ni declara contexto propio; su base Qwen2.5-0.5B-Instruct es la referencia natural, y cualquier diferencia de calidad introducida por el adaptador es desconocida.

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay benchmarks estándar ejecutados ni recibo de evaluación; el rendimiento real es desconocido.
- Sin documentación de entrenamiento: se desconoce qué datos se usaron, para qué tarea se ajustó y si introduce sesgos específicos.
- Riesgo de alucinación: heredado del base de 0,5B, que es propenso a errores factuales; el adaptador no documenta mitigaciones.
- Contexto e idiomas no declarados: no se puede asumir el contexto de 32.768 tokens del base ni el multilingüismo sin verificación empírica.
- Estado del repositorio: la model card indica HUB_PR_UNMERGED y visibilidad privada en la lectura en vivo, lo que sugiere que el artefacto puede cambiar o desaparecer.
- Recibos sin firma: los ficheros de recibo no están firmados y no hay verificación criptográfica de los pesos.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5 conviene revisar también las condiciones del base.
- Escala: con 0,5B de parámetros, no es adecuado para tareas que requieran razonamiento complejo, código avanzado o contextos muy largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/WILLAY
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Recibo de resurrección (sin firma): https://huggingface.co/SZLHOLDINGS/WILLAY/blob/805e7ea48f50494ce9e66cbe067361f018e52389/RESURRECTION_RECEIPT.json
- Recibo del modelo (sin firma): https://huggingface.co/SZLHOLDINGS/WILLAY/blob/805e7ea48f50494ce9e66cbe067361f018e52389/model_receipt.json
- Repositorio GitHub referenciado (sin commit vinculado): szl-holdings/szl-forge (REPO_NAMED_NO_COMMIT; no se dispone de URL verificada)
