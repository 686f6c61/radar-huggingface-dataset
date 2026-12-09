# ZeroYeanyi/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-Basalt es un paquete de pesos en formato `.basalt` para el motor de inferencia Basalt, derivado por conversion directa del checkpoint NVFP4 `dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4`. El modelo subyacente es un transformer de tipo Mixture-of-Experts (arquitectura `qwen4exp`) con 35 mil millones de parametros totales y aproximadamente 4 mil millones activos por token, afinado para eliminar los filtros de rechazo del modelo base Qwen4-35B-A3B. Lo publica el usuario ZeroYeanyi como empaquetado listo para servir, no como un nuevo entrenamiento.

La relevancia de esta ficha es fundamentalmente practica: el autor reporta ejecutar el modelo a 120-129,6 tok/s de decodificacion y 3236 tok/s de prefill en una GPU de portatil con solo 12 GB de VRAM (RTX 5070 Ti Laptop), gracias a la cuantizacion NVFP4 de los expertos y a una capa de decodificacion especulativa MTP incluida en el paquete. Es, por tanto, un ejemplo de como un MoE de 35B puede caber y rendir en hardware de consumo de gama alta reciente.

La contrapartida es una dependencia de hardware muy estricta: Basalt requiere instrucciones FP4 nativas de la arquitectura Blackwell (sm_120), de modo que las GPU Ampere y Ada (series RTX 30 y 40) no pueden ejecutarlo. Ademas, la licencia del checkpoint upstream (DealignAI Community Model License v0.3) restringe el hosting de inferencia para terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, familia `qwen4exp`, 40 capas, 256 expertos (8 activos por token), PLE de ancho 128 |
| Parametros totales | 35B (aproximado, segun denominacion del modelo) |
| Parametros activos | ~4B (denominacion A3B; la model card indica 4B activos) |
| Longitud de contexto | Hasta 131072 tokens en el ejemplo de servicio (`--max-context 131072`); mediciones realizadas a 8K |
| Tipos de cuantizacion | NVFP4 en expertos; int8 en KV cache (`--kv int8`); copias int8/fp8 de cabeza y proyecciones (`head_i8`, `hc_fp8`) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | DealignAI Community Model License v0.3 (base Qwen4-35B-A3B en Apache 2.0) |
| Formato de pesos | `.basalt` (paquete unico de 41,11 GiB), no safetensors ni GGUF |
| Tamano del repositorio | 44,7 GB |
| Vision | Codificador visual incluido en el paquete; desactivado por defecto (`--vision off`), activable con `--vision dynamic` |
| Decodificacion especulativa | Capa MTP incluida (`--spec 8`), desactivable con `--spec 0` |
| Motor de inferencia | Basalt (licencia MIT) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de 40 capas con 256 expertos y 8 expertos activos por token, identificado internamente como `qwen4exp`. El checkpoint upstream incorpora una tabla PLE de ancho 128, dato relevante porque difiere de la del paquete oficial de Qwen (ancho 160), lo que indica que el modelo uncensored no es un simple fine-tuning del original sino una variante con estructura propia. El paquete Basalt conserva la estructura del checkpoint: capas densas, pesos de expertos en NVFP4 con su fichero de layout, tensores del resto del modelo en formato GGUF interno, tokenizer y chat template, capa de borrador MTP y torre de vision.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del checkpoint upstream en la informacion proporcionada. El proceso de conversion documentado es puramente de formato: `tools/convert/convert.py` transforma el checkpoint en un paquete `.basalt` sin alterar los valores de los pesos, y el autor advierte explicitamente de que no debe usarse `--sections-from` con el paquete oficial por la discrepancia de ancho de la tabla PLE.

## Capacidades

- Generacion de texto en chino e ingles.
- Razonamiento y conversacion multi-turno con contexto de hasta 131072 tokens.
- Procesamiento de imagenes mediante el codificador visual incluido, activable con `--vision dynamic` (consume VRAM adicional).
- Decodificacion especulativa mediante capa MTP integrada, que acelera la generacion sin necesidad de un modelo borrador externo.
- Comportamiento "uncensored": el afinado upstream elimina los rechazos por defecto del modelo base, lo que amplia el rango de respuestas generadas.
- Servicio como API local compatible con el motor Basalt (`basalt serve`, endpoint HTTP en el puerto configurado).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso nativo: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatil con GPU Blackwell de 12 GB: el escenario medido por el autor. Un desarrollador puede servir el modelo en una RTX 5070 Ti Laptop con 32 GB de RAM y obtener ~120 tok/s de decodificacion, suficiente para asistentes interactivos sin depender de la nube.
- Prototipado de aplicaciones de chat con contexto largo: con `--max-context 131072` y KV cache en int8, el modelo puede mantener conversaciones o analizar documentos extensos en una sola sesion, aunque el rendimiento medido corresponde a 8K de contexto.
- Procesamiento de documentos con imagenes: activando `--vision dynamic`, el codificador visual permite extraer informacion de capturas, diagramas o paginas escaneadas, asumiendo el coste extra de VRAM.
- Generacion de texto sin filtros para investigacion: el caracter uncensored lo hace util para estudiar comportamiento de modelos sin rechazos, red teaming controlado y analisis de sesgos, siempre con revision humana.
- Evaluacion comparativa de cuantizacion NVFP4 frente a GGUF: el autor senala que las versiones publicas existentes son GGUF para llama.cpp, por lo que este paquete sirve para medir la diferencia de throughput entre ambos formatos en el mismo hardware.
- Despliegue de un endpoint HTTP interno: `basalt serve` expone el modelo con alias y puerto configurables, adecuado para integrarlo en herramientas internas de un equipo con hardware Blackwell.
- Pruebas de decodificacion especulativa: comparar `--spec 8` frente a `--spec 0` permite cuantificar la ganancia de la capa MTP en un flujo de produccion concreto.

