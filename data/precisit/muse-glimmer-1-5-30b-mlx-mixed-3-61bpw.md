# precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw

## Resumen

Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw es una cuantización de precisión mixta del modelo multimodal denso meta-models/Muse-Glimmer-1.5-30B (29,78 mil millones de parámetros, contexto de 1M de tokens y codificador de visión ViT-G/14 de 50 capas), publicada por precisit y optimizada exclusivamente para Apple Silicon mediante la librería MLX y mlx-vlm.

La cuantización emplea el método SegKGB v2.5, que combina escalado de canales AWQ absorbido sin sobrecoste en tiempo de ejecución con una asignación de sensibilidad minimax en cuatro ejes Winsorized-VJP. El resultado ocupa 12,50 GiB en disco con una media efectiva de 3,61 bits por peso, lo que permite ejecutar un modelo de casi 30B con visión, tool calling y contexto largo en Macs de 24 GB de memoria unificada.

Su relevancia actual reside en que reproduce el rendimiento del BF16 original en las pruebas de capacidad principales (GPQA-Diamond, MATH-500, HumanEval+ y Tool-Call) con una huella de memoria cuatro veces menor y una velocidad de 38,27 tok/s en solitario y 61,02 tok/s con decodificación especulativa DFlash-2 en un Apple M5 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso con codificador de visión ViT-G/14 de 50 capas; cuantización MLX de precisión mixta (SegKGB v2.5) |
| Parametros totales | 29,78 mil millones (modelo BF16 base); media efectiva de 3,61 bits por peso tras cuantizar |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.000.000 de tokens (modelo base); 64K con caché Q8-KV verificado en recuperación needle |
| Tipos de cuantizacion | MLX mixed-precision a 3,61 bpw, con AWQ absorbido, mxfp4 y asignación de 4 ejes minimax |
| Idiomas soportados | Inglés y multilingüe (etiquetas en, multilingual; evaluación específica en sueco: Belebele-sv 95,0%, ScaLA-sv 77,0%) |
| Licencia | Apache 2.0 (LICENSE y USAGE_POLICY.md sin modificar del modelo original) |
| Formato de pesos | safetensors en formato MLX (biblioteca mlx), tamaño del repositorio 26,9 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal denso de 29,78B parámetros con codificador de visión ViT-G/14 de 50 capas, entrenado para tareas de image-text-to-text, razonamiento, tool calling y contexto largo de hasta 1M de tokens. La versión publicada conserva la arquitectura intacta y solo modifica la representación numérica de los pesos.

