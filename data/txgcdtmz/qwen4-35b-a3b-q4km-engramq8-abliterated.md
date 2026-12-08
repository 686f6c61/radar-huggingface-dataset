# txgcdtmz/qwen4-35b-a3b-q4km-engramq8-abliterated

## Resumen

Qwen4-35B-A3B-Q4_K_M-engramQ8-abliterated es una distribución GGUF de un solo archivo del modelo Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) de la familia Qwen con 35.000 millones de parámetros totales y 3.000 millones activos por token. La publica el usuario txgcdtmz combinando dos piezas ya existentes: los pesos UD-Q4_K_M del repositorio abliterated de SC117 y la tabla PLE/engram en Q8_0 publicada por unsloth, unidas mediante `llama-gguf-split --merge`. El resultado pesa 45,42 GB y sustituye la tabla IQ4_NL de 11,5 GB del upstream por una tabla Q8_0 de 21,76 GB con mayor fidelidad de consulta.

La relevancia de esta ficha es doble. Por un lado documenta el funcionamiento de las tablas PLE (per-layer embeddings) o engram, un componente de 20.500 millones de parámetros que en Qwen4 actúa como memoria asociativa de n-gramas y que domina el tamaño del artefacto. Por otro, describe una variante abliterated, es decir, con el comportamiento de rechazo eliminado por edición de direcciones de activación, lo que la inhabilita para uso en producción con usuarios finales.