## Benchmarks y rendimiento

El autor publica mediciones de inferencia (no de calidad) en RTX 5070 Ti Laptop con 12 GB de VRAM y 32 GB de RAM, contexto de 8K y `--kv int8`:

| Metrica | Valor |
|---|---|
| Decodificacion (contexto corto) | 120,0 tok/s |
| Decodificacion (contexto largo) | 129,6 tok/s |
| Prefill | 3236 tok/s |
| Pico de VRAM | 11,1 GiB |
| RSS del proceso | 16,7 GiB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU: exclusivamente NVIDIA Blackwell (sm_120), es decir, RTX 50 series o DGX Spark. Las series RTX 30 (Ampere) y RTX 40 (Ada) no pueden ejecutar Basalt porque dependen de las instrucciones FP4 de Blackwell.
- VRAM: minimo 12 GB; el pico medido es de 11,1 GiB con contexto de 8K y KV en int8.
- RAM: minimo 32 GB; el RSS medido es de 16,7 GiB.
- Almacenamiento: el paquete ocupa 41,11 GiB (repositorio de 44,7 GB).
- Despliegue: motor Basalt (`basalt serve`), con parametros recomendados `--expert-cache auto`, `--vram-reserve-mib 700`, `--ram-reserve-mib 1024`, `--max-running 1` y `--spec 8`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.basalt` es propio del motor.
- Latencia y throughput: ver tabla de benchmarks. El autor advierte de que, con solo 12 GB, ejecutar otras aplicaciones que consuman VRAM puede impedir el llenado completo de los bloques de expertos y degradar gravemente la velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Hardware | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4-Basalt | 35B totales, ~4B activos | hasta 131072 (medido a 8K) | `.basalt` / Basalt | Solo Blackwell, 12 GB VRAM | DealignAI Community v0.3 |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 (upstream) | 35B totales, ~4B activos | no disponible | NVFP4 (checkpoint) | Requiere motor compatible con NVFP4 | DealignAI Community v0.3 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~4B activos | no disponible | safetensors | GPU con suficiente VRAM | Apache 2.0 |
| Versiones GGUF del mismo modelo (llama.cpp) | 35B totales, ~4B activos | no disponible | GGUF / llama.cpp | CPU, GPU con offload parcial o total | segun publicador |

No se dispone de datos de rendimiento de calidad para establecer una comparacion cuantitativa con alternativas; la comparacion anterior se limita a formato, hardware y licencia.

## Limitaciones y advertencias

- Dependencia total del motor Basalt y del formato `.basalt`: no hay pesos en safetensors ni GGUF en este repositorio, lo que limita la portabilidad.
- Requiere GPU Blackwell; el modelo es inutilizable en Ampere, Ada, Turing o hardware no NVIDIA.
- Con 12 GB de VRAM, la convivencia con otras aplicaciones que usen GPU provoca degradacion severa del rendimiento por fallo en el llenado de expertos.
- El caracter uncensored implica mayor probabilidad de generar contenido inapropiado, ofensivo o factualmente incorrecto; requiere moderacion y supervision en cualquier uso con usuarios finales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta documentado.
- Licencia DealignAI Community Model License v0.3: permite uso personal, de investigacion y comercial interno, pero el hosting de inferencia para terceros exige un acuerdo separado con DealignAI.
- Modelo con 0 descargas y 0 likes en el momento de la consulta, creado en diciembre de 2026: sin validacion de la comunidad ni historial de uso.
- El rendimiento medido por el autor corresponde a un unico equipo y a 8K de contexto; no hay datos a 131072 tokens.
- El proceso de conversion advierte de incompatibilidades con el paquete oficial de Qwen por diferencias en la tabla PLE; mezclar secciones de ambos rompe la carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZeroYeanyi/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Checkpoint upstream: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Licencia upstream: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4/blob/main/LICENSE
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt: https://basalt.jgulfo.com
