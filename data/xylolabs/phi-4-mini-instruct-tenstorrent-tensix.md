# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix

## Resumen
Phi-4-mini-instruct-Tenstorrent-Tensix es una versión cuantizada del modelo microsoft/Phi-4-mini-instruct, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (arquitectura NPU). El trabajo lo publica Xylolabs bajo licencia MIT, y su propósito no es otro que permitir desplegar el Phi-4-mini original en hardware Tenstorrent con un formato de pesos nativo de la NPU, en lugar de los formatos habituales para GPU.

La cuantización emplea block floating point (BFP) con precisión bfloat4_b en las capas MLP y bfloat8_b en la atención, manteniendo el resto de parámetros en bf16. Los pesos se almacenan como tiles Tensix (TT-NN), lo que reduce el tamaño del repositorio a 4,7 GB y evita conversiones en tiempo de carga. Según la model card, la divergencia media en KL respecto a la referencia bf16 es de 0,0503 sobre 16.312 posiciones de un conjunto de referencia en inglés y coreano.

Es relevante ahora porque el ecosistema de NPUs de Tenstorrent (TT-Metalium, TT-NN) está ganando tracción en despliegue de inferencia de bajo consumo, y este tipo de conversiones específicas de hardware son las que habilitan su uso práctico. No se trata de un modelo nuevo: hereda arquitectura, tamaño y capacidades de Phi-4-mini, pero con un pipeline de pesos distinto y dependiente de `tensix-runner`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Phi-4-mini-instruct; detalles completos no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible en la informacion proporcionada (corresponde al Phi-4-mini original, ~3.8B segun el modelo base, no confirmado en esta ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Block floating point: bfloat4_b en MLP, bfloat8_b en atencion, resto bf16; empaquetado en tiles Tensix |
| Idiomas soportados | Ingles (segun la model card); el conjunto de evaluacion KL incluye ingles y coreano |
| Licencia | MIT (pesos); adaptador bajo Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`) en `bfp4-packed/`; no safetensors estandar, aunque los tags incluyen safetensors |

## Arquitectura y entrenamiento
La arquitectura subyacente es la del Phi-4-mini-instruct de Microsoft, un transformer decoder-only optimizado para instrucciones. Esta publicación no entrena un modelo nuevo: aplica cuantización post-entrenamiento con block floating point (BFP) y empaquetado en tiles Tensix mediante la herramienta `tensix-bfp-gptq` de Xylolabs. Las capas MLP se cuantizan a bfloat4_b y las de atención a bfloat8_b, mientras que el resto de pesos permanece en bf16.

La innovación técnica principal es el formato de almacenamiento: los pesos se guardan directamente como bytes de tiles TT-NN, de modo que el runtime `tensix-runner` los carga sin conversión intermedia. Los valores empaquetados son idénticos a la rejilla desempaquetada salvo por el signo del cero (-0.0 se carga como +0.0). No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO, ya que esos datos pertenecen al modelo base original.

## Capacidades
- Generación de texto e instrucciones en inglés, heredadas del Phi-4-mini-instruct.
- Razonamiento y matemáticas de nivel pequeño-medio, según las capacidades del modelo base.
- Generación de código (capacidad heredada del base; no verificada específicamente en esta conversión).
- No se documenta soporte explícito de tool calling ni function calling en la información proporcionada.
- No se documenta soporte de agentes ni multi-step reasoning en esta conversión.
- Capacidades multilingües limitadas: la model card declara únicamente inglés.
- No incluye visión, audio ni modo thinking según la información disponible.

## Casos de uso
- Inferencia en hardware Tenstorrent: desplegar Phi-4-mini sobre NPUs Tensix usando `tensix-runner`, aprovechando el formato de tiles nativo para evitar conversiones y reducir el consumo energético frente a GPU.
- Prototipado en TT-QuietBox 2: evaluar cargas de generación de texto en un entorno Blackhole, aunque la model card indica que aún no hay resultados destacados en esa plataforma.
- Servicios de generación de texto en inglés de baja latencia: el tamaño de 4,7 GB y la cuantización BFP permiten cargar el modelo en memoria de NPU con un coste reducido, adecuado para asistentes conversacionales simples.
- Investigación en cuantización: usar el par `bfp4-packed` y la herramienta `tensix-bfp-gptq` como referencia para estudiar el impacto de block floating point en la calidad (KL de 0,0503 frente a bf16).
- Pipeline de evaluación de hardware: comparar el rendimiento de Phi-4-mini cuantizado en Tensix frente a versiones GGUF o bf16 en GPU, usando el runner como banco de pruebas.
- Despliegue en entornos con restricciones de memoria: al ocupar 4,7 GB empaquetados, encaja en dispositivos con memoria limitada donde un checkpoint bf16 completo no cabría.
- Fine-tuning ligero o destilación: desempaquetar a bf16 con `tensix_bfp.packed` para reutilizar los pesos en Transformers 5.23.0 como punto de partida.

## Benchmarks y rendimiento
La model card proporciona una única métrica de calidad: la divergencia KL media frente a la referencia bf16.

| Metrica | Valor |
|---|---|
| Mean KL a BF16 (16.312 posiciones, referencia EN/KO) | 0,0502733368136 |
| Tamano empaquetado | 4,689 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card remite a `BENCHMARKS.md` para comparativas completas, pero no se incluyen en los datos proporcionados.

## Requisitos de hardware
- NPU Tenstorrent Tensix (arquitectura objetivo); requiere `tensix-runner` versión e4361257 o posterior.
- Plataforma Blackhole (TT-QuietBox 2) mencionada, pero sin resultados destacados publicados aún.
- VRAM estimada: no aplica en el sentido tradicional de GPU; el modelo reside en memoria de la NPU Tensix. El tamaño empaquetado es de 4,7 GB.
- GPU recomendadas: no aplica para este formato; para ejecución en GPU habría que desempaquetar a bf16 y usar el modelo base.
- ¿Cabe en GPU de consumo? El formato Tensix no es directamente ejecutable en GPU; la versión bf16 desempaquetada podría caber en GPUs con al menos 8 GB, pero no es el propósito de esta publicación.
- Opciones de despliegue: `tensix-runner` (nativo); desempaquetado a bf16 para Transformers 5.23.0 mediante `tensix_bfp.packed`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-Tenstorrent-Tensix (este) | Heredado de Phi-4-mini (no confirmado) | No disponible | Tiles Tensix BFP4/BFP8 | MIT | NPU Tenstorrent |
| microsoft/Phi-4-mini-instruct | ~3.8B (no confirmado en esta ficha) | No disponible | Safetensors bf16 | MIT | GPU/CPU |
| Versiones GGUF de Phi-4-mini (comunidad) | ~3.8B | No disponible | GGUF (Q4, Q8, etc.) | MIT | CPU/GPU consumer |
| Otros modelos pequeños cuantizados para NPU | Variable | Variable | Especifico de hardware | Variable | NPU especifica |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias
- La cuantización BFP4/BFP8 introduce degradación medible: KL de 0,0503 frente a bf16, lo que puede afectar a tareas sensibles a la precisión.
- Idioma limitado al inglés según la model card; el conjunto de evaluación incluye coreano, pero no se declara soporte multilingüe.
- Dependencia fuerte del runtime `tensix-runner` (versión e4361257 o posterior); no es portable a otros backends sin desempaquetar.
- El formato de pesos no es estándar (tiles Tensix); requiere herramientas específicas para su uso fuera de Tenstorrent.
- No hay resultados de benchmarks estándar publicados en la información disponible, lo que dificulta la comparación objetiva.
- La model card advierte que aún no hay resultados destacados en Blackhole (TT-QuietBox 2).
- Riesgo de alucinación heredado del modelo base; no se documentan mitigaciones específicas.
- Sesgos conocidos: no documentados en la información proporcionada; se heredan los del Phi-4-mini original.
- Licencia MIT para pesos y Apache 2.0 para el adaptador, lo que permite uso comercial, pero conviene revisar `NOTICE` para los cambios documentados.

## Enlaces
- [Hugging Face: Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix](https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix)
- [Modelo base: microsoft/Phi-4-mini-instruct](https://huggingface.co/microsoft/Phi-4-mini-instruct)
- [Repositorio tensix-runner](https://github.com/XylolabsInc/tensix-runner)
- [Repositorio tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [BENCHMARKS.md del repositorio](https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md)
