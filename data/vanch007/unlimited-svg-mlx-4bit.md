# vanch007/Unlimited-SVG-MLX-4bit

## Resumen

Unlimited-SVG-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (framework MLX) del modelo baidu/Unlimited-SVG, un modelo multimodal de tipo image-text-to-text especializado en convertir imagenes en graficos vectoriales SVG. Lo publica el desarrollador vanch007 como checkpoint compacto de 2,73 GiB, pensado para ejecutarse en Macs con chip de la serie M sin necesidad de PyTorch, CUDA ni la libreria transformers en tiempo de inferencia.

El modelo base emplea una arquitectura DeepSeek-V2 de mezcla de expertos (MoE) con 3,34B parametros totales y aproximadamente 0,5B activos, junto con un codificador visual DeepEncoder que procesa imagenes de hasta 2048x2048. La cuantizacion a 4 bits reduce el peso de 6,67 GB en BF16 a 2,73 GiB, manteniendo los embeddings y la cabeza de salida en bf16 (quantize_embeddings=False) para preservar la validez del XML generado.

Su relevancia radica en que permite vectorizacion de imagenes a SVG de forma local en hardware consumer de Apple, con velocidades de decodificacion de 181,2 tok/s en un M3 Max y una tasa de exito del 100% en validez XML sobre el conjunto de prueba del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-V2 MoE (DeepEncoder 2048x2048 + transformer MoE de 12 capas y 64 expertos) |
| Parametros totales | 3,34B |
| Parametros activos | ~0,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (group_size=64, quantize_vision=False, quantize_embeddings=False) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 2,73 GiB) |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG combina un codificador visual DeepEncoder capaz de procesar imagenes de 2048x2048 con un transformer de mezcla de expertos de 12 capas y 64 expertos, con 3,34B parametros totales y aproximadamente 0,5B activos por token. La variante MLX-4bit mantiene el codificador visual SAMViTEncoder y CLIPVisionModel en precision completa (quantize_vision=False) y conserva embed_tokens y lm_head (129.280 x 1.280) en bf16, cuantizando solo las capas del transformer MoE con group_size=64.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica principal de este checkpoint es la decision de no cuantizar los embeddings: segun el autor, cuantizarlos a 4 bits degrada la similitud coseno del logit del paso 0 a 0,787 y provoca bucles de repeticion de 14.606 tokens en graficos densos, mientras que mantenerlos en bf16 restaura la validez XML en 5 de 5 imagenes de prueba.

## Capacidades

- Generacion de SVG a partir de imagenes (image-to-SVG), con salida en XML valido.
- Procesamiento de imagenes de alta resolucion (hasta 2048x2048) mediante DeepEncoder.
- Generacion de texto multimodal de tipo image-text-to-text.
- Razonamiento visual orientado a reconstruccion vectorial de logos, diagramas, badges, graficos y dashboards.
- Ejecucion en streaming de tokens SVG (flag --stream en la CLI).
- Inferencia puramente en MLX, sin dependencias de PyTorch, CUDA ni transformers.
- Soporte de API Python (load_model, generate_svg) con control de temperatura.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking ni capacidades de audio.

## Casos de uso

- Vectorizacion de logos para diseno grafico: el modelo convierte un logo rasterizado en SVG editable, adecuado para flujos de trabajo donde se necesita escalabilidad vectorial sin redibujar manualmente.
- Conversion de diagramas de arquitectura a SVG: con capacidad de procesar imagenes de 2048x2048, puede reconstruir diagramas tecnicos complejos como XML vectorial para documentacion.
- Generacion de graficos vectoriales a partir de capturas de charts: el checkpoint produce SVG valido incluso en graficos densos (caso 04_dense_chart del conjunto de prueba), util para extraer visualizaciones de informes.
- Reconstruccion de dashboards y paneles de sistema: el modelo aborda imagenes de alta densidad visual (caso 05_system_dashboard) generando XML estructurado, aplicable a la digitalizacion de interfaces.
- Automatizacion de pipelines de conversion en Mac: al ejecutarse en MLX con 181,2 tok/s de decodificacion y 0,653 s de carga en frio, se puede integrar en scripts por lotes de vectorizacion local sin GPU dedicada.
- Prototipado de badges e iconografia: la generacion de SVG en streaming permite previsualizar resultados progresivamente en herramientas de diseno sobre Apple Silicon.
- Uso en entornos con restricciones de privacidad: al no requerir CUDA ni servicios en la nube, la conversion de imagenes sensibles a SVG puede hacerse completamente en local.

