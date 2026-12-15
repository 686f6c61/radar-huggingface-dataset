# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix es un paquete de pesos cuantizados y empaquetados en tiles de Tenstorrent Tensix del modelo multimodal zai-org/GLM-4.6V-Flash, publicado por Xylolabs. No es un modelo nuevo: es una conversión del decodificador de texto y la cabeza LM del GLM-4.6V-Flash original a formatos de punto flotante de bloque (bfloat4_b y bfloat8_b) propios del hardware Tensix, con los pesos organizados en tiles para su ejecución mediante tensix-runner. El codificador de visión se omite en este paquete.

El interés práctico del repositorio es que permite ejecutar un modelo de la familia GLM-4V sobre aceleradores Tenstorrent (en concreto Blackhole p300c) sin depender de GPU NVIDIA, con un tamaño de repo de 9,4 GB y una degradación de calidad medida (KL medio de 0,02167 y 92,8 % de top-1 frente al modelo original en 16.256 posiciones de inglés y coreano). La licencia es MIT, heredada del modelo base.

Al tratarse de una cuantización de terceros, la información disponible se centra en el proceso de empaquetado y en los benchmarks de inferencia en hardware Tenstorrent; los detalles de arquitectura y entrenamiento del GLM-4.6V-Flash original no se reproducen en la model card y se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto tipo transformer con codificador de visión en el modelo base (el codificador de visión se omite en este paquete); pesos empaquetados en tiles Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block-floating-point: bfloat4_b (atención y MLP down en capas 3 en adelante; bfloat8_b en capas 0-2), bfloat8_b (MLP gate/up), bf16 para el resto |
| Idiomas soportados | zh, en (la evaluación de KL incluye inglés y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles Tensix (carpeta `bfp4-mix-packed/`), desempaquetables a bf16 para Transformers |

## Arquitectura y entrenamiento

El repositorio contiene únicamente los pesos del decodificador de texto y la cabeza LM del modelo base zai-org/GLM-4.6V-Flash, transformados a un esquema de cuantización de punto flotante de bloque (block-floating-point) y empaquetados en tiles compatibles con el stack tt-metal/ttnn de Tenstorrent. La mezcla de precisión asigna bfloat4_b a las proyecciones de atención y a la proyección down del MLP (salvo en las capas 0-2, que usan bfloat8_b), bfloat8_b a las proyecciones gate y up del MLP, y mantiene bf16 en el resto de tensores.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO, ya que la model card de esta conversión no los detalla. La innovación técnica destacable de este paquete es el formato de cuantización bfp4-mix con empaquetado en tiles, que reduce el peso a 9,430 GB y permite inferencia en un único chip Blackhole p300c con 50 W de consumo medido, a costa de una pérdida de calidad cuantificada mediante KL y top-1 frente al modelo original.

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text en el modelo base (el codificador de visión no está incluido en este paquete, por lo que la ruta de visión no es ejecutable con estos pesos).
- Razonamiento y generación de código: capacidades heredadas del modelo base GLM-4.6V-Flash, no verificadas en esta conversión.
- Soporte multilingüe en chino e inglés, con evaluación adicional en coreano.
- Ejecución en hardware Tenstorrent Tensix (Blackhole p300c) mediante tensix-runner.
- Desempaquetado a bf16 para su uso con Transformers mediante la herramienta tensix_bfp.packed unpack.
- Paridad greedy 32/32 verificada en la ruta de texto sobre Blackhole p300c.

## Casos de uso

- Inferencia de texto en aceleradores Tenstorrent: desplegar un modelo de la familia GLM-4V en un TT-QuietBox 2 o en un chip Blackhole p300c sin GPU NVIDIA, usando tensix-runner con la carpeta bfp4-mix-packed.
- Evaluación de cuantización bfp4-mix: reproducir los experimentos de KL y top-1 frente al modelo original para validar la pérdida de calidad del esquema block-floating-point antes de adoptarlo en producción.
- Investigación en hardware alternativo: estudiar el rendimiento de modelos multimodales de gran tamaño en arquitecturas Tensix, con métricas de pp512 (3.934 tok/s) y tg128 (11,57 tok/s a d0, 11,58 tok/s a d4096).
- Prototipado de asistentes de texto en inglés y chino: el paquete conserva la ruta de texto del modelo base con paridad greedy verificada, adecuado para pruebas de generación conversacional en entornos de laboratorio.
- Benchmarking energético: medir consumo y energía por token (50 W y 3,931 J/tok en Blackhole p300c) para comparar eficiencia frente a GPU.
- Base para conversiones adicionales: servir como referencia de empaquetado Tensix para otros modelos GLM-4V o para reempaquetar variantes con distintas mezclas de precisión.

## Benchmarks y rendimiento

Calidad de la cuantización frente al modelo original (KL sobre 16.256 posiciones de inglés y coreano: WikiText-2 y Wikipedia en coreano):

| Carpeta | Precisión | Tamaño (GB) | KL medio | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-mix-packed/` | bfloat4_b / bfloat8_b / bf16 en tiles Tensix | 9,430 | 0,02167 | 92,8 |

Rendimiento en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación eager, ttnn 0.83.0, paridad greedy 32/32, ruta de texto):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-mix-packed/` | 1 | 3.934 | 11,57 | 11,58 | 50,0 | 3,931 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2). El paquete está empaquetado en tiles Tensix y no está pensado para GPU convencional.
- Tamaño en disco: 9,4 GB para la carpeta bfp4-mix-packed.
- VRAM/memoria: no disponible para GPU; en Blackhole p300c se ejecuta en un único chip con 50 W de consumo medido.
- Despliegue: tensix-runner (commit fc5416c o posterior) con ttnn 0.83.0; para Transformers es necesario desempaquetar a bf16 con tensix_bfp.packed unpack (tensix-bfp-gptq).
- Throughput medido: 3.934 tok/s en prefill (pp512) y 11,57-11,58 tok/s en generación (tg128) en un chip.
- No cabe en GPU de consumo en su formato nativo Tensix; el desempaquetado a bf16 requeriría hardware y memoria no especificados en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix | no disponible | no disponible | Tensix tiles (bfp4-mix) | MIT | Hugging Face, 113 descargas |
| zai-org/GLM-4.6V-Flash (modelo base) | no disponible | no disponible | safetensors | MIT | Hugging Face |
| Otras cuantizaciones de GLM-4.6V-Flash | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a otras cuantizaciones o modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El codificador de visión se omite: estos pesos solo cubren el decodificador de texto y la cabeza LM, por lo que no se puede ejecutar la tarea image-text-to-text completa con este paquete.
- La cuantización bfp4-mix introduce pérdida de calidad medible (KL medio 0,02167, top-1 92,8 %), que puede afectar a tareas sensibles a la precisión.
- Requiere hardware Tenstorrent Tensix y el stack ttnn/tensix-runner; no es directamente utilizable en GPU sin desempaquetar a bf16.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.
- Riesgo de alucinación y sesgos heredados del modelo base GLM-4.6V-Flash, no evaluados en esta conversión.
- Idiomas soportados limitados a chino e inglés según la model card; la evaluación de KL incluye coreano pero no se declara soporte oficial.
- Licencia MIT heredada del modelo base; las modificaciones se documentan en NOTICE. Verificar los términos del modelo base antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: ./BENCHMARKS.md (en el repositorio)
