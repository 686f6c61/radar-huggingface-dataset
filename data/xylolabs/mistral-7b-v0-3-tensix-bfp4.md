# Xylolabs/Mistral-7B-v0.3-Tensix-BFP4

## Resumen

Mistral-7B-v0.3-Tensix-BFP4 es una cuantización del modelo base mistralai/Mistral-7B-v0.3 realizada por Xylolabs para su ejecución en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura transformer decoder-only de Mistral 7B v0.3, pero sustituye los pesos de atención y MLP por formatos de coma flotante por bloques (block floating point) bfloat4_b y bfloat8_b, almacenados como tiles nativos de Tensix. El objetivo es permitir inferencia eficiente en hardware de aceleración específica sin GPU convencional.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: los pesos solo son utilizables mediante el runtime tensix-runner de Xylolabs o, alternativamente, descomprimiéndolos a bf16 para usarlos con Transformers. El repositorio empaqueta dos variantes (BFP4 y BFP8) en carpetas separadas, con tamaños empaquetados de 4,466 GB y 7,956 GB respectivamente.

El modelo hereda del base Mistral 7B v0.3 su ventana de contexto extendida y su licencia Apache 2.0, pero la model card no documenta idiomas soportados ni resultados de benchmarks de calidad estándar (MMLU, HumanEval), limitándose a métricas de divergencia KL y de rendimiento en hardware Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral 7B v0.3), con pesos cuantizados en block floating point (bfloat4_b / bfloat8_b) almacenados como tiles Tensix |
| Parametros totales | no disponible (el recuento del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del base Mistral 7B v0.3, no confirmada en la model card) |
| Tipos de cuantizacion | BFP4 (atención y MLP en bfloat4_b, resto bf16) y BFP8 (atención y MLP en bfloat8_b, resto bf16); almacenamiento en tiles Tensix empaquetados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); carpetas `bfp4-packed/` y `bfp8-packed/`; descomprimible a bf16 |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado por Xylolabs: es una cuantización post-entrenamiento del checkpoint mistralai/Mistral-7B-v0.3, un transformer decoder-only denso. La innovación técnica reside en el esquema de cuantización: en lugar de escalares por tensor o por canal, se emplea block floating point con formatos bfloat4_b y bfloat8_b, que comparten un exponente por bloque de valores y permiten representar mantisas de 4 u 8 bits. Los pesos resultantes se empaquetan en el layout de tiles que consumen las NPU Tensix (tt-metal / TT-NN), de modo que el hardware los carga directamente sin reordenaciones en tiempo de ejecución.

La model card reporta la fidelidad de la cuantización mediante divergencia KL frente a bf16 sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,01882 de KL media para BFP4 y 0,00040 para BFP8, con un límite de referencia de 1,5 veces el KL de Q4_K_M. No se documentan detalles sobre datos de entrenamiento, RLHF/DPO ni procesos de calibración más allá de esta evaluación de fidelidad.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Mistral 7B v0.3.
- Razonamiento y conocimiento general en la medida en que lo conserva la cuantización (validado por KL frente a bf16).
- Soporte multilingüe parcial: la evaluación de fidelidad incluye inglés y coreano, aunque no se declara una lista oficial de idiomas.
- Ejecución en NPU Tensix (Wormhole, Blackhole) mediante tensix-runner.
- Descompresión a bf16 para uso con Transformers y ecosistema estándar.
- No se documenta soporte explícito de tool calling, function calling, agentes ni modo thinking en la model card.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar el modelo directamente sobre NPU Wormhole o Blackhole usando tensix-runner, aprovechando el formato de tiles para evitar conversiones en tiempo de ejecución y reducir el consumo energético (la model card reporta 65,6 W en decode sobre Blackhole).
- Inferencia de bajo consumo en entornos edge o de laboratorio: la variante BFP4 ocupa 4,466 GB empaquetados, lo que permite alojarla en dispositivos con memoria limitada acoplados a una NPU Tensix.
- Evaluación de cuantización block floating point: usar las dos variantes (BFP4 y BFP8) para medir el impacto de la precisión en tareas downstream, con la KL documentada como referencia de partida.
- Prototipado de pipelines de generación de texto en investigación: descomprimir a bf16 con `tensix_bfp.packed` y ejecutar con Transformers para comparar contra la inferencia en NPU.
- Generación de texto en inglés y coreano: la evaluación de fidelidad cubre ambos idiomas, por lo que es adecuado para tareas de generación en esos idiomas con la precisión validada.
- Benchmarking de hardware Tensix: emplear el modelo como carga de trabajo de referencia para medir prefill (pp512), decode (tg128) y latencia de primer token en placas TT-QuietBox 2 u otras configuraciones Blackhole.
- Reproducibilidad de investigaciones sobre Mistral 7B: al mantener la licencia Apache 2.0 y ofrecer descompresión a bf16, sirve para replicar experimentos del modelo base en hardware no convencional.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K). Sí reporta métricas de fidelidad de cuantización y de rendimiento en hardware:

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 4,466 | 7,956 |
| KL media a BF16 | 0,01882 | 0,00040 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decode trazado, relojes de fábrica, media de 3 ejecuciones):

