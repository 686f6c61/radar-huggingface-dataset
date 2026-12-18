# Pearcenator/NemoChonk-Flash-422B-Nano-95B-IQR-V4-RAD

## Resumen

NemoChonk-Flash-422B-Nano-95B-IQR-V4-RAD es un contenedor `.rad` de cuantizacion publicado por Pearcenator para el motor Radiance (fork RadianceNemoChonk v2.10.1, ABI 51) dirigido a GPU AMD RDNA4 (`gfx1201`, Radeon R9700). Empaqueta dos variantes de la familia Mistral 5 NemoChonk: Flash 422B-A24B (422,1B parametros totales, 24,1B activos) en formato `IQ3R-S` de ~172,0 GiB y Nano 95B-A7B (95,2B totales, 6,7B activos) en formato `IQ8R` con cabeza `int8` de ~55,3 GiB. Ambos son modelos MoE multimodales con vision Pixtral de 30 capas y prediccion multi-token (MTP) de 1 capa.

El problema que resuelve es el despliegue de un MoE de 422B en hardware de consumo profesional AMD: el contenedor Flash reduce los 240,53 GiB en BF16/MXFP4 nativo a 172,0 GiB mediante cuantizacion trellis con rotacion Hadamard (`fwht128`) y calibracion Hessiana por experto, permitiendo servirlo en 4x R9700 32 GB con 128-256 GB de RAM en modo `expert_tiered` y sin paginacion a disco. El contenedor Nano cabe integramente en VRAM en 4x R9700 (`all_vram`, ~14 GiB por tarjeta) o en 2x R9700 con 128 GB de RAM.

Es relevante porque demuestra una ruta de cuantizacion especifica para RDNA4 que evita el aliasing de rejilla al pasar de 4 bits a 3 bits, algo que la cuantizacion escalar directa de `fp4_e2m1` no consigue, y porque publica recetas de conversion y presets de servicio TP2/TP4 reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bloques Shortcut LatentMoE (bottleneck latente 1536, intermedio 7168, matrices w1 y w2), MTP de 1 capa y vision Pixtral de 30 capas |
| Parametros totales | Flash: 422,1B (417,15B en expertos enrutados). Nano: 95,2B |
| Parametros activos | Flash: 24,1B. Nano: 6,7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Flash: `IQ3R-S` (u3/u4, `tcq=16 tcq_code=mad`, `fwht128`, ~3,17 bpw) en expertos, `IQ8R` en trunk, `int8` en cabeza, `MXFP4` nativo en Tier-0. Nano: `IQ8R` (`w8a8 fwht128`, grupo 256) en trunk, `int8` (`logits_gemm_i8`, grupo 128) en `output.weight`, `MXFP4` nativo en expertos |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | Contenedor `.rad` (Radiance, `RAD_ABI_VERSION` 51) |

## Arquitectura y entrenamiento

La arquitectura es un MoE disperso con atencion estandar y bloques de expertos enrutados implementados como Shortcut LatentMoE con activacion `relu^2` acotada y cuello de botella latente de 1536 dimensiones sobre una anchura intermedia de 7168. Los 417,15B parametros de expertos se almacenan en dos matrices por bloque (`w1` y `w2`), lo que ocupa 206,39 GiB en MXFP4 OCP nativo a 4,25 bpw; el trunk en BF16, la MTP y la vision Pixtral suman 34,14 GiB, para un total bruto de 240,53 GiB. El modelo no incluye tablas de embeddings n-gram paginadas en NVMe (tipo Engram), lo que simplifica el despliegue.

