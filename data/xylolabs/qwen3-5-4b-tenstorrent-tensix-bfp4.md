# Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4

## Resumen
Estas son las ponderaciones del modelo Qwen3.5-4B de Qwen, cuantizadas por Xylolabs para su ejecución en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una conversión de formato: los pesos originales en bf16 se han cuantizado en block floating point (BFP4 y BFP8) y se han empaquetado como tiles nativos de TT-NN, de modo que se cargan directamente en el hardware sin conversiones intermedias.

El repositorio contiene dos variantes de precisión en carpetas separadas: BFP4 (5,474 GB empaquetados, KL media de 0,04447 frente a BF16) y BFP8 (7,258 GB, KL media de 0,00084). La variante BFP4 reduce el peso a menos de la mitad del checkpoint original, mientras que BFP8 prioriza fidelidad numérica con una degradación prácticamente despreciable. Ambas se ejecutan con la herramienta tensix-runner y pueden desempaquetarse a bf16 para usarse en Transformers.

La relevancia de esta ficha es práctica: permite desplegar un modelo multimodal de 4B parámetros en aceleradores Tenstorrent con un consumo medido de 51,6 W en decodificación, lo que lo sitúa en un nicho de eficiencia energética difícil de igualar con GPU convencionales. El modelo base Qwen3.5-4B pertenece a la familia Qwen3.5, orientada a agentes multimodales nativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atención, DeltaNet y MLP (modelo base Qwen3.5-4B); cuantización block floating point para Tensix |
| Parametros totales | 4B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención, DeltaNet y MLP), BFP8 (bfloat8_b en las mismas capas); resto en bf16/float32 |
| Idiomas soportados | no disponible (los benchmarks de KL cubren inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`tensix_pack.json`, `quant4.json`); desempaquetables a bf16 |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-4B es un transformer multimodal (pipeline image-text-to-text) que combina capas de atención estándar con capas DeltaNet, un mecanismo de atención lineal recurrente que reduce el coste computacional en secuencias largas. Xylolabs no entrena ni afina el modelo: aplica cuantización post-entrenamiento en formato block floating point, agrupando valores en bloques con un exponente compartido y manteniendo la mantisa en 4 u 8 bits. Las capas de atención, DeltaNet y MLP se cuantizan; el resto de tensores permanece en bf16 o float32.

Los pesos se almacenan como bytes de tile TT-NN, lo que elimina el coste de reformateo en tiempo de carga. Según la model card, los valores empaquetados son idénticos a la rejilla desempaquetada salvo por el signo del cero (-0.0 se carga como +0.0). La evaluación de fidelidad usa la divergencia KL sobre 16.312 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF/DPO, ya que corresponden al modelo base y no a esta conversión.

## Capacidades
- Generación de texto y razonamiento en el modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la torre de visión no se ejecuta todavía en el dispositivo Tensix; en hardware solo se admiten prompts de texto.
- Capas DeltaNet para atención lineal, orientadas a contextos largos con menor coste.
- Ejecución en NPU Tenstorrent Wormhole y Blackhole mediante tensix-runner.
- Desempaquetado a bf16 para su uso con Transformers en GPU/CPU convencionales.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, audio ni modo thinking.

## Casos de uso
- Inferencia de bajo consumo en el borde: desplegar el modelo en una TT-QuietBox 2 o en una placa p300c con un solo chip Blackhole, donde la decodificación consume 51,6 W medidos, adecuado para entornos con restricciones energéticas o de refrigeración.
- Servicio de chat de texto en NPU: usar tensix-runner con la carpeta BFP8 para atender consultas conversacionales con una latencia de primer token de 116,5 ms sobre un prompt de 512 tokens.
- Prototipado de pipelines multimodales en hardware Tenstorrent: validar la lógica de texto en el dispositivo y completar la parte de visión en GPU tras desempaquetar los pesos a bf16.
- Investigación en cuantización: comparar el impacto de BFP4 frente a BFP8 mediante la KL media publicada (0,04447 frente a 0,00084) y el tamaño de carpeta (5,474 GB frente a 7,258 GB).
- Evaluación de aceleradores alternativos: medir prefill (4.393 tok/s en pp512) y decodificación (30,6 tok/s en tg128, 29,0 tok/s a profundidad 4096) para comparar con GPU de gama similar.
- Despliegue en producción con Transformers: desempaquetar la carpeta BFP4 a un checkpoint bf16 y servirlo con las herramientas habituales del ecosistema Hugging Face cuando no se disponga de hardware Tensix.
- Docencia y demostraciones: ejecutar un modelo de 4B en un único chip con un comando de tensix-runner, sin necesidad de configurar stacks de inferencia complejos.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip de una placa p300c, batch 1, decodificación sin MTP, clocks de stock, media de 3 ejecuciones con tensix-runner `70287df` sobre TT-NN 0.83.0:

| Metrica | BFP8 |
|---|---:|
| Prefill pp512 (tok/s) | 4.393 |
| Primer token, prompt de 512 tokens (ms) | 116,5 |
| Decode tg128 (tok/s) | 30,6 |
| Decode a profundidad 4096 (tok/s) | 29,0 |
| Potencia en decodificación (W) | 51,6 |

Fidelidad frente a BF16 (KL media sobre 16.312 posiciones de inglés y coreano):

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| BFP4 (`bfp4-packed/`) | 5,474 | 0,04447 |
| BFP8 (`bfp8-packed/`) | 7,258 | 0,00084 |

En el dispositivo, 32 tokens greedy coinciden con transformers sobre los mismos pesos, y las capas 0, 16 y 31 presentan un PCC de al menos 0,99998. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole (probado en un chip Blackhole de placa p300c y en TT-QuietBox 2).
- Almacenamiento: 5,474 GB para BFP4 y 7,258 GB para BFP8 (tamaños de carpeta empaquetada); el repositorio completo ocupa 9,3 GB.
- VRAM: no aplica en el dispositivo Tensix; para uso en GPU tras desempaquetar a bf16, el checkpoint ronda los 8 GB en bf16 (estimación a partir de 4B parámetros, no verificada).
- GPU consumer: no se documenta soporte nativo; el desempaquetado a bf16 permitiría ejecución en GPUs con al menos 8-10 GB de memoria, pero no hay datos de rendimiento publicados para ese escenario.
- Software: tensix-runner `e4361257` o posterior; TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0 para las cifras de rendimiento.
- Despliegue: tensix-runner para NPU; tensix-bfp-gptq (`tensix_bfp.packed`) para desempaquetar a bf16 y usar con Transformers.
- Latencia y throughput: 116,5 ms hasta el primer token con prompt de 512 tokens; 30,6 tok/s en decodificación a batch 1; 4.393 tok/s en prefill pp512; 51,6 W de consumo en decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-4B-Tenstorrent-Tensix BFP4/BFP8 | 4B | no disponible | NPU Tensix (Wormhole, Blackhole) | Apache 2.0 | Cuantización BFP con KL medida; 51,6 W en decode |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | GPU/CPU convencionales | Apache 2.0 | Pesos bf16 originales; sin pérdida por cuantización |
| Cuantizaciones GGUF Q4_K_M del mismo base | 4B | no disponible | CPU/GPU consumer | Apache 2.0 | Referencia de KL usada por el autor (límite 1,5x) |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo con alternativas de la misma categoría; la comparación disponible se limita a fidelidad numérica y métricas de hardware.

## Limitaciones y advertencias
- La torre de visión no se ejecuta en el dispositivo Tensix: solo se admiten prompts de texto en hardware, pese a que el pipeline declarado sea image-text-to-text.
- Los pesos están empaquetados como tiles Tensix y requieren tensix-runner `e4361257` o posterior; no se cargan directamente con Transformers sin desempaquetar.
- Solo se han publicado mediciones en un chip Blackhole de placa p300c; no hay datos de rendimiento para Wormhole ni para configuraciones multi-chip.
- La fidelidad se ha evaluado únicamente en inglés y coreano sobre 16.312 posiciones; el comportamiento en otros idiomas, incluido el castellano, no está documentado.
- La cuantización BFP4 introduce una KL media de 0,04447 frente a BF16, muy superior a la de BFP8 (0,00084); para tareas sensibles a la precisión conviene usar BFP8 o desempaquetar a bf16.
- No se documentan sesgos, tasas de alucinación ni restricciones adicionales del modelo base en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el fichero NOTICE según indica el autor.
- El recuento de parámetros de 4B procede del nombre del modelo base y no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Ejecución de referencia de tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/70287df384a7751b91e23a0582afa75c1d3f8ce1
