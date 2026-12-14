# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Este repositorio contiene los pesos de Qwen/Qwen2.5-7B-Instruct cuantizados específicamente para las NPU Tensix de Tenstorrent, empleando formatos de coma flotante por bloques (block floating point, BFP) propios de la arquitectura Tensix. Lo desarrolla Xylolabs y se distribuye en dos variantes: BFP4 (MLP en bfloat4_b, atención en bfloat8_b, resto en bf16) y BFP8 (atención y MLP en bfloat8_b, resto en bf16). El modelo base es el Qwen2.5-7B-Instruct, un transformer decoder-only de 7 mil millones de parámetros desarrollado por el equipo Qwen de Alibaba.

El objetivo del artefacto no es ofrecer un modelo nuevo, sino un formato de pesos que pueda cargarse directamente en hardware Tenstorrent (Blackhole, TT-QuietBox 2, etc.) mediante la herramienta tensix-runner, evitando la conversión en tiempo de ejecución. La cuantización BFP4 reduce el tamaño del checkpoint a 6,269 GB empaquetado, mientras que BFP8 ocupa 9,121 GB; ambos se almacenan como tiles Tensix en lugar de tensores convencionales.

La relevancia actual radica en que permite desplegar un modelo de instrucciones de 7B en aceleradores Tenstorrent con una degradación de calidad medida (KL medio frente a BF16 de 0,0470 en BFP4 y 0,00158 en BFP8 sobre 16.104 posiciones de texto en inglés y coreano). La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos cuantizados en formato block floating point para Tensix |
| Parametros totales | 7B (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct; no se especifica en la model card) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16); almacenados como tiles Tensix |
| Idiomas soportados | en (segun la model card; el modelo base soporta mas idiomas, pero la card declara solo ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y tiles Tensix empaquetados (tensix_pack.json, quant4.json); no GGUF ni formatos de transformers convencionales |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only con atención completa y las mejoras introducidas en la familia Qwen2.5 (normalizacion RMSNorm, activacion SwiGLU, embeddings atados, RoPE). No se ha reentrenado ni ajustado: la model card indica explícitamente que estos pesos proceden de Qwen/Qwen2.5-7B-Instruct y solo han sido cuantizados. Por tanto, no hay datos nuevos de entrenamiento, RLHF ni DPO en este artefacto; toda la información de entrenamiento corresponde al modelo base publicado por el equipo Qwen (informe técnico arXiv:2407.10671).

La innovación técnica está en la cuantización: se emplea block floating point con formatos bfloat4_b y bfloat8_b propios de Tensix, donde los pesos se agrupan en bloques con un exponente compartido y mantisas de 4 u 8 bits. Los pesos se almacenan como bytes de tiles TT-NN (tensix_pack.json y quant4.json) y se cargan con tensix-runner (versión e4361257 o posterior). También es posible desempaquetarlos a un checkpoint bf16 para Transformers mediante `tensix_bfp.packed` del repositorio tensix-bfp-gptq. La model card advierte que los valores empaquetados son idénticos a la rejilla desempaquetada salvo por el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generación de texto en inglés con el comportamiento del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, código y matemáticas heredados del modelo base (no se documentan capacidades adicionales específicas de esta cuantización).
- Soporte de tool calling y function calling heredado del modelo base (no verificado en la model card).
- Capacidades multilingües: la model card declara únicamente inglés, aunque la evaluación KL incluye texto coreano; el modelo base soporta más idiomas, pero no se garantiza en esta distribución.
- Ejecución en NPU Tenstorrent Tensix mediante tensix-runner.
- Conversión a bf16 para su uso en Transformers mediante la herramienta de desempaquetado.
- No se documentan modos de pensamiento, visión ni audio en esta ficha.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar `bfp4-packed/` o `bfp8-packed/` con tensix-runner para ejecutar inferencia de Qwen2.5-7B-Instruct directamente en NPU Tensix, aprovechando el formato nativo de tiles y evitando conversiones en tiempo de ejecución.
- Evaluación de cuantización BFP: comparar la degradación de calidad entre BFP4 (KL 0,0470) y BFP8 (KL 0,00158) frente a BF16 sobre corpus de inglés y coreano, útil para decidir qué variante emplear según tolerancia a errores.
- Prototipado en TT-QuietBox 2 y Blackhole: usar el checkpoint como base para experimentos de inferencia en aceleradores Tenstorrent, teniendo en cuenta que la model card indica que aún no hay resultados principales en Blackhole.
- Generación de código asistida: al heredar las capacidades del Qwen2.5-7B-Instruct, puede integrarse en flujos de autocompletado o revisión de código ejecutados sobre NPU, siempre que el pipeline soporte el formato Tensix.
- Investigación en formatos de pesos: servir como referencia para estudiar el impacto de bfloat4_b y bfloat8_b en la calidad de un modelo de 7B, con métricas KL publicadas sobre 16.104 posiciones.
- Conversión y reutilización en Transformers: desempaquetar a bf16 con `tensix_bfp.packed` para reutilizar el checkpoint en entornos estándar de Hugging Face cuando no se disponga de hardware Tensix.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 6,269 | 9,121 |
| KL medio frente a BF16 | 0,0470 | 0,00158 |
| Cobertura de la evaluacion KL | 16.104 posiciones (WikiText-2 test y Wikipedia en coreano) | 16.104 posiciones (WikiText-2 test y Wikipedia en coreano) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparación completa, pero no incluye esos datos en el texto proporcionado.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole, TT-QuietBox 2 y plataformas compatibles con tt-metal, ttnn y tt-forge).
- VRAM estimada: no aplica en el sentido convencional; el checkpoint empaquetado ocupa 6,269 GB (BFP4) y 9,121 GB (BFP8) en almacenamiento, y reside en la memoria de la NPU Tensix.
- GPU recomendadas: no disponible; este artefacto está pensado para NPU Tenstorrent, no para GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecución en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: tensix-runner (versión e4361257 o posterior) para ejecución nativa; desempaquetado a bf16 con `tensix_bfp.packed` de tensix-bfp-gptq para su uso en Transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP | 7B | no disponible | Tiles Tensix BFP4/BFP8 para NPU Tenstorrent | apache-2.0 | Hugging Face (116 descargas) |
| Qwen/Qwen2.5-7B-Instruct (modelo base) | 7B | no disponible en esta ficha | safetensors bf16 para GPU/CPU | apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-7B-Instruct (GPTQ, AWQ, GGUF) | 7B | heredado del base | Formatos para GPU/CPU (no Tensix) | apache-2.0 (segun variante) | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card declara únicamente inglés como idioma soportado, aunque la evaluación KL incluye coreano; no se garantiza un rendimiento multilingüe equivalente al modelo base.
- La cuantización BFP4 introduce una degradación medible (KL medio 0,0470 frente a BF16); puede ser inaceptable en tareas sensibles a errores numéricos o de razonamiento fino.
- Los pesos están empaquetados como tiles Tensix y requieren tensix-runner e4361257 o posterior; no son cargables directamente con Transformers sin desempaquetar.
- La model card indica que no hay resultados principales en Blackhole (TT-QuietBox 2); el rendimiento en esa plataforma no está validado.
- Riesgo de alucinación y sesgos heredados del modelo base Qwen2.5-7B-Instruct; no se documentan mitigaciones adicionales en esta distribución.
- Licencia Apache 2.0 heredada del modelo base; los cambios se listan en NOTICE. No se especifican restricciones adicionales para uso comercial.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El repositorio ha sufrido reorganizaciones recientes (eliminación de carpetas desempaquetadas el 2026-12-12); verificar rutas antes de automatizar descargas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: ./BENCHMARKS.md (referenciado en la model card)
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Informe técnico Qwen2: https://arxiv.org/abs/2407.10671
