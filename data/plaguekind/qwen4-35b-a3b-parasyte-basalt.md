# Plaguekind/Qwen4-35B-A3B-Parasyte-basalt

## Resumen

Qwen4-35B-A3B-Parasyte-basalt es un empaquetado en un único fichero del modelo Qwen4-35B-A3B (Qwen, arquitectura MoE con 35.000 millones de parámetros totales y unos 3.000 millones activos) para el motor de inferencia basalt. El autor del empaquetado es Plaguekind, que parte del pack NVFP4 de RadixArk y le injerta un LoRA de abliteration de rango 1 de AtomicChat, dando lugar a una variante "uncensored" a nivel de pesos. El modelo es nativamente multimodal (entrada de texto, imagen y vídeo) y conserva el cabezal de visión Qwen3-VL.

La relevancia de este artefacto es doble. Por un lado, demuestra un flujo de cuantización agresiva NVFP4 sobre los expertos enrutados (40 capas × 256 expertos, top-k 8) manteniendo en Q6_K/Q8_0 las rutas recurrentes sensibles (atención, GDN y expertos compartidos). Por otro, incluye dos mecanismos de decodificación especulativa: un drafter de bloques DFlash 2 de RadixArk y un drafter MTP de reserva, con tasas de aceptación declaradas del 67-85 %.

El resultado es un fichero de 43,0 GiB que solo funciona sobre el motor basalt (no es un GGUF autónomo), con licencia Apache 2.0 y pensado para despliegues agénticos de alta velocidad en GPU de consumo de gama alta, como la RTX 5090 empleada por el autor para las mediciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto, imagen y vídeo), con capas GDN, atención dispersa, hyper-connections y cabezal de visión Qwen3-VL |
| Parametros totales | 35B (aproximado, según nomenclatura del modelo base) |
| Parametros activos | ~3B (MoE, top-k 8 de 256 expertos enrutados por capa, 40 capas) |
| Longitud de contexto | Hasta 1.048.576 tokens configurados en la medición del autor (`--max-context 1048576`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, escalas por bloque de 16 UE4M3), Q6_K / Q8_0 (atención, GDN, expertos compartidos), Q8_0 (tabla PLE, embeddings, cabeza de salida), BF16 (torre de visión, router, indexador, drafter DFlash 2), int8 (hyper-connections), Q2_0 (expertos del drafter MTP) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack de un solo fichero para el motor basalt); no es GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados por capa (top-k 8), lo que da unos 3B parámetros activos sobre 35B totales. Incorpora rutas GDN (atención lineal recurrente), atención dispersa con indexador propio, hyper-connections y una tabla PLE (per-layer n-gram) de 20B que reside en RAM al cargar. El pipeline es `image-text-to-text`, con torre de visión Qwen3-VL en BF16, por lo que acepta texto, imagen y vídeo como entrada.

El empaquetado de Plaguekind no reentrena el modelo: parte del pack NVFP4 calibrado de RadixArk (`Qwen4-35B-A3B-NVFP4-dflash2.basalt`) e injerta in situ un LoRA de abliteration de rango 1 (alpha 1.0) procedente de AtomicChat/Qwen4-35B-A3B-Uncensored. La fusión se realiza con `tools/convert/lora_graft.py` del árbol de basalt: cada sitio se desquantiza, se actualiza con `W += alpha·(B@A)` y se requantiza a su propio suelo de códec. Se modificaron 10.240 expertos enrutados y 82 sitios densos (ffn_down de expertos compartidos, ssm_out de GDN, attn_output, token_embd, ple_value). Los residuos de requantización declarados son de 3-4,5e-4 rms para Q6_K, 6,2e-5 para Q8_0 y 3,1e-5 para BF16. No se especifican datos de entrenamiento (número de tokens, composición del dataset ni etapas de RLHF/DPO) en la información disponible.

La innovación técnica principal es la combinación de cuantización NVFP4 calibrada con decodificación especulativa de dos niveles: el drafter de bloques DFlash 2 (prioritario) y el drafter MTP (reserva), conmutables mediante `--drafter mtp` y desactivables con `--spec 0`.

## Capacidades

- Generación de texto y razonamiento multimodal: entrada de texto, imagen y vídeo, con torre de visión Qwen3-VL en BF16.
- Modo de razonamiento con etiquetas think, gestionado por el protocolo de chat `qwen4` (codificador propio de Qwen).
- Generación de código y salida estructurada (JSON, tool calls), donde el drafter DFlash 2 alcanza su máxima tasa de aceptación.
- Tool calling y function calling, con decodificación acelerada durante las llamadas a herramientas (800-1.000+ t/s medidos).
- Uso agéntico multi-paso: el autor declara uso en producción de vídeo con contenido creativo y clínico sin rechazos.
- Capacidad "uncensored" a nivel de pesos: la maquinaria de rechazo existe pero no se activa, sin necesidad de jailbreak ni system prompt.
- Multilingüe: no disponible (no se detallan los idiomas cubiertos).

## Casos de uso

