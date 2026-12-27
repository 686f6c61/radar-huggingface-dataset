# Nolondil/Qwen3.5-9B-Abliterix-MTP-GGUF

## Resumen

Qwen3.5-9B-Abliterix-MTP-GGUF es un paquete de cuantizaciones GGUF publicado por el usuario Nolondil a partir de los pesos abliterated `wangzhang/Qwen3.5-9B-abliterated`, derivados a su vez de `Qwen/Qwen3.5-9B`. El autor ha reinsertado en el checkpoint la cabeza de prediccion multi-token (MTP) oficial de Qwen, que el modelo base abliterated no incluia, y ha convertido el resultado a GGUF usando `llama.cpp` build b12292 con una importance matrix de terceros.

La relevancia de esta ficha es de nicho: no es un modelo nuevo, sino una redistribucion empaquetada para inferencia local en `llama.cpp` y en la aplicacion movil PocketPal AI. El interes tecnico esta en dos decisiones de diseno: incrustar la cabeza MTP en el mismo fichero (unos 161 MB extra frente a los 2,43 GB de un fichero draft Q8_0 separado) y mantener los tensores de atencion lineal sin fusionar (`attn_qkv`, `attn_gate`, `ssm_beta`, `ssm_alpha`) para conservar compatibilidad con builds concretos de `llama.cpp`.

