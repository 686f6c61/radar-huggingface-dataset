# sliderforthewin/Looped-Qwen3.8-Flash-Next

## Resumen

Looped Qwen3.8-Flash-Next es un adaptador de ajuste fino publicado por el usuario `sliderforthewin` sobre el modelo base Qwen/Qwen3.8-Flash-Next (125B parametros, arquitectura MoE). El adaptador introduce una recurrencia de profundidad ("looped transformer") que repite la pasada por las 16 capas centrales (L16..L31) del modelo base, manteniendo el prelude (L0..L15) y el coda (L32..L47) en una unica pasada. El resultado es un modelo que razona mejor y gasta menos tokens en modo thinking, con la misma huella de memoria base.

El adaptador fusiona dos linajes de ajuste: el scaffold de recurrencia GSPO RLVR de `@superalesha` (adaptador v3) y un ajuste continuo "Direct" propio con proteccion de readout, empaquetado como un unico adaptador de 268 MB (132 MB en BF16 sobre MLX). Se distribuye con sidecars pre-plegados para MLX (Apple Silicon) y un plugin para vLLM (CUDA), ademas de un motor PyTorch.

Es relevante porque demuestra que la recurrencia de profundidad aplicada solo a un subconjunto de capas puede mejorar el razonamiento (AIME 2025, GPQA-Diamond, LiveCodeBench) reduciendo el consumo de tokens entre un 31% y un 38%, sin degradar la generacion de codigo en modo no-thinking. La licencia es MIT y el repo ocupa 1,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con recurrencia de profundidad (looped transformer, recurrent-depth); capas centrales L16..L31 repetidas T veces |
| Parametros totales | 125B (modelo base Qwen3.8-Flash-Next) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks se evaluan a 24k tokens en modo think y 2k-4k en modo direct) |
| Tipos de cuantizacion | BF16, FP8 (Cutlass), packs MLX a 3.3-bpw, 4.7-bpw y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador), sidecars MLX, FP8 para vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 125B parametros con 48 capas. El adaptador aplica recurrencia de profundidad unicamente sobre el bloque central L16..L31, que se ejecuta T veces (T=2 por defecto, T=3 en algunos ajustes). El prelude L0..L15, que incluye una tabla PLE de 3-gramas de 51.2B parametros, y el coda L32..L47 se ejecutan en una sola pasada. Esta particion permite ganar capacidad de razonamiento sin aumentar la huella de memoria del modelo base.

El entrenamiento combina dos fases: un scaffold de recurrencia con GSPO (Group Sequence Policy Optimization) y RLVR (Reinforcement Learning with Verifiable Rewards) desarrollado por `@superalesha`, y un ajuste continuo "Direct" con proteccion de readout que preserva la calidad de generacion de codigo en modo no-thinking. El adaptador final fusiona ambos linajes en `ckpt_final`. Se incluye ademas un especialista `sft_v21_direct/ckpt_0024.safetensors`. No se especifican en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

Entre las innovaciones tecnicas destacan: la decodificacion especulativa con `dflash`, el soporte de CUDA Graphs en vLLM, el pinning de la tabla PLE de 51.2B en RAM de host para liberar VRAM, y el mapeo en SSD de la tabla PLE de 32 GB en Mac (0 GB de RAM).

## Capacidades

- Razonamiento en modo thinking con etiquetas think, con mejoras sustanciales en AIME 2025 y GPQA-Diamond.
- Generacion de codigo en modo no-thinking (Direct), con HumanEval+ y LiveCodeBench.
- Razonamiento matematico (AIME 2025, problemas de competicion).
- Razonamiento cientifico de nivel doctorado (GPQA-Diamond).
- Generacion de codigo competitivo (LiveCodeBench v6).
- Modo dual: thinking (con etiquetas think) y Direct (sin razonamiento explicito).
- Decodificacion especulativa (`dflash`) para acelerar la inferencia.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades de vision o audio: no disponible en la informacion.

## Casos de uso

