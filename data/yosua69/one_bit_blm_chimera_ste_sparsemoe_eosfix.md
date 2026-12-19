# Yosua69/one_bit_blm_chimera_ste_sparsemoe_eosfix

## Resumen

One-Bit BLM Chimera (variante ste + sparsemoe + eosfix) es un modelo de lenguaje causal a nivel de byte desarrollado por Yosua69. Su arquitectura combina un GRU de dos capas (hidden 512) para mezclar secuencias con cuatro bloques MoE por posición (4 expertos, top-2) cuyas capas lineales se cuantizan de forma ternaria {-1, 0, +1} al estilo BitNet b1.58. El vocabulario es de 257 tokens (256 bytes más EOS) y el modelo tiene 19,54 millones de parámetros.

El modelo resuelve generación de texto directamente sobre bytes crudos, sin tokenizador, lo que elimina problemas de cobertura léxica y permite procesar cualquier secuencia de bytes. Es relevante como experimento reproducible de cuantización ternaria con straight-through estimator (STE) y MoE disperso con load-balancing loss estilo Switch, entrenado únicamente sobre wikitext-2-raw-v1.

Esta versión sustituye a `Yosua69/one_bit_blm_chimera_causal_fix` con cambios de arquitectura y formato de checkpoint, por lo que los pesos anteriores no son compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU 2 capas (hidden 512) + 4 bloques MoE por posición (4 expertos, top-2) |
| Parametros totales | 19,54 M |
| Parametros activos | No disponible (top-2 de 4 expertos por bloque) |
| Longitud de contexto | 256 bytes por chunk (evaluación sin contexto entre chunks) |
| Tipos de cuantizacion | Ternaria {-1, 0, +1} absmean estilo BitNet b1.58 (fake-quant, pesos en fp32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoint propio, cargado vía `inference.py`) |

## Arquitectura y entrenamiento

El modelo procesa bytes crudos (vocabulario de 257: 256 valores de byte más EOS). La mezcla de secuencias se realiza con un GRU causal de 2 capas y dimensión oculta 512. Sobre esa representación se aplican 4 bloques MoE por posición, cada uno con 4 expertos y enrutamiento top-2 con router y pesos de gate. Las capas lineales de los expertos usan cuantización ternaria absmean (estilo BitNet b1.58) mediante fake-quant: los pesos se almacenan en fp32 y la cuantización solo se simula, por lo que el tamaño de fichero y la velocidad de inferencia no se reducen respecto a fp32.

El entrenamiento se realizó exclusivamente sobre wikitext-2-raw-v1, sin texto de profesor en esta ejecución. Las mejoras activas de esta release son: STE puro (sin `clamp` ni `nan_to_num` en el backward, compatible con GradScaler fp16, AdamW con eps=1e-8); MoE disperso top-k con load-balancing loss estilo Switch (valor ~1,0 cuando está equilibrado), sustituyendo el MoE denso anterior; y eosfix, que entrena realmente el token EOS (256) sin PAD, con flujo de bytes cortado por chunk, validación de bits-per-byte, early stopping y schedule de learning rate basado en paso global. No es un Byte Latent Transformer: no hay patching y todas las capas operan por byte.

## Capacidades

- Generación de texto a nivel de byte en inglés (vocabulario 257, sin tokenizador).
- Modelado de lenguaje causal con ventana de 256 bytes por chunk.
- Cuantización ternaria simulada en capas lineales de expertos (BitNet b1.58, fake-quant).
- MoE disperso top-2 con enrutamiento aprendido y load-balancing.
- Entrenamiento explícito del token EOS (256) para terminación de secuencia.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Modelado de lenguaje a nivel de byte para investigación: sirve como banco de pruebas reproducible para estudiar cuantización ternaria con STE y MoE disperso sobre un dataset pequeño (wikitext-2-raw-v1), con métricas BPB publicadas (val 1,7151; test 1,7583).
- Experimentos de compresión BitNet b1.58: permite validar la viabilidad de pesos ternarios absmean en un modelo de 19,54 M de parámetros antes de escalar a modelos mayores, aunque la cuantización sea fake-quant.
- Prototipado de modelos sin tokenizador: útil para tareas donde se quiere procesar bytes crudos (por ejemplo, datos binarios o texto con caracteres fuera de vocabulario) sin dependencia de un tokenizador externo.
- Estudio de enrutamiento MoE: el load-balancing loss estilo Switch y el top-2 sobre 4 expertos permiten analizar el comportamiento del router en modelos pequeños.
- Evaluación de BPB en chunks de 256 bytes: adecuado para comparar metodologías de evaluación de modelos de byte con métricas bits-per-byte.
- Docencia y formación: modelo pequeño (19,54 M de parámetros, repo de 0,1 GB) que cabe en CPU y permite ilustrar arquitecturas GRU + MoE + cuantización ternaria con código de entrenamiento e inferencia incluidos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Val BPB (best, epoch 16) | 1,7151 |
| Test BPB | 1,7583 |
| Parametros | 19,54 M |

BPB = bits per byte sobre bytes reales (el target EOS no se cuenta), evaluado en chunks de 256 bytes sin contexto entre chunks, por lo que las posiciones iniciales de cada chunk resultan más difíciles. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 19,54 M de parámetros en fp32 el modelo ocupa aproximadamente 78 MB en pesos, más overhead de activaciones, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA (RTX 4090, RTX 3090, A100, H100) o incluso CPU; el código de ejemplo selecciona CUDA si está disponible y CPU en caso contrario.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: carga mediante `huggingface_hub` y el script `inference.py` del repositorio (PyTorch). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La cuantización es fake-quant, por lo que no hay aceleración respecto a fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| One-Bit BLM Chimera (ste + sparsemoe + eosfix) | 19,54 M | 256 bytes/chunk | GRU + MoE + cuantización ternaria simulada, byte-level | Apache 2.0 | Hugging Face |
| BitNet b1.58 (referencia de cuantización ternaria) | No disponible en la información | No disponible | Transformer con pesos ternarios reales | No disponible en la información | No disponible en la información |
| Byte Latent Transformer (referencia byte-level) | No disponible en la información | No disponible | Patching dinámico a nivel de byte | No disponible en la información | No disponible en la información |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Entrenado únicamente sobre wikitext-2-raw-v1: cobertura lingüística y de dominios muy limitada; el soporte se declara solo para inglés.
- Riesgo alto de alucinación y de generar texto incoherente fuera de dominios similares a wikitext.
- Contexto efectivo de 256 bytes por chunk sin contexto entre chunks: no apto para tareas que requieran memoria de largo alcance.
- La cuantización ternaria es fake-quant (pesos en fp32): no aporta reducción de tamaño ni aceleración real en inferencia.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es un experimento de investigación sin garantías de calidad en producción.
- Checkpoint incompatible con la versión anterior (`one_bit_blm_chimera_causal_fix`); no se pueden reutilizar pesos antiguos.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación externa.
- No dispone de tool calling, agentes, visión ni capacidades multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/Yosua69/one_bit_blm_chimera_ste_sparsemoe_eosfix
- Versión anterior: https://huggingface.co/Yosua69/one_bit_blm_chimera_causal_fix