La cuantización SegKGB v2.5 se apoya en dos técnicas: escalado de canales AWQ absorbido (con parámetro act_ABC α=0,25) que no introduce sobrecoste de ejecución, y asignación de precisión mediante sensibilidad minimax en cuatro ejes con Winsorized-VJP. Frente a la versión v2.0 del mismo repositorio, la v2.5 reduce la divergencia KL frente al profesor en 16K un 39,3% (de 0,17660 a 0,10731) y eleva el Top-1 de 85,07% a 87,63%, sin incremento de disco, RAM ni latencia. La versión v2.0 queda fijada en la etiqueta git v2.0 (826ba9f295). El modelo se carga directamente en mlx-vlm estándar (PR #3022) sin parches privados.

## Capacidades

- Generación de texto conversacional en inglés y multilingüe, con soporte de razonamiento explícito (etiquetas think) y ajuste de esfuerzo de razonamiento (reasoning_effort).
- Comprensión de imagen y texto (pipeline image-text-to-text) con codificador ViT-G/14 de 50 capas; la evaluación de visión reporta 4/4 y se preserva íntegra tras la cuantización.
- Tool calling y function calling en formato Harmony/JSON, con 12/12 en la evaluación de referencia (frente a 11/12 del BF16 base).
- Razonamiento agéntico multi-paso y sesiones largas de contexto gracias a la ventana de 1M de tokens del modelo base y la verificación de recuperación needle a 64K con caché Q8-KV.
- Generación de código y matemáticas de nivel alto (HumanEval+ 90,2%, MATH-500 nivel 4-5 87,5%).
- Decodificación especulativa mediante el asistente companion DFlash-2 (precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit), con aceleraciones de 1,59× a 2,55× según plataforma.
- Capacidades multilingües verificadas en sueco (Belebele-sv 95,0%, ScaLA-sv 77,0%).

## Casos de uso

- Asistente de programación agéntico en portátil: con 12,50 GiB en disco y un pico de 14,58 GiB a 1K (16,40 GiB con DFlash-2 y 17,13 GiB a 16K con Q8-KV), deja margen en un Mac de 24 GB para sesiones de 32K a 128K tokens junto con navegador e IDE, manteniendo HumanEval+ al 90,2%.
- Atención al cliente multimodal multi-turno: la ventana de 1M tokens del modelo base permite conservar historiales extensos e imágenes adjuntas en una sola sesión sin truncar contexto.
- Análisis documental con imágenes y texto largo: el codificador ViT-G/14 permite extraer información de capturas, diagramas o PDF rasterizados y razonar sobre ellos en el mismo contexto.
- Automatización con herramientas y agentes: el 12/12 en Tool-Call y el soporte de parser Harmony/JSON habilitan pipelines de agentes que invocan APIs, ejecutan comandos y encadenan pasos de forma fiable.
- Resolución de problemas científicos y matemáticos en local: GPQA-Diamond 83,3% y MATH-500 L4-5 87,5% con inferencia 100% local en Apple Silicon, apto para entornos con requisitos de privacidad.
- Prototipado y evaluación de modelos multimodales en investigación: al cargarse en mlx-vlm estándar y ofrecer identidad exacta de tokenizador en 20/20 pruebas frente al BF16, sirve como referencia reproducible de cuantización en laboratorio.
- Despliegue con decodificación especulativa en producción local: combinado con el asistente DFlash-2 alcanza 61,02 tok/s en M5 Max y 20,80 tok/s en un Apple M6 base, suficiente para interfaces interactivas de chat y edición de código.

## Benchmarks y rendimiento

Evaluación determinista con temperature=0,0, reasoning_effort="low", max_tokens=2048 y parser unificado Harmony/JSON (suite precisit_eval_v3). Todos los niveles MLX verifican identidad exacta de tokenizador 20/20 frente al BF16.

| Modelo | Disco (GiB) | KLD medio 16K | P99 KLD | Top-1 | GPQA-Diamond (198) | MATH-500 L4-5 (120) | HumanEval+ (164) | Tool-Call (12) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 55,46 | 0,00000 | 0,0000 | 100,0% | 82,8% (164/198) | 88,3% (106/120) | 90,2% (148/164) | 11/12 (92%) |
| precisit 6.35bpw v2.5 | 22,00 | 0,00336 | 0,0436 | 97,33% | 82,8% (164/198) | 87,5% (105/120) | 89,0% (146/164) | 11/12 (92%) |
| precisit 4.67bpw v2.5 | 16,20 | 0,03132 | 0,4042 | 93,63% | 83,3% (165/198) | 90,0% (108/120) | 89,6% (147/164) | 11/12 (92%) |
| Este modelo (3.61bpw v2.5) | 12,50 | 0,10731 | No disponible | 87,63% | 83,3% (165/198) | 87,5% (105/120) | 90,2% (148/164) | 12/12 (100%) |
| LM Studio MLX-4bit (Meta QAT-INT4) | 16,18 | 0,05931 | 0,8468 | 91,41% | 82,3% (163/198) | 89,2% (107/120) | 89,6% | No disponible |
| precisit 3.17bpw (glimmer-air) | 11,00 | 0,22168 | No disponible | 82,73% | 76,8% | 83,3% | 92,7% | No disponible |

Rendimiento en inferencia (tok/s a 1K, en solitario y con DFlash-2):

| Plataforma | Solo | Con DFlash-2 | Aceleración | Pico de memoria |
|---|---:|---:|---:|---:|
| Apple M5 Max | 38,27 | 61,02 | 1,59× | 16,40 GiB (1K 14,58 GiB; 17,13 GiB a 16K Q8-KV) |
| Apple M6 base | 11,90 | 20,80 | 1,75× | No disponible |

## Requisitos de hardware

- VRAM/RAM unificada estimada: carga en 12,51 GiB y pico de 14,58 GiB a 1K; 16,40 GiB con DFlash-2; 17,13 GiB a 16K con caché Q8-KV.
- Plataformas objetivo: Apple Silicon con 24 GB de memoria unificada (Mac de 24 GB como mínimo recomendado); para el nivel 3,17bpw (glimmer-air) se apunta a MacBook Air o Mini de 16 GB.
- GPU destacadas: Apple M5 Max (38,27 tok/s en solitario, 61,02 tok/s con DFlash-2) y Apple M6 base (11,90 tok/s en solitario, 20,80 tok/s con DFlash-2).
- No es ejecutable en GPU NVIDIA ni AMD: los pesos están en formato MLX y dependen de la librería mlx y mlx-vlm.
- Opciones de despliegue: mlx-vlm estándar (PR #3022), con soporte opcional del asistente DFlash-2 (precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit, 1,59 GiB).
- Latencia y throughput: ver tabla de benchmarks; la decodificación especulativa con DFlash-2 ofrece entre 1,59× y 2,55× de aceleración según plataforma.

## Comparativa con modelos similares

| Aspecto | Este modelo (3.61bpw v2.5) | precisit 4.67bpw v2.5 | precisit 3.17bpw (glimmer-air) | LM Studio MLX-4bit (QAT-INT4) |
|---|---|---|---|---|
| Modelo base | Muse-Glimmer-1.5-30B | Muse-Glimmer-1.5-30B | Muse-Glimmer-1.5-30B | Muse-Glimmer-1.5-30B |
| Parámetros | 29,78B (denso) | 29,78B (denso) | 29,78B (denso) | 29,78B (denso) |
| Contexto | 1M (64K Q8-KV verificado) | 1M | 1M | 1M |
| Disco (GiB) | 12,50 | 16,20 | 11,00 | 16,18 |
| Top-1 (16K vs BF16) | 87,63% | 93,63% | 82,73% | 91,41% |
| GPQA-Diamond | 83,3% | 83,3% | 76,8% | 82,3% |
| HumanEval+ | 90,2% | 89,6% | 92,7% | 89,6% |
| Mac objetivo | 24 GB compacto / contexto largo | 24 GB flagship | 16 GB Air / Mini | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 | Apache 2.0 (heredada del base) |
| Disponibilidad | Hugging Face (precisit) | Hugging Face (precisit) | Hugging Face (precisit) | Hugging Face (precisit) |

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: al estar en formato MLX, no es utilizable en CUDA, ROCm ni CPU convencional sin conversión adicional.
- Divergencia frente al BF16: la KLD media a 16K asciende a 0,10731 (frente a 0,00336 en el nivel 6,35bpw), con Top-1 del 87,63%; en tareas muy sensibles a matices de baja probabilidad puede haber degradación.
- Riesgo de alucinación: como todo modelo generativo de 30B, puede producir afirmaciones falsas, especialmente en contextos muy largos o en idiomas distintos del inglés no evaluados.
- Cobertura lingüística limitada en la documentación: solo se aportan métricas para inglés y sueco (Belebele-sv, ScaLA-sv); el rendimiento en otros idiomas no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se incluye un USAGE_POLICY.md del modelo original que conviene revisar antes de desplegar en producción.
- El contexto de 1M tokens es una especificación del modelo base; en esta cuantización solo se ha verificado recuperación needle a 64K con caché Q8-KV, y el pico de memoria crece con la longitud de contexto (17,13 GiB a 16K).
- No se han publicado datos de P99 KLD para este nivel concreto en la información disponible.
- Dependencia de mlx-vlm (PR #3022) para la carga: versiones antiguas de la librería pueden no soportar la arquitectura o los formatos de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Versión v2.0 fijada (git tag): https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw/tree/v2.0
- Nivel 6,35bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw
- Nivel 4,67bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw
- Nivel 3,17bpw (glimmer-air): https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw
- Asistente DFlash-2: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Visualización de asignación de bits: https://tensorlens.dev/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw
- Artículos referenciados en las etiquetas: arXiv:2504.13181 y arXiv:2609.19969
