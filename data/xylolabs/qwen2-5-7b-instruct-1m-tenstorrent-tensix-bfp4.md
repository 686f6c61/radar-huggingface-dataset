# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4 es una cuantización del modelo Qwen/Qwen2.5-7B-Instruct-1M, publicada por Xylolabs, optimizada específicamente para las NPU Tensix de Tenstorrent. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución de pesos del modelo base de Qwen cuantizados mediante block floating point (BFP) para su ejecución eficiente sobre hardware Tensix a través del stack tt-metal/ttnn. El modelo base Qwen2.5-7B-Instruct-1M es un transformer decoder-only de 7.615.616.512 parámetros con una ventana de contexto extendida hasta 1 millón de tokens, desarrollado por el equipo Qwen de Alibaba.

La relevancia de esta ficha radica en que permite desplegar un modelo conversacional de 7B con contexto de 1M tokens sobre aceleradores Tensix de Tenstorrent, una alternativa a las GPU tradicionales. La cuantización reduce el peso del repositorio hasta 6,26 GB en formato BFP4 (frente a los 40,4 GB del repo completo con todas las variantes), lo que facilita su carga en memoria DRAM de las NPU. El autor publica métricas de divergencia KL frente a BF16 para cada formato, lo que permite evaluar la pérdida de calidad introducida por la cuantización.

La licencia es Apache 2.0, heredada del modelo base, y los idiomas declarados en la model card se limitan al inglés, aunque el modelo base Qwen2.5 tiene cobertura multilingüe más amplia. Esta versión está pensada para usuarios con hardware Tenstorrent o para quienes necesiten pesos cuantizados en block floating point con fines de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado en block floating point (BFP) para Tensix |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M tokens (heredada del modelo base Qwen2.5-7B-Instruct-1M) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atención bfloat8_b, resto bf16); BFP8 (atención y MLP bfloat8_b, resto bf16); variantes "packed" en tiles Tensix |
| Idiomas soportados | en (según model card); el modelo base Qwen2.5 tiene cobertura multilingüe más amplia |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct-1M, un transformer decoder-only con mecanismos de atención estándar de la familia Qwen2.5, ajustado por instrucciones y extendido a una ventana de contexto de 1M tokens mediante las técnicas descritas en el informe técnico Qwen2.5-1M (arXiv:2501.15383). Xylolabs no entrena el modelo: aplica cuantización post-entrenamiento en block floating point, un esquema en el que bloques de valores comparten un exponente y cada elemento se almacena con una mantisa reducida. En la variante BFP4, las capas MLP usan bfloat4_b y las de atención bfloat8_b, mientras que el resto de tensores permanece en bf16. En BFP8, tanto atención como MLP pasan a bfloat8_b.

La model card reporta la divergencia KL media frente a BF16 calculada sobre 16.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,03451 para BFP4 y 0,00154 para BFP8. Las carpetas "packed" contienen los mismos valores almacenados como tiles Tensix y se cargan con tensix-runner (commit 1cd8d64 o posterior); el autor indica que, comparadas tensor a tensor con las carpetas grid, los valores son idénticos salvo el signo del cero (-0.0 se carga como +0.0), por lo que las métricas de precisión del formato grid aplican también a las packed.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat propia de Qwen2.5.
- Razonamiento y resolución de problemas en lenguaje natural, heredado del ajuste por instrucciones del modelo base.
- Generación de código y matemáticas (capacidades del modelo base Qwen2.5-7B-Instruct-1M; no se detallan métricas específicas en esta ficha).
- Manejo de contexto muy largo: hasta 1M tokens según el modelo base, lo que habilita tareas de recuperación y resumen sobre documentos extensos.
- Soporte de tool calling / function calling: no se menciona explícitamente en la model card de esta cuantización; debe verificarse contra el modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta ficha.
- Capacidades multilingües: la model card declara únicamente inglés; el modelo base Qwen2.5 soporta más idiomas, pero esta cuantización no los declara.
- Capacidades especiales (thinking mode, visión, audio): no disponibles en esta versión.

## Casos de uso

