# Xylolabs/Qwen3-4B-Base-Tensix-BFP4

## Resumen

Qwen3-4B-Base-Tensix-BFP4 es una cuantización del modelo base Qwen3-4B-Base de Alibaba Qwen, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitectura tt-metal/ttnn). El modelo conserva la arquitectura transformer densa del original, con 4.411 millones de parámetros, y aplica cuantización de bloque en coma flotante (block floating point, BFP) sobre las capas de atención y MLP, dejando el resto de pesos en bf16. El resultado es un checkpoint de aproximadamente 2,8 GB empaquetado en formato BFP4, con una divergencia media de KL de 0,04765 frente al modelo en bf16.

La relevancia de esta ficha radica en que no se trata de una cuantización genérica para GPU, sino de un artefacto pensado para el ecosistema de hardware de Tenstorrent, una alternativa de aceleradores de inferencia de código abierto. El repositorio incluye tanto los pesos en formato de rejilla (compatibles con transformers) como versiones empaquetadas en tiles de Tensix, además de scripts de empaquetado y verificación. La licencia Apache 2.0 del modelo base se mantiene.

Es importante subrayar que se trata de un modelo *base*, no ajustado por instrucciones: continúa texto y no responde a comandos conversacionales, aunque su tokenizador conserva la plantilla de chat del modelo original. El contexto máximo no está especificado en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado en block floating point para Tensix |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) sobre atención y MLP; resto en bf16 |
| Idiomas soportados | no disponible (el modelo base Qwen3 cubre 119 idiomas; la cuantización no documenta evaluación por idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/`, `bfp4-packed/`, `bfp8/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-4B-Base, es un transformer denso de la familia Qwen3, preentrenado sobre 36 billones de tokens en 119 idiomas según la model card upstream, con una mezcla de datos de código, STEM, razonamiento, libros, multilingüe y datos sintéticos. La model card de Xylolabs no detalla el proceso de entrenamiento del modelo base más allá de citar la ficha original.

La innovación de esta publicación es la cuantización BFP: las matrices de atención y MLP se almacenan en formato bfloat4_b o bfloat8_b, un esquema de bloque en coma flotante nativo de Tensix, mientras que el resto de tensores permanece en bf16. El repositorio ofrece dos variantes por formato: una en rejilla estándar (cargable con transformers) y otra empaquetada en tiles de Tensix, con valores idénticos salvo el signo del cero. La divergencia media de KL frente a bf16 es de 0,04765 para BFP4 y 0,00126 para BFP8, medida sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 y Wikipedia en coreano). No se documenta RLHF ni DPO, al tratarse de un modelo base.

## Capacidades

- Generación de texto por continuación: el modelo es base, no instruido; completa secuencias a partir de un prefijo.
- Razonamiento y conocimiento general heredados del preentrenamiento de Qwen3-4B-Base.
- Generación de código y matemáticas, según la composición del corpus upstream (no evaluado en esta cuantización).
- Capacidades multilingües del modelo original (119 idiomas), sin evaluación específica publicada para la versión cuantizada.
- Soporte de tool calling / function calling: no disponible en un modelo base sin ajuste.
- Soporte de agentes y razonamiento multi-paso: no disponible sin ajuste por instrucciones.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Inferencia en hardware Tenstorrent: el caso principal; el modelo está empaquetado para cargarse en NPU Tensix mediante ttnn, con scripts de empaquetado y verificación incluidos.
- Investigación en cuantización BFP: permite comparar la degradación de BFP4 frente a BFP8 (KL de 0,04765 frente a 0,00126) sobre un mismo modelo y corpus.
- Evaluación de precisión en aceleradores: útil para medir el impacto del formato de bloque en tareas downstream antes de desplegar modelos mayores.
- Prototipado de pipelines de generación de texto en entornos con memoria limitada: el checkpoint BFP4 ocupa unos 2,8 GB, lo que facilita pruebas en dispositivos con DRAM reducida.
- Fine-tuning posterior sobre la versión en rejilla: al cargarse con transformers en bf16, puede servir de punto de partida para ajustes específicos de dominio.
- Benchmarking de infraestructura: comparar latencia y throughput entre las variantes empaquetada y sin empaquetar en una misma NPU.

## Benchmarks y rendimiento

La información disponible solo incluye la divergencia KL frente a bf16, no resultados en tareas estándar (MMLU, HumanEval, GSM8K).

| Variante | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| BFP4 (`bfp4/`) | 2,822 | 0,04765 |
| BFP4 empaquetado (`bfp4-packed/`) | 3,607 | 0,04765 |
| BFP8 (`bfp8/`) | 4,639 | 0,00126 |
| BFP8 empaquetado (`bfp8-packed/`) | 5,424 | 0,00126 |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint BFP4 empaquetado ocupa 3,607 GB en disco; la carga en memoria para inferencia depende del runtime, pero el tamaño de pesos ronda los 2,8-3,6 GB.
- GPU recomendadas: el modelo está diseñado para NPU Tensix de Tenstorrent; para ejecución en GPU convencional se usaría la carpeta en rejilla con transformers en bf16, requiriendo aproximadamente 9 GB de VRAM (4.411 M de parámetros en bf16).
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090) usando la variante en rejilla.
- Opciones de despliegue: ttnn/tt-metal para Tensix, transformers para la variante en rejilla; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-4B-Base-Tensix-BFP4 | 4.411 M | no disponible | BFP4/BFP8 | Apache 2.0 | Tensix |
| Qwen/Qwen3-4B-Base | 4.411 M | no disponible | bf16 | Apache 2.0 | GPU/CPU |
| Otras cuantizaciones de Qwen3-4B (GPTQ, AWQ) | 4.411 M | no disponible | 4/8 bits enteros | Apache 2.0 | GPU |

No se dispone de datos de rendimiento comparativo en tareas entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde a preguntas ni sigue instrucciones; solo continúa texto.
- La cuantización BFP4 introduce una divergencia de KL de 0,04765 frente a bf16, notablemente mayor que la de BFP8 (0,00126); puede degradar la calidad en tareas sensibles.
- Riesgo de alucinación inherente al modelo base, sin mitigaciones documentadas.
- Idiomas: no se documenta evaluación por idioma de la versión cuantizada; la cobertura multilingüe del original no garantiza calidad tras la cuantización.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y el NOTICE con los cambios.
- Dependencia de hardware: el formato empaquetado requiere tensix-runner 1cd8d64 o posterior; fuera de Tensix debe usarse la carpeta en rejilla.
- Longitud de contexto no especificada en esta ficha; conviene consultar la model card upstream antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- README upstream de Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base/blob/906bfd4b4dc7f14ee4320094d8b41684abff8539/README.md