## Benchmarks y rendimiento

Datos publicados por el autor en un M3 Max de 128 GB sobre una suite de 5 imagenes SVG:

| Metrica | Valor | Notas |
|---|---|---|
| Tamano en disco / carga en frio | 2,7G (2,73 GiB) / 0,653 s | Frente a 6,67 GB en BF16 |
| Velocidad de decodificacion | 181,2 tok/s de media (175,3 - 191,2) | 50,2x mas rapido que PyTorch CPU (3,61 tok/s) |
| Velocidad de prefill | 2.318 tok/s de media (2.232 - 2.395) | 54,2x PyTorch CPU (42,8 tok/s) |
| Codificacion visual (2048x2048) | 1,74 s de media (1,70 - 1,83) | SAMViTEncoder + CLIPVisionModel en MLX puro |
| TTFT | 2,22 s de media (2,16 - 2,31) | 135x mas rapido que PyTorch CPU (300,21 s) |
| Similitud coseno logit paso 0 vs PyTorch | 0,8541 | Coincide con top-1 `` valido |
| Memoria | 8,982 GB pico MLX / 3,606 GB RSS | -81,3% RSS frente a PyTorch CPU (19,304 GB) |
| PyTorch MPS | Falla (NotImplementedError) | `aten::_upsample_bicubic2d_aa.out` no implementado |

El checkpoint hermano de 8 bits (vanch007/Unlimited-SVG-MLX-8bit, 3,7G) alcanza 202,5 tok/s y una similitud coseno de logit de 0,9967.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,982 GB de pico en MLX y 3,606 GB RSS en el M3 Max de 128 GB; el peso en disco es de 2,73 GiB.
- GPU recomendadas: chips Apple Silicon de la serie M con memoria unificada suficiente para el pico de ~9 GB; el autor reporta resultados en M3 Max.
- Compatibilidad con consumer GPU: si, en Macs con Apple Silicon; no se documenta soporte para GPU NVIDIA ni CUDA.
- Opciones de despliegue: runtime propio mlx-unlimited-svg (CLI y API Python) sobre MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 181,2 tok/s, prefill de 2.318 tok/s, TTFT de 2,22 s y carga en frio de 0,653 s en M3 Max.
- Nota: PyTorch MPS falla con NotImplementedError en `aten::_upsample_bicubic2d_aa.out`, por lo que la ruta MLX es la soportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vanch007/Unlimited-SVG-MLX-4bit | 3,34B totales / ~0,5B activos | no disponible | 181,2 tok/s, 5/5 XML valido, coseno 0,8541 | MIT | Hugging Face (MLX) |
| vanch007/Unlimited-SVG-MLX-8bit | 3,34B totales / ~0,5B activos | no disponible | 202,5 tok/s, coseno 0,9967, 3,7G | MIT | Hugging Face (MLX) |
| baidu/Unlimited-SVG (BF16) | 3,34B totales / ~0,5B activos | no disponible | 6,67 GB en BF16; referencia PyTorch | MIT (segun el checkpoint derivado) | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de image-to-SVG en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits reduce la similitud coseno del logit del paso 0 a 0,8541 frente a PyTorch BF16; para paridad casi sin perdida (0,9967) se recomienda el checkpoint de 8 bits.
- Cuantizar los embeddings a 4 bits provoca bucles de repeticion de 14.606 tokens en graficos densos; este checkpoint lo evita manteniendolos en bf16, pero es una restriccion a tener en cuenta si se modifica la configuracion.
- PyTorch MPS no es funcional (NotImplementedError en `aten::_upsample_bicubic2d_aa.out`); la inferencia debe hacerse via MLX.
- El modelo esta orientado exclusivamente a Apple Silicon; no hay soporte documentado para CUDA ni GPU NVIDIA.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo base.
- La longitud de contexto no esta documentada, lo que limita la planificacion de entradas muy largas.
- El recuento de parametros no esta verificado segun la metadata de Hugging Face; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La licencia MIT se hereda del checkpoint derivado; se preserva la atribucion a baidu/Unlimited-SVG, pero no se detallan restricciones adicionales del modelo base.

## Enlaces

- Hugging Face (checkpoint 4-bit): https://huggingface.co/vanch007/Unlimited-SVG-MLX-4bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Checkpoint hermano 8-bit: https://huggingface.co/vanch007/Unlimited-SVG-MLX-8bit
- Repositorio GitHub del runtime: https://github.com/vanch007/mlx-unlimited-svg
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- X (Twitter) del autor: https://x.com/vanchYe