Se ofrecen dos cuantizaciones: IQ4_XS (5,34 GB) y Q3_K_M (4,76 GB), pensadas para telefonos con 12 GB de RAM y contexto de 4K a 8K. El autor reporta una divergencia KL de 0,0105 respecto al modelo base, dato que corresponde a los pesos abliterated y no al proceso de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal (tensores SSM: `ssm_beta`, `ssm_alpha`) y cabeza MTP; 33 bloques segun metadatos (`block_count = 33`, 32 capas de tronco mas `blk.32` MTP) |
| Parametros totales | 9B segun la nomenclatura del modelo base; recuento no verificado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el autor recomienda 4K-8K en telefonos con 12 GB de RAM |
| Tipos de cuantizacion | IQ4_XS (5.344.243.936 bytes) y Q3_K_M (4.758.843.616 bytes), generadas con importance matrix; `blk.32.nextn.eh_proj.weight` en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (destinado a `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B: un transformer con capas de atencion lineal expresadas como tensores SSM separados, mas una cabeza MTP opcional (`qwen35.nextn_predict_layers = 1`). Sobre los pesos abliterated de `wangzhang` se injertaron los 15 tensores BF16 oficiales `mtp.*` extraidos de `Qwen/Qwen3.5-9B`, de modo que la comprobacion del draft durante la decodificacion especulativa queda resuelta dentro del propio fichero GGUF.

El proceso de abliteration corresponde al metodo Abliterix aplicado por `wangzhang`; la model card reporta una divergencia KL de 0,0105 frente al modelo base, sin detallar el dataset de calibracion ni el numero de tokens empleados. No hay informacion sobre datos de entrenamiento, fase de RLHF o DPO en la documentacion disponible. La cuantizacion se realizo con `llama.cpp` b12292 (commit `af6b5243d6871923dfecbe06814bd566d9dc383b`) usando la importance matrix de `mradermacher/Qwen3.5-9B-abliterated-i1-GGUF` conservando los nombres originales de los tensores. La conversion es solo de texto: el codificador de vision (mmproj) no esta incluido.

## Capacidades

- Generacion de texto conversacional en formato GGUF para `llama.cpp`; el pipeline concreto no esta declarado en la ficha de Hugging Face.
- Decodificacion especulativa mediante la cabeza MTP incrustada (`--spec-type draft-mtp` en `llama.cpp`), sin necesidad de fichero draft separado.
- Ejecucion en dispositivos moviles via PocketPal AI v1.25.1 (`llama.rn` 0.13.0-rc.11), con la advertencia del autor de que en CPUs moviles lentas (Snapdragon 8 Gen 1) es mas rapido desactivar la decodificacion especulativa.
- Compatibilidad con builds mas recientes de `llama.cpp` (verificado en b13725), que recurren al layout sin fusionar de los tensores de atencion lineal.
- No se documentan capacidades de vision (el codificador mmproj no se incluye), ni de tool calling, agentes, audio o modo de razonamiento. Los idiomas soportados no estan indicados.

## Casos de uso

- Inferencia local en telefono: cargar directamente IQ4_XS o Q3_K_M en PocketPal AI para asistentes conversacionales sin conexion; el autor recomienda 4K-8K de contexto con 12 GB de RAM.
- Experimentacion con decodificacion especulativa: usar `llama-cli -m ... --spec-type draft-mtp` para medir la ganancia de la cabeza MTP incrustada frente a un draft file separado de 2,43 GB.
- Investigacion sobre abliteration: evaluar en local el efecto de la ablacion de rechazos (KL 0,0105 reportada) en tareas de generacion abierta.
- Despliegue en estaciones de trabajo sin GPU: los dos ficheros (4,76 y 5,34 GB) caben en RAM de portatiles convencionales para prototipos de chat.
- Integracion en pipelines `llama.cpp` existentes: al seguir los nombres sin fusionar `attn_qkv`, `attn_gate`, `ssm_beta` y `ssm_alpha`, encaja en entornos ya fijados a b12292 o versiones posteriores con fallback.
- Banco de pruebas de cuantizacion con importance matrix: comparar IQ4_XS frente a Q3_K_M con la misma imatrix de mradermacher para medir perdida de calidad por byte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la divergencia KL de 0,0105 reportada por el autor de los pesos abliterated respecto al modelo base, que no constituye un benchmark de tareas.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 5,34 GB para IQ4_XS y 4,76 GB para Q3_K_M, mas la memoria de la cache KV segun el contexto elegido.
- Dispositivos moviles: el autor ha probado en Snapdragon 8 Gen 1 y recomienda contexto de 4K a 8K en telefonos con 12 GB de RAM.
- GPU de escritorio: no se especifican modelos recomendados; los ficheros de ~5 GB caben con holgura en GPUs consumer con 8 GB o mas.
- Opciones de despliegue: `llama.cpp` (CLI con `--spec-type draft-mtp`) y PocketPal AI v1.25.1 (`llama.rn` 0.13.0-rc.11). No se mencionan vLLM, TGI, Ollama ni otros runtimes.
- Latencia y throughput: no disponibles; el autor indica cualitativamente que en CPUs moviles con poco margen termico la decodificacion especulativa resulta mas lenta que desactivarla, y que en GPU o CPUs de escritorio rapidas conviene activarla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nolondil/Qwen3.5-9B-Abliterix-MTP-GGUF | 9B (no verificado) | no disponible (4K-8K recomendado en movil) | GGUF IQ4_XS / Q3_K_M | Apache-2.0 | MTP incrustada, solo texto |
| wangzhang/Qwen3.5-9B-abliterated | 9B | no disponible | pesos originales | no disponible en esta ficha | Sin cabeza MTP; origen de los pesos |
| mradermacher/Qwen3.5-9B-abliterated-i1-GGUF | 9B | no disponible | GGUF i1 | no disponible en esta ficha | Sin MTP incrustada; fuente de la importance matrix |
| Qwen/Qwen3.5-9B | 9B | no disponible | pesos oficiales (BF16) | Apache-2.0 (segun la ficha de este repo) | Modelo oficial, incluye tensores MTP y vision; no abliterated |

## Limitaciones y advertencias

- Alucinacion: es un modelo de 9B cuantizado a 4 y 3 bits; la cuantizacion Q3_K_M introduce perdida adicional de calidad frente a IQ4_XS.
- Abliteration: los pesos han sido modificados para reducir rechazos; cabe esperar menor adherencia a directrices de seguridad y sesgos no evaluados. No hay evaluaciones publicadas de seguridad.
- Sin vision: el codificador mmproj no esta incluido, por lo que el modelo es solo de texto aunque el base Qwen3.5-9B sea multimodal.
- Idiomas: no se documenta la cobertura linguistica; conviene verificarla antes de usar en produccion multilingue.
- Compatibilidad fragil: los tensores de atencion lineal sin fusionar dependen de builds concretos de `llama.cpp` (b12292 verificado; b13725 con fallback). Runtimes distintos de `llama.cpp` o `llama.rn` pueden no cargar el fichero.
- MTP dormida: si se desactiva la decodificacion especulativa, la cabeza MTP incrustada no aporta nada y solo ocupa espacio.
- Confianza de la fuente: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el recuento de parametros no esta verificado y el autor no publica evaluaciones propias.
- Licencia: Apache-2.0 declarada en el repo, pero conviene comprobar las condiciones de los pesos base y de la importance matrix antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nolondil/Qwen3.5-9B-Abliterix-MTP-GGUF
- Modelo base abliterated: https://huggingface.co/wangzhang/Qwen3.5-9B-abliterated
- Modelo oficial Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Importance matrix: https://huggingface.co/mradermacher/Qwen3.5-9B-abliterated-i1-GGUF
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
