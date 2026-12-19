# Xylolabs/Nanbeige4.3-33B-Tensix-BFP4

## Resumen

Nanbeige4.3-33B-Tensix-BFP4 es una cuantización de bloques de precisión reducida (block floating point, formato `bfloat4_b`) del modelo base Nanbeige/Nanbeige4.3-33B, empaquetada específicamente como tiles de Tensix para NPUs de Tenstorrent (Wormhole y Blackhole). El proyecto lo mantiene Xylolabs, un proyecto comunitario independiente sin afiliación con Tenstorrent Inc., y se distribuye bajo licencia Apache 2.0, la misma que el modelo base.

El artefacto no es un modelo nuevo, sino una redistribución optimizada para inferencia en hardware de Tenstorrent: las capas de atención y MLP se almacenan en `bfloat4_b` y el resto de los pesos en `bf16`, con un tamaño empaquetado de 22,092 GB y una divergencia media KL de 0,0702 frente a BF16 medida sobre 16.220 posiciones de WikiText-2 y Wikipedia en coreano. Está orientado a desarrolladores que despliegan modelos de lenguaje en aceleradores Tensix mediante el stack `tt-metal`/`ttnn`/`tt-forge` y las herramientas `tensix-runner` y `tensix-bfp-gptq`.

Su relevancia es doble: por un lado, demuestra una ruta práctica de cuantización a 4 bits en bloques para hardware no-GPU; por otro, publica métricas de rendimiento y consumo energético (prefill y decode en tok/s, vatios y julios por token) para configuraciones de 1, 2 y 4 chips Blackhole, datos poco habituales en fichas de modelos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tags del repo); arquitectura detallada del modelo base no disponible |
| Parametros totales | 33B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point `bfloat4_b` (atención y MLP) + `bf16` (resto); pesos empaquetados como tiles Tensix |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en `bfp4-packed/` (tiles Tensix); desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-33B es un transformer de 33.000 millones de parámetros con arquitectura tipo Llama, según los tags del repositorio. La model card de esta ficha no aporta detalles sobre el entrenamiento del modelo base: no se especifican número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se documentan innovaciones técnicas del modelo original (atención lineal, decodificación especulativa, modo de razonamiento, etc.).

La contribución de esta variante es la cuantización: Xylolabs aplica GPTQ con formato de bloque flotante `bfloat4_b` a las capas de atención y MLP, manteniendo el resto en `bf16`, y empaqueta los pesos resultantes en tiles Tensix compatibles con `tt-metal`/`ttnn`. La calidad de la cuantización se reporta como una divergencia KL media de 0,0702 frente a BF16 sobre 16.220 posiciones de WikiText-2 test y Wikipedia en coreano. Según la model card, la decodificación greedy con 32 tokens coincide con la implementación de transformers en 30+2 de 32 casos con 1 chip, 31+1 con 2 chips y 30+2 con 4 chips, con una correlación PCC por capa mayor o igual a 0,999987. El proceso de cuantización y desempaquetado está implementado en el repositorio `tensix-bfp-gptq`.

## Capacidades

- Generación de texto en inglés y chino.
- Inferencia sobre NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante el stack `tt-metal`/`ttnn`/`tt-forge`.
- Desempaquetado a BF16 para ejecución en otros entornos, mediante `tensix-bfp-gptq`.
- Ejecución multi-chip con paralelismo de tensor (TP2 y TP4) usando `tensix-runner`.
- Soporte de decodificación greedy verificada frente a transformers (coincidencia de 30-31 de 32 tokens según configuración).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Despliegue de un LLM de 33B en aceleradores Tenstorrent: el paquete `bfp4-packed/` está listo para cargarse con `tensix-runner` sobre Wormhole o Blackhole, evitando la conversión manual de pesos a tiles Tensix.
- Inferencia de bajo consumo energético en borde o servidor: con 1 chip Blackhole el modelo consume 91,1 W y 3,976 J/token en decode, lo que lo hace adecuado para entornos con presupuesto térmico o eléctrico ajustado.
- Escalado horizontal con paralelismo de tensor: en configuraciones de 2 y 4 chips Blackhole el throughput de decode sube de 22,62 a 37,48 y 46,05 tok/s (tg128), útil cuando se necesita mayor capacidad de servicio por nodo.
- Evaluación de calidad de cuantización BFP4: el repo publica KL frente a BF16 y coincidencia greedy con transformers, lo que permite a investigadores comparar formatos de cuantización en hardware Tensix con métricas reproducibles.
- Prototipado de pipelines de generación de texto en inglés y chino: el modelo base soporta ambos idiomas y la variante cuantizada mantiene la fidelidad de salida verificada en decodificación greedy.
- Investigación en eficiencia energética de inferencia: las métricas de vatios y julios por token para 1, 2 y 4 chips permiten estudiar el compromiso entre throughput y consumo en NPUs Tensix.
- Integración en flujos de trabajo con `tensix-bfp-gptq`: el desempaquetado a BF16 permite reutilizar los pesos en entornos transformers cuando no se dispone de hardware Tenstorrent.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decode trazado sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 711,76 | 22,62 | 21,18 | 22,92 | 91,1 | 3,976 |
| `bfp4-packed/` | 2 | 702,24 | 37,48 | 34,59 | 38,51 | 167,5 | 4,350 |
| `bfp4-packed/` | 4 | 627,00 | 46,05 | 42,48 | 48,29 | 285,8 | 5,918 |

