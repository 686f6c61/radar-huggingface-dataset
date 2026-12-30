# Quat3rnion/NemoChonk-Nano-95B-A7B-Preview-Halogen-Loom

## Resumen

NemoChonk Nano 95B-A7B Preview — Halogen Loom es una conversion de solo pesos (weights-only) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, una arquitectura MoE multimodal de Mistral con 95.000 millones de parametros totales y 7.000 millones activos por token, orientada a tareas de imagen-texto-a-texto (Pixtral). El autor de la conversion es Quat3rnion, que la prepara para el runtime Halogen (Loom 0.3.0) desarrollado por peonist-ai y optimizado para la iGPU AMD Strix Halo (gfx1151).

El repositorio no contiene codigo del runtime: solo entrega los pesos cuantizados en precision mixta (MXFP4 para expertos enrutados, W4-N16K16 para densas de prefill, Q4_0 alineado para decodificacion y cabezal LM), con un total de 19 ficheros safetensors y unos 54,8 GiB en disco (52,5 GiB de texto vivo). El objetivo es ejecutar un MoE de 95B en hardware consumer con memoria unificada, reduciendo peso y ancho de banda frente a BF16.

Es relevante porque combina tres piezas que rara vez coinciden en un mismo artefacto: ventana de contexto anunciada de 1M tokens, soporte multimodal con vision (codificador Pixtral en BF16) y decodificacion especulativa mediante MTP y DFlash2 adaptativo, todo empaquetado para un backend especifico de Strix Halo. La licencia es la Mistral 5 Ecosystem Open-Weight License, que hay que revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tags: pixtral, mtp, dflash2); arquitectura interna detallada no disponible |
| Parametros totales | 95B (segun nombre del modelo base) |
| Parametros activos | 7B (segun nombre del modelo base) |
| Longitud de contexto | 1M tokens anunciados en tags (`1m-context`); en la card se menciona un LM head objetivo de 262K |
| Tipos de cuantizacion | Precision mixta: MXFP4 sin perdida en expertos enrutados, W4-N16K16 (4,0625 bpw) en densas de prefill, Q4_0 alineado en decodificacion, Q4_0 uniforme en proyecciones `w_beta`/`w_decay`, BF16/F32 en normas, convoluciones, embeddings, salida de vision y MTP |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other` en Hugging Face) |
| Formato de pesos | safetensors (`parameter/*.safetensors`, 19 ficheros, ~54,8 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral con 95B totales y 7B activos por token, con capacidad de entrada de imagen (etiqueta pixtral) y decodificacion especulativa MTP. La conversion de Quat3rnion reorganiza los pesos en 12 shards `layers_00`..`layers_66` que agrupan expertos enrutados MXFP4 coalescidos junto a normas y convoluciones en BF16/F32; un shard `n16.safetensors` (1,50 GiB) con densas de prefill en W4-N16K16 que aplica rotacion de Sylvester `H_128` sobre las proyecciones no `w2` y recorte MSE de 5 puntos, ahorrando 4,41 GiB frente a BF16; y un shard `aq.safetensors` (2,29 GiB) con decodificacion densa en Q4_0 alineado y el cabezal LM de 262K construido como `@q1k_table` en tiempo de carga. Los shards restantes cubren `q4_tiny.safetensors` (5,3 MiB, 64 proyecciones `w_beta`/`w_decay` en Q4_0 uniforme), `io.safetensors` (1,60 GiB, embeddings BF16, norma final y `wide_residual_readout.read_logit`, con `output.weight` BF16 eliminado), `index.safetensors` (35 MiB), `mtp.safetensors` (1,80 GiB) y `vision.safetensors` (3,11 GiB, codificador Pixtral en BF16).

No se documentan en la informacion disponible detalles sobre volumen de tokens de entrenamiento, composicion del dataset, ni si la alineacion del modelo base uso RLHF, DPO u otro metodo. La innovacion tecnica destacable de esta ficha es la cuantizacion asimetrica por etapa (prefill vs. decodificacion) con rotacion de Hadamard y recorte MSE, junto con el soporte de borrador especulativo adaptativo DFlash2 y hasta 16 lanes concurrentes mediante `--slots 16` en el instalador de Halogen.

## Capacidades

- Generacion de texto y razonamiento en un MoE de 95B con 7B activos, orientado a un equilibrio entre calidad y coste por token.
- Entrada de imagen y texto (pipeline `image-text-to-text`), con codificador Pixtral en BF16 para tareas de vision-lenguaje.
- Contexto largo anunciado de 1M tokens, pensado para documentos extensos y conversaciones de muchos turnos.
- Decodificacion especulativa integrada: MTP en el modelo base y DFlash2 adaptativo como borrador opcional.
- Soporte de plantilla con hasta 16 lanes concurrentes en el runtime Halogen.
- Capacidades de tool calling y agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se listan idiomas en la ficha de Hugging Face.

## Casos de uso

- Analisis de documentos largos con imagenes intercaladas: informes financieros, expedientes o papers con figuras que requieren cruzar texto e imagenes dentro de una ventana anunciada de 1M tokens, aprovechando el codificador Pixtral y el MoE de 7B activos.
- Asistente tecnico con diagramas: soporte a desarrolladores que adjuntan diagramas de arquitectura, capturas de error o esquemas de red y necesitan explicaciones ligadas al texto del repositorio.
- Procesamiento batch de PDF escaneados en un solo nodo Strix Halo: el runtime Loom con `--slots 16` permite mantener varias lanes concurrentes sobre memoria unificada, reduciendo el coste por pagina frente a descargar a un servicio en la nube.
- Prototipado de agentes de vision en local: equipos que validan pipelines de image-text-to-text en hardware consumer AMD antes de escalar a GPU de centro de datos, usando esta conversion como checkpoint de referencia.
- Extraccion estructurada de informacion de capturas y formularios: el modelo recibe imagen junto a texto de contexto y devuelve campos normalizados, con la ventaja de no enviar datos sensibles fuera del equipo.
- Evaluacion comparativa de cuantizaciones: investigadores que miden el impacto de MXFP4 + W4-N16K16 + Q4_0 frente a BF16 en tareas multimodales sobre el mismo modelo base, usando los shards y scripts de packing del proyecto Halogen.
- Aceleracion de inferencia con decodificacion especulativa: escenarios interactivos donde el borrador DFlash2 adaptativo (`--dflash`) reduce la latencia de generacion de secuencias largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan aproximadamente 54,8 GiB en disco y unos 52,5 GiB de texto vivo, segun la card; el pico de inferencia sera mayor por el KV cache, especialmente con contexto de 1M tokens.
- GPU objetivo: AMD Strix Halo con iGPU `gfx1151`, para la que se prepara especificamente esta conversion.
- GPU NVIDIA: no se documenta compatibilidad con A100, H100 ni RTX 4090 en la informacion disponible; el formato de pesos y el runtime apuntan a la ruta AMD.
- Hardware consumer: encaja en equipos Strix Halo con memoria unificada de 128 GB; no cabe en GPUs consumer de 24 GB como la RTX 4090 por el tamano de pesos.
- Despliegue: runtime Halogen / Loom 0.3.0 (programa en peonist-ai/textiles, subcarpeta `programs/Quat3rnion/nemochonk`), instalado con `tools/install.py`; se mencionan las opciones `--dflash` y `--slots 16`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles numericamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Halogen-Loom | 95B totales / 7B activos | 1M anunciados | Mistral 5 Ecosystem Open-Weight | Hugging Face, solo pesos para Halogen |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B | No disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face, pesos originales |
| Alternativas de mismo tipo en hardware AMD | No disponible | No disponible | No disponible | No disponible |

El resto de la comparativa frente a otros modelos MoE multimodales (por ejemplo, de la familia Mistral Pixtral o Qwen) no puede completarse con los datos proporcionados, por lo que se marca como no disponible.

## Limitaciones y advertencias

- Es un repositorio de solo pesos: sin el runtime Halogen y los ficheros de programa, tokenizer y scripts de packing de peonist-ai/textiles el artefacto no es directamente utilizable en otros ecosistemas.
- La cuantizacion MXFP4 y W4-N16K16, aunque sin perdida declarada y con rotacion de Hadamard y recorte MSE, introduce aproximaciones que conviene validar con evaluaciones propias en las tareas objetivo.
- La ventana de 1M tokens es una etiqueta anunciada; la card menciona un cabezal LM de 262K, por lo que el alcance efectivo de contexto requiere verificacion empirica.
- La licencia Mistral 5 Ecosystem Open-Weight License es una licencia propietaria con condiciones; debe revisarse el fichero LICENSE antes de uso comercial o redistribucion.
- No se listan idiomas soportados ni resultados de sesgos o evaluaciones de seguridad en la informacion disponible; el riesgo de alucinacion habitual en modelos de este tamano no se cuantifica.
- La disponibilidad de tool calling, agentes y rendimiento en tareas de codigo o matematicas no esta documentada.
- Dependencia fuerte de la plataforma Strix Halo (`gfx1151`): el rendimiento en otras GPUs no esta garantizado.
- El repositorio presenta cero descargas en el momento de la consulta, lo que implica poco rodaje y escasa validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Quat3rnion/NemoChonk-Nano-95B-A7B-Preview-Halogen-Loom
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/Quat3rnion/NemoChonk-Nano-95B-A7B-Preview-Halogen-Loom/blob/main/LICENSE
- Repositorio Halogen (textiles): https://github.com/peonist-ai/textiles
- Carpeta del programa: https://github.com/peonist-ai/textiles/tree/main/programs/Quat3rnion/nemochonk
