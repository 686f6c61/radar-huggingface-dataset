# tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-2.5bit-1M-MLX

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino una cuantización extrema del modelo Qwen3.6-35B-A3B de Alibaba, publicada por el usuario independiente tejadabheja. Se trata de un checkpoint en formato MLX, pensado exclusivamente para Apple Silicon, que comprime los aproximadamente 35.950 millones de parámetros del modelo original (con 3.000 millones activos por token, al ser una arquitectura MoE) hasta 2,5764 bits por peso. El resultado ocupa unos 10,22 GiB de memoria unificada en inferencia, lo que permite ejecutar un modelo de clase 36B en MacBooks de 16 GB.

La propuesta técnica se apoya en una combinación de cuantización mixta por experto (los 48 expertos con mayor energía espectral por capa se mantienen a 3 bits y los 208 restantes bajan a 2 bits), GPTQ con escritura selectiva de residuos, y un esquema propio de cuantización del KV cache denominado PolarQJL-BLUE que reduce el contexto de un millón de tokens a unos 3,14 GiB. Además, incluye decodificación especulativa con MTP y kernels Metal personalizados para ejecutar el enrutamiento mixto en un solo lanzamiento.

Es relevante ahora porque demuestra que es posible servir un modelo de razonamiento y código de gama alta en hardware de consumo Apple con contexto de un millón de tokens, algo que con cuantización de 4 bits requeriría más de 38 GiB y recurriría a swap. La contrapartida es una pérdida medible de perplejidad (6,3073 frente a 5,8280 en WikiText-2) y un ecosistema de despliegue muy restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`), cuantizado en MLX con kernels Metal propios |
| Parametros totales | 35.950 millones (declarados en la model card); 3.072.125.568 parámetros en safetensors del repo |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | Hasta 1.000.000 de tokens (KV cache PolarQJL-BLUE de 3,1409 GiB) |
| Tipos de cuantizacion | Mixta 3 bits / 2 bits por experto (2,5764 bpw efectivos); KV cache a 2,594 bpp |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 3 shards, 10,388 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con mezcla de expertos: 40 capas MoE, 35.950 millones de parámetros totales y 3.000 millones activos por token, con un backbone en BF16 de aproximadamente 64,6 GB. Sobre ese modelo, el autor aplica una estrategia de cuantización en dos niveles. Primero mide las puntuaciones de apalancamiento espectral (operator-norm) sobre activaciones de validación en cada una de las 40 capas MoE y descubre una concentración de ley de potencias: los 48 expertos con mayor energía capturan el 73,3 % de la energía espectral enrutada, los 64 mejores el 80,8 % y los 96 mejores el 90,2 %. En consecuencia, mantiene esos 48 expertos «pesados» a 3 bits con retícula de Gosset (3,25 bpw) y comprime los 208 expertos «ligeros» a 2 bits (2,25 bpw) mediante GPTQ con escritura selectiva de residuos (RW-GPTQ-Gosset-v3).

La innovación de despliegue está en los kernels Metal personalizados (DioLLLE8MixedSwitchGLU), que ejecutan el enrutamiento mixto 3/2 bits en un único lanzamiento con una tabla LUT de 8 KB en SRAM por grupo de hilos, alcanzando el 100 % de ocupación en Apple M5. La verificación especulativa agrupa y deduplica los tokens candidatos del MTP. Para el contexto largo, el KV cache combina cuantización Householder polar de 2 bits con un boceto de signo residual QJL de 1 bit en subespacio ortogonal, con plegado de escalas Wiener-BLUE sin operaciones en coma flotante. No hay información sobre el dataset de entrenamiento del modelo base ni sobre fases de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, heredados del modelo base Qwen3.6-35B-A3B.
- Generación de código funcional: la model card verifica 4/4 tareas de Python ejecutable, JSON y refactorización.
- Razonamiento matemático: 8/8 aciertos en una evaluación puntual de GSM8K con temperatura 0.
- Recuperación en contexto largo: 100 % exacto en la prueba needle de 32K tokens, con soporte declarado hasta 1M.
- Decodificación especulativa con MTP (multi-token prediction) integrada en los kernels.
- Compatibilidad con API estilo OpenAI (tag `openai-compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local para desarrolladores con MacBook: el checkpoint cabe en 10,22 GiB de memoria unificada y genera a 48–49,6 tok/s, por lo que se puede mantener un asistente de autocompletado y refactorización funcionando en segundo plano en un equipo de 16 GB sin recurrir a la nube.
- Análisis de repositorios completos: con un KV cache de 1M tokens que ocupa solo 3,14 GiB, es viable cargar un monorepositorio entero y hacer preguntas cruzadas entre ficheros manteniendo el contexto activo en 13,03–13,36 GiB totales en un Mac de 32 GB.
- Procesamiento de documentación legal o técnica extensa: la recuperación exacta al 100 % en 32K tokens y el soporte hasta 1M permiten resumir contratos o manuales largos sin trocear el documento, con la ventaja de que todo el pipeline corre en local.
- Prototipado de agentes con API compatible con OpenAI: al exponer una interfaz estilo OpenAI, se puede apuntar un framework de agentes existente al servidor MLX local y probar flujos multi-paso sin coste de tokens ni fuga de datos.
- Evaluación de cuantizaciones en investigación: el repo incluye scripts de benchmark (`benchmark_v3_dual_35b.py`) y JSON de resultados, lo que lo convierte en una referencia reproducible para estudiar el impacto de la cuantización sub-3-bit en modelos MoE.
- Inferencia de razonamiento matemático offline: los 8/8 en GSM8K a temperatura 0 permiten usar el modelo como solucionador de problemas en entornos sin conectividad, por ejemplo en aulas o laboratorios aislados.
- Servicio de chat privado en pequeñas oficinas: con 2,08 s de carga en frío desde SSD y sin swap a contexto máximo, se puede levantar un endpoint de conversación multi-turno en un Mac mini o MacBook compartido.