- Despliegue en NPU Tenstorrent: cargar la carpeta bfp4/ o bfp8/ en una NPU Tensix mediante ttnn y tensix-runner para servir un modelo conversacional de 7B con bajo consumo de DRAM (6,26 GB en BFP4 frente a ~15 GB en bf16). Adecuado para equipos que ya trabajan con el stack tt-metal.
- Investigación en cuantización: usar las métricas de divergencia KL publicadas (0,03451 en BFP4, 0,00154 en BFP8) como referencia para estudiar el impacto del block floating point en modelos de 7B con contexto largo.
- Procesamiento de documentos largos: aprovechar la ventana de 1M tokens del modelo base para resumir, extraer información o responder preguntas sobre corpus extensos, siempre que el hardware Tensix soporte la longitud efectiva.
- Asistente conversacional en inglés: integrar el modelo en aplicaciones de chat donde se requiera un modelo de 7B con licencia Apache 2.0 y pesos cuantizados para hardware específico.
- Evaluación comparativa de formatos: comparar BFP4 y BFP8 sobre la misma NPU para medir el equilibrio entre tamaño (6,26 GB frente a 9,11 GB) y fidelidad (KL 0,03451 frente a 0,00154).
- Prototipado con transformers: cargar la carpeta bfp4/ con AutoModelForCausalLM en bfloat16 y device_map="auto" para validar el comportamiento del modelo antes de empaquetarlo en tiles Tensix con pack_tensix.py.
- Reproducción de pipelines de empaquetado: usar verify_grid.py para comprobar que los pesos empaquetados coinciden tensor a tensor con los publicados, útil en flujos de CI para artefactos de modelos cuantizados.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (bfp4/) | 6,262 | 0,03451 |
| BFP4 packed (bfp4-packed/) | 6,269 | 0,03451 |
| BFP8 (bfp8/) | 9,114 | 0,00154 |
| BFP8 packed (bfp8-packed/) | 9,121 | 0,00154 |

La KL se calcula sobre 16.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 6,26 GB para BFP4 y 9,11 GB para BFP8 (tamaños empaquetados reportados); el repositorio completo ocupa 40,4 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent, ejecutadas mediante tt-metal, ttnn y tensix-runner (commit 1cd8d64 o posterior para las carpetas packed).
- GPU consumer: no se documenta soporte nativo para GPU; la carga con transformers en bfloat16 requiere memoria suficiente para un modelo de 7B (~15 GB), por lo que cabría en GPU con 16 GB o más, pero no es el objetivo de esta distribución.
- Opciones de despliegue: transformers (carga de las carpetas grid), ttnn para empaquetado en tiles, tensix-runner para las carpetas packed, y los scripts pack_tensix.py y verify_grid.py incluidos en el repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4 | 7,6B | 1M | Apache 2.0 | BFP4/BFP8 para Tensix |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7,6B | 1M | Apache 2.0 | safetensors bf16, GPU/CPU |
| Otras cuantizaciones de Qwen2.5-7B-Instruct-1M (GGUF, AWQ, GPTQ) | 7,6B | 1M | Apache 2.0 | GGUF/AWQ/GPTQ, GPU/CPU |

La comparativa se limita al modelo base y a cuantizaciones genéricas; no se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Cuantización agresiva: BFP4 introduce una divergencia KL media de 0,03451 frente a BF16, lo que puede degradar la calidad en tareas sensibles; BFP8 reduce la divergencia a 0,00154.
- Idiomas: la model card declara únicamente inglés; el uso en otros idiomas no está garantizado por el autor de la cuantización.
- Hardware específico: los formatos packed requieren tensix-runner y hardware Tensix; no son portables a GPU sin conversión.
- Riesgo de alucinación: inherente al modelo base Qwen2.5-7B-Instruct-1M; no se documentan mitigaciones adicionales en esta ficha.
- Sesgos: no se documentan sesgos específicos en la información disponible; deben evaluarse contra el modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y las notas del archivo NOTICE.
- Contexto efectivo: aunque el modelo base soporta 1M tokens, no se documenta el comportamiento de la cuantización BFP a longitudes extremas de contexto.
- Repositorio grande: 40,4 GB en total; conviene descargar solo la carpeta del formato deseado con el filtro --include.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Informe técnico Qwen2.5-1M: https://arxiv.org/abs/2501.15383
- BENCHMARKS.md (en el repo): https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
