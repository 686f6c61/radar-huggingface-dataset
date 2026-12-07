# x0rium/Gorynych-v8-0.5B-Base-1B

## Resumen

Gorynych-v8-0.5B-Base-1B es el checkpoint base crudo (sin alineamiento) del modelo Gorynych v8, desarrollado por el usuario independiente x0rium. Se trata de un transformer experimental de 512,9 millones de parametros totales (380,5M en el cuerpo y 132,4M en embeddings atados) entrenado desde cero sobre 1.000 millones de tokens de texto en ingles del dataset DCLM. Su interes principal reside en la arquitectura, que prescinde por completo del codificado posicional rotatorio (0% RoPE) y combina capas Householder DeltaNet, una capa Polar Titans-MLP, atencion con seleccion top-K dispersa, un MoE disperso de 16 expertos y una cabeza auxiliar de prediccion multi-token (MTP-2).

El modelo se publica como material de reproducibilidad abierta junto a su hermano post-entrenado Gorynych-v8-0.5B-Agent-1M. La relevancia actual es doble: por un lado, demuestra que arquitecturas hibridas sin RoPE pueden alcanzar resultados comparables a modelos densos mucho mas entrenados (Pythia-410M con 300B tokens) usando solo 1B tokens; por otro, ofrece paridad exacta de pesos entre PyTorch CUDA y MLX en Apple Silicon, lo que facilita la experimentacion en hardware de consumo.

El contexto de entrenamiento es de solo 1.024 tokens, aunque el autor reporta una evaluacion zero-shot de recuperacion en contexto (NIAH) con precision del 100% hasta 32K tokens, lo que sugiere una extrapolacion notable gracias al diseno sin RoPE. Es un modelo base: no esta alineado, no sigue instrucciones y esta pensado para investigacion y como punto de partida para post-entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido sin RoPE: 8x Householder DeltaNet + 1x Polar Titans-MLP + 3x SymTopKAttention (GQA, H_kv=4, K=16) + mHC Sinkhorn de 4 flujos + MoE disperso Pade-GLU de 16 expertos (top-2 + compartido) + MTP-2 |
| Parametros totales | 512.861.996 (380,5M cuerpo + 132,4M embeddings atados) |
| Parametros activos | top-2 de 16 expertos mas experto compartido (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 1.024 tokens en entrenamiento; evaluacion zero-shot NIAH hasta 32K tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el repo usa safetensors y MLX) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria MLX; paridad con PyTorch CUDA) |

## Arquitectura y entrenamiento

La arquitectura abandona el codificado posicional rotatorio (0% RoPE) y sustituye la atencion clasica por un esquema hibrido de 12 capas: ocho capas Householder DeltaNet (estado recurrente lineal), una capa Polar Titans-MLP en la posicion 5, y tres capas SymTopKAttention en las posiciones 3, 7 y 11 con atencion de grupo (GQA, 4 cabezas KV) y seleccion top-K de 16. Sobre esta columna se anaden un mecanismo mHC de Sinkhorn con 4 flujos, una capa MoE dispersa Pade-GLU de 16 expertos con enrutamiento top-2 mas un experto compartido, y una cabeza auxiliar MTP-2 (prediccion multi-token) que actua como perdida auxiliar durante el entrenamiento y permite decodificacion especulativa en inferencia.

El entrenamiento se realizo desde cero sobre 1.000 millones de tokens de ingles del dataset DCLM (mlfoundations/dclm-baseline-1.0) con longitud de secuencia T=1.024, usando el optimizador MuonAdamW y la perdida auxiliar MTP-2. El autor reporta un mejor PPL de validacion de 38,78. El computo total fue de 2 horas y 10 minutos sobre 8x RTX 5090, con un throughput de 114.916 tok/s y un coste estimado de 28 dolares. No se menciona RLHF ni DPO: es un checkpoint base crudo. La innovacion destacable es la paridad 1:1 entre plataformas: los pesos cargan con strict=True (518/518 claves exactas) tanto en PyTorch CUDA (omega/torch_v8) como en MLX para Apple Silicon (omega/hydra_omega), con kernels Triton/FLA y 15 kernels Metal publicados en el repositorio.

## Capacidades

- Generacion de texto autoregresiva en ingles (modelo base, sin alineamiento).
- Razonamiento de sentido comun basico y completado de frases (ver benchmarks).
- Recuperacion en contexto (NIAH) zero-shot hasta 32K tokens pese a entrenar con 1K.
- Decodificacion especulativa sin perdida mediante la cabeza MTP-2 (accept=2,94 de 3, salida exacta).
- Inferencia nativa en Apple Silicon via MLX y en CUDA via PyTorch.
- No soporta tool calling ni function calling de forma nativa (no es un modelo post-entrenado).
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues limitadas al ingles.
- No es un modelo de agentes ni de razonamiento multi-paso alineado.

## Casos de uso