## Benchmarks y rendimiento

Resultados medidos por el autor en un MacBook Pro con Apple M5, 153,6 GB/s de ancho de banda y 32 GB de memoria unificada:

| Metrica | MLX-4bit oficial | DioLLLE8-3bit (v3) | DioLLLE8-2.5bit (este repo) |
|---|---:|---:|---:|
| Bits efectivos por peso | 4,50 bpw | 3,332 bpw | 2,5764 bpw |
| Backbone en disco | 19,001 GiB | 13,435 GiB | 10,388 GiB |
| RAM GPU en reposo | 18,169 GiB | 13,266 GiB | 10,220 GiB (9,89 sin MTP) |
| Carga en frío (SSD M5) | 5,46 s | 2,85 s | 2,08 s |
| Perplejidad WikiText-2 (16K @ 2K) | 5,8280 | 5,9193 | 6,3073 |
| Perplejidad Python 3.12 (8K @ 2K) | 1,6275 | 1,6924 | 1,8103 |
| GSM8K (temp=0) | no disponible | 8/8 (100 %) | 8/8 (100 %) |
| Código ejecutable / JSON / refactor | 100 % | 4/4 (100 %) | 4/4 (100 %) |
| Decodificación de chat (MTP K=2 + sufijo) | 54,4 tok/s | 50,6–52,3 tok/s | 47,96–49,64 tok/s (41,6 base) |
| KV cache de 1M tokens | 19,07 GiB (FP16) | 3,7085 GiB | 3,1409 GiB (2,594 bpp) |
| Needle de 32K | no disponible | 100 % (28,34 tok/s) | 100 % exacto (29,53 tok/s) |
| RAM total a 1M de contexto | 38,1 GiB (swap/OOM) | 16,97 GiB | 13,03–13,36 GiB, 0 MB swap |

Estos datos proceden exclusivamente de la model card y de los ficheros de benchmark del autor; no se han verificado de forma independiente.

## Requisitos de hardware

