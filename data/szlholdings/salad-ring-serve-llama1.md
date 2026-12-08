# SZLHOLDINGS/salad-ring-serve-llama1

## Resumen

salad-ring-serve-llama1 es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base unsloth/Llama-3.2-1B-Instruct. Se trata de un artefacto de linaje interno del denominado "estate" de SZL Holdings, etiquetado por el propio autor como histórico y superado por su línea frontier actual. No es un modelo entrenado desde cero, sino un conjunto de pesos de adaptador que requiere cargar el modelo base Llama-3.2-1B-Instruct para funcionar.

El modelo hereda por tanto la arquitectura transformer decoder-only de Llama 3.2 1B, con aproximadamente 1.240 millones de parámetros en el modelo base y una ventana de contexto de 128.000 tokens según la especificación de Llama 3.2. El adaptador añade un tamaño de repositorio de 0,7 GB, coherente con pesos de adaptador en varios checkpoints (41 archivos de pesos según la auditoría del autor).

Su relevancia práctica es limitada: registra cero descargas públicas, no incluye resultados de benchmarks y el autor lo marca explícitamente como superseded. Resulta útil principalmente como referencia de linaje, como ejemplo de flujo PEFT sobre Llama 3.2 1B o como artefacto reproducible para auditar el pipeline de SZL Holdings, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador PEFT/LoRA |
| Parametros totales | ~1.240 millones en el modelo base; adaptador de tamano no especificado (repo de 0,7 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2 1B Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el quickstart usa bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (PEFT adapter, subcarpeta `final/`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT en formato LoRA sobre unsloth/Llama-3.2-1B-Instruct, un transformer decoder-only con atención por grupos (GQA), RoPE y normalización RMSNorm, propio de la familia Llama 3.2. El adaptador se distribuye en la subcarpeta `final/` junto con su tokenizer y se carga mediante PeftModel.from_pretrained sobre el modelo base en bfloat16.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o ajuste supervisado. La model card menciona una auditoría interna (lap105) y una verificación de carga y generación en CPU (lap108) con escaneo de secretos sin hallazgos, pero no aporta detalles del procedimiento de entrenamiento ni innovaciones técnicas. El autor clasifica el modelo como artefacto histórico superado.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Llama-3.2-1B-Instruct.
- Razonamiento básico y respuesta a instrucciones, condicionado por el ajuste del adaptador (no documentado).
- Generación de código y matemáticas elementales, limitada por el tamaño de 1B del modelo base.
- Soporte de tool calling y function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles en la información del repositorio.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo base Llama 3.2 1B es solo texto.

## Casos de uso

- Reproducción de linaje interno: cargar el adaptador sobre el modelo base para verificar la trazabilidad del estate de SZL Holdings, tal como se describe en la verificación lap108.
- Pruebas de integración PEFT: usar el adaptador como caso de prueba para validar pipelines de carga con transformers y peft en entornos CPU.
- Fine-tuning incremental sobre Llama 3.2 1B: servir de punto de partida o referencia para experimentos de ajuste LoRA adicionales sobre el mismo modelo base.
- Prototipado de bajo coste en local: al apoyarse en un modelo de 1B, permite experimentar en máquinas sin GPU dedicada, aunque el adaptador no documenta mejoras concretas.
- Auditoría de seguridad de artefactos: el repositorio incluye evidencia de escaneo de secretos, útil como ejemplo de proceso de publicación controlada.
- Evaluación comparativa de adaptadores: comparar su comportamiento frente al modelo base sin adaptador para medir el efecto del ajuste, dado que no hay benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1B en bfloat16 requiere aproximadamente 2,5 GB de VRAM; en cuantización de 4 bits, en torno a 1 GB (estimación para el modelo base, no confirmada para el adaptador).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas; también se verificó la ejecución en CPU según la model card.
- Opciones de despliegue: transformers junto con peft (flujo documentado); vLLM, llama.cpp, Ollama o TGI requerirían fusionar el adaptador con el modelo base, lo que no está documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| salad-ring-serve-llama1 | ~1,24B (base) + adaptador | 128.000 | llama3.2 | Repositorio público, 0 descargas | Adaptador histórico, sin benchmarks |
| unsloth/Llama-3.2-1B-Instruct | ~1,24B | 128.000 | llama3.2 | Ampliamente disponible | Modelo base sin adaptador |
| meta-llama/Llama-3.2-1B-Instruct | ~1,24B | 128.000 | llama3.2 | Ampliamente disponible | Modelo original de Meta |
| Llama-3.2-3B-Instruct | ~3,2B | 128.000 | llama3.2 | Ampliamente disponible | Mayor capacidad, más requisitos de VRAM |

## Limitaciones y advertencias

- El autor marca el modelo como histórico y superado por su línea frontier actual; no se recomienda para nuevos despliegues.
- No hay benchmarks publicados, por lo que se desconoce si el adaptador mejora o degrada el comportamiento del modelo base.
- Cero descargas públicas y ausencia de validación externa; la única verificación documentada es interna (lap108).
- Riesgo de alucinación inherente a un modelo de 1B, especialmente en tareas de razonamiento complejo o matemáticas.
- Idiomas soportados no documentados; el comportamiento multilingüe dependerá del modelo base.
- La licencia llama3.2 impone condiciones de uso comercial y de atribución que deben revisarse antes de cualquier despliegue en producción.
- No se documentan sesgos específicos del adaptador; los sesgos del modelo base Llama 3.2 siguen aplicando.
- El adaptador requiere cargar el modelo base, lo que añade dependencia y complejidad frente a un modelo fusionado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-ring-serve-llama1
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Evidencia de auditoría citada: SZLHOLDINGS/wave-logs (lap105 y lap108), referenciada en la model card
- Documentación de PEFT: https://huggingface.co/docs/peft
- Documentación de Llama 3.2: https://huggingface.co/docs/transformers/model_doc/llama
