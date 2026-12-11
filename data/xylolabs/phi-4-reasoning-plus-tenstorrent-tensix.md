# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix es una cuantizacion del modelo microsoft/Phi-4-reasoning-plus realizada por Xylolabs, optimizada especificamente para su ejecucion sobre las NPU Tensix de Tenstorrent. El modelo conserva la arquitectura transformer densa y las capacidades de razonamiento del Phi-4-reasoning-plus original, pero sus pesos han sido convertidos a formatos de bloque de coma flotante (block floating point, BFP) compatibles con el stack tt-metal/ttnn de Tenstorrent. Esta pensado para desarrolladores que despliegan inferencia en hardware Tenstorrent en lugar de GPU convencionales.

La distribucion incluye dos carpetas con los mismos valores: `bfp4/` (pesos en formato de rejilla, cargables con transformers y ttnn) y `bfp4-packed/` (los mismos pesos empaquetados como tiles Tensix, cargables con tensix-runner). La cuantizacion aplica bfloat4_b a las capas MLP, bfloat8_b a la atencion y mantiene el resto en bf16, reduciendo el tamano empaquetado a unos 11,03 GB frente a los 39,3 GB del repositorio completo.

Es relevante porque demuestra un flujo de cuantizacion post-entrenamiento especifico para aceleradores alternativos a GPU, con metricas de divergencia (KL medio de 0,0212 frente a BF16 sobre 14.528 posiciones) que permiten evaluar la perdida de calidad. El modelo base es de Microsoft, la licencia es MIT y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de microsoft/Phi-4-reasoning-plus) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4: MLP en bfloat4_b, atencion en bfloat8_b, resto bf16; carpeta empaquetada con tiles Tensix |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors; tiles Tensix en la carpeta `bfp4-packed/` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Phi-4-reasoning-plus de Microsoft, un transformer denso especializado en razonamiento con etiquetas think que generan un bloque de pensamiento antes de la respuesta final. Xylolabs no ha reentrenado el modelo: aplica un proceso de cuantizacion post-entrenamiento (GPTQ sobre formatos BFP) para adaptar los pesos al hardware Tensix. La asignacion de precision es selectiva: las capas MLP usan bfloat4_b, las capas de atencion bfloat8_b y el resto de componentes permanecen en bf16, un esquema mixto que busca preservar la calidad de la atencion mientras reduce el coste de las proyecciones MLP.

La model card reporta un KL medio de 0,0211821047483 frente a BF16, calculado sobre 14.528 posiciones de una referencia bilingue ingles/coreano de 16 secuencias. El tamano empaquetado de la carpeta `bfp4/` es de 11,03 GB y el de `bfp4-packed/` de 11,04 GB. La carpeta empaquetada contiene exactamente los mismos valores que la de rejilla (verificado tensor a tensor, salvo el signo del cero), por lo que las metricas de precision de `bfp4/` son aplicables a ambas. No se detallan en la informacion disponible los datos de entrenamiento originales del modelo base ni el numero de tokens.

## Capacidades

- Generacion de texto con razonamiento explicito: el modelo escribe un bloque de pensamiento (etiquetas think) antes de la respuesta final.
- Razonamiento multi-paso y resolucion de problemas, heredado del Phi-4-reasoning-plus.
- Generacion de codigo y matematicas (capacidades propias de la familia Phi-4, no verificadas en esta ficha).
- Inferencia sobre NPU Tensix mediante ttnn (formato de rejilla) o tensix-runner (formato empaquetado).
- Carga estandar con transformers en bfloat16 para validacion o despliegue en GPU.
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones con roles.
- Capacidades multilingues: limitadas al ingles segun el campo `language` del repositorio.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Permite ejecutar un modelo de razonamiento sobre NPU Tensix usando ttnn, cargando los pesos de `bfp4/` o `bfp4-packed/` segun el stack disponible.
- Validacion de calidad de cuantizacion: investigadores pueden reproducir el calculo de KL frente a BF16 usando los scripts `pack_tensix.py` y `verify_grid.py` para auditar la perdida de precision del esquema BFP4 mixto.
- Prototipado de razonamiento en entornos con aceleradores no GPU: util cuando el presupuesto de hardware se orienta a Tenstorrent y se necesita un modelo con modo de pensamiento explicito.
- Benchmarking de stacks alternativos: sirve como referencia para comparar el rendimiento de tt-metal/ttnn frente a vLLM o llama.cpp en tareas de razonamiento.
- Investigacion sobre formatos block floating point: el repositorio documenta la conversion a bfloat4_b y bfloat8_b, util para estudiar el impacto de estos formatos en la calidad del modelo.
- Evaluacion de inferencia con contexto de razonamiento: al generar bloques de pensamiento largos (hasta 4096 tokens nuevos en el ejemplo de la model card), permite medir latencia y throughput en Tensix para cargas de razonamiento extendido.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 | 0,0211821047483 |
| Posiciones evaluadas | 14.528 |
| Referencia | 16 secuencias en ingles/coreano |
| Tamano empaquetado (`bfp4/`) | 11,03 GB |
| Tamano empaquetado (`bfp4-packed/`) | 11,04 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, con el stack tt-metal/ttnn y tensix-runner 1cd8d64 o posterior para la carpeta empaquetada.
- VRAM estimada en GPU: no disponible; el modelo esta pensado para Tensix, aunque puede cargarse en bfloat16 con transformers y `device_map="auto"`.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; el repositorio completo ocupa 39,3 GB y la cuantizacion empaquetada 11,03 GB, pero no se especifica el requisito de memoria en GPU.
- Opciones de despliegue: ttnn (formato de rejilla), tensix-runner (formato empaquetado), transformers en bfloat16 para validacion. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Phi-4-reasoning-plus-Tenstorrent-Tensix | no disponible | no disponible | safetensors BFP4/BFP8/BF16 | MIT | Tensix (Tenstorrent) |
| microsoft/Phi-4-reasoning-plus | no disponible | no disponible | safetensors BF16 | MIT | GPU |
| Otras cuantizaciones de Phi-4-reasoning-plus | no disponible | no disponible | GGUF, AWQ, etc. | MIT | GPU/CPU |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el campo `language` del repositorio declara unicamente `en`; el rendimiento en castellano no esta garantizado.
- Perdida de precision por cuantizacion: el KL medio de 0,0212 frente a BF16 indica divergencia respecto al modelo original; en tareas sensibles puede degradarse la calidad.
- Dependencia de hardware: el formato empaquetado solo carga con tensix-runner 1cd8d64 o posterior y el formato de rejilla requiere ttnn; no es portable a otros aceleradores sin conversion.
- Riesgo de alucinacion: inherente a los modelos de razonamiento generativo; el bloque de pensamiento no garantiza correccion factual.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base de Microsoft.
- Licencia MIT: permite uso comercial, pero se recomienda revisar `NOTICE` por los cambios registrados respecto al modelo original.
- Fecha de creacion del repositorio (2026-11-13) y actualizaciones recientes; verificar compatibilidad con la version del stack Tenstorrent antes de desplegar en produccion.
- No se documentan requisitos de contexto ni limites de longitud de secuencia en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Codigo de cuantizacion (tensix-bfp-gptq v0.1.0): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Comparativa completa: BENCHMARKS.md (en el repositorio de Hugging Face)
