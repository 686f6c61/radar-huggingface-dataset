# Qntology/zoro-1-gguf

## Resumen

Zoro-1 GGUF es la distribucion cuantizada del modelo `trillionlabs/Zoro-1`, empaquetada por Qntology con el objetivo de hacerlo ejecutable en hardware de consumo. El paquete incluye pesos en formato GGUF en varias recetas de cuantizacion (Q8_0, piramide sin perdida, bonsai ternario experimental y niveles NVFP8/NVFP4 para GPUs NVIDIA), junto con sidecars multimodales de audio y vision procedentes de una destilacion sintetica propia. El modelo base declara una arquitectura hibrida con atencion lineal DeltaNet y decodificacion especulativa interna, orientada a tareas de agente y tool calling con decisiones tipadas.

El dato mas relevante tecnicamente es que el modelo declara 3.497.342.976 parametros totales, lo que lo situa en la categoria de 3,5B, pero con un diseno hibrido que combina capas transformer con bloques DeltaNet y un encoder ViT de 24 capas para vision. La model card describe ademas tecnicas de difusion por bloques y decodificacion especulativa autoalimentada, asi como cabezas de puntero calibradas para inferencia acustica en el rango de 0 a 50 kHz.

La relevancia practica del paquete esta en su estrategia de despliegue: ofrece variantes que caben en GPUs de gama media y baja (se documentan pruebas en RX 6600 y RTX 3050 Laptop de 4 GB), con metricas de latencia y calidad de cuantizacion verificadas por el autor. Es, por tanto, un caso de estudio de compresion agresiva sobre un modelo multimodal pequeno, mas que un modelo nuevo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida transformer + DeltaNet (atencion lineal), difusion por bloques, encoder ViT de 24 capas para vision |
| Parametros totales | 3.497.342.976 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, pyramid (zoro-safe), bonsai hibrido ternario 1.58-bit, NVFP8, NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | qntology-dual-upstream-apache-mit (licencia "other" con doble ascendencia Apache/MIT) |
| Formato de pesos | GGUF, safetensors (sidecars) |

## Arquitectura y entrenamiento

La model card describe el modelo base como una arquitectura hibrida que intercala bloques DeltaNet (atencion lineal con estado recurrente) con capas de atencion completa, e incorpora un encoder de vision ViT de 24 capas con operaciones nativas en GPU (LayerNorm tipo Chan-Welford, RoPE 2D fusionado y GELU con sesgo). Se mencionan ademas mecanismos de difusion por bloques y decodificacion especulativa autoalimentada, etiquetados como "block-diffusion" e "hybrid-diffusion". No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El paquete GGUF anade sidecars de destilacion sintetica audio-vision: un stem FISHER en CPU para sub-bandas de 0 a 50 kHz (384 dimensiones, u8 con escala), un puente de cross-attention de 2560 dimensiones con proyecciones MRL de 768 y 256, y una cabeza de puntero calibrada con escala 0,08. Las cuantizaciones NVFP8 y NVFP4 se generan con GPTQ por bloques (BlockHessian con Cholesky, B <= 256) calibrado con imatrix fuera de muestra, manteniendo en GGUF los embeddings, las normas y los tensores SSM pequenos. La innovacion destacable es la receta "bonsai", que aplica cuantizacion ternaria de 1.58 bits solo a las FFN DeltaNet intermedias y conserva el resto en BF16/Q8, logrando 33,1 ms/token frente a 115,4 ms/token del Q8 de referencia en una RX 6600.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con modo de decodificacion especulativa interna.
- Tool calling y function calling, con soporte declarado para agentes y decisiones tipadas ("typed-decisions").
- Razonamiento multi-paso orientado a bucles autonomos de agente.
- Vision: encoder ViT de 24 capas integrado en el paquete multimodal.
- Audio: inferencia acustica y de vibracion en el rango de 0 a 50 kHz mediante los sidecars FISHER y el puente AV.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Cabezas de puntero calibradas (JEV) para tareas de seleccion y verificacion con umbral de confianza.

## Casos de uso

- Monitorizacion industrial predictiva: los sidecars acusticos permiten clasificar senales de vibracion de 0 a 50 kHz en el propio dispositivo, con una tasa de acierto de 0,9911 en la prueba de estres de 112 muestras documentada por el autor.
- Agentes autonomos con tool calling: el modelo declara soporte de decisiones tipadas y bucles multi-paso, adecuado para orquestar llamadas a APIs en pipelines de automatizacion.
- Inspeccion visual en el borde: el encoder ViT de 24 capas y las variantes que caben en 3 GB de VRAM permiten desplegar tareas de vision en GPUs de gama baja como la RX 6600.
- Asistencia tecnica en entornos con hardware limitado: la variante bonsai de 3,7 GB permite generar texto a 33 ms/token en una GPU de consumo, suficiente para respuestas interactivas en atencion al cliente interna.
- Verificacion y control de calidad de senales: la cabeza JEV con calibracion ECE de 0,0011 en la prueba limpia sirve para tareas de aceptacion/rechazo con umbral de confianza explicito.
- Prototipado de investigacion en cuantizacion: el paquete incluye cinco recetas comparables (Q8, pyramid, bonsai, NVFP8, NVFP4) con metricas NLL y top-1 documentadas, util para estudiar el impacto de la compresion en modelos multimodales pequenos.
- Despliegue en portatiles con 4 GB de VRAM: aunque la generacion greedy se omite por presupuesto de VRAM en la RTX 3050, la evaluacion teacher-forcing y el encoder de vision si se verifican, lo que permite usos de scoring y validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos aportados por el autor son metricas internas de cuantizacion y de las cabezas auxiliares:

