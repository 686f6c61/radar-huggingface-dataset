# Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-plus-Tensix-BFP4-MLP es una cuantizacion del modelo microsoft/Phi-4-reasoning-plus realizada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent. El modelo base es un transformer denso de 14.659.507.200 parametros (aproximadamente 14,7 mil millones) especializado en razonamiento, y esta version preserva la arquitectura original mientras reduce el peso de los pesos mediante formatos de coma flotante en bloque (block floating point) propios del hardware Tensix.

La relevancia de esta ficha radica en que no se trata de una cuantizacion generica para GPU, sino de un artefacto pensado para el ecosistema tt-metal/ttnn de Tenstorrent. El autor aplica bfloat4_b a las capas MLP y bfloat8_b a la atencion, dejando el resto en bf16, con un tamano empaquetado de 11,03 GB y una divergencia media KL de 0,0211821047483 respecto a BF16 sobre 14.528 posiciones de una referencia en ingles y coreano.

El modelo hereda las capacidades de razonamiento del Phi-4-reasoning-plus original, incluido el modo de pensamiento con etiquetas think, y se distribuye bajo licencia MIT. Esta pensado para desarrolladores que despliegan inferencia sobre aceleradores Tenstorrent y necesitan un modelo de razonamiento de ~14B con pesos ya adaptados al formato de tiles del hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la de microsoft/Phi-4-reasoning-plus) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLP en bfloat4_b; atencion en bfloat8_b; resto en bf16; carpetas bfp4/ y bfp4-packed/ |
| Idiomas soportados | Ingles (etiqueta de idioma del repo); la evaluacion KL usa referencia en ingles y coreano |
| Licencia | MIT |
| Formato de pesos | safetensors (carpeta bfp4/), tiles Tensix empaquetados (carpeta bfp4-packed/) |
| Tamano empaquetado | 11,03 GB (bfp4/), 11,04 GB (bfp4-packed/) |
| Tamano del repo | 39,3 GB |
| Divergencia KL media a BF16 | 0,0211821047483 (14.528 posiciones) |
| Libreria | transformers |
| Hardware objetivo | NPU Tenstorrent Tensix (tt-metal, ttnn) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del transformer denso Phi-4-reasoning-plus de Microsoft, que incorpora un modo de razonamiento explicito: el modelo genera un bloque de pensamiento delimitado por etiquetas think antes de emitir la respuesta final. Xylolabs no reentrena el modelo; aplica un esquema de cuantizacion en coma flotante en bloque (block floating point) con granularidad por matriz, asignando bfloat4_b a las proyecciones MLP y bfloat8_b a las proyecciones de atencion, manteniendo el resto de tensores en bf16.

La innovacion tecnica esta en el formato y el flujo de empaquetado para Tensix. La carpeta bfp4/ contiene los pesos en safetensors con un mapa de cuantizacion (quant4.json) que indica el formato de cada matriz, y la carpeta bfp4-packed/ almacena los mismos valores como bytes de tile Tensix, cargables con tensix-runner 1cd8d64 o posterior. El autor verifica la equivalencia tensor a tensor entre ambas carpetas, con la unica diferencia del signo del cero (-0.0 se carga como +0.0). El repo incluye scripts pack_tensix.py y verify_grid.py (de tensix-bfp-gptq v0.1.0, bajo Apache 2.0) para empaquetar y verificar los pesos en dispositivo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con bloque de pensamiento previo a la respuesta (etiquetas think).
- Razonamiento matematico y resolucion de problemas, heredado del modelo base Phi-4-reasoning-plus.
- Generacion de codigo, segun las capacidades del modelo original de Microsoft.
- Conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Capacidades multilingues limitadas: el repo declara ingles como idioma; la referencia de evaluacion KL incluye coreano, pero no se documenta soporte multilingue amplio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta version cuantizada.
- Capacidades de agente y multi-step reasoning: no documentadas especificamente para esta cuantizacion.
- Modo de muestreo recomendado por el autor: temperature 0.8, top_k 50, top_p 0.95, max_new_tokens 4096.

## Casos de uso

