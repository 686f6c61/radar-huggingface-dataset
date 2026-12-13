# staccs/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF-Qwencoin

## Resumen

Este repositorio contiene una cuantización GGUF de tipo Q4_K_XL del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parámetros nominales y aproximadamente 3 mil millones activos por token, según indica el nombre del modelo. La versión ha sido modificada mediante la técnica conocida como "abliteration", que elimina o atenúa los mecanismos de rechazo aprendidos durante el alineamiento, dando lugar a un modelo "uncensored" que responde a peticiones que el modelo base rechazaría. El autor del artefacto es el usuario de Hugging Face `staccs`, que parte de la cuantización GGUF publicada por Unsloth (`unsloth/Qwen4-35B-A3B-GGUF`) y aplica ediciones sobre un subconjunto de tensores.

La model card es inusual: no documenta el modelo en sí, sino un proceso de "open bake" con una lista de tareas abiertas y una tabla de comprobaciones (gate) que en su mayoría aparecen como fallidas o pendientes. El autor retira explícitamente afirmaciones anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1 incrustados en los pesos, y reconoce que ninguna conversión de esta familia (`DflashForCausalLM`) ha pasado el control de calidad. El repositorio incluye, además de los dos shards GGUF del modelo, un proyector de visión en dos cuantizaciones (Q8_0 y F16), una plantilla de chat Jinja y binarios precompilados de llama.cpp para Windows y Linux.

