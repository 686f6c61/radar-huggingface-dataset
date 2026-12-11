# Xylolabs/clef-flash-Tenstorrent-Tensix

## Resumen

Clef-Flash for Tenstorrent Tensix es una versión cuantizada del modelo Cloudflare/clef-flash, publicada por Xylolabs y optimizada para su ejecución en NPUs de Tenstorrent de las familias Wormhole y Blackhole mediante el stack tt-metal y TT-NN. No se trata de un modelo generativo al uso, sino de un modelo de decisión y clasificación de texto que evalúa en una sola pasada de inferencia todas las opciones permitidas de un conjunto de preguntas estructuradas sobre un estado dado (por ejemplo, los campos de una factura).

El modelo base procede de Cloudflare y la cuantización la firma Xylolabs, que aplica block floating point de 4 bits (bfloat4_b) en las proyecciones de atención, DeltaNet y MLP, manteniendo el resto de pesos en bf16. El resultado ocupa 9,12 GB empaquetados en el formato propio `bfp4/`, con una divergencia media de KL frente a BF16 de 0,0084616933, lo que indica una degradación muy contenida para una cuantización de 4 bits.

La relevancia de esta ficha está en que muestra un caso real de despliegue de modelos en hardware alternativo a las GPU: pesos preparados para tesselado Tensix, scripts de empaquetado y verificación, y una API de inferencia que devuelve distribuciones de probabilidad por opción. La licencia Apache 2.0, heredada del modelo original, facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con componentes DeltaNet y MLP, modelo de decisión y clasificación (no generativo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como cifra oficial; los registros de evaluación cubren de 152 a 16.384 tokens |
| Tipos de cuantizacion | bfloat4_b en atención, DeltaNet y MLP; resto en bf16; opción de empaquetado BFP8 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp4-packed/`), con metadatos de cuantización en `quant4.json` |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-flash es un transformer con bloques de atención, capas DeltaNet y MLP, orientado a tareas de decisión y clasificación sobre registros estructurados. En lugar de generar texto libre, procesa un estado (por ejemplo, un objeto JSON con campos de negocio) junto con una lista de preguntas tipadas (elección entre opciones, preguntas de sí/no) y devuelve logits por cada opción permitida, evaluando todas las opciones en una única pasada hacia delante. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La aportación de Xylolabs es la cuantización para Tensix: las proyecciones del backbone se almacenan en bfloat4_b con formato block floating point, mientras que el resto de tensores permanece en bf16. La carpeta `bfp4-packed/` contiene los mismos valores que `bfp4/` pero almacenados como tiles Tensix, con verificación tensor a tensor que confirma identidad salvo el signo del cero. El repositorio incluye los scripts `pack_tensix.py` y `verify_grid.py` (procedentes de tensix-bfp-gptq v0.1.0) para empaquetar y validar los pesos, y el cargador `tensix-runner` en su commit 1cd8d64 o posterior.

## Capacidades

- Clasificación y decisión sobre registros estructurados: evalúa preguntas de tipo elección múltiple y de sí/no contra un estado dado.
- Evaluación conjunta de todas las opciones permitidas en un solo forward pass, devolviendo una distribución de probabilidad por pregunta.
- Manejo de registros largos: la evaluación documentada cubre entradas de 152 a 16.384 tokens.
- Soporte de esquemas tipados mediante `joint_schema_model` (funciones `encode_record`, `collate_records`, `load_release_model`).
- Inferencia en GPU con PyTorch y CUDA (Transformers 5.23.0) y en NPU Tensix mediante TT-NN.
- Capacidades multilingües limitadas a inglés y coreano según la model card.
- No es un modelo generativo: no produce texto libre ni admite tool calling ni razonamiento multi-paso en el sentido habitual.

## Casos de uso

- Validación de facturas y documentos financieros: el modelo recibe el estado de una factura (proveedor, importe, moneda, estado) y responde preguntas como si está vencida o si supera un umbral, devolviendo probabilidades por opción para umbralizar en un pipeline contable.
- Triaje de tickets de soporte: con un estado que describa el ticket, el modelo clasifica la categoría o la urgencia entre opciones predefinidas, lo que permite enrutar automáticamente en un sistema de helpdesk.
- Extracción de decisiones en procesos de onboarding: dado un registro con datos de cliente, responde preguntas de cumplimiento (por ejemplo, si falta documentación) con distribuciones calibradas.
- Moderación de contenido estructurado: clasifica registros de texto en categorías permitidas, aprovechando la evaluación de todas las opciones en una pasada para reducir latencia.
- Despliegue en hardware Tenstorrent: al estar cuantizado para Wormhole y Blackhole, encaja en entornos donde se quiere evitar GPU y usar NPUs con el stack tt-metal, por ejemplo en servidores de inferencia de bajo consumo.
- Evaluación por lotes de formularios: el script de ejemplo y la API de `collate_records` permiten procesar lotes de registros con preguntas tipadas, útil para auditorías masivas de datos.
- Prototipado de clasificadores con contexto largo: los registros de hasta 16.384 tokens permiten clasificar documentos extensos sin trocear manualmente.

## Benchmarks y rendimiento

La model card incluye una comparación de divergencia KL media frente a BF16 sobre el mismo conjunto de 44 registros, 55 preguntas y 40 preguntas etiquetadas, con longitudes de 152 a 16.384 tokens.

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | Atención, DeltaNet y MLP en bfloat4_b; resto bf16 | 9,12 | 0,0084616933 |
| Xylolabs BFP4 empaquetado (`bfp4-packed/`) | Mismos valores en tiles Tensix | 9,14 | 0,0084616933 (idéntica a `bfp4/`) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 25,0 GB y la carpeta `bfp4/` empaquetada 9,12 GB, por lo que se necesita al menos esa cifra de memoria del dispositivo para cargar los pesos.
- GPU recomendadas: la model card exige PyTorch con CUDA y Transformers 5.23.0; no especifica modelos concretos de GPU.
- NPUs compatibles: Tenstorrent Wormhole y Blackhole con tt-metal y TT-NN, usando layout de matriz [in, out] y memoria DRAM.
- ¿Cabe en GPU consumer? No hay datos publicados; el tamaño de 9,12 GB en bfp4 sugiere que podría caber en GPUs con 12 GB o más, pero no está confirmado por el autor.
- Opciones de despliegue: PyTorch + Transformers en CUDA, TT-NN en Tensix con `tensix-runner` (commit 1cd8d64 o posterior), y scripts propios `pack_tensix.py` y `verify_grid.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/clef-flash-Tenstorrent-Tensix | no disponible | hasta 16.384 tokens en evaluación | bfp4 / Tensix y CUDA | Apache 2.0 | Cuantización para NPU Tenstorrent |
| Cloudflare/clef-flash | no disponible | no disponible | bf16 original | Apache 2.0 | Modelo base sin cuantizar |
| Otros clasificadores de decisión cuantizados | no disponible | no disponible | variable | variable | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de la misma categoría en términos de rendimiento o parámetros.

## Limitaciones y advertencias

- Modelo de clasificación y decisión, no generativo: no sirve para generación de texto libre, chat, código ni matemáticas.
- Idiomas limitados a inglés y coreano según la model card; el rendimiento en otros idiomas no está documentado.
- La cuantización a bfloat4_b introduce una divergencia media de KL de 0,0084616933 frente a BF16; en dominios sensibles conviene validar el impacto en la precisión de decisión.
- El formato `bfp4-packed/` requiere `tensix-runner` en el commit 1cd8d64 o posterior; versiones anteriores pueden no cargarlo.
- La verificación tensor a tensor confirma identidad salvo el signo del cero (-0.0 se carga como +0.0), un detalle a tener en cuenta en comparaciones bit a bit.
- No se publican datos de sesgos, tasas de alucinación ni evaluación de robustez; al ser un clasificador, el riesgo se traslada a decisiones erróneas sobre opciones, no a texto inventado.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda citar el release original de Cloudflare/clef-flash y revisar `NOTICE` para los cambios documentados.
- El repositorio tiene 151 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Cargador tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