- Razonamiento asistido en entornos Tenstorrent: despliegue del modelo sobre NPU Tensix para tareas de razonamiento y matematicas, aprovechando los pesos ya empaquetados en bfp4-packed/ y el runner tensix-runner.
- Generacion de codigo en pipelines internos: el modelo puede producir y explicar codigo, integrándose en flujos de revision o generacion de parches siempre que el hardware objetivo sea Tensix o se use la carpeta bfp4/ en transformers.
- Analisis y resolucion de problemas tecnicos: uso del bloque de pensamiento para descomponer problemas de ingenieria y documentar el razonamiento antes de la respuesta.
- Prototipado de agentes de razonamiento: la ventana de generacion de hasta 4096 tokens nuevos permite cadenas de pensamiento largas, adecuadas para tareas de planificacion.
- Evaluacion comparativa de cuantizaciones: la metrica KL publicada (0,0211821047483) permite medir el impacto de bfloat4_b/bfloat8_b frente a BF16 en cargas reales.
- Investigacion en formatos de coma flotante en bloque: el repo sirve como referencia reproducible para estudiar el empaquetado de tiles Tensix y la verificacion tensor a tensor.
- Despliegue en ingles para asistencia tecnica: conversaciones multi-turno en ingles con contexto gestionado por la plantilla de chat del modelo base.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media a BF16 | 0,0211821047483 |
| Posiciones evaluadas | 14.528 |
| Referencia de evaluacion | 16 secuencias en ingles y coreano |
| Tamano empaquetado bfp4/ | 11,03 GB |
| Tamano empaquetado bfp4-packed/ | 11,04 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor remite a BENCHMARKS.md del repositorio para la comparacion completa con variantes rivales, pero esos datos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el modelo esta pensado para NPU Tensix de Tenstorrent. En GPU, la carpeta bfp4/ se carga con transformers en bfloat16 y requiere memoria equivalente a un modelo de ~14,7B en bf16 (del orden de 29-30 GB), aunque los pesos en disco ocupen 11,03 GB.
- GPU recomendadas para la ruta transformers: A100 40 GB, H100, o GPUs consumer de 24 GB solo con cuantizacion adicional no incluida en este repo.
- Cabe en consumer GPU: no de forma directa con la carpeta bfp4/ en bf16; se requiere hardware Tensix o cuantizacion adicional.
- Opciones de despliegue: tensix-runner 1cd8d64 o posterior para bfp4-packed/; transformers con device_map="auto" para bfp4/; ttnn para cargar matrices individuales en dispositivo Tensix.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Scripts incluidos: pack_tensix.py y verify_grid.py para empaquetado y verificacion en dispositivo (soporte de --device para round-trip).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP | 14,66B | No disponible | bfloat4_b / bfloat8_b / bf16 | MIT | Hugging Face |
| microsoft/Phi-4-reasoning-plus | 14,66B | No disponible en la informacion | bf16 original | MIT | Hugging Face |
| Otras cuantizaciones de Phi-4-reasoning-plus (GGUF, AWQ, GPTQ) | 14,66B | No disponible | Varias | MIT (heredada) | No disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia medible frente a BF16 (KL media de 0,0211821047483); no es una copia exacta del modelo original.
- El formato esta disenado para NPU Tensix; en GPU la ruta transformers carga los pesos en bf16 y pierde la ventaja de tamano del formato bfloat4_b.
- El repo declara unicamente ingles como idioma soportado; el uso en castellano u otros idiomas no esta validado.
- No se documentan sesgos especificos de esta cuantizacion; se heredan los del modelo base Phi-4-reasoning-plus.
- Riesgo de alucinacion inherente a los modelos de razonamiento; el bloque de pensamiento no garantiza correccion factual.
- La licencia MIT permite uso comercial, pero se recomienda revisar NOTICE y LICENSE del repo, asi como la licencia del modelo base.
- El modelo base puede requerir ajuste de plantilla de chat y parametros de muestreo; el autor recomienda temperature 0.8, top_k 50 y top_p 0.95.
- La carpeta bfp4-packed/ requiere tensix-runner 1cd8d64 o posterior; versiones anteriores pueden no cargar los tiles correctamente.
- No hay informacion publica sobre latencia, throughput ni estabilidad en produccion de esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Codigo tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- tensix-runner (commit 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
- Licencia del repo: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix/blob/main/LICENSE