| Metrica | BFP8 |
|---|---|
| Prefill pp512 (tok/s) | 4.698 |
| Primer token con prompt de 512 tokens (ms) | 109,0 |
| Decode tg128 (tok/s) | 30,8 |
| Decode a profundidad 4096 (tok/s) | 29,2 |
| Potencia en decode (W) | 65,6 |

La model card indica que, en dispositivo, 32 tokens greedy coinciden con Transformers sobre los mismos pesos y que las capas 0, 16 y 31 coinciden con PCC de al menos 0,99998. No se proporcionan datos de rendimiento para la variante BFP4 en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole (probado en TT-QuietBox 2 con placa p300c).
- Memoria: la carpeta BFP4 empaquetada ocupa 4,466 GB y la BFP8 7,956 GB; el requisito de memoria del dispositivo debe cubrir al menos el tamaño de la carpeta cargada más los buffers de activaciones, no especificados en la model card.
- GPU convencionales: no aplica para la ejecución nativa; para usar con Transformers es necesario descomprimir a bf16, lo que requiere memoria equivalente a un checkpoint bf16 de Mistral 7B (no cuantificado).
- Despliegue: tensix-runner (versión e4361257 o posterior) sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0; alternativa de descompresión con `tensix_bfp.packed` de tensix-bfp-gptq.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (prefill 4.698 tok/s, decode 30,8 tok/s en BFP8 sobre Blackhole).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-Tensix-BFP4 (este) | no disponible (base Mistral 7B) | no disponible | BFP4 / BFP8 en tiles Tensix | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) |
| mistralai/Mistral-7B-v0.3 (base) | 7B (aproximado, según nomenclatura) | no disponible en esta ficha | bf16 | Apache 2.0 | GPU / CPU |
| Mistral-7B-Instruct-v0.3 | 7B (aproximado) | no disponible en esta ficha | bf16, GGUF, AWQ, GPTQ | Apache 2.0 | GPU / CPU |
| Otras cuantizaciones GPTQ/AWQ de Mistral 7B | 7B (aproximado) | no disponible en esta ficha | 4-8 bits por peso | Apache 2.0 | GPU |

La comparación directa con cuantizaciones convencionales no es posible en términos de rendimiento porque este artefacto está atado a hardware Tensix y no publica benchmarks de calidad estándar; la ventaja diferencial es la ejecución nativa en NPU con formatos block floating point, mientras que las alternativas GPTQ/AWQ están orientadas a GPU.

## Limitaciones y advertencias

- Sesgos: no documentados en la model card; se heredan los del modelo base Mistral 7B v0.3.
- Riesgo de alucinación: inherente al modelo base; la cuantización BFP4 introduce una divergencia KL media de 0,01882 frente a bf16, lo que puede amplificar errores en tareas sensibles a la precisión.
- Idiomas: no se declara una lista oficial; la evaluación de fidelidad solo cubre inglés y coreano.
- Contexto: la longitud de contexto no se confirma en la model card; debe verificarse contra el modelo base antes de usarlo en producción.
- Licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y el archivo NOTICE con los cambios realizados por Xylolabs.
- Dependencia de hardware: los pesos empaquetados solo se cargan con tensix-runner (versión e4361257 o posterior); fuera de Tensix es necesario descomprimir a bf16, perdiendo el beneficio de tamaño y eficiencia.
- Formato propietario: los archivos `tensix_pack.json` y `quant4.json` no son estándar del ecosistema Transformers; la interoperabilidad depende de las herramientas de Xylolabs.
- Cambios recientes: el 2026-12-12 se eliminaron las carpetas de rejilla sin empaquetar (`bfp4/`, `bfp8/`), por lo que versiones anteriores del repositorio ya no están disponibles en el mismo espacio.
- Sin benchmarks de calidad estándar: no hay datos de MMLU, HumanEval ni GSM8K para esta cuantización, lo que impide evaluar su degradación en tareas concretas sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización y descompresión tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos del repositorio: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tensix-BFP4/blob/main/BENCHMARKS.md
- Repositorio del modelo con ambas variantes (BFP4 y BFP8): https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix
