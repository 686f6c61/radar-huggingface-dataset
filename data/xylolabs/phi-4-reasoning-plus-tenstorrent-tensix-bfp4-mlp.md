# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP es una versión cuantizada del modelo microsoft/Phi-4-reasoning-plus, adaptada específicamente para su ejecución sobre las NPU Tensix de Tenstorrent. El trabajo lo publica Xylolabs, un tercero independiente, y no Microsoft. El modelo base es un transformer denso de la familia Phi-4 orientado a razonamiento, y esta variante conserva su comportamiento mientras reduce el espacio de pesos mediante cuantización en bloque de coma flotante (block floating point) con formato bfloat4_b en las capas MLP y bfloat8_b en la atención.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni un checkpoint para GPU convencional, sino un artefacto de despliegue para hardware Tenstorrent. Los pesos se almacenan como tiles Tensix empaquetados (tensix_pack.json, quant4.json) y se cargan con la herramienta tensix-runner, o bien se desempaquetan a bf16 para usarlos con Transformers. El repositorio ocupa 11,0 GB en su carpeta empaquetada.

El modelo resuelve el problema de ejecutar un modelo de razonamiento de tamaño medio en aceleradores Tensix con un coste de memoria reducido y una degradación medida frente a bf16 (KL medio de 0,0212 sobre 14.528 posiciones de referencia). No hay datos de benchmarks de calidad publicados en la información disponible, por lo que la evaluación debe apoyarse en la métrica de divergencia indicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-reasoning-plus); pesos empaquetados como tiles Tensix |
| Parámetros totales | no disponible (el recuento del repositorio no está verificado) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | bfloat4_b en MLP, bfloat8_b en atención, bf16 en el resto; block floating point |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); desempaquetable a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base, microsoft/Phi-4-reasoning-plus, es un transformer denso de la familia Phi-4 especializado en razonamiento. Esta variante no reentrena ni ajusta el modelo: aplica cuantización post-entrenamiento en formato block floating point sobre los pesos originales. Concretamente, las capas MLP se cuantizan a bfloat4_b y las capas de atención a bfloat8_b, mientras que el resto de los pesos permanece en bf16. Los pesos resultantes se almacenan como bytes de tile TT-NN, un formato nativo de la pila tt-metal/ttnn de Tenstorrent.

La innovación técnica es el empaquetado en tiles Tensix, que permite cargar los pesos directamente en la NPU sin conversión en tiempo de ejecución. El autor reporta una divergencia media de KL frente a bf16 de 0,0211821047483, calculada sobre 14.528 posiciones de una referencia de 16 secuencias en inglés y coreano. No se detalla en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base Phi-4-reasoning-plus.
- Razonamiento matemático y resolución de problemas, según las capacidades del modelo original.
- Generación de código, conforme al modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para esta variante.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información de esta variante.
- Capacidades multilingües limitadas: la model card declara únicamente inglés como idioma soportado.
- Modo thinking: el modelo base emplea etiquetas think; esta variante no documenta cambios al respecto.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar un modelo de razonamiento de tamaño medio directamente sobre NPU Tensix usando tensix-runner, aprovechando el empaquetado nativo de tiles para evitar conversiones en tiempo de ejecución.
- Inferencia con memoria reducida: la cuantización bfloat4_b en MLP y bfloat8_b en atención disminuye la huella de pesos respecto a bf16, lo que resulta adecuado en entornos Tensix con presupuesto de memoria ajustado.
- Evaluación de cuantización: usar la métrica de KL frente a bf16 (0,0212 sobre 14.528 posiciones) como referencia para decidir si la pérdida de fidelidad es aceptable en una aplicación concreta.
- Investigación en formatos block floating point: servir como artefacto de estudio para comparar bfloat4_b y bfloat8_b en capas MLP y de atención sobre una misma arquitectura.
- Prototipado de pipelines de razonamiento: emplear el modelo desempaquetado a bf16 con Transformers para validar flujos de razonamiento antes de portarlos a la NPU.
- Reproducción de resultados: cargar los pesos empaquetados con tensix-runner (versión e4361257 o posterior) para replicar la divergencia reportada y comparar con otras variantes de cuantización.

## Benchmarks y rendimiento

La información disponible solo incluye la métrica de divergencia frente a bf16, no resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros).

| Métrica | Valor |
|---|---|
| KL medio frente a bf16 | 0,0211821047483 |
| Posiciones evaluadas | 14.528 |
| Referencia | 16 secuencias en inglés y coreano |
| Tamaño de la carpeta empaquetada | 11,04 GB |
| Resultado principal en Blackhole (TT-QuietBox 2) | no disponible |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent; el autor indica que se requiere tensix-runner e4361257 o posterior.
- VRAM estimada para inferencia: no disponible; el repositorio ocupa 11,0 GB en formato empaquetado, pero no debe inferirse el tamaño del modelo ni la VRAM a partir de ese dato.
- GPU recomendadas: no aplica; este artefacto está pensado para NPU Tensix, no para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; el formato de pesos no es directamente cargable en GPU sin desempaquetar a bf16.
- Opciones de despliegue: tensix-runner para ejecución en Tensix; desempaquetado a bf16 con tensix_bfp.packed (tensix-bfp-gptq) para su uso con Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.
- Blackhole (TT-QuietBox 2): sin resultado principal publicado todavía según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Phi-4-reasoning-plus Tensix BFP4) | no disponible | no disponible | Tiles Tensix empaquetados | MIT | Hugging Face, 146 descargas |
| microsoft/Phi-4-reasoning-plus (base) | no disponible en la información | no disponible | safetensors (bf16) | MIT | Hugging Face |
| Otras variantes cuantizadas de Phi-4-reasoning-plus | no disponible | no disponible | GGUF, AWQ, GPTQ (genérico) | según autor | no disponible |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de despliegue para hardware Tenstorrent; no es utilizable directamente en GPU convencionales sin desempaquetar a bf16.
- La cuantización introduce degradación: KL medio de 0,0212 frente a bf16, que puede traducirse en pérdida de calidad en tareas sensibles al razonamiento.
- Idioma: solo inglés declarado; el modelo base puede tener capacidades adicionales, pero no están garantizadas en esta variante.
- Sesgos y riesgo de alucinación: no documentados específicamente para esta variante; se heredan los del modelo base.
- Licencia MIT, lo que permite uso comercial, pero se recomienda revisar el archivo NOTICE por los cambios registrados respecto al original.
- Requiere una versión concreta de tensix-runner (e4361257 o posterior); versiones anteriores pueden no cargar los pesos correctamente.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- No hay resultados de benchmarks de calidad publicados; la evaluación se limita a la métrica de divergencia.
- Sin resultado principal en Blackhole (TT-QuietBox 2) según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
