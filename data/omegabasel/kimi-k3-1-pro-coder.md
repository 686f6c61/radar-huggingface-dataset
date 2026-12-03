# omegabasel/Kimi-K3.1-Pro-Coder

## Resumen

Kimi-K3.1-Pro-Coder es una cuantizacion MoE de precision mixta del modelo `moonshotai/Kimi-K3.1-Pro`, publicada por el usuario `omegabasel` en Hugging Face. El modelo base es un transformer MoE de 2,8 billones de parametros con 93 capas y 896 expertos enrutados por capa, y esta version comprime unicamente los expertos enrutados (82.432 en total) mediante una estrategia denominada Strata-Coder 3-Tier Mixed-Bit, manteniendo en BF16/F32 todos los parametros no enrutados (embeddings, atencion KDA y MLA, proyecciones AttnRes, expertos compartidos, lm_head y torre de vision).

El resultado ocupa 774,97 GB en 96 shards (un 56,2% menos que el modelo original) con un promedio efectivo de aproximadamente 1,98 bits por peso en la parte MoE. Segun la model card, la evaluacion end-to-end sobre 93 capas en una NVIDIA RTX PRO 6000 Blackwell mantiene una paridad casi exacta con el modelo base en AIME 2025 y LiveCodeBench, lo que la convierte en una alternativa practica para desplegar un modelo de esta escala en hardware mucho mas modesto que el requerido por los pesos nativos.