La relevancia práctica es limitada pero concreta: se trata de un artefacto listo para ejecutar con llama.cpp en hardware de consumo, con soporte de visión y sin las restricciones de rechazo del modelo base, lo que interesa a quienes investigan comportamiento de modelos sin alinear o necesitan inferencia local. Sin embargo, la documentación técnica del propio modelo base es escasa en este repositorio y las afirmaciones del autor sobre modificaciones estructurales no están verificadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia declarada `DflashForCausalLM`, `model_type: dflash`; sin confirmar en el loader estándar) |
| Parámetros totales | 56.376.690.560 (dato de safetensors del modelo base); nominal 35B-A3B según el nombre |
| Parámetros activos | ~3B (según el sufijo A3B del nombre; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_XL (GGUF); proyector de visión en Q8_0 y F16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards), más mmproj GGUF para visión |
| Tamaño del repositorio | 88,7 GB |
| Descargas | 2.018 |
| Fecha de creación | 2026-12-06 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención densa y capas MoE, según la convención de nombres de la familia Qwen. El nombre "35B-A3B" indica 35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token, aunque el campo de safetensors del modelo base reporta 56,4 mil millones de parámetros, discrepancia que el repositorio no aclara. La model card declara la familia `DflashForCausalLM` con `model_type: dflash`, y la propia tabla de comprobaciones reconoce que el loader estándar de `transformers` no reconoce esa clase ("DflashForCausalLM does not exist in transformers"), lo que sugiere que el modelo solo es ejecutable mediante el binario precompilado de llama.cpp incluido en el repositorio.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base dentro de la información proporcionada. La modificación "abliterated" consiste en la edición de 78 tensores del primer shard (el resto de bytes son los originales de Unsloth), una intervención típica de abliteration que proyecta fuera las direcciones de rechazo. El segundo shard contiene la tabla de n-gram y es idéntico al de Unsloth. El autor incluye además una plantilla de chat propia ("Arrow 4.2.2 para Qwen4") y binarios de llama.cpp modificados (`llama-q4-cp4`) para Windows y Linux.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat Jinja incluida.
- Razonamiento y respuesta sin los rechazos del modelo alineado (comportamiento "uncensored").
- Capacidad de visión mediante el proyector `mmproj` en Q8_0 o F16 (procesamiento de imágenes junto a texto).
- Ejecución local mediante llama.cpp con los binarios precompilados incluidos.
- Soporte de servidor HTTP en el puerto 8080 mediante `llama-server`.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta modo de razonamiento extendido ni capacidades de audio.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Inferencia local sin censura: el modelo permite generar respuestas que el Qwen4 alineado rechazaría, útil para investigación sobre comportamiento de modelos abliterated y evaluación de robustez de alineamiento.
- Procesamiento de imágenes en local: con el proyector `mmproj-Q8_0.gguf` (610 MB) se puede describir, clasificar o extraer información de imágenes en un equipo de escritorio, sin depender de APIs externas.
- Despliegue de servidor conversacional en red local: el launcher arranca `llama-server` en el puerto 8080, lo que permite integrar el modelo en aplicaciones internas mediante HTTP.
- Análisis de documentos largos con contexto amplio: si el modelo base mantiene la ventana de contexto de la familia Qwen4, puede usarse para resumir y extraer información de textos extensos, aunque la longitud exacta no está documentada en este repositorio.
- Experimentación con cuantizaciones Q4_K_XL: el artefacto sirve para medir la degradación de calidad frente a cuantizaciones mayores en un MoE de este tamaño, comparando con los shards originales de Unsloth.
- Reproducción de entornos Windows/Linux con llama.cpp: los binarios y scripts incluidos permiten montar un entorno de pruebas reproducible sin compilar llama.cpp manualmente.
- Generación de contenido creativo sin restricciones temáticas: escritura de ficción o guiones que el modelo base filtraría, con la advertencia de que la calidad y coherencia pueden degradarse respecto al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente una tabla de comprobaciones de integridad del proceso de "bake" (stock-loader, base-identity, forward-reads-circuit, sha256-trace, leanify-trace, node-invariant, card), con estados mayoritariamente `fail` o `pending`, que no constituyen métricas de rendimiento del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: los dos shards GGUF suman aproximadamente 36,2 GB (24,7 GB + 11,5 GB), por lo que se necesita al menos 40 GB de VRAM para cargar el modelo completo en GPU, o bien descarga parcial a CPU.
- El proyector de visión añade 610 MB (Q8_0) o 899 MB (F16).
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU con 2×RTX 4090 (24 GB cada una) mediante offload parcial.
- No cabe en una única GPU de consumo de 24 GB a cuantización Q4_K_XL completa; sí podría ejecutarse con offload de capas a RAM del sistema.
- El launcher de referencia está pensado para un i7-12700H con 16 hilos, lo que indica que el autor espera ejecución híbrida CPU/GPU o íntegramente en CPU.
- Opciones de despliegue: llama.cpp mediante los binarios `llama-q4-cp4` incluidos; llama-server en el puerto 8080; también debería funcionar con Ollama o llama.cpp estándar si el formato GGUF es compatible, aunque no está verificado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated | ~35B (3B activos) | no disponible | apache-2.0 | GGUF Q4_K_XL | Abliterated, visión, binarios incluidos |
| unsloth/Qwen4-35B-A3B-GGUF | ~35B (3B activos) | no disponible | apache-2.0 | GGUF | Modelo base sin abliterar, cuantizaciones oficiales de Unsloth |
| Qwen4-35B-A3B (original) | ~35B (3B activos) | no disponible | apache-2.0 (según este repo) | safetensors | Modelo alineado de referencia, sin modificar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La model card reconoce que el loader estándar de `transformers` no soporta la familia `DflashForCausalLM`, por lo que el modelo depende de los binarios modificados incluidos y no es portable a vLLM, TGI u otras pilas estándar sin trabajo adicional.
- Las afirmaciones anteriores del autor sobre circuitos SHA-256, QWork/1 o Leanify/1 incrustados en los pesos han sido retiradas; no deben asumirse capacidades criptográficas o de verificación en el modelo.
- La abliteration degrada la coherencia y la seguridad: el modelo puede generar contenido dañino, ilegal o incorrecto sin filtros, lo que exige supervisión humana en cualquier despliegue.
- Riesgo elevado de alucinación, agravado por la cuantización Q4_K_XL y por la modificación de 78 tensores.
- No hay información sobre sesgos específicos ni sobre idiomas soportados; la plantilla de chat propia puede alterar el comportamiento respecto al modelo base.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen4 puede tener condiciones adicionales que este repositorio no detalla; conviene verificar la licencia del modelo original antes de producción.
- La discrepancia entre los 35B nominales del nombre y los 56,4B reportados en safetensors no está explicada y debe verificarse antes de dimensionar hardware.
- El repositorio incluye binarios ejecutables (`.tar.xz`, `.ps1`, `.sh`) que conviene auditar antes de ejecutar en entornos de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF-Qwencoin
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