- Investigacion en arquitecturas sin RoPE: sirve como referencia reproducible para estudiar el efecto de eliminar el codificado posicional en modelos pequenos, con pesos identicos en PyTorch y MLX.
- Experimentos de extrapolacion de contexto: el 100% en NIAH hasta 32K con entrenamiento a 1K lo convierte en banco de pruebas para tecnicas de extension de contexto.
- Desarrollo de decodificacion especulativa: la cabeza MTP-2 permite medir aceleraciones lossless (2,60x reportado en M5 Max) en pipelines de inferencia propios.
- Prototipado en Apple Silicon: al cargar en MLX con paridad exacta, es util para validar kernels Metal y flujos de inferencia en Mac antes de portar a CUDA.
- Punto de partida para post-entrenamiento: al ser un base crudo con licencia MIT, se puede usar como semilla para SFT o DPO en dominios concretos (el autor publica un hermano post-entrenado como referencia).
- Docencia y divulgacion: modelo pequeno (512,9M) y barato de entrenar (28 dolares) que permite reproducir el pipeline completo en un laboratorio con 8 GPUs de consumo.
- Estudio de MoE disperso: la combinacion de 16 expertos con top-2 y experto compartido sirve para analizar enrutamiento y eficiencia computacional en modelos de menos de 1B parametros.

## Benchmarks y rendimiento

| Benchmark | Gorynych-v8-0.5B-Base-1B (1B tok) | Pythia-410M (300B tok) |
|---|---:|---:|
| HellaSwag (0-shot, limit=500) | 42,0% | 40,6% |
| ARC-Easy (0-shot, limit=500) | 46,2% (51,0% acc) | 45,6% |
| WinoGrande (0-shot, limit=500) | 53,4% | 53,8% |
| PIQA (0-shot, limit=500) | 61,8% (63,0% acc) | 67,2% |
| BoolQ (0-shot, limit=500) | 56,0% | 60,4% |
| Zero-Shot NIAH 1K / 4K / 16K / 32K | 100,0% (+6,31 / +6,24 / +5,91 / +5,66 nats) | no disponible |
| MTP-2 Lossless Decode (M5 Max, BF16 MLX) | 307,5 tok/s (2,60x vs 118,2; accept=2,94/3) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 512,9M parametros, en BF16 requiere aproximadamente 1 GB de pesos; el repo ocupa 1,0 GB. Con cuantizacion a 8 bits o 4 bits cabria en menos de 1 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: el autor entreno en 8x RTX 5090; para inferencia basta una GPU de consumo moderna (RTX 3060 en adelante) o incluso CPU para pruebas.
- Cabe en GPU de consumo: si, en cualquier GPU con 2 GB o mas de VRAM en BF16.
- Apple Silicon: soporte nativo via MLX; el autor reporta 307,5 tok/s en M5 Max con decodificacion MTP-2.
- Opciones de despliegue: MLX (libreria principal del repo), PyTorch CUDA (omega/torch_v8). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 114.916 tok/s durante entrenamiento en 8x RTX 5090; 307,5 tok/s en inferencia en M5 Max. Datos de latencia en CUDA no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HellaSwag | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gorynych-v8-0.5B-Base-1B | 512,9M (MoE top-2) | 1K entrenamiento / 32K NIAH | 42,0% | MIT | Hugging Face (MLX, safetensors) |
| Pythia-410M | 410M denso | 2K | 40,6% | Apache 2.0 | Hugging Face |
| Gorynych-v8-0.5B-Agent-1M | 512,9M (MoE top-2) | 4K extendido, 1M NIAH | no disponible | MIT | Hugging Face |

La comparativa se limita a Pythia-410M, unico modelo con el que el autor publica resultados directos. Frente a el, Gorynych v8 iguala o supera en HellaSwag, ARC-Easy y WinoGrande con solo 1B tokens de entrenamiento frente a 300B, aunque queda por detras en PIQA y BoolQ. No se dispone de datos de benchmarks frente a otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base crudo: no sigue instrucciones, no esta alineado y puede generar contenido incoherente o inapropiado.
- Riesgo alto de alucinacion en tareas de conocimiento factual, dado el bajo volumen de entrenamiento (1B tokens).
- Entrenado exclusivamente en ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Contexto de entrenamiento muy corto (1.024 tokens); aunque la evaluacion NIAH llega a 32K, el uso en produccion con contextos largos no esta validado.
- No se publican datos sobre sesgos; al entrenar sobre DCLM (crawl web) es probable que herede sesgos presentes en ese corpus.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado para produccion sin post-entrenamiento previo.
- Descargas y likes nulos en el momento de la consulta; el ecosistema de herramientas (vLLM, llama.cpp) no esta soportado oficialmente.
- Los kernels Triton/FLA y Metal son especificos del repositorio del autor; su mantenimiento futuro no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/x0rium/Gorynych-v8-0.5B-Base-1B
- Hermano post-entrenado: https://huggingface.co/x0rium/Gorynych-v8-0.5B-Agent-1M
- Codigo fuente, kernels Triton/FLA y Metal: https://github.com/x0rium/gorynych-v8
- Dataset de entrenamiento: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
