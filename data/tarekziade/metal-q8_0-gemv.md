# tarekziade/metal-q8_0-gemv

## Resumen

metal-q8_0-gemv es un kernel de multiplicación matricial (matmul) con pesos cuantizados en formato GGUF Q8_0, escrito en Metal y compilado en tiempo de ejecución desde PyTorch mediante `torch.mps.compile_shader`. Lo desarrolla tarekziade y está publicado con licencia MIT. No es un modelo de lenguaje, sino un componente de inferencia: un kernel GEMV (multiplicación matriz-vector) optimizado para la fase de decodificación en GPUs de Apple Silicon.

El problema que resuelve es concreto: `transformers` no dispone de un runtime int8 sobre Metal (bitsandbytes es solo CUDA y la ruta GGUF deconvierte a fp16). Esto hacía que `transformers serve` fuese aproximadamente el doble de lento y el doble de pesado en memoria que `llama.cpp` para un modelo de 4B. El kernel lee directamente el layout Q8_0 de GGUF (int8 `q` más escalas fp16 por cada 32 pesos), de modo que un modelo GGUF se ejecuta de forma nativa en int8 en la GPU en lugar de deconvirtirse a fp16.

La relevancia es práctica: en decodificación con batch size 1 el rendimiento en GPUs de Apple está limitado por el ancho de banda de memoria de los pesos, por lo que leer int8 en lugar de fp16 duplica aproximadamente el throughput de un solo stream y reduce a la mitad la RAM ocupada por los pesos. El resultado es un kernel exacto respecto a los pesos GGUF (error absoluto máximo ≈ 2e-3, atribuible al redondeo de activaciones en fp16) y con rendimiento comparable al kernel affine int8 de MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernel Metal (GEMV) para matmul con pesos Q8_0; un simdgroup de 32 lanes por fila de salida |
| Parametros totales | no disponible (no es un modelo) |
| Parametros activos | no disponible (no es un modelo) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | Q8_0 exclusivamente (int8 simetrico, grupo de 32 pesos, una escala fp16 `d` por bloque; valor = `d·q`) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | GGUF Q8_0 leido directamente; tensores int8 `q` [N,K] y escalas fp16 [N,K/32] |

## Arquitectura y entrenamiento

No es un modelo entrenado, por lo que no hay dataset, tokens ni proceso de RLHF/DPO. Se trata de un kernel de cómputo escrito en Metal e integrado en Python (`q8_0_metal.py`), con el código Metal embebido como cadena y compilado en el primer uso mediante `torch.mps.compile_shader`, sin necesidad de toolchain de compilación ni de Xcode.

La implementación asigna un simdgroup (32 lanes) por cada fila de salida; los lanes recorren los bloques `K/32` con cargas vectorizadas `char4`/`half4` y una reducción `simd_sum`. Al operar sobre el layout Q8_0 nativo no requiere zero-point, ni empaquetado uint32, ni un round-trip de recuantización, lo que lo hace exacto respecto a los pesos GGUF. La ruta optimizada es la GEMV de decodificación (`y = x @ dequant(W).T`, M=1); para prefill (M>1) se recurre a un matmul fp16 con deconversión.

## Capacidades

- Ejecución nativa int8 de pesos GGUF Q8_0 en GPU Metal/MPS sin deconvertir a fp16.
- Sustitución directa de capas `nn.Linear` en float16 sin sesgo mediante `Q8_0Linear.from_linear`.
- API de bajo nivel: `quantize_q8_0(weight)` produce `q` int8 y `scales` fp16; `q8_0_gemv(x, q, scales)` ejecuta la GEMV de decodificación.
- Carga directa de bloques Q8_0 procedentes de ficheros GGUF.
- Compilación JIT del shader desde PyTorch, sin toolchain externo.
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un componente de cómputo, no un modelo generativo.

## Casos de uso