Calidad de cuantización:

| Métrica | Valor |
|---|---|
| Divergencia KL media a BF16 | 0,0702 |
| Posiciones evaluadas | 16.220 (WikiText-2 test + Wikipedia coreano) |
| Coincidencia greedy-32 con transformers | 30+2/32 (1c), 31+1/32 (2c), 30+2/32 (4c) |
| PCC por capa mínimo | >= 0,999987 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/tamaño: el paquete empaquetado ocupa 22,092 GB en disco; el repo completo pesa 22,1 GB. El tamaño en memoria tras desempaquetar a BF16 no está indicado en la información disponible.
- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole. Los benchmarks se han medido en Blackhole p300c dentro de un TT-QuietBox 2.
- Configuraciones validadas: 1, 2 y 4 chips Blackhole con TP1, TP2 y TP4 respectivamente.
- GPU consumer: no aplica; el formato empaquetado está diseñado para Tensix, no para CUDA. El desempaquetado a BF16 permitiría, en principio, ejecución en GPU, pero no se documentan requisitos ni rendimiento en ese escenario.
- Opciones de despliegue: `tensix-runner` (repositorio de Xylolabs) con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download`; desempaquetado con `tensix-bfp-gptq`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks. El prefill pp512 ronda 627-712 tok/s según número de chips; el decode sostenido va de 22,92 a 48,29 tok/s.
- Consumo: 91,1 W (1 chip), 167,5 W (2 chips) y 285,8 W (4 chips), con 3,976 a 5,918 J/token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-Tensix-BFP4 | 33B (sin verificar) | No disponible | Tiles Tensix BFP4/BF16 empaquetados | Apache 2.0 | Hugging Face (Xylolabs) |
| Nanbeige/Nanbeige4.3-33B (base) | 33B | No disponible | Safetensors BF16 (presumible) | Apache 2.0 | Hugging Face (Nanbeige) |
| Otras cuantizaciones del base (GPTQ/AWQ/GGUF) | 33B | No disponible | No disponible en la información | Apache 2.0 | No disponible en la información |

La información disponible no incluye datos de rendimiento de modelos comparables de la misma categoría, por lo que no es posible establecer comparaciones cuantitativas de benchmarks frente a alternativas.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad: la divergencia KL media de 0,0702 frente a BF16 implica degradación medible, y la coincidencia greedy con transformers es de 30-31 de 32 tokens, no del 100 %.
- El formato está empaquetado para Tensix; no es directamente cargable en transformers ni en runtimes CUDA sin desempaquetar a BF16.
- No se documentan sesgos conocidos del modelo base en la información disponible.
- Riesgo de alucinación: no evaluado en la información disponible; aplican las limitaciones típicas de un LLM de 33B.
- Idiomas: solo inglés y chino; no hay soporte declarado de español ni de otros idiomas.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso que dependan de ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero las modificaciones deben documentarse (el repo incluye `NOTICE`).
- El proyecto es comunitario e independiente; no está afiliado, respaldado ni patrocinado por Tenstorrent Inc., y las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Los benchmarks se han medido con versiones concretas de software (`tensix-runner` ce67aea/f80b900, `tensix-kernels` 02d7470, TT-NN 0.83.0) y con MTP desactivado; los resultados pueden variar con otras versiones.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño en VRAM a partir del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tensix-BFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tensix-BFP4/blob/main/BENCHMARKS.md
