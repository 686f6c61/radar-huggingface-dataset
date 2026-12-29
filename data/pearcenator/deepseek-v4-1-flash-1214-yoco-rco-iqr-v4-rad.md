# Pearcenator/DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD

## Resumen

DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD es una cuantizacion multi-tasa del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214` publicada por el usuario Pearcenator (4188 descargas, 13 likes, licencia MIT). El contenedor empaqueta el modelo base en un unico fichero `.rad` de 251,94 GiB (270.517.260.288 bytes) con un ratio medio de 2,08 bits por peso, pensado para ejecutarse en GPUs AMD RDNA4 (`gfx1201`) mediante el motor de inferencia Radiance, escrito en C++/HIP.

El modelo base tiene 763.000 millones de parametros totales con aproximadamente 32.000 millones activos por token: un transformer MoE de 40 capas con atencion MLA dispersa YOCO-RCO, 384 expertos por capa (top-8 mas un experto compartido), una tabla PLE Engram de dos capas, un drafter DSpark de tres etapas y una torre de vision ViT nativa de 32 capas. Esta cuantizacion rebaja el modelo a un tamano desplegable en configuraciones de 1 a 4 GPUs de 32 GB, algo que el checkpoint original en precision nativa no permite.

La relevancia actual es doble: por un lado demuestra una via de despliegue de modelos de 763 B en hardware AMD de consumo/prosumer mediante reparto por capas y tiering entre VRAM, RAM y NVMe; por otro, la validacion de calidad esta incompleta, ya que la KLD contra los pesos nativos originales sigue en curso en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA dispersa YOCO-RCO, PLE Engram de 2 capas, drafter DSpark de 3 etapas y torre de vision ViT de 32 capas |
| Parametros totales | 763 B (modelo base) |
| Parametros activos | ~32 B (top-8 + 1 experto compartido, 384 expertos por capa) |
| Longitud de contexto | Hasta 400.000 tokens en TP4 (131.072 en TP2, 65.536 en TP1) |
| Tipos de cuantizacion | MoE en Trellis GPTQ multi-tasa (u4/u3/u2, fwht128, escalas por fila f32); attention y expert compartido en INT8 rotado (i8a8h, fwht128, escalas bf16 por grupo de 128); residuales, routers y normas en F32/BF16; tabla Engram en ggml iq4_nl; embeddings y lm_head en ggml q8_0; torre ViT en BF16/F32 |
| Idiomas soportados | No disponible (la model card no lista idiomas; el modelo base es DeepSeek-V4.1-Flash-1214) |
| Licencia | MIT |
| Formato de pesos | Contenedor `.rad` unico para Radiance (f25,94 GiB / 270.517.260.288 bytes), SHA-256 `411239f9611dc6fc47ea30d881ff586f65e0451b79b0ed23a4ba1eb96ec54910` |

## Arquitectura y entrenamiento

El tronco consta de 40 capas (`blk.0` a `blk.39`), de las cuales 20 son de auto-atencion y 20 son capas YOCO de reutilizacion de KV, con 384 expertos rutados por capa, enrutamiento top-8 mas un experto compartido y 4 flujos mHC de residuales. Incluye una tabla PLE Engram de n-gramas en dos capas (`blk.1` y `blk.14`, ~103 GiB) con pesos de embedding por capa y token. El drafter especulativo DSpark ocupa tres etapas (`blk.40` a `blk.42`) con 96 unidades de experto en TP4 y una lista corta de Markov de 32 candidatos en BF16. La torre de vision es un ViT nativo de 32 capas (`v.blk.0` a `v.blk.31`) mas proyector, en BF16/F32.

La cuantizacion se calibro de forma multi-tasa: los pesos del MoE se asignan a tres cohortes (`u4`, `u3`, `u2`) segun su sensibilidad a KLD, con 1214 matrices Hessian de calibracion y un ratio global de 2,08 bits por peso. Los pesos de atencion y el experto compartido van en INT8 rotado con transformada Walsh-Hadamard (`fwht128`), mientras que routers, normas y coeficientes residuales quedan en precision completa para minimizar degradacion. La evaluacion de calidad publicada en el repositorio (`benchmarks/kld-wave3.json`) solo compara este contenedor con una version cuantizada anterior; la evaluacion de KLD contra el checkpoint nativo de DeepSeek-V4.1-Flash-1214 esta pendiente. La model card no detalla datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO (el entrenamiento corresponde al modelo base, no al autor del contenedor).

## Capacidades

- Generacion de texto y razonamiento con modo think activable mediante etiquetas think en la plantilla de chat (`deepseek41-1214-minja.jinja`).
- Capacidades multimodales de imagen a texto mediante la torre ViT de 32 capas y tokens de imagen (`<｜deepseek_image｜>`), con 0,91 s de TTFT multimodal segun la model card.
- Tool calling y function calling en formato DeepSeek DSML (`<｜DSML｜function_calls>`).
- Razonamiento multi-paso y flujos de agente, con ventanas de hasta 400.000 tokens en TP4.
- Decodificacion especulativa integrada mediante el drafter DSpark de tres etapas y lista corta de Markov.
- Memoria n-gram de contexto via tabla Engram PLE, con opcion de residir en RAM o en disco.
- Capacidades multilingues: no documentadas en la model card; heredadas del modelo base, no disponible.

## Casos de uso

- Atencion al cliente automatizada en ciclos largos: con ventanas de hasta 400.000 tokens en TP4, el modelo mantiene conversaciones multi-turno con historial extenso y documentacion de producto adjunta.
- Analisis de documentos largos e imagenes combinados: el pipeline `image-text-to-text` permite extraer datos de capturas, diagramas escaneados o documentos tecnicos en una unica llamada, con la torre ViT cargada solo bajo demanda.
- Agentes de codigo y automatizacion: el formato DSML de tool calling y la ventana de contexto permiten funciones en bucle para refactorizacion, extraccion de datos o ejecucion guiada de comandos.
- Razonamiento sobre bases de codigo extensas: la memoria Engram de n-gramas y la ventana de 400k tokens reducen la necesitud de chunking en tareas de revision de repositorios.
- Investigacion en hardware AMD: como caso de prueba reproducible de despliegue de un MoE de 763 B en GPUs RDNA4 con reparto tensor-parallel 1/2/4 y tiering VRAM/RAM/NVMe.
- Generacion asistida de descripciones de imagen en entornos regulados (catalogo, accesibilidad): el modelo corre en hardware local sin dependencias de API externas, con licencia MIT que facilita el despliegue interno.
- Benchmarking y evaluacion de cuantizacion: los ficheros de perfil de activacion y configuraciones TP1-TP4 permiten comparar latencia, VRAM hit rate (95,3-96,1%) y calidad frente a checkpoints nativos o alternativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica publicada es un microBenchmark V2 con puntuacion 85,96 para la variante V1 (2,08 bpw) segun la model card; la methodology no se detalla y no es comparable con benchmarks publicos.

| Metrica | Valor | Nota |
|---|---|---|
| microBenchmark V2 | 85,96 | Segun la model card; sin methodology detallada |
| KLD contra checkpoint nativo | Pendiente | En curso para V1 (2,08 bpw) y V2 (1,83 bpw) |
| KLD vs Wave 0-2 | En `benchmarks/kld-wave3.json` | Solo compara cuantizaciones, no el modelo original |
| TTFT multimodal | 0,91 s | Segun la model card |

## Requisitos de hardware

- VRAM estimada: 128 GiB (4x32 GB) para contexto de 400.000 tokens; 64 GiB (2x32 GB) para 131.072 tokens; 32 GiB (1x32 GB) para 65.536 tokens, con tiering a RAM y NVMe.
- RAM recomendada: 192-256 GiB; con 256 GiB es posible fijar la tabla Engram en RAM (`ngram-placement: ram`). En hosts con menos RAM, la tabla (~103 GiB) se sirve desde NVMe.
- GPU recomendadas: GPUs AMD RDNA4 con `gfx1201` (p. ej. RX 9070 XT de 16 GB o equivalentes de 32 GB); no se indica soporte para NVIDIA en la model card.
- Colocacion de expertos: `placement: expert_tiered` con 128 GiB de VRAM mas 80 GiB de RAM fijada; hit rate de VRAM en vivo del 95,3-96,1%.
- Opciones de despliegue: motor Radiance v2.13.0 + TP4-Lab (ABI 53, repositorio Pearcenator/RadianceTP4-Lab) o imagen `ghcr.io/pearcenator/radiance-tp4-lab:latest`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible mas alla del TTFT multimodal (0,91 s). El drafter DSpark de tres etapas reduce la latencia de decodificacion al usar decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD (V1) | 763 B totales, ~32 B activos | Hasta 400k (TP4) | MIT | `.rad` / Radiance | 2,08 bpw, 251,94 GiB |
| DeepSeek-V4.1-Flash-1214-V2-IQR-V4-1.83bpw-RAD | 763 B totales, ~32 B activos | No disponible | MIT | `.rad` / Radiance | 1,83 bpw, 236,20 GiB; misma serie |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (nativo) | 763 B totales, ~32 B activos | No disponible | Segun model card del modelo base | Pesos nativos | Precision nativa, requiere mucho mas VRAM |
| deepseek-v4.1-flash-1214-yoco-rco.rad (Wave 0-2) | 763 B totales, ~32 B activos | No disponible | MIT | `.rad` / Radiance | 258,13 GiB, contenedor cuantizado anterior |

No se dispone de comparacion con alternativas de otros proveedores (por ejemplo, otros MoE de 600-800 B) en la informacion suministrada.

## Limitaciones y advertencias

- La validacion de calidad contra los pesos nativos originales esta pendiente: la KLD publicada solo compara cuantizaciones entre si, por lo que la degradacion real respecto al modelo base no esta cuantificada.
- La cuantizacion a 2,08 bpw en la mayor parte del MoE introduce perdida no medida de precision, especialmente en tareas sensibles a razonamiento o matematicas.
- Sesgos conocidos: no documentados en la model card; el comportamiento etnico, de genero u otros sesgos no ha sido evaluado por el autor del contenedor.
- Riesgo de alucinacion: no evaluado; el modelo base no incluye informe de tasas de alucinacion en la informacion disponible.
- Restriccion de contexto: las ventanas de 400k/131k/65k dependen de la configuracion TP y del tiering a RAM/NVMe; con menos RAM la tabla Engram se sirve desde disco y la latencia por token aumenta.
- Requisito duro de hardware: solo AMD RDNA4 (`gfx1201`); no hay soporte documentado para NVIDIA, lo que limita el despliegue en infraestructura convencional.
- La model card advierte de no usar el parche de codigo fuente de `v2.9.0`: es obligatorio Radiance v2.13.0 con TP4-Lab (ABI 53), lo que introduce riesgo de incompatibilidad con versiones futuras.
- La plantilla de chat requiere Minja-compatible (`deepseek41-1214-minja.jinja`); plantillas no compatibles pueden romper el formato DSML de tool calling.
- La licencia MIT es permisiva para uso comercial, pero cualquier evaluacion legal debe revisar la licencia del modelo base (no disponible en la informacion suministrada).
- Los idiomas soportados no estan documentados en la model card; el comportamiento fuera de ingles/castellano no esta verificado.

## Enlaces

- Contenedor en Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante V2 (1,83 bpw): https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-V2-IQR-V4-1.83bpw-RAD
- Repositorio de motor y configuraciones: https://github.com/Pearcenator/RadianceTP4-Lab
- Imagen de contenedor: ghcr.io/pearcenator/radiance-tp4-lab:latest
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Ficheros indicados en la model card: `deepseek-v4.1-flash-1214-yoco-rco-u2fast.rad`, `deepseek41-1214-minja.jinja`, `ds41-1214-live-expert-profile-43l.json`, `recipes/deepseek41-1214-yoco-rco-w3-f0.40.recipe` y `benchmarks/kld-wave3.json`
- Configuraciones incluidas: `configs/tp4-4x32gb-400k.yaml`, `configs/tp2-2x32gb-131k.yaml`, `configs/tp1-1x32gb-65k.yaml`
- Paper: no disponible