El modelo está pensado para investigación y evaluación en entornos con poca VRAM: la model card reporta decodificación de 45,1 tok/s a 512K de contexto en una RTX 4060 Laptop de 8 GB con 32 GB de RAM, gracias a mantener los expertos y la tabla PLE en memoria del sistema y solo el trunk en GPU. La licencia es Apache-2.0 y los idiomas declarados son chino e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con tabla PLE/engram por capa |
| Parametros totales | 56.376.690.560 (56,4B, incluye la tabla PLE de 20,5B); 35B en el trunk segun la model card |
| Parametros activos | 3B por token (trunk MoE) |
| Longitud de contexto | 262.144 de entrenamiento; metadatos GGUF 1.048.576; mas alla de 256K requiere YaRN |
| Tipos de cuantizacion | Pesos UD-Q4_K_M (mezcla Q4_K / Q5_K / Q8_0); tabla PLE en Q8_0; KV cache configurable en fp16, int8, k8v4 o q4_0 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF de un solo archivo (45,42 GB, 912 tensores) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35.000 millones de parámetros en el trunk de los que se activan aproximadamente 3.000 millones por token, lo que reduce el coste computacional de decodificación manteniendo capacidad de representación. Sobre esa base, Qwen4 incorpora una tabla PLE (per-layer token embedding) de 128 filas por 160.003.584 columnas, es decir, 20.500 millones de parámetros adicionales que funcionan como memoria de n-gramas consultada por capa. En este repositorio esa tabla se almacena en Q8_0 (21,76 GB) en lugar del IQ4_NL de 11,5 GB del upstream, lo que eleva el total del archivo pero mejora la precisión de la consulta.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La variante abliterated implica una edición post-entrenamiento que elimina la dirección de activación asociada al rechazo, sin reentrenamiento adicional documentado. El proceso de este repositorio concreto es puramente de empaquetado: se toma el shard 1 de SC117 sin modificar y se fusiona con la tabla Q8_0 de unsloth mediante `llama-gguf-split --merge`, que solo reescribe cabeceras y offsets de tensores, sin tocar los valores de los pesos. La model card indica que no se incluyen los pesos del modelo borrador de decodificación especulativa DFlash2.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés.
- Razonamiento y respuesta a instrucciones sobre el trunk MoE de 3B activos.
- Consulta de memoria asociativa de n-gramas mediante la tabla PLE, que aporta conocimiento factual y patrones de secuencia con bajo coste por token.
- Contexto largo: hasta 262.144 tokens sin escalado y hasta 1.048.576 con YaRN según metadatos.
- Compatible con llama.cpp y con el motor Strata (layout `qwen4exp`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y comportamiento de rechazo: la variante abliterated permite estudiar qué representaciones internas codifican la negativa a responder, comparando activaciones con el modelo base alineado en tareas controladas de laboratorio.
- Evaluación de tablas PLE y engram: al sustituir la tabla IQ4_NL por Q8_0, el artefacto sirve para medir cuánta calidad se gana en tareas de recuperación factual y modelado de n-gramas al subir la precisión de la tabla, manteniendo el resto de pesos constante.
- Procesamiento de documentos largos en chino e inglés: con 262K tokens nativos y hasta 512K con YaRN x2 en 32 GB de RAM, permite resumir o extraer información de contratos, informes o expedientes completos en una sola pasada.
- Despliegue en hardware de consumo: la configuración documentada (RTX 4060 Laptop 8 GB + 32 GB RAM, expertos y PLE en CPU) habilita prototipos de inferencia local a 45 tok/s a 512K, útil para demos y pruebas de concepto sin clúster.
- Análisis de código y texto técnico bilingüe: el modelo puede procesar repositorios o documentación extensa en chino e inglés dentro de la misma ventana de contexto, útil para auditoría estática asistida.
- Generación de datos sintéticos para ajuste fino: al no tener rechazo, produce continuaciones sobre temas que un modelo alineado filtraría, lo que resulta útil para construir datasets de entrenamiento de clasificadores de seguridad o de robustez.
- Experimentación con motores de inferencia: el repositorio incluye scripts de conversión para Strata y permite comparar rendimiento entre llama.cpp y Strata con el mismo artefacto, midiendo latencia, throughput y uso de memoria.

## Benchmarks y rendimiento

La model card solo publica mediciones de decodificación en hardware concreto (Strata 0.1.74, RTX 4060 Laptop 8 GB, 32 GB RAM, trunk de 40 capas, tabla Q8_0, caché de expertos automática, KV en memoria):

| Contexto | KV | YaRN | Ubicacion cache expertos | Decodificacion |
|---|---|---|---|---|
| 256K | int8 2,58 GB | No | RAM | 47,4 tok/s |
| 512K (recomendado) | int8 5,16 GB | x2 | RAM | 45,1 tok/s |
| 576K | int8 5,80 GB | x2,25 | RAM | 44,1 tok/s |
| 640K | int8 6,45 GB | x2,5 | SSD (no cabe) | No apto para uso diario |
| 992K | q4_0 5,45 GB | x4 | RAM | 43,1 tok/s |
| 1M | q4_0 5,63 GB | x4 | SSD (no cabe) | 12-13 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: el trunk cuantizado UD-Q4_K_M ocupa aproximadamente 23,66 GB; con `-ngl 99` y la tabla fijada a CPU (`-ot per_layer_token_embd=CPU`) la GPU solo aloja el trunk, por lo que 8 GB de VRAM son suficientes para el modo mixto documentado.
- RAM del sistema: 32 GB es el mínimo práctico para 512K de contexto con caché de expertos en memoria; por debajo, los expertos se leen de SSD y la decodificación cae a 12-13 tok/s.
- GPU recomendadas: RTX 4060 Laptop 8 GB (medido), RTX 4090 24 GB, A100 40/80 GB y H100 80 GB para alojar el trunk completo en VRAM y evitar el trasiego por PCIe.
- Cabe en GPU de consumo: sí, en el modo mixto con tabla PLE en CPU; en una RTX 4090 de 24 GB el trunk Q4_K_M entra justo y permite mayor caché de expertos en VRAM.
- Opciones de despliegue: llama.cpp (build b12971 o superior, PR #33626, con pre-tokenizador `qwen4`), motor Strata 0.1.74 con `--native` y `--ple-gguf`, y servidores compatibles con endpoints de llama.cpp. vLLM, TGI y Ollama no están documentados para esta arquitectura en la información disponible.
- Latencia y throughput: 47,4 tok/s a 256K, 45,1 tok/s a 512K y 43,1 tok/s a 992K en el hardware de referencia; la conversión a layout Strata requiere unos 23 GB de espacio temporal y aproximadamente un minuto.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion del artefacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (txgcdtmz) | 56,4B (incluye PLE 20,5B) / 3B | 262K nativo, 1M con YaRN | UD-Q4_K_M + PLE Q8_0, 45,42 GB | Apache-2.0 | GGUF unico en HF |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 56,4B / 3B | 262K nativo | UD-Q4_K_M + PLE IQ4_NL, ~35,18 GB | Apache-2.0 | GGUF en dos shards |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4B / 3B | 262K nativo | Varias, con tabla engram Q8_0 separada | Apache-2.0 | GGUF + tabla engram aparte |
| Qwen/Qwen4-35B-A3B (base alineado) | 56,4B / 3B | 262K nativo | safetensors y cuantizaciones de la comunidad | Apache-2.0 | Pesos originales |

La diferencia frente a SC117 es únicamente la tabla PLE: Q8_0 en lugar de IQ4_NL, con 10,24 GB adicionales de tamaño a cambio de mayor fidelidad de consulta. Frente a unsloth, este repositorio integra la tabla en el mismo archivo y aplica la edición abliterated, mientras que unsloth distribuye la tabla por separado y sin ese tratamiento.

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo ha sido eliminado, por lo que puede generar contenido dañino, ilegal o sexualmente explícito sin filtro. No debe desplegarse de cara a usuarios finales ni en aplicaciones comerciales sin una capa de moderación externa.
- Riesgo de alucinación: como cualquier modelo generativo, la tabla PLE aporta recuperación de n-gramas pero no verifica hechos; las respuestas factuales deben contrastarse.
- Idiomas limitados a chino e inglés según la model card; el rendimiento en castellano no está documentado y probablemente sea degradado.
- Contexto efectivo: aunque los metadatos declaren 1.048.576 tokens, más allá de 262.144 se depende de YaRN y la calidad decae; además, en 32 GB de RAM el millón de tokens obliga a leer expertos de SSD y cae a 12-13 tok/s.
- Requiere una build específica de llama.cpp (b12971 / PR #33626) con pre-tokenizador `qwen4`; versiones anteriores no cargan el archivo.
- El motor Strata exige una conversión previa del GGUF a layout de 40 capas de trunk, con 23 GB de espacio temporal adicional.
- No incluye los pesos del modelo borrador de decodificación especulativa DFlash2, por lo que no se puede activar esa optimización con este artefacto.
- La integridad del archivo debe verificarse con `checksums.sha256`; el proceso de fusión no altera los pesos, pero una descarga corrupta sí produciría salidas incorrectas.
- Licencia Apache-2.0 permite uso comercial del artefacto, pero la ausencia de alineación traslada al desplegador toda la responsabilidad legal y ética sobre las salidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/txgcdtmz/qwen4-35b-a3b-q4km-engramq8-abliterated
- Modelo base abliterated (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Repositorio de cuantizaciones de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (PR #33626, soporte del pre-tokenizador `qwen4`): https://github.com/ggml-org/llama.cpp/pull/33626