- Acelerar la decodificación de LLMs GGUF en Mac: integrar el kernel en un servidor de inferencia basado en `transformers` para que los pesos Q8_0 se lean en int8 sobre MPS, doblando el throughput de un solo stream frente a la ruta fp16.
- Reducir el uso de memoria en equipos Apple Silicon: al mantener los pesos en int8 en lugar de fp16, la RAM dedicada a pesos se reduce aproximadamente a la mitad, lo que permite cargar modelos más grandes en Macs con memoria unificada limitada.
- Sustitución de capas en modelos existentes: reemplazar capas `nn.Linear` fp16 por `Q8_0Linear` en un modelo PyTorch que corre en `mps` para obtener inferencia int8 sin cambiar el resto del grafo.
- Evaluación comparativa de kernels: usar los benchmarks incluidos (formas de un modelo 4B: hidden 3072, FFN 8256, vocab 98304) como referencia para medir alternativas de cuantización en Metal.
- Prototipado de runtimes int8 en Apple Silicon: servir de base para implementar rutas de decodificación int8 en herramientas que hoy dependen de `llama.cpp` para obtener rendimiento equivalente.
- Investigación sobre cuantización: al ser exacto respecto a Q8_0 (error máximo ≈ 2e-3), permite aislar el efecto del redondeo de activaciones en fp16 del efecto de la propia cuantización de pesos.

## Benchmarks y rendimiento

Decodificación M=1 en Apple Silicon (serie M), activaciones float16. Tiempos en ms por llamada (menor es mejor); formas de un modelo de 4B.

| Matmul | fp16 matmul | Este kernel | MLX affine int8 | Aceleración vs fp16 |
|---|---|---|---|---|
| qkv/o 3072×3072 | 0.225 | 0.089 | 0.083 | 2.5× |
| gate/up 8256×3072 | 0.423 | 0.231 | 0.208 | 1.8× |
| down 3072×8256 | 0.428 | 0.214 | 0.212 | 2.0× |
| lm_head 98304×3072 | 4.71 | 2.44 | 2.58 | 1.9× |

El autor indica que el rendimiento está a la par del kernel affine int8 de MLX (referencia `kernels-community/mlx-quantization-metal-kernels`, affine int8 grupo 64) y es más rápido en `lm_head`, siendo además exacto para Q8_0.

## Requisitos de hardware

- GPU Apple Silicon (serie M) con macOS.
- PyTorch ≥ 2.15, necesario para `torch.mps.compile_shader`.
- VRAM: no aplica como modelo; el beneficio es que los pesos Q8_0 ocupan aproximadamente la mitad que en fp16.
- No requiere GPU NVIDIA (A100, H100, RTX 4090) ni CUDA; está diseñado exclusivamente para Metal/MPS.
- Cabe en cualquier Mac con GPU de la serie M; el límite práctico es la memoria unificada disponible para el modelo completo.
- Despliegue: uso como módulo Python dentro de PyTorch sobre el backend `mps`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: según los benchmarks del autor, entre 1.8× y 2.5× más rápido que el matmul fp16 en las formas medidas.

## Comparativa con modelos similares

| Componente | Plataforma | Formato | Exactitud | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| metal-q8_0-gemv | Apple Silicon (Metal/MPS) | Q8_0 nativo | Exacto vs GGUF Q8_0 (error ≈ 2e-3) | MIT | Hugging Face |
| MLX affine int8 (kernels-community) | Apple Silicon (Metal) | Affine int8 grupo 64 | No exacto para Q8_0 | no disponible | Hugging Face |
| bitsandbytes int8 | CUDA | int8 | no disponible | no disponible | Librería |
| Ruta GGUF de transformers | Metal/MPS | Deconvierte a fp16 | Exacto tras deconversión | no disponible | Librería |

## Limitaciones y advertencias

- Solo optimiza decodificación GEMV (M=1); el prefill (M>1) cae a un matmul fp16 con deconversión, por lo que no acelera esa fase.
- Soporta únicamente Q8_0 (int8 simétrico, grupo 32); no admite otros formatos de cuantización GGUF.
- No soporta sesgo (`bias`) en las capas lineales.
- Diseñado para una sola petición; no es un kernel con batching ni paginación de KV cache.
- Requiere PyTorch ≥ 2.15 y una GPU Apple Silicon; no funciona en CUDA ni en CPU.
- Al ser un componente de bajo nivel, no incorpora salvaguardas de contenido, alineación ni filtrado; los sesgos y alucinaciones dependerán del modelo sobre el que se aplique.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo GGUF cuyos pesos se carguen con el kernel.

## Enlaces

- Hugging Face: https://huggingface.co/tarekziade/metal-q8_0-gemv
- Kernel de referencia MLX affine int8: `kernels-community/mlx-quantization-metal-kernels` (citado en la model card)
- Documentación de PyTorch MPS y `torch.mps.compile_shader`: no disponible en la información proporcionada
- Repositorio del código (`q8_0_metal.py`): no disponible en la información proporcionada
