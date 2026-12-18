# RaspizdAI/goose-v1-mini

## Resumen

`goose-v1-mini` es un modelo de lenguaje causal de tipo decoder-only desarrollado por RaspizdAI, entrenado íntegramente desde cero (tokenizador, preentrenamiento y SFT en un único pipeline). Con 18,88 millones de parámetros totales (12,59 millones sin contar los embeddings), es un modelo conversacional en inglés de escala minúscula, pensado para validar stacks completos de entrenamiento de LLM en un tiempo de ejecución de pocas horas.

La arquitectura sigue el esquema `LlamaForCausalLM` con 8 capas, atención GQA de 6 cabezas de consulta y 2 de clave/valor, `head_dim` de 64, SwiGLU y RMSNorm. Emplea un vocabulario BPE personalizado de 16.384 tokens entrenado sobre el propio corpus de preentrenamiento, y una longitud de contexto máxima de 2048 tokens.

Su relevancia radica en su carácter didáctico y de bajo coste: cabe en 38 MB en BF16 y se ejecuta en CPU, lo que lo convierte en una referencia útil para experimentación con tokenizadores, optimizadores (Muon + AdamW) y despliegues locales en hardware muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM` decoder-only (8 capas, GQA 6 Q / 2 KV, head_dim 64, SwiGLU, RMSNorm) |
| Parametros totales | 18,88 M (12,59 M sin embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | BF16 en `.safetensors`; no se publica GGUF ni otras cuantizaciones |
| Idiomas soportados | Ingles |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `.safetensors` (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer causal estándar de 8 capas con atención por grupos de consulta (GQA): 6 cabezas de consulta y 2 de clave/valor, con `head_dim` de 64. Usa SwiGLU en las capas feed-forward y RMSNorm como normalización. El tokenizador es un BPE a nivel de byte con 16.384 tokens, entrenado sobre el corpus de preentrenamiento, con tokens especiales `<|endoftext|>` (eos/bos), `<|pad|>`, `<|system|>`, `<|user|>` y `<|assistant|>`.

El preentrenamiento se realizó sobre `HuggingFaceFW/fineweb-edu` (muestra `sample/10BT`) con 3.500 millones de tokens, secuencia de 1024 tokens y una cola de contexto largo de 2048. El batch efectivo fue de 64 × 8 × 1024 = 524.288 tokens por paso. Se empleó Muon en todas las matrices de pesos y AdamW en embeddings y normalizaciones, con 300 pasos de warmup y decaimiento coseno, autocast en BF16 y `torch.compile`. El ajuste supervisado (SFT) se hizo sobre `HuggingFaceTB/smoltalk` durante 3 épocas con pérdida solo en los tramos del asistente (completion-only loss), secuencia de 1024 y el mismo esquema de optimizadores.

Las pérdidas de validación reportadas por el autor son 4,4567 (perplejidad 86,2) tras el preentrenamiento y 2,8971 (perplejidad 18,1) tras el SFT.

## Capacidades

- Generación de texto y continuación en inglés.
- Conversación breve y directa en formato chat (soporte limitado de multi-turno).
- Seguimiento de instrucciones sencillas y preguntas y respuestas simples.
- Imitación de estilo y continuación de texto similar a los datos de SFT.
- Plantilla de chat incluida (`chat_template.jinja`, estilo Zephyr) y `apply_chat_template` operativo.
- Sin soporte de persona, memoria persistente, tool calling, agentes, razonamiento multi-paso, matemáticas complejas, código ni visión.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Experimentación local con tokenizadores y optimizadores: el modelo permite reproducir un pipeline completo de entrenamiento (BPE, Muon + AdamW, SFT) en pocas horas y en hardware modesto, útil como banco de pruebas para investigar hiperparámetros.
- Chat de demostración en dispositivos de bajos recursos: con 38 MB en BF16 y ~150 MB de RAM/VRAM, puede ejecutarse en una Raspberry Pi, un portátil o una GPU integrada para prototipos de interfaz conversacional.
- Evaluación comparativa de baselines minúsculos: sirve como referencia inferior en estudios de escalado o ablaciones de arquitectura (GQA frente a MHA, SwiGLU, RMSNorm) frente a modelos mayores.
- Docencia y formación: permite mostrar de extremo a extremo cómo se entrena un LLM real (preentrenamiento sobre fineweb-edu, SFT sobre smoltalk, plantilla de chat) sin infraestructura de clúster.
- Pruebas de integración de despliegue: útil para validar pipelines de `transformers`, `text-generation-inference` o endpoints compatibles con un modelo de 19 M de parámetros antes de pasar a modelos mayores.
- Generación de continuaciones de texto cortas y controladas: con temperatura 0,6–0,8, top_p 0,9 y penalización de repetición 1,15, puede producir respuestas breves en inglés para pruebas de calidad de sampling y penalizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta pérdidas de validación y perplejidad:

| Checkpoint | Val loss | Perplejidad |
|---|---|---|
| Preentrenamiento (3,5B tokens) | 4,4567 | 86,2 |
| Tras SFT | 2,8971 | 18,1 |

## Requisitos de hardware

- VRAM estimada en BF16: ~150 MB (pesos de 37,7 MB más overhead de activaciones y contexto).
- Inferencia en CPU: viable con PyTorch CPU-only, ~150 MB de RAM.
- GPU recomendadas: cualquier GPU moderna o integrada; el modelo no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo y en SBC (Raspberry Pi y similares).
- Opciones de despliegue: `transformers` (nativo vía `AutoModelForCausalLM`), `text-generation-inference` (etiqueta `endpoints_compatible`), endpoints compatibles. No hay build GGUF publicado para llama.cpp, Ollama ni LM Studio; el BPE de 16k es convertible con el pre-tokenizador BPE por defecto si se construye manualmente.
- Latencia y throughput: no disponible en la información proporcionada; por tamaño, la inferencia es del orden de milisegundos por token en CPU y sub-milisegundo en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| goose-v1-mini (RaspizdAI) | 18,88 M | 2048 | CC BY-SA 4.0 | Hugging Face, safetensors BF16 |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Con ~19 M de parámetros, la precisión factual y la aritmética son muy limitadas; el modelo no es apto para razonamiento complejo, matemáticas multi-paso, código, búsqueda factual ni traducción.
- El contexto de entrenamiento fue mayoritariamente de 1024 tokens; conviene mantener los prompts por debajo de ~1k tokens para calidad óptima, aunque la ventana declarada sea de 2048.
- Con temperatura superior a 0,9 aparecen repeticiones y deriva rápidamente.
- Multi-turno, seguimiento de instrucciones y conciencia de contexto están marcados como LIMITED; sin soporte de persona ni memoria persistente.
- Solo inglés; no hay capacidades multilingües.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y obligación de compartir derivados bajo la misma licencia (share-alike). Revisar `DATASET_LICENSES.md` del repositorio para las obligaciones de los datos de entrenamiento.
- No apto para cargas de producción como asistente; el propio autor lo declara fuera de alcance.
- No hay build GGUF oficial; el despliegue en llama.cpp/Ollama requiere conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/RaspizdAI/goose-v1-mini
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
