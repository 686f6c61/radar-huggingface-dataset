# Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo Qwen3-4B-SafeRL de Alibaba Qwen, adaptada específicamente para su ejecución en NPUs Tensix de Tenstorrent. El trabajo de cuantización y empaquetado lo desarrolla Xylolabs, que publica los pesos en formato block floating point (BFP4 y BFP8) almacenados como tiles nativos de Tensix. El modelo base es una variante alineada en seguridad de Qwen3-4B, entrenada con aprendizaje por refuerzo (RL) usando Qwen3Guard-Gen como señal de recompensa para reducir respuestas dañinas sin caer en rechazos excesivos.

Este repositorio concreto corresponde a la variante BFP4, en la que las capas del decodificador se cuantizan a bfloat4_b y el resto de componentes se mantienen en bf16. El resultado es un checkpoint de aproximadamente 3,6 GB empaquetado, con una divergencia media KL de 0,067 frente al modelo en BF16 sobre 16.240 posiciones evaluadas en textos en inglés y coreano. La relevancia actual radica en que permite desplegar un modelo de 4.000 millones de parámetros en hardware de inferencia especializado (Tenstorrent Blackhole / TT-QuietBox 2) con un consumo de memoria reducido, algo estratégico para entornos que buscan alternativas a GPU en inferencia de borde o servidores de bajo consumo.

La arquitectura subyacente es un transformer denso de Qwen3 con 4.000 millones de parámetros, sin mezcla de expertos, y el modelo hereda las capacidades del Qwen3 original: generación de texto, razonamiento, código y matemáticas, además del modo de razonamiento (thinking) característico de la familia Qwen3. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial, aunque la cadena de herramientas de ejecución (tensix-runner) es específica de Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado en block floating point para Tensix |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-SafeRL) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en decodificador, resto bf16) y BFP8 (bfloat8_b en decodificador, resto bf16) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tiles empaquetados (tensix_pack.json, quant4.json); descomprimible a bf16 safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-SafeRL es un transformer denso de 4.000 millones de parámetros de la familia Qwen3, alineado mediante aprendizaje por refuerzo con una función de recompensa híbrida que combina tres objetivos: maximización de seguridad (penalización de contenido inseguro detectado por Qwen3Guard-Gen-4B), maximización de utilidad (evaluada por WorldPM-HelpSteer2) y minimización de rechazos innecesarios. Este esquema busca evitar el comportamiento de rechazo indiscriminado que suele aparecer en modelos sobre-alineados, manteniendo respuestas útiles ante peticiones legítimas.

Sobre esa base, Xylolabs aplica un proceso de cuantización post-entrenamiento a block floating point (BFP) específico para la arquitectura Tensix de Tenstorrent. En la variante BFP4, las matrices del decodificador se representan en bfloat4_b (bloques de 4 bits con exponente compartido por bloque) mientras que el resto de tensores permanecen en bf16. Los pesos se almacenan directamente como tiles de TT-NN, el formato nativo del hardware, eliminando la necesidad de conversión en tiempo de carga. La fidelidad de la cuantización se mide mediante divergencia KL frente al checkpoint BF16 sobre textos guardados en inglés y coreano, con cuatro fragmentos de cada uno.

## Capacidades

- Generación de texto general con el estilo y calidad del modelo Qwen3-4B original.
- Razonamiento en modo thinking, heredado de Qwen3, con etiquetas think para separar el razonamiento interno de la respuesta final.
- Generación y explicación de código, así como resolución de problemas matemáticos.
- Respuestas alineadas en seguridad: menor probabilidad de generar contenido dañino que el Qwen3-4B sin alinear, con menor tasa de rechazos innecesarios.
- Soporte multilingüe limitado a inglés y coreano según la model card.
- Compatible con el ecosistema Transformers 5.23.0 tras descomprimir a bf16.
- Ejecución nativa en NPUs Tenstorrent Tensix mediante tensix-runner.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue del modelo en TT-QuietBox 2 o aceleradores Blackhole para entornos que buscan alternativas de bajo consumo a las GPU, aprovechando el formato de tiles nativo y evitando conversiones en tiempo de ejecución.
- Asistentes conversacionales con requisitos de seguridad: el alineamiento RL del modelo base reduce respuestas dañinas y mantiene utilidad, adecuado para chatbots de atención al cliente que deben rechazar peticiones abusivas sin bloquear consultas legítimas.
- Generación de código asistida en pipelines internos: el modelo puede integrarse en herramientas de autocompletado o revisión de código donde el hardware objetivo sea una NPU Tensix y el contexto de seguridad sea relevante.
- Evaluación de fidelidad de cuantización: investigadores pueden usar este checkpoint como referencia para medir el impacto de BFP4 frente a BF16 en tareas de generación, comparando la divergencia KL publicada.
- Prototipado en entornos de borde: el tamaño empaquetado de 3,6 GB permite desplegar el modelo en dispositivos con memoria limitada que no podrían alojar el checkpoint BF16 completo.
- Investigación en alineamiento de seguridad: el modelo sirve como base para estudiar el equilibrio entre seguridad y utilidad en modelos pequeños, dado que el proceso RL está documentado en el informe técnico de Qwen3Guard.
- Fine-tuning posterior tras descompresión: al poder desempaquetarse a bf16 safetensors, el modelo se puede adaptar con Transformers y PyTorch antes de volver a cuantizar para Tensix.

