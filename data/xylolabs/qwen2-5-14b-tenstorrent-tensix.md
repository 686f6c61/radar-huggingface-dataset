# Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix

## Resumen

Qwen2.5-14B-Tenstorrent-Tensix es una cuantizacion del modelo base Qwen/Qwen2.5-14B realizada por Xylolabs para su ejecucion sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. El paquete incluye los pesos en formatos de bloque de coma flotante (BFP4 y BFP8) especificos del hardware, junto con scripts de empaquetado y verificacion, y se distribuye bajo licencia Apache 2.0.

El modelo resuelve el problema de desplegar un LLM de 14 000 millones de parametros en hardware Tensix, donde los formatos estandar de cuantizacion (INT8, GGUF) no son directamente utilizables. Xylolabs aplica cuantizacion por bloques con precision mixta: capas MLP gate/up en bfloat4_b y atencion junto con MLP down en bfloat8_b, manteniendo el resto en bf16. Se ofrecen dos variantes por precision, cada una en formato desempaquetado y empaquetado en tiles Tensix.

Es relevante porque demuestra un flujo de cuantizacion orientado a NPUs de Tenstorrent con metricas de divergencia KL verificables frente al modelo en BF16, y porque el modelo base Qwen2.5-14B es un transformer denso con 32 768 tokens de contexto ampliamente utilizado. No obstante, al ser un artefacto de pesos cuantizados para hardware concreto, su utilidad fuera de Tensix es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) |
| Parametros totales | 14 000 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-14B soporta 32 768 tokens) |
| Tipos de cuantizacion | BFP4 (bfloat4_b + bfloat8_b mixto), BFP8 (bfloat8_b + bf16 mixto) |
| Idiomas soportados | en (segun la model card; el modelo base es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4, bfp4-packed, bfp8, bfp8-packed) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B es un transformer denso decoder-only de la familia Qwen2.5. Esta publicacion no reentrena el modelo: aplica cuantizacion post-entrenamiento con precision mixta sobre los pesos originales. Las capas MLP gate y up se almacenan en bfloat4_b, mientras que la atencion y la capa MLP down usan bfloat8_b; el resto de tensores permanece en bf16. Cada carpeta incluye un fichero quant4.json que describe el formato por capa, y el indice safetensors permite localizar cada tensor.

La innovacion tecnica principal es el empaquetado en tiles Tensix (carpetas `-packed`), que almacena los pesos como bytes de tile listos para cargarse con tensix-runner, evitando la conversion en tiempo de ejecucion. La model card reporta divergencia KL frente a BF16 calculada sobre 8184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0.08835 para BFP4 y 0.00178 para BFP8. Los pesos empaquetados son identicos a los desempaquetados salvo el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generacion de texto autoregresiva en modo continuacion (modelo preentrenado, no ajustado a instrucciones).
- Inferencia sobre NPUs Tenstorrent Tensix mediante tt-metal, ttnn y tt-forge.
- Carga de pesos en formato BFP4 o BFP8 con precision mixta y verificacion tensor a tensor.
- Soporte de empaquetado en tiles Tensix para carga directa con tensix-runner (version e4361257 o posterior).
- Compatibilidad con el tokenizer y la plantilla de chat del modelo base Qwen2.5-14B, aunque sin ajuste instructivo.
- Capacidades heredadas del modelo base: razonamiento, codigo, matematicas y multilingueismo, sujetas a la degradacion introducida por la cuantizacion.
- No se documentan tool calling, function calling ni modo thinking en esta publicacion.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar las carpetas `bfp8-packed` o `bfp4-packed` con tensix-runner para ejecutar inferencia en NPUs Tensix sin conversion previa de pesos.
- Evaluacion de cuantizacion: comparar la divergencia KL de BFP4 (0.08835) y BFP8 (0.00178) frente a BF16 sobre corpus en ingles y coreano para decidir el formato segun tolerancia de calidad.
- Prototipado de pipelines de generacion de texto en entornos con aceleradores Tenstorrent, usando el modo de continuacion de texto para tareas de completado.
- Investigacion en formatos de bloque de coma flotante: el repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para reproducir el empaquetado y la verificacion de tiles.
- Servicio de completado de texto en ingles con contexto medio, aprovechando el tamano de 14 000 millones de parametros y el formato BFP8 de mayor fidelidad.
- Benchmarking de hardware: medir latencia y throughput de un modelo de 14B en Tensix en configuraciones BFP4 frente a BFP8, dado que la diferencia de tamano empaquetado es de 13,764 GB a 17,161 GB.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 13,756 (desempaquetado) / 13,764 (packed) | 17,154 (desempaquetado) / 17,161 (packed) |
| KL media frente a BF16 | 0,08835 | 0,00178 |
| Corpus de evaluacion | 8184 posiciones (WikiText-2 test y Wikipedia coreana) | 8184 posiciones (WikiText-2 test y Wikipedia coreana) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix; no esta pensado para GPU convencionales.
- VRAM/DRAM estimada: aproximadamente 13,8 GB para BFP4 y 17,2 GB para BFP8 en formato empaquetado, segun los tamanos de fichero reportados.
- GPU recomendadas: no aplica; el modelo esta cuantizado para Tensix. La carga via transformers con `dtype="bfloat16"` requiere memoria suficiente para 14 000 millones de parametros en bf16 (unos 28 GB), por lo que no cabe en GPUs de consumo de 24 GB sin offload.
- Cabe en consumer GPU: no de forma directa en el formato Tensix; la variante bf16 para transformers no cabe en RTX 4090 (24 GB) sin tecnicas de offload.
- Opciones de despliegue: tensix-runner (recomendado para las carpetas packed), ttnn/tt-metal para conversion manual, transformers para carga en bf16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix | 14B | no disponible | BFP4 / BFP8 mixto | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen2.5-14B | 14B | 32 768 tokens | bf16 | Apache 2.0 | GPU/CPU |
| Qwen/Qwen2.5-14B-Instruct | 14B | 32 768 tokens | bf16 | Apache 2.0 | GPU/CPU |
| Qwen/Qwen2.5-14B-Instruct-GGUF | 14B | 32 768 tokens | Q2 a Q8 | Apache 2.0 | CPU/GPU (llama.cpp) |

La diferencia clave frente a las alternativas es el backend: esta publicacion solo es practica sobre NPUs Tensix, mientras que las variantes oficiales y GGUF cubren GPU y CPU convencionales.

## Limitaciones y advertencias

- Modelo preentrenado: no esta ajustado a instrucciones; no debe usarse directamente como asistente conversacional sin ajuste o prompting adecuado.
- La cuantizacion BFP4 introduce una divergencia KL de 0,08835 frente a BF16, sustancialmente mayor que la de BFP8 (0,00178); puede degradar la calidad en tareas sensibles.
- Idioma declarado: solo ingles en la model card, aunque el modelo base es multilingue; el soporte real de otros idiomas tras la cuantizacion no esta verificado.
- Dependencia de hardware: requiere tensix-runner e4361257 o posterior y NPUs Tensix; no es portable a GPU o CPU sin reconversion.
- La evaluacion de calidad se limita a divergencia KL sobre 8184 posiciones de ingles y coreano; no hay benchmarks de tareas.
- Riesgo de alucinacion inherente al modelo base, no mitigado por esta publicacion.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen2.5-14B y los avisos de NOTICE.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Comparativa completa: BENCHMARKS.md en el repositorio de Hugging Face