- Atención al cliente automatizada: con hasta 1.048.576 tokens de contexto configurados, el modelo puede mantener conversaciones multi-turno con historiales largos y documentación adjunta sin truncar, y el drafter acelera las respuestas estructuradas típicas de un chatbot.
- Generación de código en producción: soporta tool calling y salida estructurada; la decodificación especulativa rinde al máximo en JSON y código, lo que lo hace adecuado para pipelines de CI/CD que necesiten generar parches o llamadas a APIs.
- Agentes autónomos multi-paso: la combinación de contexto largo, tool calling y velocidades de 300-500 t/s en tráfico agéntico normal permite cadenas de razonamiento y ejecución de herramientas con latencia baja en una sola GPU de consumo.
- Análisis de documentos con imágenes: al aceptar imagen y vídeo como entrada, puede procesar capturas, diagramas o fotogramas junto al texto en tareas de extracción y resumen.
- Creación de contenido creativo sin filtros: el injerto de abliteration permite generar narrativa, guiones o material clínico sin rechazos, según la verificación del autor en uso agéntico real.
- Prototipado e investigación sobre cuantización: el pack sirve como referencia reproducible de NVFP4 calibrado con injerto LoRA in situ, útil para estudiar el impacto de la cuantización en la calidad (KLD 0,0196 frente a BF16).
- Despliegue de un asistente multimodal en una RTX 5090: el fichero de 43,0 GiB cabe en 32 GB de VRAM solo con offload parcial de la tabla PLE a RAM, lo que permite montar un asistente local con visión y contexto de un millón de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento publicados son métricas de calidad de cuantización y de velocidad de inferencia medidas por el autor:

| Metrica | Valor |
|---|---|
| KLD frente a BF16 (28 conversaciones, 12.383 filas) | 0,0196 ± 0,0022 |
| Top-1 frente a BF16 | 95,69 ± 0,28 % |
| KLD del build principal (re-redondeo desde BF16) | 0,0230 |
| Top-1 del build principal | 95,19 % |
| Aceptación del drafter DFlash 2 | 67-85 % (mediana ~60-65 % en tráfico mixto) |
| Decode en RTX 5090 (tráfico agéntico) | 300-500 t/s |
| Decode en RTX 5090 (tool calls) | 800-1.000+ t/s |
| Prefill en RTX 5090 (en frío) | ~15.000-25.000 tok/s |

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 43,0 GiB; los expertos NVFP4 y las matrices Q6_K/Q8_0 deben residir en VRAM, mientras que la tabla PLE de 20B es residente en RAM al cargar, lo que reduce el requisito efectivo de VRAM.
- GPU recomendadas: RTX 5090 (validada por el autor con `--kv int8 --max-context 1048576`), y por capacidad, A100 80 GB, H100 80 GB o RTX 6000 Ada para despliegues sin offload.
- GPU de consumo: cabe en una RTX 5090 de 32 GB con la tabla PLE en RAM; en GPUs de 24 GB (RTX 4090) no hay datos publicados y probablemente requiera offload adicional de secciones.
- Opciones de despliegue: exclusivamente el motor basalt (https://github.com/jesdga95/basalt); no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un GGUF ni safetensors estándar.
- Latencia y throughput: decode de 300-500 t/s en tráfico normal y 800-1.000+ t/s en tool calls; prefill en frío de ~15.000-25.000 tok/s, con la caché de prompt amortizando el prefill en turnos diarios.
- Decodificación especulativa: DFlash 2 activo por defecto; MTP como reserva (`--drafter mtp`); desactivable con `--spec 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Parasyte-basalt | 35B totales / ~3B activos | Hasta 1.048.576 | NVFP4 + Q6_K/Q8_0/BF16 | Apache 2.0 | basalt |
| Qwen4-35B-A3B-NVFP4-dflash2 (RadixArk) | 35B totales / ~3B activos | No disponible | NVFP4 + Q6_K/Q8_0/BF16 | Apache 2.0 | basalt |
| Qwen4-35B-A3B-Uncensored (AtomicChat) | 35B totales / ~3B activos | No disponible | BF16 (adaptador LoRA separado) | Apache 2.0 | safetensors / LoRA |
| Qwen4-35B-A3B (base, Qwen) | 35B totales / ~3B activos | No disponible | BF16 | Apache 2.0 | safetensors |

La diferencia principal frente a los packs de RadixArk y AtomicChat es la fusión permanente del LoRA de abliteration en los pesos y la inclusión simultánea de los drafters DFlash 2 y MTP en un único fichero. Frente al modelo base de Qwen, la ventaja es la reducción de tamaño (43,0 GiB frente a un BF16 de ~70 GB) y la aceleración especulativa, a costa de depender exclusivamente del motor basalt.

## Limitaciones y advertencias

- Dependencia total del motor basalt: no es un GGUF ni safetensors y no puede cargarse en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y el ecosistema de herramientas.
- Naturaleza "uncensored": el injerto de abliteration elimina los rechazos a nivel de pesos; en producción implica riesgo de generar contenido dañino, ilegal o clínicamente inapropiado sin salvaguardas, y exige filtros externos.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; como todo LLM, puede inventar datos, especialmente con contexto muy largo.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe ni calidad por idioma.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y la responsabilidad del contenido generado recae en el desplegador.
- Sin benchmarks estándar: no hay datos de MMLU, HumanEval o GSM8K que permitan comparar su calidad frente a alternativas.
- Huella de memoria: la tabla PLE de 20B es residente en RAM, por lo que el sistema completo necesita RAM abundante además de la VRAM.
- Madurez: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el autor es un particular (Plaguekind), no el equipo de Qwen ni RadixArk; conviene validar el pack en el propio entorno antes de usarlo en producción.
- Integridad verificable: el autor publica SHA-256 del fichero y de la base pre-injerto, pero la reproducibilidad del injerto depende de sus herramientas y de su archivo de activos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Plaguekind/Qwen4-35B-A3B-Parasyte-basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack NVFP4 de origen (RadixArk): `Qwen4-35B-A3B-NVFP4-dflash2.basalt` (referenciado en la model card, sin URL directa)
- Adaptador de abliteration de origen: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored
- Motor basalt: https://github.com/jesdga95/basalt