## Benchmarks y rendimiento

El repositorio publica métricas de fidelidad de cuantización, no benchmarks de tareas. La model card del modelo base incluye resultados del Qwen3-4B-SafeRL original, pero la tabla aparece truncada en la información disponible y no se pueden citar valores completos con fiabilidad.

| Metrica | Valor |
|---|---|
| Tamano empaquetado BFP4 | 3,612 GB |
| Tamano empaquetado BFP8 | 5,428 GB |
| Divergencia KL media BFP4 vs BF16 | 0,067215654 |
| Divergencia KL media BFP8 vs BF16 | 0,001148298 |
| Posiciones evaluadas para KL | 16.240 (inglés y coreano, texto crudo y chat) |
| Resultados en Blackhole (TT-QuietBox 2) | No publicados todavía |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta variante cuantizada en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole, TT-QuietBox 2). No está pensado para ejecución directa en GPU.
- Memoria: el checkpoint BFP4 empaquetado ocupa 3,612 GB; el BFP8, 5,428 GB. La VRAM o memoria de NPU necesaria para inferencia no está especificada en la información disponible.
- GPU de consumo: no aplica en su formato nativo; tras descomprimir a bf16, el modelo de 4.000 millones de parámetros requeriría aproximadamente 8 GB en bf16, pero ese dato no lo proporciona la model card.
- Despliegue: tensix-runner (versión e4361257 o posterior) para ejecución nativa en Tensix; Transformers 5.23.0 con PyTorch tras descomprimir con tensix_bfp.packed.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4 (este) | 4.000 M | no disponible | BFP4 / BFP8 | Apache 2.0 | NPU Tensix |
| Qwen/Qwen3-4B-SafeRL | 4.000 M | no disponible | BF16 | Apache 2.0 | GPU / CPU |
| Qwen/Qwen3-4B | 4.000 M | no disponible | BF16 y otras | Apache 2.0 | GPU / CPU |

La comparativa se limita a la familia Qwen3-4B porque no se dispone de datos de otros modelos cuantizados para Tensix en la información proporcionada. El modelo base sin alinear (Qwen3-4B) presenta mayor tasa de respuestas inseguras según la tabla parcial de la model card, mientras que esta variante prioriza seguridad manteniendo utilidad.

## Limitaciones y advertencias

- Idiomas: solo inglés y coreano declarados; el rendimiento en castellano no está garantizado ni evaluado.
- Cuantización agresiva: la variante BFP4 introduce una divergencia KL media de 0,067 frente a BF16, lo que puede degradar la calidad en tareas sensibles a precisión.
- Formato propietario: los pesos están empaquetados como tiles Tensix y requieren tensix-runner o el desempaquetado con tensix_bfp.packed; no se cargan directamente con Transformers sin conversión.
- Sin resultados en Blackhole: la model card indica que ningún directorio del repositorio tiene resultados principales en Blackhole todavía, por lo que el rendimiento real en ese hardware no está validado.
- Riesgo de alucinación: inherente a los modelos de 4.000 millones de parámetros; el alineamiento de seguridad no elimina errores factuales.
- Sesgos: no documentados en la información disponible; el modelo hereda los sesgos del corpus de entrenamiento de Qwen3.
- Licencia: Apache 2.0 permite uso comercial, pero la cadena de herramientas de Tenstorrent y tensix-runner tienen sus propias condiciones que deben revisarse.
- Contexto: la longitud de contexto no se especifica en la información proporcionada, lo que impide planificar despliegues con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B original: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Informe técnico de Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
