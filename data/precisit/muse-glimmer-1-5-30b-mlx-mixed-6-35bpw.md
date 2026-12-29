# precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw

## Resumen
Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw es una cuantizacion mixta en formato MLX del modelo multimodal denso Muse-Glimmer-1.5-30B de meta-models, preparada por el usuario precisit para ejecucion en Apple Silicon. El modelo original es un transformer denso de 29,78B parametros en BF16 con encoder de vision ViT-G/14 de 50 capas y una ventana de contexto de 1M tokens, orientado a tareas image-text-to-text, razonamiento, conversacional y tool calling.

La cuantizacion emplea el metodo propietario SegKGB v2.5, combinando escalado de canales AWQ absorbido sin sobrecoste y asignacion de sensibilidad minimax en 4 ejes (Winsorized-VJP). El resultado ocupa 22,00 GiB en disco con una media efectiva de 6,35 bits por peso (bpw), lo que permite cargar el modelo en Macs de 32 GB o superiores con `mlx-vlm` estandar.

Su relevancia actual reside en que acerca un modelo de 30B con vision y 1M de contexto a hardware de consumo Apple, manteniendo una divergencia KL de 0,00336 respecto a BF16 a 16K y un 97,33% de coincidencia Top-1, con licencia Apache 2.0 y sin parches privados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal con encoder de vision ViT-G/14 (50 capas) |
| Parametros totales | 29,78B (modelo base); cuantizacion a 6,35 bpw efectivos |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens (hasta 64K verificado con vision cargada) |
| Tipos de cuantizacion | MLX mixed-precision 6,35 bpw (SegKGB v2.5: AWQ absorbido + asignacion minimax 4 ejes); vision en 8@64 |
| Idiomas soportados | Ingles y multilingue (capacidades verificadas en sueco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 29,78B parametros en BF16 con encoder de vision ViT-G/14 de 50 capas, disenado para entrada image-text-to-text y con ventana de contexto de hasta 1M tokens. La cuantizacion de precisit no modifica la arquitectura: redistribuye bits por capa y por eje segun sensibilidad, aplicando escalado de canales AWQ absorbido que no anade latencia en tiempo de ejecucion.

Segun la model card, los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se especifican en la informacion disponible. La cuantizacion se evalua con `precisit_eval_v3` a 16K tokens frente al modelo BF16 de referencia (55,46 GiB), reportando KL media de 0,00336, P99 de 0,044 y P99.9 de 0,151. Todas las lineales de vision (303) se cuantizan a 8 bits con grupo 64.

## Capacidades
- Generacion de texto en ingles y multilingue, con capacidad verificada en sueco (ScaLA-sv 80,0%, Belebele-sv 94,5%).
- Razonamiento complejo: 83,3% en GPQA-Diamond y 89,2% en MATH-500 nivel 4-5.
- Generacion de codigo: 89,0% en HumanEval+.
- Tool calling / function calling: 11/12 en pruebas de llamada a herramientas.
- Comprension de imagenes mediante encoder ViT-G/14, con 4/4 sondas deterministicas de vision superadas.
- Contexto largo de hasta 1M tokens (recuperacion needle verificado a 64K con KV en BF16).
- Modo conversacional multi-turno.
- Compatibilidad con decodificacion especulativa DFlash-2 mediante el modelo asistente complementario.
- Carga directa en `mlx-vlm` estandar (PR #3022) sin parches.

## Casos de uso
- Asistente local en Mac de 32 GB: el modelo cabe en 22,00 GiB en disco y pico de 22,7 GiB a 1K en M6, permitiendo un asistente multimodal privado sin conexion a la nube.
- Analisis de documentos e imagenes con contexto largo: la ventana de 1M tokens permite procesar contratos, manuales o informes extensos junto con capturas o diagramas.
- Generacion de codigo asistida: soporte de tool calling y 89,0% en HumanEval+ lo hacen adecuado para integrarse en editores locales y flujos de revision de codigo en Apple Silicon.
- Razonamiento matemático y cientifico: los resultados en MATH-500 y GPQA-Diamond permiten usarlo como tutor o apoyo en resolucion de problemas tecnicos de nivel avanzado.
- Agentes multi-paso: el tool calling y el contexto largo facilitan cadenas de llamadas a herramientas con historial extenso de conversacion.
- Atencion al cliente multilingue: el soporte multilingue y conversacional permite gestionar hilos multi-turno con contexto amplio en Mac locales.
- Prototipado de pipelines VLM en investigacion: la licencia Apache 2.0 y la carga en `mlx-vlm` estandar simplifican experimentos academicos sin dependencias propietarias.

## Benchmarks y rendimiento

| Benchmark | Resultado (6,35 bpw v2.5) | Referencia BF16 | Otros modelos de la familia |
|---|---|---|---|
| KL media 16K (`precisit_eval_v3`) | 0,00336 | 0,00000 | 0,03132 (4,67 bpw) / 0,22168 (3,17 bpw) |
| Top-1 vs BF16 | 97,3% | 100,0% | 93,6% (4,67 bpw) / 87,6% (3,61 bpw) |
| GPQA-Diamond (198) | 83,3% | 82,3% | 84,3% (4,67 bpw) / 77,8% (3,17 bpw) |
| MATH-500 L4-5 (120) | 89,2% | 89,2% | 91,7% (4,67 bpw) / 86,7% (3,17 bpw) |
| HumanEval+ (164) | 89,0% | 90,2% | 89,6% (4,67 bpw) / 92,7% (3,17 bpw) |
| Tool-Call | 11/12 | No disponible | No disponible |
| Decodificacion M5 Max 1K (tok/s) | 24,2 | 10,3 | 32,4 (4,67 bpw) / 37,8 (3,61 bpw) |
| Decodificacion M6 1K (tok/s) | 6,5 | No disponible | 9,6 (4,67 bpw) / 11,7 (3,61 bpw) |

## Requisitos de hardware
- VRAM/peso en disco: 22,00 GiB en disco; pico de 22,7 GiB a 1K en Apple M6 (32 GB) y 23,0 GiB a 1K / 24,5 GiB a 64K en Apple M5 Max (128 GB).
- Objetivo recomendado: Mac de 32 GB o superior con Apple Silicon; en M6 puede requerir elevar el limite de memoria GPU por encima del limite predeterminado de macOS (29 GiB).
- En M6 32 GB se reportan 302 tok/s en prompt prefill / 6,5 tok/s de decodificacion en modo autonómo; 15,3 tok/s con DFlash-2.
- En M5 Max se reportan 1.015 tok/s de prefill / 24,2 tok/s de decodificacion; 50,5 tok/s con DFlash-2.
- Opciones de despliegue: `mlx-vlm` estandar (compatible con esta cuantizacion), con el modelo complementario `assistant-MLX-4bit` para decodificacion especulativa DFlash-2.
- No se reportan requisitos para GPU NVIDIA ni para despliegues con vLLM, llama.cpp o TGI en esta model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Peso en disco |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw (este) | 29,78B denso | 1M | Apache 2.0 | Hugging Face, `mlx-vlm` | 22,00 GiB |
| Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw | 29,78B denso | 1M | Apache 2.0 | Hugging Face | 16,20 GiB |
| Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw | 29,78B denso | 1M | Apache 2.0 | Hugging Face | 12,50 GiB |
| Muse-Glimmer-1.5-30B BF16 (upstream) | 29,78B denso | 1M | Apache 2.0 | Hugging Face | 55,46 GiB |
| LM Studio QAT-INT4 | 29,78B denso | 1M | Apache 2.0 | LM Studio | No disponible |
| Meta Muse-Glimmer-1.5-30B-NVFP4 | 29,78B denso | 1M | Apache 2.0 | Hugging Face (no carga en `mlx-vlm` estandar) | No disponible |

## Limitaciones y advertencias
- Alucinacion: como modelo generativo de 30B, presenta riesgo de afirmaciones incorrectas, especialmente en contextos muy largos o tareas fuera de dominio.
- Sesgos: no se publican evaluaciones de sesgo en la informacion disponible; el idioma principal de entrenamiento es ingles y las capacidades multilingues se han verificado solo parcialmente (sueco).
- Contexto: aunque la ventana nominal es de 1M tokens, las pruebas reportadas se limitan a 16K y 64K; en 32 GB con vision cargada y contexto de 64K puede necesitarse ampliar el limite de memoria GPU de macOS.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se incluye `USAGE_POLICY.md` upstream que debe revisarse antes de producción.
- Compatibilidad: esta cuantizacion depende de `mlx-vlm` (PR #3022) y de Apple Silicon; no es portable a vLLM, llama.cpp ni GPU NVIDIA.
- Rendimiento en hardware modesto: en M6 32 GB la decodificacion autonoma es de 6,5 tok/s, lo que puede ser insuficiente para aplicaciones interactivas sin DFlash-2.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version anterior v2.0 (tag git): https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw/tree/v2.0
- Coleccion completa: https://huggingface.co/collections/precisit/muse-glimmer-15-30b-mlx-segkgb
- Mapa interactivo de bits en TensorLens: https://tensorlens.dev/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw
- Fact Sheet PDF: ./assets/muse-glimmer-1.5-fact-sheet.pdf (relativo al repositorio en Hugging Face)
- Modelo complementario DFlash-2: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Variante 4,67 bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw
- Variante 3,61 bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw
- Variante 3,17 bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw
- Articulo arXiv 2504.13181: https://arxiv.org/abs/2504.13181
- Articulo arXiv 2609.19969: https://arxiv.org/abs/2609.19969