| Prueba | Metrica | Valor |
|---|---|---|
| Round 1 clean test (n=84) | accuracy / rev_agree / ECE / AUROC | 1,0000 / 0,9881 / 0,0011 / 0,9554 |
| Round 2 stress test (n=112) | accuracy / rev_agree / ECE / AUROC | 0,9911 / 0,9821 / 0,0084 / 0,9299 |
| Round 2 stress test | P1-CF / BOUNDARY-P4-CF | 0,9286 / 1,0000 |
| zoro-q8 (RX 6600) | Gate 3 / NLL / latencia | 46/46 (max_dp 0,00294) / 0,30779 / 115,4 ms/token |
| zoro-pyramid (RTX 3050) | NLL / top-1 match | 3,27638 (+0,00046) / 98,81 % |
| zoro-nvfp8 (RTX 3050) | NLL / top-1 match | 3,28133 (+0,00542) / 97,39 % |
| zoro-nvfp4 (RTX 3050) | NLL / top-1 match | 3,27352 (-0,00239) / 94,77 % |
| zoro-bonsai (RX 6600) | latencia / VRAM | 33,1 ms/token / 3108 MB |
| GPU E2E | ROCm / Vulkan | 16/16 (2270,51 ms) / 8/8 (6422,11 ms) |

## Requisitos de hardware

- VRAM estimada: 3,1 GB para la variante bonsai en ROCm; alrededor de 4,0 GB para pyramid y 4,3 GB para Q8.
- GPU verificadas por el autor: AMD RX 6600 (ROCm y Vulkan) y NVIDIA RTX 3050 Laptop de 4 GB (CUDA 13.3, sm_86).
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o mas; en la RTX 3050 la generacion greedy se omite por presupuesto de VRAM, pero la evaluacion teacher-forcing y el encoder de vision funcionan.
- Niveles NVIDIA: NVFP8 y NVFP4 requieren sm_80+ (Ada/Hopper para NVFP8, Blackwell para NVFP4), con prefill mediante GEMM BF16 en Tensor Cores.
- Opciones de despliegue: runtime propio `Qntology/zoro-gravity` (candle-rocm-vulkan), con rutas CUDA, ROCm y Vulkan; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 33,1 ms/token en bonsai y 115,4 ms/token en Q8 sobre RX 6600; 24,0 ms/token en modo especulativo Q8.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento en benchmarks estandar que permitan una comparacion fiable con alternativas de tamano similar, y la arquitectura hibrida con sidecars acusticos no tiene equivalentes directos documentados en la model card.

## Limitaciones y advertencias

- La generacion greedy no es viable en GPUs de 4 GB como la RTX 3050, lo que limita el uso interactivo en ese hardware.
- La variante bonsai introduce 207 cambios de token sobre 2798 en la evaluacion del writer (NLL 0,37613), por lo que no es sin perdida.
- Los benchmarks publicados son internos del autor, con muestras pequenas (n=84 y n=112) y sin validacion externa.
- No se detallan sesgos conocidos, composicion del dataset ni cobertura idiomatica, lo que impide evaluar riesgos de alucinacion o sesgo por idioma.
- La licencia es "other" con doble ascendencia Apache/MIT; conviene revisar el fichero LICENSE antes de un uso comercial, ya que las condiciones exactas no se detallan en la informacion disponible.
- El modelo base y los sidecars provienen de multiples ascendentes (trillionlabs, KRAFTON, Google, jiangab), lo que puede imponer obligaciones adicionales de atribucion.
- El despliegue depende del runtime propietario zoro-gravity; no se documenta compatibilidad con ecosistemas estandar de inferencia.
- Las capacidades de audio y vision dependen de sidecars separados que deben cargarse junto con los pesos principales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qntology/zoro-1-gguf
- Paquete de sidecars audio-vision: https://huggingface.co/Qntology/zoro-1-av-distill
- Runtime y libreria de destilacion: https://github.com/Qntology/zoro-gravity
- Caso de estudio industrial: https://github.com/Qntology/blueprint-sandbox
- Modelo base: https://huggingface.co/trillionlabs/Zoro-1
- Ascendente KRAFTON: https://huggingface.co/KRAFTON/Raon-1-nano
- Ascendente de embeddings: https://huggingface.co/google/embeddinggemma-2
- Ascendente FISHER: https://huggingface.co/jiangab/FISHER-small-0723