- Razonamiento matematico de competicion: el modelo resuelve problemas de AIME 2025 con un 86,67% de acierto en modo thinking a 24k tokens, adecuado para tutoria automatica o generacion de soluciones verificables.
- Evaluacion cientifica automatizada: con un 92% en GPQA-Diamond, sirve para responder preguntas de nivel doctorado en fisica, quimica y biologia en pipelines de evaluacion o investigacion.
- Generacion de codigo en produccion (modo Direct): con un 93,90% en HumanEval+ a 2k tokens, es apto para autocompletado, generacion de funciones y refactorizacion en IDE o CI/CD.
- Codigo competitivo y algoritmia: un 80% en LiveCodeBench v6 lo hace util para generar soluciones a problemas de programacion con restricciones de eficiencia.
- Despliegue local en Apple Silicon: el instalador detecta la RAM del Mac (64-192 GB) y elige automaticamente la cuantizacion MLX adecuada (3.3-bpw, 4.7-bpw u 8-bit), permitiendo chat local con UI de navegador y API compatible con OpenAI.
- Servicio de inferencia en GPU NVIDIA: con vLLM 0.34.0 y FP8 alcanza 556,6 tok/s en una H200, adecuado para servir cargas por lotes con latencia baja.
- Reduccion de coste en tokens de razonamiento: al gastar entre un 31% y un 38% menos tokens en modo thinking con mejor precision, reduce el coste por consulta en despliegues de razonamiento a gran escala.
- Ajuste sobre modelos existentes: el adaptador de 268 MB se aplica como drop-in sobre Qwen3.8-Flash-Next sin cambiar la huella de memoria base.

## Benchmarks y rendimiento

| Benchmark (temperature=0.0, greedy) | Stock Qwen3.8-Flash-Next (T=1) | Adaptador SFT (sft_v21_direct, T=3) | Adaptador RLVR de @superalesha (v3, T=2) | Adaptador fusionado (ckpt_final, T=2) | Delta de tokens vs T=1 |
|---|---:|---:|---:|---:|---:|
| AIME 2025 (n=30, think @ 24k) | 63,33% (19/30) | — | 80,00% (24/30) | 86,67% (26/30, p=0,016) | -31,5% (9.438 vs 13.771) |
| GPQA-Diamond (n=50, think @ 24k) | 80,00% (40/50) | 86,67%* (26/30) | 90,00% (45/50) | 92,00% (46/50, p=0,031) | -36,0% (5.798 vs 9.057) |
| LiveCodeBench v6 (n=40, think @ 24k) | 57,50% (23/40) | — | 80,0% / 82,5% (32-33/40) | 80,00% (32/40, p=0,012) | -38,3% (9.212 vs 14.927) |
| HumanEval+ Direct (n=164, direct @ 2k) | 95,12% (156/164) | — | 91,46% (150/164) | 93,90% (154/164, +4/-0 vs v3) | -11,3% (224 vs 252) |
| LCB Medium Direct52 (n=52, direct @ 4k) | 55,77% (29/52) | 61,54% (32/52) | 51,92% (27/52) | 55,77% (29/52, T=3) / 53,85% (T=2) | -67,4% (531 vs 1.630) |
| Suites think agrupadas (120 problemas) | 68,33% (82/120) | — | 84,17%-85,00% (101-102) | 86,67% (104/120, +23/-1 vs T=1) | -35,8% (556,6 tok/s en H200) |
| Todos los 336 problemas agrupados | 79,46% (267/336) | — | 82,74%-83,04% (278-279) | 85,12% (T=2) / 85,42% (T=3/2) | — |

\*El guard GPQA de `sft_v21_direct` se evaluo sobre el subconjunto de 30 items `xhigh @ 20.480` (Stock T=1 = 27/30 = 90,0%).

