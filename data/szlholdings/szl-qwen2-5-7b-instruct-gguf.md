# SZLHOLDINGS/SZL-Qwen2.5-7B-Instruct-GGUF

## Resumen

SZL-Qwen2.5-7B-Instruct-GGUF es una republicación en formato GGUF del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, publicada por SZL Holdings. No se trata de un modelo entrenado o afinado por el autor: es una copia del repositorio `lmstudio-community/Qwen2.5-7B-Instruct-GGUF`, podada a un único archivo en cuantización Q4_K_M, con el propósito declarado de servir como paquete de referencia fijado por hash para una lane de revisión interna denominada szl-ouroboros. El autor indica explícitamente que no aporta entrenamiento, fine-tuning, merge ni ninguna afirmación de calidad propia.

El modelo subyacente, Qwen2.5-7B-Instruct, es un transformer denso de 7.615.616.512 parámetros (según los pesos safetensors del modelo base), con licencia Apache-2.0, diseñado para generación de texto conversacional e instrucciones. La relevancia de esta ficha concreta es limitada: al ser una republicación de una cuantización comunitaria, su interés práctico reside en la trazabilidad (hash sha256 y recuento de bytes documentados) más que en capacidades nuevas.

La model card restringe el uso previsto a inferencia local sin clave para una lane de investigación interna y declara explícitamente que no está pensado para despliegue en producción. Para cualquier uso real, resulta más adecuado acudir directamente al modelo base Qwen2.5-7B-Instruct o a la cuantización original de lmstudio-community.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 (pesos del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de la model card usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (único archivo incluido) |
| Idiomas soportados | en (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente al modelo base Qwen2.5-7B-Instruct: un transformer denso de aproximadamente 7.600 millones de parámetros. El autor no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original; esos datos pertenecen a la documentación oficial de Qwen y no se reproducen en esta model card.

La única transformación aplicada es la cuantización a Q4_K_M realizada por el publicador comunitario LM Studio, seguida de una poda del repositorio para dejar un solo archivo de 4.683.073.952 bytes con sha256 `3e357ab3eda2c442f25c0080bb8998eedc05fd16ce1728eacff9ccc5c3d240c6`. El autor declara que la pérdida de calidad inherente a Q4_K_M frente al bf16 original no ha sido medida por su parte. No hay innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) documentadas en esta ficha.

## Capacidades

- Generación de texto conversacional e instrucciones, heredadas del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y código: capacidades propias del modelo base, no evaluadas ni verificadas por el autor de esta republicación.
- Soporte multilingüe: la model card declara únicamente `en`, aunque el modelo base Qwen2.5 es multilingüe; esta ficha no puede confirmar el alcance real.
- Tool calling / function calling: no documentado en esta model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no documentadas; el modelo base es solo texto.
- Ejecución local sin clave mediante llama.cpp u Ollama, según los ejemplos incluidos.

## Casos de uso

- Verificación de integridad en pipelines internos: el paquete permite fijar un GGUF por hash sha256 y recuento de bytes exactos, útil para lanes de validación que necesitan un artefacto reproducible y auditable.
- Reproducción de revisiones internas: la lane szl-ouroboros lo emplea como modelo de referencia local sin dependencia de servicios externos ni claves de API.
- Inferencia local en entornos aislados: al ser un único archivo GGUF, puede desplegarse con `llama-server -c 8192` en máquinas sin acceso a internet.
- Pruebas de integración con Ollama: el ejemplo de Modelfile permite crear una etiqueta local (`szl-qwen25-7b`) para validar flujos conversacionales básicos.
- Comparación de cuantizaciones: sirve como punto de partida para medir la degradación de Q4_K_M frente al bf16 original, aunque el autor no aporta esas mediciones.
- Prototipado de aplicaciones de texto: para desarrolladores que necesiten un modelo conversacional de 7B ejecutable en local, aunque en este caso es preferible usar directamente el repositorio original de lmstudio-community o el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explícitamente que no aplica ningún recibo de evaluación de su parte y que la pérdida por cuantización no ha sido medida.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 4.683.073.952 bytes (aproximadamente 4,36 GiB); con overhead de contexto y KV cache, se recomienda disponer de al menos 6-8 GB de VRAM para una ventana de 8K.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para Q4_K_M; para contextos largos o mayor throughput, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores).
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (mediante Modelfile), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZL-Qwen2.5-7B-Instruct-GGUF | 7,6B | No disponible | Apache-2.0 | GGUF Q4_K_M | Republicación de una sola cuantización, uso previsto solo investigación |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | No disponible en esta ficha | Apache-2.0 | Safetensors | Modelo base original, referencia canónica |
| lmstudio-community/Qwen2.5-7B-Instruct-GGUF | 7,6B | No disponible en esta ficha | Apache-2.0 | GGUF (múltiples cuantizaciones) | Origen directo de esta republicación; ofrece más opciones de cuantización |

## Limitaciones y advertencias

- No es un modelo nuevo ni afinado: es una copia podada de una cuantización comunitaria; no aporta mejoras sobre el modelo base.
- El autor declara explícitamente que no está pensado para producción y que no hay evaluación de calidad propia.
- La pérdida por cuantización Q4_K_M frente a bf16 no ha sido medida; puede afectar a tareas sensibles a precisión (matemáticas, código).
- Solo se incluye un archivo y una cuantización; no hay alternativas de precisión en el repositorio.
- El campo de idioma declara únicamente `en`, lo que puede no reflejar las capacidades multilingües reales del modelo base.
- Riesgo de alucinación y sesgos: no evaluados ni documentados por el autor; son los inherentes al modelo base Qwen2.5-7B-Instruct.
- Aunque la licencia es Apache-2.0, conviene revisar los términos del modelo base y del publicador original de la cuantización antes de un uso comercial.
- El repositorio incluye referencias a recibos y auditorías internas del autor que no constituyen validación técnica independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Qwen2.5-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio original de la cuantización: https://huggingface.co/lmstudio-community/Qwen2.5-7B-Instruct-GGUF
- Registro de recibos del autor: https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Recibos del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
