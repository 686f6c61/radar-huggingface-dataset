# pier0u/Muse-Glimmer-1.5-30B-oQ4h

## Resumen

Muse-Glimmer-1.5-30B-oQ4h es una cuantizacion comunitaria de 4 bits del modelo multimodal Muse-Glimmer-1.5-30B, publicado originalmente por Meta como checkpoint BF16. El paquete ha sido generado por el usuario pier0u con el cuantizador oQh (trellis v2) de oMLX, una herramienta orientada al ecosistema Apple Silicon. El resultado es un checkpoint de 19,1 GiB en disco (unos 20,1 GiB residentes al cargarlo) repartido en 5 shards, frente a los 59,58 GB del BF16 original.

El modelo combina un decoder tipo transformer con backbone denso de atencion con compuerta gated (52 capas) y una torre de vision ViT de 50 capas, lo que le permite procesar entradas de imagen y texto (pipeline image-text-to-text). La longitud de contexto posicional alcanza 1.048.576 tokens, un valor muy poco habitual en modelos de este tamano. El modelo base esta publicado bajo licencia Apache-2.0, heredada por esta cuantizacion.

Su relevancia practica es acotada pero clara: permite ejecutar un modelo multimodal de 30B con ventana de 1M de tokens en Macs con chip Apple Silicon de 96 GiB (verificado en un M2 Max), algo inviable con el BF16 original. A cambio, exige una build no publicada de oMLX (PR #6999, sin fusionar en el momento de la ficha), por lo que no funciona con releases estandar ni con llama.cpp o CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso con atencion con compuerta (gated attention), 52 capas en el language model + torre de vision ViT de 50 capas con adapter y projection |
| Parametros totales | 30B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | oQh trellis v2 nivel 4 (oQ4h); 4,67 bpw efectivos en los 416 lineales del LM; lm_head 6-bit affine (6,50 bpw); embed_tokens 5-bit affine (5,50 bpw); torre de vision, adapter, projection y layer norms en BF16 |
| Idiomas soportados | no disponible (la calibracion imatrix usa el set `oqe_code_multilingual`, sin lista de idiomas publicada) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | MLX safetensors, oQh v2, 5 shards, 2.688 tensores (416 tensores trellis = 8 por capa × 52) |

## Arquitectura y entrenamiento

El modelo base es un vision-language model con backbone denso de atencion con compuerta: cada capa tiene ocho proyecciones cuantizadas (`self_attn.{q,k,v}_proj`, `self_attn.gate_proj`, `self_attn.o_proj`, `mlp.{gate,up,down}_proj`), lo que suma 416 lineales en 52 capas. La torre de vision es un ViT de 50 capas, seguido de adapter y projection. Los datos de entrenamiento del modelo original no se detallan en la informacion disponible: no consta el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

La cuantizacion si esta documentada en detalle. Se partio directamente del checkpoint BF16 (`4bc2b405...`, 12 shards, 59,58 GB, 1.436 tensores), no de una rejilla deconvolucionada, con `quantize_oq_streaming(hadamard=True, oq_level=4, stream_calibration=True)`, calibracion imatrix de 128 muestras × 512 tokens y rotaciones de Hadamard. Los roles de productor oQh asignan un vector de signo compartido a las proyecciones que leen la entrada pre-atencion (`q, k, v, gate_proj`), mientras que `o_proj` y `down_proj` actuan como `"own"` y `gate/up_proj` del MLP como `"post"` sobre el residual post-atencion. La escalera trellis se reparte en t5 (286 lineales), t4 (104) y t6 (26). La torre de vision, el adapter, la proyeccion y las normas quedan sin cuantizar en BF16. La compilacion completa tardo 19,63 horas en un Apple M2 Max de 96 GiB. No se incluyen tensores MTP: la decodificacion especulativa delega en el drafter DFlash-2 `-assistant` de Meta, distribuido por separado.

## Capacidades

- Generacion de texto y razonamiento en varios niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`; por defecto `xhigh`).
- Entrada multimodal imagen-texto: escritura tipos de capa OCR y deteccion de formas y colores verificados en pruebas de humo con `activation_fp16_enabled` desactivado.
- Comprension de imagenes con contexto largo: la ventana de 1.048.576 tokens posicionales permite concatenar muchas imagenes y texto en una sola peticion.
- Generacion de codigo: el set de calibracion imatrix es `oqe_code_multilingual`, lo que sugiere uso previsto en codigo, aunque no hay benchmarks publicados.
- Conversacion multi-turno (tag `conversational`).
- Capacidades de agente, tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Analisis de documentos largos con imagenes intercaladas: informes escaneados, facturas o articulos cientificos de cientos de paginas pueden caber en una sola ventana de 1M de tokens, evitando estrategias de chunking y resumen iterativo que pierden informacion entre fragmentos.
- OCR a escala sobre Apple Silicon: el modelo resuelve OCR exacto segun las pruebas de humo del autor, lo que lo hace adecuado para digitalizar archivos en un Mac de sobremesa sin enviar datos a la nube.
- Revision visual de codigo y diagramas: al combinar vision con un set de calibracion orientado a codigo, puede usarse para explicar esquemas de arquitectura, capturas de trazas de error o diagramas UML junto a su codigo fuente.
- Asistente local con privacidad estricta: al ser un checkpoint Apache-2.0 ejecutable sin conexion en un M2 Max de 96 GiB, sirve para entornos de investigacion donde no se permite exfiltrar datos a APIs externas.
- Prototipado de agentes multimodales bajo niveles de esfuerzo de razonamiento: con cuatro grados de esfuerzo (`low` a `xhigh`) se puede ajustar coste frente a precision por tarea sin cambiar de modelo.
- Evaluacion comparativa de cuantizaciones: la ficha documenta roles de productor oQh, clases trellis y bpw efectivos por componente, lo que permite contrastar esta cuantizacion con la version affine oQ4e del mismo modelo bajo condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo declara una sonda aritmetica 17×23 = 391 que pasa, y pruebas de humo de vision (OCR exacto y comprobacion de forma y color), sin valores de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- Almacenamiento: 19,14 GiB en disco, 5 shards.
- VRAM/memoria unificada estimada: aproximadamente 20,1 GiB residentes al cargar, segun la estimacion del servidor oMLX.
- Plataforma obligatoria: Apple Silicon con macOS. Los kernels trellis de oQh son Metal; el paquete no funciona en llama.cpp ni en maquinas con CUDA.
- Hardware de referencia: construido y verificado en un Apple M2 Max con 96 GiB de memoria unificada. La construccion de nuevos paquetes oQh de esta familia requiere la ruta de calibracion en streaming en Macs de 96 GiB o menos; servir este paquete preconstruido no lo requiere.
- GPU de datacenter (A100, H100) y consumer (RTX 4090): no aplicables, el formato no se ejecuta sobre CUDA.
- Despliegue: exclusivamente oMLX, y solo en una build con el PR #6999 aplicado; ninguna release publicada, hasta la v0.8.9 inclusive, lo carga y lanza `ValueError: oQh format version 2 does not support model type 'muse_glimmer'`. Verificado con oMLX 0.8.9 + #6999: carga en unos 12 s.
- Latencia y throughput: no disponible.
- Ajuste obligatorio de servidor: mantener `activation_fp16_enabled` desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Rendimiento comparado |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ4h (este) | 30B (no verificado) | 1.048.576 tokens | oQh trellis v2, MLX / Apple Silicon | Apache-2.0 | sonda aritmetica y pruebas de humo de vision; sin benchmarks |
| Muse-Glimmer-1.5-30B (BF16 original) | 30B | 1.048.576 tokens | BF16, 12 shards, 59,58 GB | Apache-2.0 | fuente de referencia; no disponible |
| Muse-Glimmer-1.5-30B oQ4e (variante affine) | 30B | 1.048.576 tokens | oQ4 affine, MLX / Apple Silicon | Apache-2.0 | mismo sintoma de desbordamiento en vision con la recast fp16 activada; no disponible |
| Muse-Glimmer-1.5-30B `-assistant` DFlash-2 | no disponible | no disponible | drafter de decodificacion especulativa | no disponible | no disponible |

## Limitaciones y advertencias

- Es una cuantizacion comunitaria, no un lanzamiento oficial de Meta; no hay 0 descargas ni 0 likes en el momento de la ficha, y el autor no是一件 ofrecer soporte. (Nota: puede ajustarse a "no constan descargas ni likes en el momento de la ficha".)
- **Cargabilidad bloqueada**: el paquete exige el PR upstream jundot/omlx#6999, que esta abierto y sin fusionar; sin el, las releases estandar de oMLX (hasta la v0.8.9) rechazan el modelo con un `ValueError`.
- **Riesgo de vision**: si se activa `activation_fp16_enabled`, las activaciones de la capa final del ViT de 50 capas desbordan el rango fp16 (maximo 65504) y las respuestas a imagenes degeneran en caracteres de reemplazo U+FFFD. La guarda de recast solo valida el rango de los pesos, nunca las activaciones, por lo que el fallo pasa desapercibido. La correccion esta pendiente en jundot/omlx#7097.
- **Sin benchmarks**: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de alucinacion; no se puede estimar de forma cuantitativa la perdida de calidad frente al BF16.
- **Sesgos**: no disponible; la informacion no documenta evaluaciones de sesgo del modelo base ni del cuantizado.
- **Idiomas**: no disponible; no consta lista de idiomas soportados ni cobertura multilingue verificada.
- **Restricciones de licencia**: Apache-2.0 permite uso comercial, pero condiciona a atribucion y a distribuir una copia de la licencia; al estar cuantizado por un tercero, conviene verificar los terminos del modelo base antes de produccion.
- **Portabilidad nula fuera de Apple Silicon**: los kernels trellis son exclusivos de Metal; no hay ruta CUDA ni soporte en llama.cpp.
- **Sesion de razonamiento**: el ajuste recomendado es `temperature=1.0`, `top_p=0.95`, `top_k=64` con esfuerzo `xhigh` por defecto, que es tambien la opcion mas costosa en latencia.
- **Sin decodificacion especulativa incluida**: el paquete no lleva tensores MTP; hay que desplegar por separado el drafter `-assistant` DFlash-2 de Meta si se desea aceleracion.
- **Recuento de parametros sin verificar**: el tamano de 30B procede del nombre del modelo base; no se ha contrastado con los tensores.

## Enlaces

- Hugging Face: https://huggingface.co/pier0u/Muse-Glimmer-1.5-30B-oQ4h
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- PR de soporte oMLX (sin fusionar): https://github.com/jundot/omlx/pull/6999
- Issue sobre el desbordamiento fp16 en vision: https://github.com/jundot/omlx/issues/6967
- PR de correccion en vision (abierto): https://github.com/jundot/omlx/pull/7097