Rendimiento de inferencia: 556,6 tok/s en vLLM 0.34.0 con FP8 Cutlass sobre 1x NVIDIA H200 (con la tabla PLE de 51.2B en RAM de host pinned y CUDA Graphs). Verificado identico en vLLM 0.34.0 Cutlass FP8 (470,6 tok/s) y PyTorch FP8 para HumanEval+ Direct.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 125B parametros; en FP8 requiere aproximadamente 125 GB de VRAM mas la tabla PLE (51.2B) que puede residir en RAM de host pinned. En BF16 la huella se duplica.
- GPU recomendadas: NVIDIA H200 (556,6 tok/s con FP8 y vLLM 0.34.0); configuraciones de 2x GPU soportadas por el instalador CUDA; A100 y H100 no se mencionan explicitamente en la informacion disponible.
- Apple Silicon: Mac con 64 GB o mas de memoria unificada. El instalador elige automaticamente 3.3-bpw (~54 GB de RAM) para 64-95 GB, 4.7-bpw (~75 GB) para 96-191 GB y 8-bit (~138 GB) para 192 GB o mas, con la tabla PLE de 32 GB mapeada en SSD (0 GB de RAM).
- Cabe en GPU consumer: no disponible; el modelo base de 125B no cabe en GPUs consumer convencionales (RTX 4090, etc.) segun la informacion disponible.
- Opciones de despliegue: vLLM 0.34.0+ (plugin `jasontitus/loopedqwen-next`), MLX en Apple Silicon (runtime aislado, sin PyTorch), motor PyTorch, servidor compatible con OpenAI `/v1` en `http://127.0.0.1:11235`. llama.cpp, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: 556,6 tok/s en 1x H200 con vLLM 0.34.0 FP8; 470,6 tok/s en la verificacion de HumanEval+ Direct.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento (AIME 2025) | Codigo (HumanEval+ Direct) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Looped Qwen3.8-Flash-Next (adaptador fusionado) | 125B (base) | no disponible | 86,67% | 93,90% | MIT | Hugging Face |
| Qwen3.8-Flash-Next (stock, T=1) | 125B | no disponible | 63,33% | 95,12% | no disponible | Hugging Face (Qwen) |
| Looped-Qwen3.8-Flash-Next de @superalesha (v3) | 125B (base) | no disponible | 80,00% | 91,46% | MIT | Hugging Face (alesha-pro) |

La comparativa se limita a las variantes del mismo modelo base documentadas en la informacion disponible; no se dispone de datos de modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- El adaptador esta disenado especificamente para Qwen3.8-Flash-Next y sus variantes FP8; no es portable a otros modelos base.
- Los benchmarks tienen tamanos de muestra pequenos (n=30 en AIME 2025, n=40 en LiveCodeBench v6, n=50 en GPQA-Diamond), lo que limita la significacion estadistica; los p-valores reportados (0,012-0,031) son ajustados.
- En HumanEval+ Direct el modelo fusionado (93,90%) queda por debajo del stock (95,12%), aunque recupera frente al adaptador v3 (91,46%); la mejora en modo Direct no es uniforme.
- El rendimiento en modo thinking depende de T (numero de repeticiones); T=2 y T=3 dan resultados distintos segun el benchmark, lo que exige ajuste por caso de uso.
- No hay informacion disponible sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del adaptador.
- El modelo base de 125B requiere hardware de gama alta (H200, multiples GPU o Mac con 64 GB o mas); no es desplegable en GPUs consumer segun la informacion disponible.
- La licencia MIT del adaptador no exime de verificar la licencia del modelo base Qwen3.8-Flash-Next para uso comercial.
- El autor reporta 0 descargas y 33 likes en el momento de la consulta; el proyecto es reciente (creado el 2026-12-02) y no cuenta con validacion independiente.
- El instalador descarga y ejecuta scripts remotos (`curl | bash`); conviene revisar el codigo antes de ejecutarlo en entornos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next
- Repositorio del autor (codigo, plugin vLLM, motor PyTorch, helper MLX): https://github.com/jasontitus/loopedqwen-next
- Adaptador de @superalesha: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- Proyecto Strata de @superalesha: https://github.com/alesha-pro/Strata
- Repositorio de experimentos MLX: https://github.com/jasontitus/loopedqwen
- Issue de Strata sobre el modelo: https://github.com/Niko1221/Strata/issues/7693
- Blog de analisis: https://blog.tiltastech.com/projects/looped-qwen38-flash-next-recurrent-depth/
- Variante Looped-Qwen3.8-27B: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Paper de referencia: arXiv:2610.02185