La innovacion tecnica principal es la cuantizacion trellis por bandas de capas. La conversion aplica una rotacion Hadamard `fwht128` que mezcla 128 coordenadas MXFP4 independientes en coordenadas casi gaussianas antes de la cuantizacion Viterbi `tcq=16 tcq_code=mad`, calibrada contra matrices Gram de activaciones por experto (`RADIANCE_CALIB_ROWS_EXPERT`) registradas desde el contenedor Tier-0 nativo MXFP4 de 224,5 GiB. Se mantiene un ancho de bits uniforme por matriz MoE (`u4` en `w2` de entrada y en los 5 bloques finales; `u3` en el resto), de modo que `MoeQ` despacha un unico kernel `moe_gemm_iqr` a plena ocupacion por matriz, con 2 lanzamientos por capa sobre los 64 CU de la R9700. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable en tres niveles de esfuerzo (`low`, `high`, `max`) mediante etiquetas think del template `mistrallarge5.jinja`.
- Llamada a herramientas mediante el formato `[TOOL_CALLS]` del template Mistral v15 Tekken.
- Capacidad multimodal de entrada imagen-texto con marcadores `[IMG]` de Pixtral y 30 capas de vision.
- Prediccion multi-token (MTP) de 1 capa, con kernels acoplados especificos para RDNA4.
- Capacidades de agente y razonamiento multi-paso derivadas del soporte de tool calling y del modo de pensamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia multimodal en estaciones AMD RDNA4: el contenedor Nano de ~55,3 GiB se sirve en 4x R9700 32 GB en modo `all_vram` (~14 GiB por tarjeta) con el preset TP4, adecuado para equipos de investigacion sin acceso a GPU NVIDIA.
- Despliegue de un MoE de 422B en hardware de gama profesional: el contenedor Flash de ~172,0 GiB usa `expert_tiered` con ~96 GiB de expertos residentes en VRAM y ~58 GiB en pool de host fijado, sin spill a disco, lo que permite servir el modelo con 4x R9700 y 128-256 GB de RAM.
- Asistentes con razonamiento controlado por coste: los niveles `low`/`high`/`max` del template permiten ajustar el esfuerzo de pensamiento segun la tarea, reduciendo tokens generados en consultas simples y aumentandolos en tareas complejas.
- Pipelines de agentes con herramientas: el formato `[TOOL_CALLS]` y el razonamiento multi-paso permiten integrar el modelo en flujos que invocan APIs externas, con el motor Radiance gestionando el estado de la conversacion.
- Analisis de documentos con imagenes: las 30 capas de vision Pixtral y los marcadores `[IMG]` permiten procesar capturas, diagramas o paginas escaneadas junto con texto en una misma peticion.
- Reproduccion y auditoria de cuantizaciones: las recetas incluidas (`nemochonk-flash-tier0-iq8r-mxfp4.recipe`, `nemochonk-flash-iq3r-s.recipe`, `nemochonk-nano-iq8r-head.recipe`) permiten regenerar los contenedores y verificar la calibracion Hessiana por experto.
- Evaluacion comparativa de precision de cuantizacion: la disponibilidad del oraculo Tier-0 nativo MXFP4 de 224,5 GiB frente al contenedor `IQ3R-S` de 172,0 GiB permite medir la perdida de calidad introducida por la cuantizacion trellis a ~3,17 bpw.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Flash 422B `IQ3R-S` (~172,0 GiB): 4x Radeon R9700 32 GB mas 128-256 GB de RAM del sistema en modo `expert_tiered`, con ~96 GiB de expertos residentes en VRAM y ~58 GiB en pool de host fijado, 0 B de spill a disco.
- Flash 422B Tier-0 nativo MXFP4: 224,5 GiB, requiere configuracion de mayor capacidad que la documentada para el contenedor cuantizado.
- Nano 95B `IQ8R-Head` (~55,3 GiB): 4x R9700 32 GB en modo `all_vram` (~14 GiB por tarjeta) o 2x R9700 32 GB mas 128 GB de RAM en modo `expert_tiered`.
- GPU soportadas: AMD RDNA4 `gfx1201` (Radeon R9700). No se documenta soporte para NVIDIA A100, H100 ni RTX 4090 en la informacion proporcionada.
- Motor de despliegue: RadianceNemoChonk v2.10.1 (fork de StillDeadcode/radiance), con kernels RDNA4 GDP/SDSA/wide-residual/coupled-MTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Presets incluidos: YAML en `configs/` para TP4 (Nano `all_vram`, Flash `expert_tiered` con 128 GiB y 256 GiB) y TP2 (Nano con 128 GiB).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B `IQ3R-S` (este contenedor) | 422,1B / 24,1B | no disponible | `.rad` ~172,0 GiB | mistral-5-ecosystem-open-weight-license | Receta y soporte de motor listos; subida del contenedor pendiente |
| NemoChonk-Nano-95B `IQ8R-Head` (este contenedor) | 95,2B / 6,7B | no disponible | `.rad` ~55,3 GiB | mistral-5-ecosystem-open-weight-license | Receta y soporte de motor listos; subida del contenedor pendiente |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B / 24,1B | no disponible | pesos originales (MXFP4/BF16) | mistral-5-ecosystem-open-weight-license | Publicado en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | no disponible | pesos originales (MXFP4/BF16) | mistral-5-ecosystem-open-weight-license | Publicado en Hugging Face |

La comparativa se limita a los modelos base de la misma familia; no se dispone de datos de rendimiento ni de modelos alternativos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos listos para usar: segun la matriz de conversion, ambos contenedores estan en estado "pendiente de subida" y solo se publican recetas, template y configuraciones. Las descargas y likes son 0.
- El formato `.rad` solo es utilizable con el motor Radiance (fork RadianceNemoChonk v2.10.1, ABI 51) y kernels especificos para RDNA4 `gfx1201`; no hay compatibilidad documentada con otros runtimes.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo `other` y no equivale a Apache 2.0 ni MIT; deben revisarse las restricciones de uso comercial en el archivo LICENSE.md antes de llevar el modelo a produccion.
- La cuantizacion `IQ3R-S` a ~3,17 bpw introduce perdida de precision respecto al oraculo Tier-0 MXFP4 de 224,5 GiB; no se publican metricas de esa degradacion.
- Los idiomas soportados no estan documentados, por lo que no puede asumirse cobertura multilingue.
- La longitud de contexto no esta disponible, lo que impide planificar despliegues con ventanas largas.
- No se han publicado benchmarks, por lo que no hay evidencia publicada de calidad en tareas de razonamiento, codigo o vision.
- El modelo base es una version Preview, sujeta a cambios y sin garantias de estabilidad.
- El despliegue del contenedor Flash exige configuracion `expert_tiered` con pool de host fijado de ~58 GiB; un ajuste incorrecto de la memoria del sistema provocaria fallos por falta de memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Nano-95B-IQR-V4-RAD
- Modelo base Flash: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Modelo base Nano: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor RadianceNemoChonk: https://github.com/Pearcenator/RadianceNemoChonk
- Motor Radiance original: https://codeberg.org/StillDeadcode/radiance
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
