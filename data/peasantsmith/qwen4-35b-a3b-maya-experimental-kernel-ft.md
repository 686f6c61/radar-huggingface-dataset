# peasantsmith/Qwen4-35B-A3B-Maya-Experimental-Kernel-FT

## Resumen

Qwen4-35B-A3B-Maya-Experimental-Kernel-FT es un ajuste fino experimental publicado por el usuario de Hugging Face peasantsmith sobre el modelo base Qwen/Qwen4-35B-A3B. Se distribuye como un repositorio de respaldo (backup) de pesos, con un tronco GGUF cuantizado en UD-Q4_K_XL y un adaptador LoRA sin fusionar en formato safetensors. El autor lo etiqueta explicitamente como experimental y no probado, sin evaluacion de benchmarks ni de tareas de codigo completada en el momento de la subida.

El modelo hereda la arquitectura y la licencia Apache 2.0 del base Qwen4-35B-A3B, un modelo de tipo Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B). El repositorio ocupa 28,4 GB y combina un shard GGUF de 24,72 GB con un adaptador LoRA de 3,72 GB, lo que indica que el ajuste se aplico mediante LoRA y no se fusiono en los pesos del tronco.

Su relevancia es limitada y de nicho: se trata de un experimento de un particular, con 244 descargas y 0 likes en el momento de la consulta, pensado para probar tecnicas de kernel experimental sobre un modelo MoE grande. No es un modelo listo para produccion y su uso principal es la investigacion y la reproduccion de experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) heredada del base Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | 35.000 millones (segun nomenclatura 35B del base) |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B del base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (per-tensor layout de Unsloth); adaptador LoRA en safetensors sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada del base) |
| Formato de pesos | GGUF (shard 1 de 2, 24,72 GB) y safetensors (LoRA sin fusionar, 3,72 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y unos 3.000 millones activos por token. Sobre ese base se aplico un ajuste fino mediante LoRA, cuyos pesos se conservan sin fusionar en `final_adapter/adapter_model.safetensors` (3,72 GB) junto con `adapter_config.json`. El tronco GGUF del repositorio utiliza el layout por tensor de la cuantizacion `UD-Q4_K_XL` de Unsloth.

El autor no documenta el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si hubo etapas de RLHF o DPO. Tampoco se describe en que consiste el "kernel experimental" que da nombre al ajuste. Un detalle tecnico relevante es que el repositorio no es autocontenido para inferencia GGUF: el shard 1 debe emparejarse con el shard 2 sin cambios del base (embeddings por capa, 11,52 GB) y, opcionalmente, con el drafter MTP del base en Q8_0 (2,01 GB) para decodificacion especulativa. El repositorio incluye `SHA256SUMS.txt` para verificar la integridad de las descargas.

## Capacidades

- Generacion de texto y razonamiento: heredadas del base Qwen4-35B-A3B, aunque no hay evaluacion publicada del ajuste.
- Generacion de codigo: el autor indica que la evaluacion en tareas de codigo no se ha completado, por lo que el rendimiento real es desconocido.
- Tool calling y function calling: no documentado en la model card; se asume lo que soporte el base, sin verificar.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el campo de idiomas del repositorio figura como no disponible.
- Decodificacion especulativa: posible emparejando el tronco con el drafter MTP opcional del base (Q8_0, 2,01 GB).
- Ajuste mediante LoRA: el adaptador sin fusionar permite inspeccionar o recombinar el ajuste con el base.

## Casos de uso

- Investigacion de tecnicas de kernel experimental: el proposito declarado del repositorio es servir de banco de pruebas para el ajuste experimental; se usaria cargando el tronco GGUF junto con el shard 2 del base y comparando salidas frente al modelo sin ajustar.
- Reproduccion de experimentos de LoRA sobre MoE: el adaptador sin fusionar permite aplicar el ajuste sobre el base con distintas configuraciones y medir el efecto del entrenamiento con LoRA en un MoE de 35B.
- Evaluacion comparativa de cuantizaciones GGUF: al usar el layout UD-Q4_K_XL de Unsloth, sirve para medir el impacto de esa cuantizacion en calidad y velocidad frente a otras variantes del mismo base.
- Pruebas de decodificacion especulativa con MTP: el emparejamiento opcional con el drafter MTP del base permite experimentar con aceleracion de inferencia en llama.cpp.
- Desarrollo de pipelines de evaluacion: al no tener benchmarks publicados, es un candidato para construir suites de evaluacion propias (codigo, matematicas, instrucciones) y documentar resultados.
- Estudio de riesgos de modelos no verificados: util como caso practico de por que los pesos de origen comunitario y sin evaluacion requieren verificacion de checksums y pruebas antes de cualquier uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los pesos no han completado evaluacion de benchmarks ni de tareas de codigo.

## Requisitos de hardware

- VRAM estimada para inferencia GGUF: el tronco cuantizado UD-Q4_K_XL ocupa 24,72 GB (shard 1) mas 11,52 GB del shard 2 requerido del base, es decir, unos 36 GB de pesos en disco; en VRAM se necesitan aproximadamente 36-40 GB segun el overhead de contexto y el backend.
- Con el drafter MTP opcional (2,01 GB) se anaden unos 2 GB adicionales.
- GPU recomendadas: A100 80 GB, H100, o configuraciones multi-GPU consumer (por ejemplo, dos RTX 4090 de 24 GB) para el tronco GGUF completo.
- No cabe en una unica GPU consumer de 24 GB con la cuantizacion UD-Q4_K_XL indicada.
- Opciones de despliegue: llama.cpp o cualquier runtime compatible con GGUF (Ollama, LM Studio) para el tronco; el adaptador LoRA safetensors requiere un runtime que soporte LoRA sobre el base Qwen4-35B-A3B (por ejemplo, vLLM o transformers con PEFT).
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Maya-Experimental-Kernel-FT | 35B totales, ~3B activos | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (244 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales, ~3B activos | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita al base y a la cuantizacion GGUF de Unsloth, ya que no se dispone de datos de rendimiento ni de contexto de ninguno de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental y no probado: el propio autor advierte de que los pesos son una subida temprana de respaldo y que no se ha completado la evaluacion; no deben usarse en produccion sin verificacion exhaustiva.
- Repositorio no autocontenido: el GGUF requiere el shard 2 del base de Unsloth y, opcionalmente, el drafter MTP; no funciona de forma aislada.
- Sin benchmarks ni evaluacion de codigo: no hay evidencia publicada de calidad, por lo que cualquier afirmacion de rendimiento seria especulativa.
- Riesgo de alucinacion: no cuantificado para este ajuste; al heredar del base y no estar evaluado, debe asumirse el riesgo habitual de los modelos de lenguaje.
- Idiomas y contexto no documentados: el campo de idiomas figura como no disponible y no se indica la longitud de contexto.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los componentes de Unsloth deben cumplir sus propias condiciones; verificar antes de redistribuir.
- Sesgos conocidos: no documentados; el ajuste LoRA sobre datos desconocidos puede introducir sesgos no caracterizados.
- Trazabilidad: el autor es un usuario individual sin historial verificable en el repositorio; se recomienda comprobar `SHA256SUMS.txt` antes de cargar los pesos.

## Enlaces

- Repositorio del modelo: https://huggingface.co/peasantsmith/Qwen4-35B-A3B-Maya-Experimental-Kernel-FT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Shard 2 requerido del base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/main/UD-Q4_K_XL/Qwen4-35B-A3B-UD-Q4_K_XL-00002-of-00002.gguf
- Drafter MTP opcional: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/main/MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf
