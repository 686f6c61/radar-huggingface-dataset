# OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism-TurboFusion

## Resumen

Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism-TurboFusion es un modelo de difusión para generación de vídeo (text-to-video e image-to-video) publicado por el usuario OliviaRossi en Hugging Face. No es un modelo entrenado desde cero, sino un merge de tres vías (denominado Tri-PRISM) que combina los modelos Sulphur-3, 10Eros-Max 8stepTurbo y Singularity V2 (ref2va), todos ellos derivados o finetunes de MiniMaxAI/MiniMax-H3. Sobre ese merge se han aplicado técnicas de plegado de curvas AdaLN de rango 8, la fusión LightX2V Turbo-Fusion de 8 pasos y un ajuste de realismo MMH3.

El modelo se distribuye en múltiples variantes cuantizadas (BF16, INT8 ConvRot, W6A8, W4A8 mixto y versiones H3-Tiny con poda de profundidad de 42 bloques) pensadas para ejecutarse en ComfyUI. El repositorio ocupa 179,5 GB e incluye además híbridos construidos sobre SenseNova-Realita V1.0 mediante injerto de conocimiento (knowledge graft) con SLERP hiperesférico asimétrico y protección coseno.

Su relevancia radica en que empaqueta en un solo checkpoint un pipeline de vídeo acelerado (8 pasos) con cuantizaciones agresivas (hasta W4A8) y variantes podadas para reducir requisitos de VRAM, lo que facilita el despliegue en GPUs de consumo dentro de flujos ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión transformer (derivado de MiniMax-H3), con bloques AdaLN de rango 8 y token_refiner; layout ComfyUI fusionado (qkv_proj, fc1 SwiGLU) |
| Parametros totales | no disponible (la variante H3-Tiny se denomina "17B-style" tras poda de profundidad, sin cifra exacta publicada) |
| Parametros activos | no disponible (se menciona un "MoE Patch" en vídeo externo, sin datos de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, INT8 ConvRot (int8_tensorwise, convrot_groupsize=256), W6A8 (w6a8_int8, group_size=32), W4A8 mixto (asym_w4a8_int8, group_size=16, codebook de 16 entradas) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (etiquetada como "other") |
| Formato de pesos | safetensors (variantes pruned de 50 bloques y H3-Tiny de 42 bloques) |

## Arquitectura y entrenamiento

El modelo es un merge de difusión basado en MiniMax-H3. La construcción Tri-PRISM combina Sulphur-3, 10Eros-Max 8stepTurbo y Singularity V2 (ref2va) con plegado exacto de curvas AdaLN de rango 8 (canonical_t1), integrando además LightX2V Turbo-Fusion a 8 pasos (peso 1.0) y el MMH3 Realism Slider (peso 1.5). Los checkpoints están podados a 50 bloques en formato ComfyUI, con proyecciones AdaLN en FP32 y layout fusionado qkv_proj / fc1 SwiGLU.

Las variantes H3-Tiny aplican poda de profundidad sin entrenamiento según fuyi25/MiniMax-H3-Tiny, eliminando los bloques [6, 7, 8, 9, 10, 11, 13, 15] para quedarse en 42 bloques, seguida de cuantización INT8 ConvRot con recorte MSE sobre 176 capas (error relativo L2 medio de 0,914 %). La cuantización W6A8 reporta 208 capas cuantizadas más token_refiner INT8 con error relativo L2 medio de 2,289 %, y la W4A8 mixta 200 capas con error de 7,315 %.

Los híbridos SenseNova-Realita V1.0 se obtienen convirtiendo transformer_realita (14 shards Diffusers) al layout ComfyUI e injertando conocimiento visual y de realismo de piel desde el merge BF16 mediante SLERP hiperesférico asimétrico con protección coseno. El perfil de injerto escala los MLP de 0,14 (bloque 0) a 0,34 (bloque 49), mantiene la atención entre 0,08 y 0,14 para proteger el enrutado causal, y aplica pesos menores (0,06-0,10) a token_refiner, proyecciones de parche de vídeo y condition_proj.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) e imagen (image-to-video) en ComfyUI.
- Generación acelerada en 8 pasos gracias a la integración de LightX2V Turbo-Fusion.
- Control de realismo ajustable mediante el MMH3 Realism Slider (fijado en 1,5 en este merge).
- Variante ref2va (referencia a vídeo/audio) heredada de Singularity V2, con atención causal en streaming y sincronización audio-labios estable en los híbridos Realita.
- Ejecución nativa en ComfyUI con soporte de cuantizaciones INT8 ConvRot, W6A8 y W4A8.
- Compatibilidad con el flujo estándar "Load Diffusion Model" para las variantes H3-Tiny.
- Capacidades multilingües: no disponible.

## Casos de uso