- Memoria unificada mínima: unos 10,22 GiB para los pesos con MTP (9,89 GiB sin MTP), lo que permite ejecutarlo en MacBooks de 16 GB.
- Para contexto de 1M tokens: 13,03–13,36 GiB totales, viables en Macs de 32 GB con más de 18 GiB libres.
- Hardware objetivo: Apple Silicon con Metal; los benchmarks se tomaron en un Apple M5 (Mac17,2) con 153,6 GB/s de ancho de banda. No es compatible con GPU NVIDIA ni AMD.
- Carga en frío: 2,08 s desde SSD en M5.
- Throughput: 47,96 tok/s de media y 49,64 tok/s de pico en decodificación de chat con MTP K=2; 41,6 tok/s sin MTP; 29,53 tok/s en recuperación needle a 32K.
- Opciones de despliegue: runtime MLX con los kernels Metal propios del autor; no hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI, dado que el formato y los kernels son específicos de MLX y Apple Silicon.
- VRAM estimada en hardware no Apple: no disponible, al no existir port a CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RAM en inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DioLLLE8-2.5bit (este repo) | 35,95B totales / 3B activos | 1M | 10,22 GiB (13,03–13,36 GiB a 1M) | Apache 2.0 | MLX / Apple Silicon |
| DioLLLE8-3bit (v3, mismo autor) | 35,95B totales / 3B activos | 1M | 13,27 GiB (16,97 GiB a 1M) | Apache 2.0 | MLX / Apple Silicon |
| mlx-community Qwen3.6-35B-A3B-4bit | 35,95B totales / 3B activos | no disponible | 18,17 GiB (38,1 GiB a 1M, con swap) | Apache 2.0 | MLX / Apple Silicon |
| Qwen3.6-35B-A3B (BF16 original) | 35,95B totales / 3B activos | no disponible | ~64,6 GB de backbone | Apache 2.0 | Multiplataforma |

La comparativa se limita a las variantes del mismo modelo base porque la información proporcionada no incluye datos de modelos competidores de otros fabricantes.

## Limitaciones y advertencias

- Pérdida de fidelidad medible: la perplejidad en WikiText-2 sube de 5,8280 (4 bits) a 6,3073, un deterioro del 8,2 %; en Python 3.12 pasa de 1,6275 a 1,8103. Las evaluaciones funcionales son puntuales (8 y 4 muestras) y no constituyen una validación estadística robusta.
- Dependencia total del ecosistema Apple: requiere MLX y kernels Metal personalizados; no hay ruta de despliegue en CUDA, ROCm ni CPU convencional.
- Los kernels y el esquema de cuantización son código propio del autor, sin auditoría externa ni revisión por pares; los benchmarks no han sido replicados de forma independiente.
- El repositorio declara 35,95B de parámetros en la model card, pero los safetensors suman 3.072.125.568 parámetros, una discrepancia que conviene verificar antes de confiar en las cifras de memoria.
- No hay información sobre idiomas soportados, sesgos conocidos ni comportamiento en dominios distintos de código y matemáticas.
- Riesgo de alucinación inherente al modelo base, agravado por la cuantización agresiva a 2 bits en la mayoría de expertos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad del checkpoint cuantizado ni sobre posibles incumplimientos derivados del modelo base.
- El contexto de 1M está validado con una prueba needle de 32K, no a la longitud máxima; el rendimiento real a 1M no está medido en la información disponible.
- El repo tiene 0 likes y 1294 descargas, con fecha de creación de diciembre de 2026; es un artefacto reciente y de un único autor, sin comunidad de validación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-2.5bit-1M-MLX
- Repositorio hermano de 3 bits: https://huggingface.co/tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX
- Repositorio Looped-Qwen3.8-27B: https://huggingface.co/tejadabheja/Looped-Qwen3.8-27B-DioLLLE8-1M-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Script de benchmark citado: `diollle8_mlx/benchmark_v3_dual_35b.py` (incluido en el repo)
- Resultados JSON del benchmark: `benchmark_v3_spectral_25bit_polar.json` (incluido en el repo)
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
