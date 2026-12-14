# SyzygyResearch/Majorana-1

## Resumen

Majorana 1 es una cuantización extrema del modelo multimodal Inkling-2-Mini de Thinking Machines, desarrollada por SyzygyResearch. Comprime los 26.070 millones de parámetros de texto del modelo base desde 18,89 GB hasta 4,89 GB (variante 1S, a 1,5 bits por peso) o 5,59 GB (variante por defecto, a 1,716 bits por peso), manteniendo la torre de visión y el drafter MTP sin modificar. Está pensada para ejecutar un modelo de escala 26B en hardware de consumo, algo imposible con los pesos originales en BF16.

El modelo es relevante porque demuestra que la cuantización agresiva por debajo de 2 bits por peso puede conservar casi íntegramente las capacidades del modelo original: según los datos del autor, la retención media sobre 14 benchmarks es del 99,9%, con una media en tareas agénticas del 102,6% (es decir, ligeramente superior al original en DeepSWE v1.1 y AIME 2025). Esto lo sitúa como una opción práctica para despliegues en GPU de consumo o entornos con VRAM limitada.

La arquitectura subyacente es un mixture-of-experts (MoE) multimodal con capacidad de procesamiento de imagen y texto, heredada de Inkling-2-Mini. La licencia Apache 2.0 facilita el uso comercial, y el ecosistema incluye pesos empaquetados para vLLM y un fork propio de llama.cpp (llama.cpp-mach) capaz de decodificar directamente los códigos comprimidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal, basada en Inkling-2-Mini |
| Parametros totales | 26,07 mil millones (parámetros de texto) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en los ejemplos de ejecución del autor); máximo no especificado |
| Tipos de cuantizacion | 1,5 bits por peso (Majorana 1S) y 1,716 bits por peso (Majorana 1 por defecto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados (para vLLM) y GGUF (para llama.cpp-mach) |

## Arquitectura y entrenamiento

Majorana 1 no es un modelo entrenado desde cero, sino una cuantización del modelo base thinkingmachines/Inkling-2-Mini, que es un mixture-of-experts multimodal (image-text-to-text). El proceso de cuantización comprime únicamente los parámetros de texto, dejando intactas la torre de visión y el drafter MTP (multi-token prediction) del modelo original, que se copian sin cambios en el decodificador. Los pesos resultantes se empaquetan en dos variantes: 1,5 bits por peso (4,89 GB) y 1,716 bits por peso (5,59 GB).

El autor no detalla en la información disponible el dataset de entrenamiento ni si hubo fases de RLHF o DPO, ya que se trata de una compresión de un modelo preexistente. La innovación técnica principal es el formato de pesos empaquetados que vLLM puede decodificar, junto con un fork específico de llama.cpp (llama.cpp-mach) que ejecuta el modelo directamente desde sus códigos comprimidos, algo que el llama.cpp principal no puede hacer. Además, se conserva la posibilidad de usar decodificación especulativa con el drafter DSpark oficial de Inkling-2-Mini.

## Capacidades

- Generación de texto y razonamiento de propósito general, con retención casi total en benchmarks como MMLU-Redux (98,4%) y MuSR (95,5%).
- Razonamiento matemático de alto nivel: AIME 2025 con retención del 101,3% y MATH-500 con retención del 100%.
- Generación de código: HumanEval+ (100,6% de retención) y MBPP+ (100%).
- Capacidades agénticas y de uso de terminal: Terminal-Bench 2.1 (97,2% de retención) y AutomationBench (94,5%).
- Tool calling y function calling: BFCL v3 con retención del 100%.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de visión heredada.
- Seguimiento de instrucciones: IFEval (98,0%) e IFBench (97,3%).
- Soporte de decodificación especulativa mediante el drafter MTP/DSpark del modelo base.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un modelo de 26B en GPU de consumo: con 4,89 GB de pesos empaquetados, Majorana 1S cabe en tarjetas con 8-12 GB de VRAM, permitiendo razonamiento de escala grande en estaciones de trabajo locales.
- Asistencia de codificación en producción: la retención del 100,6% en HumanEval+ y del 100% en MBPP+ lo hace adecuado para integrarse en pipelines de CI/CD y revisión de código, con tool calling verificado en BFCL v3.
- Agentes autónomos de terminal: los resultados en Terminal-Bench 2.1 (76,11 frente a 78,33 del original) lo hacen viable para tareas de automatización de sistemas y ejecución de comandos en entornos controlados.
- Automatización de flujos de trabajo empresariales: AutomationBench 1.0.6 con 55,67 puntos permite orquestar tareas de múltiples pasos en dominios diversos.
- Razonamiento matemático y educativo: AIME 2025 con 95,83 puntos y MATH-500 con 98,20 lo sitúan como opción para tutores automáticos y verificación de problemas.
- Procesamiento de documentos con imagen y texto: la torre de visión intacta permite extracción de información de capturas, formularios o gráficos combinada con razonamiento textual.
- Servicio de API compatible con OpenAI: el fork llama.cpp-mach incluye llama-server con plantilla Jinja, lo que facilita sustituir endpoints existentes sin reescribir clientes.

## Benchmarks y rendimiento

Datos publicados por el autor para la variante de 1,716 bits por peso, comparados con Inkling-2-Mini original ejecutado en el mismo harness:

| Benchmark | Tareas | Majorana 1 | Original | Retención |
|---|---:|---:|---:|---:|
| DeepSWE v1.1 | 107 | 46,73 | 40,19 | 116,3% |
| Terminal-Bench 2.1 | 60 x 3 | 76,11 | 78,33 | 97,2% |
| AutomationBench 1.0.6 | 600 | 55,67 | 58,92 | 94,5% |
| AIME 2025 | 30 x 8 | 95,83 | 94,58 | 101,3% |
| HumanEval+ | 164 | 94,51 | 93,90 | 100,6% |
| GSM8K | 1.319 | 95,68 | 95,22 | 100,5% |
| MATH-500 | 500 | 98,20 | 98,20 | 100,0% |
| MBPP+ | 378 | 96,56 | 96,56 | 100,0% |
| BFCL v3 | 4.441 | 67,01 | 67,01 | 100,0% |
| AIME 2026 | 30 x 8 | 95,00 | 96,25 | 98,7% |
| MMLU-Redux | 5.700 | 89,44 | 90,93 | 98,4% |
| IFEval | 541 | 91,13 | 92,98 | 98,0% |
| IFBench | 300 | 71,67 | 73,67 | 97,3% |
| MuSR | 756 | 64,95 | 67,99 | 95,5% |
| Media core (11 EvalScope) | | | | 99,1% |
| Media agéntica (3 suites) | | | | 102,6% |
| Media global (14 benchmarks) | | | | 99,9% |

Todas las pruebas se ejecutaron con vllm/vllm-openai:inkling-2-mini sin decodificación especulativa y temperatura 1,0. El autor advierte que las columnas deben compararse entre sí y no con puntuaciones publicadas bajo otros agentes o límites de contexto.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-6 GB para los pesos de texto en las variantes 1,5 y 1,716 bits, más el coste del contexto KV y de la torre de visión. El tamaño del repositorio es de 16 GB, pero los pesos empaquetados de texto son de 4,89-5,59 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para la variante 1S; se recomienda 12 GB o más para contexto largo y visión. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, dado el reducido tamaño de los pesos.
- Opciones de despliegue: vLLM con los pesos empaquetados, y llama.cpp-mach (fork del autor) con el GGUF de 5,71 GB. El llama.cpp principal no puede cargar este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Majorana 1 (1,716 bpw) | 26,07B (MoE) | 32K (usado en ejemplos) | Apache 2.0 | Pesos empaquetados + GGUF | Retención del 99,9% frente a Inkling-2-Mini |
| Majorana 1S (1,5 bpw) | 26,07B (MoE) | 32K (usado en ejemplos) | Apache 2.0 | Pesos empaquetados + GGUF | 4,89 GB, un 12,5% menos que la variante por defecto |
| Inkling-2-Mini (original) | 26,07B (MoE) | no disponible | no disponible | BF16, 18,89 GB | Modelo base; referencia de los benchmarks |
| Ternary-Bonsai-2.5-27B | 27B | no disponible | no disponible | GGUF ternario | Citado por el autor en la comparativa de densidad de inteligencia; puntuaciones y tamaños tomados del informe de PrismML |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría más allá de las citadas en la model card.

## Limitaciones y advertencias

- La cuantización a 1,5-1,716 bits por peso puede degradar tareas no cubiertas por los benchmarks publicados; la retención del 99,9% se refiere únicamente a las 14 pruebas reportadas.
- Ligera pérdida en tareas de seguimiento de instrucciones y conocimiento factual: IFEval 98,0%, MMLU-Redux 98,4% y MuSR 95,5% de retención.
- El modelo solo es ejecutable con el fork llama.cpp-mach en formato GGUF; el llama.cpp principal no puede cargarlo, lo que limita la portabilidad.
- Los pesos empaquetados para vLLM requieren el decodificador correspondiente a cada revisión; mezclar revisiones puede romper la carga.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Inkling-2-Mini antes de un uso comercial a gran escala.
- El autor advierte que las comparaciones de benchmarks deben hacerse entre las dos columnas de su tabla y no con puntuaciones externas obtenidas con otros agentes o límites de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SyzygyResearch/Majorana-1
- GGUF: https://huggingface.co/SyzygyResearch/Majorana-1-GGUF
- Fork de llama.cpp: https://github.com/SyzygyResearch/llama.cpp-mach
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Informe de Ternary-Bonsai-2.5-27B citado: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF#benchmarks
- Revisión 1.5bpw: https://huggingface.co/SyzygyResearch/Majorana-1/tree/1.5bpw