- Prototipado rápido de vídeo en ComfyUI: la variante Turbo-Fusion de 8 pasos permite generar clips con muy pocas iteraciones de muestreo, adecuada para iterar ideas de guion o storyboard sin esperar pipelines lentos.
- Image-to-video para marketing y redes sociales: a partir de una imagen fija se animan productos o escenas con la variante BF16 o INT8, manteniendo coherencia temporal en clips cortos.
- Despliegue en GPUs de consumo: las variantes H3-Tiny (42 bloques) y W4A8 reducen el peso del checkpoint (INT8 ConvRot de Realita ocupa 21,1 GB frente a 40,3 GB en BF16), lo que permite cargar el modelo en tarjetas de 24 GB con cuantización agresiva.
- Generación de vídeo con referencia visual/audio: los híbridos Realita conservan atención causal en streaming y estabilidad de lip-sync, útiles para avatares parlantes o doblaje visual.
- Investigación en merges y cuantización: los informes merge_report.json, quant_report.json y realita_graft_report.json permiten reproducir y auditar el proceso de fusión, útil para estudiar técnicas PRISM, SLERP hiperesférico y cuantización W4A8/W6A8.
- Integración en pipelines de postproducción: al ser un checkpoint safetensors cargable en ComfyUI, se puede encadenar con nodos de upscaling, interpolación de fotogramas o corrección de color dentro de un grafo reproducible.
- Evaluación de realismo de piel y anatomía: el injerto de conocimiento desde Sulphur-3/10Eros-Max está orientado a texturas y detalle dérmico, adecuado para pruebas comparativas de fidelidad visual en primeros planos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas internas de cuantización e injerto:

| Metrica | Valor |
|---|---|
| Error relativo L2 medio (W6A8, 208 capas + token_refiner) | 2,289 % |
| Error relativo L2 medio (W4A8 mixto, 200 capas) | 7,315 % |
| Error relativo L2 medio (H3-Tiny INT8 ConvRot, 176 capas) | 0,914 % |
| Error relativo L2 medio (Realita INT8 ConvRot, 200 lineales) | 0,915 % |
| Coseno mínimo (Realita INT8 ConvRot) | 0,999924 |
| Error relativo de curva AdaLN (Realita) | 4,44e-5 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de tamaños de checkpoint: BF16 pruned 50 bloques (tamaño no indicado), Realita BF16 40,3 GB, Realita INT8 ConvRot 21,1 GB, H3-Tiny INT8 y W4A8 (tamaños no indicados). El repo completo ocupa 179,5 GB.
- GPU recomendadas: no disponible. La model card recomienda Ampere SM 80+ para W6A8 nativo; el resto de variantes no especifica GPU objetivo.
- Cabe en GPU de consumo: presumiblemente las variantes H3-Tiny y W4A8 (alrededor de 21 GB o menos según el checkpoint), aunque no se publican cifras exactas de VRAM en inferencia.
- Opciones de despliegue: ComfyUI (librería declarada). W6A8 requiere ComfyUI >= v0.45.0; W4A8 carga de forma nativa en ComfyUI >= v0.31.0 o mediante ComfyUI-W4A8-Loader; las variantes H3-Tiny se cargan con el nodo estándar "Load Diffusion Model". No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput: no disponible. Se indica que el pipeline está pensado para 8 pasos de muestreo, pero sin cifras de tiempo por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism-TurboFusion | no disponible (H3-Tiny "17B-style") | no disponible | sin benchmarks publicados | minimax-h3-community-license | Hugging Face, ComfyUI |
| MiniMaxAI/MiniMax-H3 (base) | no disponible | no disponible | no disponible | minimax-h3-community-license | Hugging Face |
| SulphurAI/Sulphur-3 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| TenStrip/10Eros-Max | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| sensenova/SenseNova-Realita-V1.0 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Los tres últimos son modelos base del merge; no se dispone de datos comparativos de parámetros, contexto ni benchmarks en la información proporcionada.

## Limitaciones y advertencias

- Licencia minimax-h3-community-license: es necesario revisar sus términos antes de cualquier uso comercial, ya que se etiqueta como "other" y no como licencia permisiva estándar.
- Sin benchmarks públicos: no hay evidencia cuantitativa de calidad frente a los modelos base; el rendimiento real depende del pipeline ComfyUI y de los parámetros de muestreo.
- Riesgo de alucinación visual y artefactos: al ser un merge de difusión con poda de bloques y cuantización agresiva (W4A8 con 7,315 % de error L2), pueden aparecer artefactos en texturas, anatomía o movimiento, especialmente en las variantes más comprimidas.
- Poda de profundidad no entrenada: las variantes H3-Tiny eliminan 8 bloques sin reentrenamiento, lo que puede degradar la coherencia en secuencias largas o escenas complejas.
- Dependencia estricta de ComfyUI: las variantes W6A8 y W4A8 requieren versiones concretas de ComfyUI (>= v0.45.0 y >= v0.31.0 respectivamente) o nodos adicionales; no son portables a otros runtimes sin conversión.
- Idiomas no especificados: no se documenta el soporte multilingüe de los prompts de texto.
- Tamaño del repositorio elevado (179,5 GB): requiere almacenamiento significativo y descarga selectiva de checkpoints.
- Sin información de sesgos: no se documentan sesgos conocidos en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism-TurboFusion
- Vídeo sobre el MoE Patch (Winnougan): https://youtu.be/ZVo_WNnW3rc
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base Sulphur-3: https://huggingface.co/SulphurAI/Sulphur-3
- Modelo base 10Eros-Max: https://huggingface.co/TenStrip/10Eros-Max
- Modelo base Singularity: https://huggingface.co/WarmBloodAban/Minimax-h3_Singularity
- Modelo base SenseNova-Realita V1.0: https://huggingface.co/sensenova/SenseNova-Realita-V1.0
- Repositorio H3-Tiny (referenciado en la model card): fuyi25/MiniMax-H3-Tiny (sin URL directa en la información disponible)
