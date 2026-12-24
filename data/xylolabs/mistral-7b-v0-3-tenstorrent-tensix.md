# Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix

## Resumen

Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix es una cuantizacion especifica del modelo base mistralai/Mistral-7B-v0.3 de Mistral AI, preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (por ejemplo, Blackhole). El objetivo es adaptar el modelo al formato de tiles block-floating-point nativo del hardware Tensix, de modo que la inferencia se realice directamente en el silicio sin conversiones costosas en tiempo de ejecucion. Se distribuyen dos variantes empaquetadas: `bfp4-packed/` (atención y MLP en `bfloat4_b`, resto en BF16) y `bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en BF16).

El modelo conserva la arquitectura y el conocimiento del Mistral-7B-v0.3 original, con licencia Apache 2.0, y esta pensado para desarrolladores que despliegan LLMs en hardware no NVIDIA, especialmente en tarjetas o nodos basados en Blackhole (TT-QuietBox 2). La model card incluye datos medidos de rendimiento por numero de chips (1, 2 y 4) y de calidad respecto a BF16 (KL media de 0,01882 para BFP4 y 0,00040 para BFP8), lo que permite evaluar el compromiso entre huella de memoria, velocidad y fidelidad numerica.

Relevante ahora porque el ecosistema de inferencia en Tenstorrent (tt-metal, ttnn, tt-forge) esta consolidando formatos de cuantizacion propietarios y todavia hay pocos checkpoints publicos optimizados para Tensix; este repositorio ofrece una opcion lista para `tensix-runner` con validacion de coincidencia greedy frente a Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3), cuantizado a tiles block-floating-point Tensix |
| Parametros totales | 7B (modelo base); cuantizado a `bfloat4_b` / `bfloat8_b` en atención y MLP, BF16 en el resto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | `bfloat4_b` (BFP4, ~4,466 GB empaquetados); `bfloat8_b` (BFP8, ~7,956 GB empaquetados); tensores restantes en BF16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre posiciones en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El checkpoint parte de mistralai/Mistral-7B-v0.3, un transformer decoder-only de 7 mil millones de parametros. Xylolabs no entrena desde cero: aplica un proceso de cuantizacion GPTQ (indicado por el repositorio `tensix-bfp-gptq`) que convierte las capas de atencion y MLP a formatos block-floating-point propietarios de Tensix (`bfloat4_b` y `bfloat8_b`), manteniendo el resto de tensores en BF16. Cada formato se guarda en su propia carpeta y los pesos se almacenan directamente como tiles Tensix, de modo que el runtime (`tensix-runner`) los carga sin reordenaciones.

La cuantizacion de BLOCK floating-point agrupa valores en bloques con un exponente compartido, una tecnica adecuada para los motores matriciales de Tensix. La model card reporta la divergencia respecto a BF16 mediante KL media sobre 8.184 posiciones de texto plano en ingles y coreano: 0,01882 para BFP4 y 0,00040 para BFP8. La decodificacion greedy coincide con Transformers en 32 de 32 casos en todas las configuraciones medidas, con un PCC minimo por capa de al menos 0,999990. No se detalla en la informacion disponible el dataset de calibracion ni si hubo etapas adicionales de ajuste.

## Capacidades

- Generacion de texto autoregresiva en modo decoder-only, con decodificacion greedy validada frente a Transformers.
- Razonamiento y generacion de codigo heredados del Mistral-7B-v0.3 base (sin cuantizacion especifica de tareas).
- Ejecucion en aceleradores Tenstorrent Tensix mediante `tensix-runner` (v0.2.0 o superior) y en paralelo por tensor (TP2 y TP4 con `FABRIC_1D_RING`).
- Soporte de dos precisiones de cuantizacion seleccionables por carpeta (`bfp4-packed/` y `bfp8-packed/`) para ajustar memoria y velocidad.
- Posibilidad de desempaquetar los tiles a BF16 con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Despliegue en nodos Blackhole (TT-QuietBox 2): cargar `bfp4-packed/` en 1, 2 o 4 chips para servir un LLM de 7B con hasta 134,58 tok/s sostenidos en decodificacion (BFP4, 4 chips), apropiado para entornos donde no se quiere depender de GPUs NVIDIA.
- Evaluacion energetica de inferencia: usar las metricas de energia por token (0,969 J/tok en BFP4 con 1 chip; 2,201 J/tok en BFP8 con 4 chips) para comparar eficiencia en cargas de trabajo reales de atencion al cliente o generacion de texto.
- Prototipado de pipelines de generacion en entornos de investigacion con hardware Tenstorrent: aprovechar `tensix-runner` para ejecutar prompts directamente (`tensix-runner run ... "What is the capital of France?"`) sin infraestructura CUDA.
- Comparacion de precisiones en produccion: servir `bfp8-packed/` cuando se prioriza fidelidad (KL 0,00040) y `bfp4-packed/` cuando se prioriza memoria (4,466 GB frente a 7,956 GB) o rendimiento de prefill (4.008,45 tok/s en pp512 con 1 chip).
- Integracion en flujos de generacion de codigo o documentacion tecnica en ingles y coreano, idiomas cubiertos en la evaluacion KL del checkpoint.
- Desempaquetado y reutilizacion de pesos: emplear `tensix_bfp.packed unpack` para obtener tensores BF16 y reutilizarlos en otros runtimes o en analisis de cuantizacion.

## Benchmarks y rendimiento

Datos medidos en Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.008,45 | 80,51 | 70,43 | 89,21 | 86,4 | 0,969 |
| `bfp4-packed/` | 2 | 5.715,76 | 125,72 | 107,63 | 133,35 | 151,3 | 1,135 |
| `bfp4-packed/` | 4 | 8.946,90 | 125,83 | 111,72 | 134,58 | 227,7 | 1,692 |
| `bfp8-packed/` | 1 | 3.721,26 | 53,23 | 49,45 | 57,57 | 78,7 | 1,367 |
| `bfp8-packed/` | 2 | 4.988,53 | 90,56 | 80,93 | 94,26 | 155,7 | 1,652 |
| `bfp8-packed/` | 4 | 7.214,97 | 106,16 | 95,27 | 113,33 | 249,5 | 2,201 |

Metricas de calidad frente a BF16: KL media 0,01882 (BFP4) y 0,00040 (BFP8) sobre 8.184 posiciones en ingles y coreano; coincidencia greedy 32/32 con Transformers y PCC minimo por capa >= 0,999990. No se publican en la informacion disponible resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole; las mediciones se realizaron en TT-QuietBox 2 con chips `p300c` (180 W TDP).
- Memoria: el checkpoint completo pesa 11,9 GB en el repositorio; `bfp4-packed/` ocupa 4,466 GB y `bfp8-packed/` 7,956 GB (empaquetados).
- Escalado: soporta 1, 2 y 4 chips con paralelismo por tensor (TP2/TP4 con `FABRIC_1D_RING`); el mayor rendimiento de decode se estabiliza entre 2 y 4 chips en BFP4 (133,35 frente a 134,58 tok/s).
- Consumo: 86,4 W (BFP4, 1 chip) hasta 249,5 W (BFP8, 4 chips).
- Software: `tensix-runner` v0.2.0 o superior, `ttnn 0.83.0`, ecosistema `tt-metal` y `tt-forge`.
- No se documenta soporte para GPU consumer (RTX 4090, etc.) ni para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: ver tabla de benchmarks; el rendimiento de decode a contexto largo (d=4096) cae entre un 11 y un 13 por ciento respecto a d=0 en las configuraciones medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix | 7B | no disponible | Apache 2.0 | Tenstorrent Tensix | Cuantizado BFP4/BFP8 en tiles Tensix |
| mistralai/Mistral-7B-v0.3 (base) | 7B | no disponible | Apache 2.0 | GPU convencional | Pesos BF16 originales, sin cuantizacion Tensix |
| Otras cuantizaciones de Mistral-7B-v0.3 (GPTQ/AWQ/GGUF) | 7B | no disponible | Apache 2.0 | GPU / CPU | Formatos estandar, no optimizados para Tensix |

No se dispone en la informacion proporcionada de modelos comparables del mismo autor ni de benchmarks cruzados con otras cuantizaciones.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia notable respecto a BF16 (KL media 0,01882 frente a 0,00040 en BFP8); para tareas sensibles a precision conviene usar `bfp8-packed/`.
- El checkpoint esta atado al stack de Tenstorrent (`tensix-runner`, `tt-metal`, `ttnn`); no es directamente utilizable en vLLM, llama.cpp u otros runtimes sin desempaquetado previo.
- La evaluacion de calidad solo cubre posiciones en ingles y coreano; no hay datos publicados sobre otros idiomas ni sobre tareas especificas.
- Riesgo de alucinacion y sesgos heredados del modelo base Mistral-7B-v0.3, no evaluados en la model card.
- La model card advierte de que es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0: se permite uso comercial, pero se debe citar `mistralai/Mistral-7B-v0.3` y revisar el archivo `NOTICE` por los cambios introducidos.
- No se documentan mecanismos de seguridad, filtrado de contenido ni evaluaciones de robustez recomendables antes de usar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks (referenciado en la model card): https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
