# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer.all

## Resumen
Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros desarrollado por Qwen (Alibaba), del que existen 3.000 millones de parámetros activos por token. Esta ficha concreta corresponde a un artefacto cuantizado de terceros: WaveCut empaqueta el GGUF IQ2_S producido por ISTA-DASLab (GSQ-RCO, 2,75 bits por peso) para el motor de inferencia NInfer-all, un fork de NInfer.

El interés de este artefacto radica en que permite ejecutar un MoE multimodal de 35B en una GPU de consumo como la RTX 3090 gracias a la cuantización agresiva por tensor (GSQ) combinada con asignación de tipos bajo presupuesto de tamaño (RCO). Incluye la torre de visión, un bloque MTP para decodificación especulativa y el drafter DFlash2 de RadixArk. No es un modelo entrenado desde cero, sino una redistribución cuantizada y adaptada a un runtime específico.

Conviene subrayar que el artefacto solo funciona con NInfer-all: las compilaciones estándar de NInfer rechazan el archivo porque la familia de modelos y los formatos `gguf_*` solo existen en ese fork.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados por capa, 8 activos + 1 compartido |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S global (2,75 bits/peso); mezcla interna IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16 y FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (NInfer v3, con bloques ggml por tensor) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas: 30 capas Gated DeltaNet (atención lineal con puertas) y 10 capas de atención dispersa QSA. Cada capa aloja 256 expertos enrutados, de los que se activan 8 más un experto compartido por token, lo que sitúa los parámetros activos en torno a 3B. Incorpora además un embedding de n-gramas con hash (PLE), una torre de visión y un bloque MTP (multi-token prediction).

La cuantización GSQ (Group-wise Scalar Quantization) cuantiza cada tensor de forma individual y RCO (Rate-Constrained Optimization) asigna a cada tensor su tipo ggml bajo un presupuesto de tamaño. En este artefacto se conservan los bloques ggml byte a byte, salvo las matrices de hyper-connection, que se recuantizan a Q8_0. El bloque MTP se actualizó el 7 de diciembre de 2026 con los pesos publicados por Qwen ese día; el resto de pesos permanece idéntico byte a byte. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento multi-paso.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, torre de visión incluida).
- Decodificación especulativa mediante bloque MTP con proposal head (131.072 filas del output head en Q5_K) y drafter DFlash2 de RadixArk.
- Ejecución de MoE con multiplicación de bloques in-place en el motor NInfer-all.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso
- Inferencia local en RTX 3090: el artefacto ocupa 44,4 GB en disco y está diseñado explícitamente para ejecutarse en una RTX 3090 con 24 GB de VRAM mediante cuantización IQ2_S y descarga dinámica de expertos, lo que permite disponer de un MoE de 35B en hardware de consumo.
- Decodificación especulativa de baja latencia: el bloque MTP con proposal head y el drafter DFlash2 permiten generar varios tokens por paso de verificación, reduciendo la latencia en tareas interactivas como chat o asistencia en IDE.
- Procesamiento de documentos con imágenes: la torre de visión integrada permite tareas image-text-to-text como extracción de información de capturas, tablas o diagramas en un flujo local sin depender de APIs externas.
- Experimentación en investigación sobre cuantización extrema: el artefacto sirve para evaluar el impacto de IQ1_S/IQ2_XXS en expertos enrutados frente a capas de atención en BF16, útil para estudiar compensaciones entre calidad y tamaño.
- Despliegue en entornos con presupuesto de VRAM ajustado: al mantener routers, índices y proyecciones PLE en BF16 y cuantizar solo los expertos, se preserva la calidad de enrutamiento mientras se reduce el peso total.
- Integración en pipelines de CI/CD para pruebas de modelos: el formato GGUF con bloques ggml por tensor facilita la inspección y validación de cuantizaciones en pipelines automatizados.
- Evaluación comparativa de motores de inferencia: al requerir NInfer-all, el artefacto permite medir el rendimiento de este fork frente a llama.cpp o vLLM en el mismo modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repo ocupa 44,4 GB en disco; con descarga dinámica de expertos y cuantización IQ2_S (2,75 bits/peso) el artefacto está orientado a una RTX 3090 (24 GB), aunque no se especifica el consumo exacto de VRAM en inferencia.
- GPU recomendadas: RTX 3090 (objetivo declarado en los tags); no se indican otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, según el tag `rtx-3090` y el diseño del artefacto.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all, commit `bd95713857`, release 2026-12-06.2) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las compilaciones estándar de NInfer rechazan el archivo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| ISTA-DASLab Qwen4-35B-A3B GSQ-RCO GGUF | 35B | ~3B | no disponible | Apache 2.0 | Hugging Face (GGUF IQ2_S) |
| Este artefacto (WaveCut, NInfer v3) | 35B | ~3B | no disponible | Apache 2.0 | Hugging Face; solo NInfer-all |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Dependencia exclusiva de NInfer-all: las compilaciones estándar de NInfer rechazan el archivo; sin el fork no se puede cargar.
- Cuantización muy agresiva (2,75 bits/peso, con expertos en IQ1_S e IQ2_XXS): previsible degradación de calidad frente al modelo en BF16, aunque no se aportan métricas.
- El bloque MTP se actualizó el 7 de diciembre de 2026; las descargas anteriores contienen el bloque antiguo y deben repetirse. Las cachés de contexto en disco o perfiles de expertos grabados con el artefacto anterior no son compatibles.
- Idiomas soportados no documentados.
- No se documentan sesgos conocidos ni riesgo de alucinación específico.
- Licencia Apache 2.0: permite uso comercial, pero el artefacto hereda las condiciones del modelo base y de los pesos cuantizados de ISTA-DASLab.
- El autor solicita patrocinio para sufragar el alquiler de GPU del proyecto; no afecta a la licencia pero conviene tenerlo en cuenta para la sostenibilidad del runtime.
- El repositorio ocupa 44,4 GB, lo que exige espacio en disco considerable aunque la inferencia se haga con descarga dinámica.

## Enlaces
- https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer.all
- https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- https://github.com/iamwavecut/ninfer-all
- https://github.com/iamwavecut/ninfer-all/releases/latest
- https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-06.2
- https://github.com/Neroued/ninfer
- https://selit.ski/#contact
- arXiv:2604.18556
- arXiv:2605.00649