La relevancia actual radica en que demuestra que la cuantizacion selectiva por capas y por frecuencia de activacion del router permite conservar capacidades de razonamiento matematico y de codigo en modelos de escala frontera, a costa de un pipeline de offloading en tres niveles (VRAM, RAM y NVMe).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal KDA + MLA gated NoPE, LatentMoE (SiTU-GLU) y AttnRes |
| Parametros totales | 1.269.951.106.816 (~1,27 billones segun safetensors; la model card declara 2,8T en el modelo base) |
| Parametros activos | no disponible (top_k=16 expertos enrutados por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16/F32 para pesos no enrutados; 2,81 bpw (Tier 1), 2,56 bpw (Tier 2) y 1,44 bpw (Tier 3) para expertos enrutados; promedio MoE ~1,98 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code, 96 shards, 774,97 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE de 93 capas con 896 expertos enrutados por capa y `top_k=16`, combinando atencion lineal KDA (Kimi Delta Attention) con atencion completa MLA gated NoPE, mezcla de residuales entre capas mediante AttnRes y activacion SiTU-GLU en los expertos. Incluye ademas una torre de vision, lo que justifica el pipeline `image-text-to-text`.

Esta version no reentrena el modelo: aplica una cuantizacion de precision mixta en tres niveles sobre los expertos enrutados, calibrada segun la frecuencia de activacion del router en tareas de codigo y razonamiento matematico. El Tier 1 (134 expertos por capa, 15%) se mantiene a 2,81 bpw y se almacena en VRAM; el Tier 2 (269 expertos, 30%) a 2,56 bpw en RAM fijada; y el Tier 3 (493 expertos, 55%) a 1,44 bpw en NVMe con `mmap`. El runtime se apoya en el motor Strata con `RouterLookahead` y en kernels Triton fusionados de desquantizacion (dr-triton). No se documentan datos de entrenamiento adicionales ni procesos de RLHF/DPO especificos de esta variante.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con resultados de 29/30 en AIME 2025 segun la model card.
- Generacion y resolucion de codigo: 29/30 en LiveCodeBench en ventana rodante (2024.10-2025.05), con paridad en los niveles facil, medio y dificil.
- Procesamiento de imagen y texto (`image-text-to-text`), heredado de la torre de vision del modelo base.
- Razonamiento matematico con formato de respuesta exacta (prediccion de enteros en `\boxed{}`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de codigo en produccion: el modelo resuelve problemas de nivel LeetCode, AtCoder y Codeforces con paridad respecto al base, por lo que puede integrarse en pipelines de generacion y verificacion de parches con tests unitarios.
- Razonamiento matematico asistido: util para sistemas de tutoria o verificacion de demostraciones donde se requiere respuesta exacta y trazabilidad del resultado.
- Despliegue en hardware de gama alta para investigacion: gracias al esquema de offloading en tres niveles, un solo servidor con 102,6 GB de VRAM, RAM amplia y NVMe rapido puede ejecutar el modelo completo sin recurrir a un cluster multi-GPU.
- Sustitucion de modelos frontera en entornos con restricciones de VRAM: al mantener los pesos no enrutados en BF16 y comprimir solo los expertos, se conserva calidad en atencion y salida mientras se reduce el espacio en disco y memoria.
- Analisis de documentos con imagen y texto: el pipeline image-text-to-text permite extraer y razonar sobre contenido visual combinado con instrucciones textuales.
- Benchmarking de tecnicas de cuantizacion: sirve como referencia reproducible para comparar metodos de compresion MoE (mixed-bit, tiering por activacion) frente al modelo base.
- Fine-tuning o adaptacion posterior: al publicarse en safetensors con licencia Apache 2.0 y `custom_code`, puede servir de punto de partida para ajustes especificos, siempre que se disponga de infraestructura para 775 GB de pesos.

## Benchmarks y rendimiento

| Benchmark / metrica | Kimi-K3.1-Pro (base) | Kimi-K3.1-Pro-Coder | Delta |
|---|---|---|---|
| AIME 2025 (30 problemas, Pass@1) | 29/30 (96,67%) | 29/30 (96,67%) | 0,00% |
| LiveCodeBench ventana rodante (30 problemas) | 29/30 (96,67%) | 29/30 (96,67%) | 0,00% |
| LiveCodeBench facil / medio / dificil | 9/10 / 10/10 / 10/10 | 9/10 / 10/10 / 10/10 | paridad |
| Top-1 next-token agreement (AIME / LCB) | 100,00% | 95,20% / 95,06% | -4,8% / -4,94% |
| Top-5 next-token agreement (AIME / LCB) | 100,00% | 99,91% / 99,92% | -0,09% / -0,08% |
| KL divergence media (AIME / LCB) | 0,00000 | 0,01912 / 0,02248 | ~0,020 nats |
| Perplejidad AIME 2025 | 2,2135 | 2,2358 | +1,01% |
| Perplejidad LiveCodeBench dificil | 2,1136 | 2,1562 | +2,02% |
| Perplejidad LiveCodeBench global | 2,6911 | 2,7629 | +2,67% |
| Throughput MoE (RTX PRO 6000) | no disponible | 3.382,7 layer-tok/s | 36,77 tok/s batch de 93 capas |

Las cifras proceden de la model card del autor y corresponden a una evaluacion de 22.307 tokens en 70 secuencias sobre una NVIDIA RTX PRO 6000 Blackwell Server Edition con 102,6 GB de GDDR7.

## Requisitos de hardware

- VRAM estimada: 114,76 GB para los pesos no enrutados (BF16/F32) mas el Tier 1 (160,58 GB) si se mantiene en VRAM; el modelo completo necesita 774,97 GB distribuidos entre VRAM, RAM y NVMe.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (102,6 GB) es la unica configuracion validada en la model card; para el modelo completo sin offloading se requeriria un conjunto multi-GPU de clase H100 o superior.
- Cabe en GPU de consumo: no. Un modelo de 775 GB no puede residir en una RTX 4090 (24 GB) ni en ninguna GPU consumer actual; solo es viable con offloading a RAM y NVMe.
- Opciones de despliegue: motor Strata con cargador de tres niveles y `RouterLookahead` (https://github.com/grawnchtoader/strata) y kernels Triton de desquantizacion dr-triton (https://github.com/grawnchtoader/dr-triton). vLLM, llama.cpp, Ollama o TGI no estan documentados para este formato.
- Latencia y throughput: 36,77 tok/s en batch de 93 capas y 3.382,7 layer-tok/s en la RTX PRO 6000 segun la model card; no se proporcionan latencias para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-Coder (este) | 1,27B en safetensors (2,8T declarados en base) | no disponible | Apache 2.0 | Hugging Face, 37 descargas | Cuantizacion mixed-bit 3 niveles |
| moonshotai/Kimi-K3.1-Pro (base) | 2,8T | no disponible | no disponible | Hugging Face | Referencia de calidad, pesos nativos |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia medible: KL media de ~0,020 nats y caida de Top-1 next-token agreement al 95,1%, aunque el Top-5 se mantiene por encima del 99,9%.
- La tasa de acierto en AIME y LiveCodeBench es identica al base en la muestra evaluada, pero el tamano muestral (30 problemas por benchmark) es reducido y no permite descartar degradaciones en otros dominios.
- El Tier 3 usa 1,44 bpw con cosine de matriz del 82,51% frente al base MXFP4, lo que puede afectar a tareas fuera de codigo y matematicas.
- El rendimiento depende criticamente del almacenamiento NVMe y de la RAM disponible; un disco lento degradara gravemente el throughput.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento de tool calling; debe validarse antes de usos en produccion.
- Riesgo de alucinacion inherente a modelos de esta escala, no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codigo `custom_code` deben revisarse por separado.
- El numero de parametros reportado por safetensors (1,27B) no coincide con los 2,8T declarados en la model card; conviene verificar la integridad de los shards antes de desplegar.
- El repositorio tiene solo 37 descargas y 0 likes, sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/omegabasel/Kimi-K3.1-Pro-Coder
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Motor Strata: https://github.com/grawnchtoader/strata
- Kernels dr-triton: https://github.com/grawnchtoader/dr-triton
