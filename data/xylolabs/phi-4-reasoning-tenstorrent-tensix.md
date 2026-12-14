# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix es una distribución cuantizada del modelo microsoft/Phi-4-reasoning, adaptada por Xylolabs para ejecutarse sobre NPUs Tensix de Tenstorrent. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos que reemplaza las operaciones de alto coste computacional por versiones de precisión reducida en formato block-floating-point (BFP), almacenadas como tiles nativos de Tensix. Esto permite desplegar un modelo de razonamiento de la familia Phi-4 en hardware de aceleración específico, sin GPU convencional.

La cuantización aplicada es selectiva: las capas MLP se almacenan en bfloat4_b, las capas de atención en bfloat8_b y el resto de parámetros permanece en bf16. El resultado es un paquete de 11,0 GB con una divergencia media de 0,015808 en KL respecto al modelo BF16 de referencia, medida sobre 14.528 posiciones de texto en inglés y coreano. Esa cifra es el principal indicador de fidelidad disponible y conviene interpretarla con cautela: es una métrica de distribución, no de rendimiento en tareas.

El modelo hereda la licencia MIT del base y está pensado para desarrolladores que ya trabajan con el stack tt-metal/ttnn y el runner tensix-runner. Su relevancia actual es acotada pero clara: demuestra que un modelo de razonamiento de tamaño medio puede empaquetarse en formato de tiles para NPUs Tensix, con un coste de almacenamiento contenido y una degradación medida y documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de microsoft/Phi-4-reasoning); pesos empaquetados como tiles Tensix |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 selectiva: MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16; almacenamiento en tiles Tensix (tensix_pack.json, quant4.json) |
| Idiomas soportados | en (segun la model card); la evaluacion KL incluye tambien texto en coreano |
| Licencia | MIT (igual que el modelo base) |
| Formato de pesos | Tiles Tensix empaquetados (bfp4-packed/); convertible a checkpoint bf16 para Transformers mediante tensix_bfp.packed |

## Arquitectura y entrenamiento

El modelo base es microsoft/Phi-4-reasoning, un transformer decoder-only de la familia Phi-4 orientado a razonamiento. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos deben consultarse en la model card del modelo base. Lo que sí está documentado es el proceso de adaptación: Xylolabs aplica una cuantización post-entrenamiento con formato block-floating-point, en la que cada bloque de pesos comparte un exponente y los valores se almacenan con mantisa reducida. La asignación de precisión es asimétrica: bfloat4_b para las proyecciones MLP, bfloat8_b para atención y bf16 para el resto.

La innovación técnica relevante no está en el entrenamiento sino en el empaquetado. Los pesos se almacenan directamente como bytes de tiles TT-NN, de modo que el runner no necesita conversiones intermedias al cargar. El repositorio incluye además una herramienta de desempaquetado que reconstruye un checkpoint bf16 utilizable con Transformers, lo que permite auditar o reutilizar los pesos fuera del hardware Tensix. La fidelidad se reporta como KL media frente a BF16 sobre WikiText-2 test y Wikipedia en coreano, con 14.528 posiciones evaluadas.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados de Phi-4-reasoning.
- Razonamiento matemático y resolución de problemas, según las capacidades del modelo base.
- Generación y análisis de código, según las capacidades del modelo base.
- Ejecución sobre NPUs Tensix mediante tensix-runner (versión e4361257 o posterior).
- Desempaquetado a bf16 para su uso con Transformers en GPU convencional.
- Capacidades multilingües limitadas: la model card declara únicamente inglés, aunque la evaluación KL incluye coreano.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada.
- Capacidades de visión o audio: no disponibles en este modelo.
- Modo thinking explícito: no documentado en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Un equipo con TT-QuietBox u otra plataforma Tensix puede cargar el paquete con tensix-runner y ejecutar inferencia de razonamiento sin depender de GPUs NVIDIA o AMD, aprovechando el formato de tiles nativo.
- Evaluación de cuantización BFP4: investigadores que estudien el impacto de la precisión reducida por bloques pueden usar este paquete y su KL de 0,015808 como punto de referencia frente a otras estrategias de cuantización.
- Prototipado de pipelines de razonamiento en entornos de bajo consumo: al reducir el peso a 11 GB y delegar el cómputo en NPUs, encaja en laboratorios con restricciones energéticas o de espacio en rack.
- Auditoría y reutilización de pesos: mediante el desempaquetado a bf16, un equipo puede inspeccionar los pesos cuantizados o ejecutar el modelo en Transformers para comparar resultados con la versión Tensix.
- Investigación sobre formatos block-floating-point: el repositorio y las herramientas asociadas (tensix-bfp-gptq, tensix-runner) sirven como referencia para implementar BFP en otros modelos.
- Docencia y experimentación con hardware alternativo: permite a grupos universitarios trabajar con un modelo de razonamiento en plataformas Tensix sin adquirir GPUs de gama alta.

## Benchmarks y rendimiento

La información proporcionada no incluye resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). El único dato de calidad disponible es la divergencia KL frente a BF16:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,015808 |
| Posiciones evaluadas | 14.528 |
| Corpus de evaluacion | WikiText-2 test (ingles) y Wikipedia en coreano |
| Tamano del paquete | 11,042 GB |

No se han publicado resultados de benchmarks de tareas en la información disponible. Tampoco hay datos de latencia o throughput en Blackhole; la model card indica explícitamente que ningún directorio del repositorio tiene aún un resultado destacado en esa plataforma.

## Requisitos de hardware

- Hardware objetivo: NPUs Tensix de Tenstorrent (stack tt-metal, ttnn, tt-forge). No es un paquete para GPU convencional en su formato nativo.
- VRAM: no aplica en el formato empaquetado; el requisito es memoria de la NPU Tensix, cuyo tamaño no se detalla en la información proporcionada.
- GPU: no se especifican GPU recomendadas para el paquete Tensix. Para la versión desempaquetada a bf16, el tamaño del checkpoint (superior a 11 GB) exige GPUs con al menos 16-24 GB de VRAM, aunque esta estimación no está confirmada por el autor.
- Cabe en GPU de consumo: la versión bf16 desempaquetada probablemente sí en tarjetas de 24 GB, pero es una inferencia no verificada; el paquete nativo no está pensado para GPU.
- Despliegue: tensix-runner (versión e4361257 o posterior) para Tensix; Transformers tras desempaquetar con tensix_bfp.packed.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-reasoning-Tenstorrent-Tensix | no disponible | no disponible | Tiles Tensix BFP4 | MIT | Hugging Face, 141 descargas |
| microsoft/Phi-4-reasoning (base) | no disponible en la informacion | no disponible | safetensors bf16 | MIT | Hugging Face |
| Otras cuantizaciones de Phi-4-reasoning (GGUF, AWQ, GPTQ) | no disponible | no disponible | GGUF, safetensors | MIT | Hugging Face |

La comparación con alternativas de la misma categoría (cuantizaciones para GPU de Phi-4-reasoning) no puede completarse con datos de rendimiento porque la información proporcionada no los incluye. La diferencia principal frente a esas alternativas es el destino de hardware: este paquete apunta a NPUs Tensix, no a GPU.

## Limitaciones y advertencias

- La cuantización BFP4 introduce degradación medible: la KL de 0,015808 frente a BF16 implica una divergencia no nula que puede afectar a tareas sensibles a la precisión, como matemáticas o código.
- El modelo declara únicamente inglés; el rendimiento en otros idiomas, incluido el coreano presente en la evaluación KL, no está garantizado.
- No hay resultados de benchmarks de tareas publicados, por lo que no es posible afirmar que el modelo mantenga las capacidades de razonamiento del base tras la cuantización.
- No hay resultados en Blackhole (TT-QuietBox 2); el soporte en esa plataforma está pendiente de validación por parte del autor.
- Dependencia de una versión concreta del runner (e4361257 o posterior); versiones anteriores pueden no cargar el paquete.
- El formato de pesos no es estándar: requiere herramientas específicas de Xylolabs para cargar o desempaquetar.
- Riesgo de alucinación: inherente al modelo base y no cuantificado en la información proporcionada.
- Sesgos: no documentados en la model card; deben evaluarse a partir del modelo base.
- Licencia MIT permite uso comercial, pero conviene revisar el archivo NOTICE por si recoge condiciones adicionales sobre los cambios realizados.
- El autor eliminó el directorio desempaquetado (bfp4/) el 2026-12-12; solo queda el paquete de tiles, lo que obliga a usar la herramienta de desempaquetado si se necesita bf16.
- El número de descargas (141) y de likes (0) sugiere una adopción muy limitada; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Documentación de Tenstorrent (tt-metal): https://github.com/tenstorrent/tt-metal
