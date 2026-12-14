# Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-Tensix-BFP4-MLP es una cuantización del modelo microsoft/Phi-4-reasoning, publicada por Xylolabs, específicamente empaquetada para su ejecución sobre las NPU Tensix de Tenstorrent (arquitectura Blackhole y Wormhole, a través del stack tt-metal/ttnn/tt-forge). No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos que preserva las capacidades del Phi-4-reasoning original adaptando su representación numérica al formato de tiles nativo de Tensix.

La innovación principal reside en el esquema de cuantización de bloque (block floating point): las capas MLP se almacenan en `bfloat4_b` (4 bits por valor con exponente compartido por bloque) mientras que las capas de atención se mantienen en `bfloat8_b`, y el resto de parámetros permanece en bf16. Según la model card, esta configuración alcanza una divergencia media de KL de 0,015808 frente al checkpoint bf16 de referencia, medida sobre 14.528 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano).

El resultado es un checkpoint de 11,0 GB empaquetado que puede cargarse directamente con `tensix-runner` o descomprimirse a bf16 para su uso con Transformers. Es relevante para el ecosistema de hardware alternativo a GPU: permite desplegar un modelo de razonamiento de la familia Phi-4 en aceleradores Tenstorrent con una huella de memoria reducida, manteniendo una fidelidad numérica razonable respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de microsoft/Phi-4-reasoning) |
| Parametros totales | no disponible (el recuento del repo no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLP en bfloat4_b; atencion en bfloat8_b; resto en bf16; block floating point almacenado como tiles Tensix |
| Idiomas soportados | en (ingles declarado; la evaluacion KL incluye tambien texto en coreano) |
| Licencia | MIT (igual que el modelo base) |
| Formato de pesos | safetensors empaquetado como tiles Tensix (`tensix_pack.json`, `quant4.json`); descomprimible a bf16 |
| Tamano del repo | 11,0 GB |
| Hardware objetivo | NPU Tenstorrent Tensix (tt-metal, ttnn, tt-forge) |
| Divergencia KL media vs bf16 | 0,015808 (14.528 posiciones, ingles y coreano) |
| Version minima de runtime | tensix-runner e4361257 o posterior |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo original microsoft/Phi-4-reasoning, un transformer decoder-only optimizado para razonamiento de varios pasos. Xylolabs no ha reentrenado el modelo: ha aplicado un proceso de cuantización post-entrenamiento con GPTQ sobre representación de bloque (block floating point), según se deduce del repositorio `tensix-bfp-gptq`. Las capas MLP, que concentran la mayor parte de los parámetros, se comprimen a 4 bits con exponente compartido por bloque, mientras que la atención se conserva a 8 bits para preservar la precisión en los mecanismos de atención, más sensibles a la cuantización agresiva.

Los pesos resultantes se almacenan directamente en el formato de tiles que consume TT-NN, lo que evita conversiones en tiempo de carga en la NPU. La model card indica que los valores empaquetados son idénticos a la rejilla sin empaquetar salvo por el signo del cero (-0.0 se carga como +0.0). No se proporcionan datos sobre el dataset de calibración de GPTQ, el número de tokens de entrenamiento original ni la composición del corpus de Phi-4-reasoning en esta información.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados de Phi-4-reasoning.
- Razonamiento matemático y resolución de problemas estructurados.
- Generación y comprensión de código, según las capacidades del modelo base.
- Cadena de pensamiento extensa (el modelo base emplea etiquetas think para separar el razonamiento de la respuesta final).
- Ejecución en NPU Tenstorrent mediante tensix-runner, con carga directa de tiles empaquetados.
- Desempaquetado a bf16 para su uso con Transformers en GPU/CPU convencionales.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es solo de texto.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma; la evaluación KL incluye coreano pero no se declara soporte oficial.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el checkpoint está pensado para cargarse con tensix-runner sobre NPU Tensix (Wormhole/Blackhole), permitiendo ejecutar un modelo de razonamiento en hardware no-GPU con 11 GB de pesos empaquetados.
- Investigación en cuantización de bloque: sirve como referencia reproducible para estudiar el impacto de bfloat4_b en MLP frente a bfloat8_b en atención, con una métrica KL publicada frente a bf16.
- Servicio de razonamiento en entornos con restricciones de memoria: la compresión a 4 bits en MLP reduce la huella frente al bf16 original, útil en nodos con memoria limitada por NPU.
- Evaluación comparativa de stacks: permite medir latencia y throughput de tt-metal/ttnn frente a vLLM o llama.cpp en el mismo modelo base, aislando el efecto del hardware.
- Prototipado de pipelines de razonamiento: al descomprimirse a bf16, puede integrarse en flujos de Transformers para validar prompts y cadenas de razonamiento antes de portarlos a la NPU.
- Docencia y experimentación con hardware alternativo: adecuado para cursos o laboratorios que trabajen con NPU Tenstorrent y necesiten un modelo de razonamiento con licencia MIT.
- Generación de código asistida en entornos de desarrollo con aceleradores Tenstorrent: el modelo base soporta código; la cuantización permite ejecutarlo localmente en la NPU sin depender de la nube.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL frente a bf16. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Valor |
|---|---|
| Divergencia KL media vs BF16 | 0,015808 |
| Posiciones evaluadas | 14.528 |
| Corpus de evaluacion | WikiText-2 test (ingles) y Wikipedia en coreano |
| Resultado en Blackhole (TT-QuietBox 2) | no disponible (sin resultado principal publicado) |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 11,0 GB para el checkpoint empaquetado en tiles Tensix; el descomprimido a bf16 ocupa más y no se especifica su tamano exacto.
- Hardware objetivo: NPU Tenstorrent Tensix (tt-metal, ttnn, tt-forge). La model card menciona Blackhole (TT-QuietBox 2) sin resultados publicados y el stack Tensix en general.
- GPU consumer: no aplica directamente; el formato empaquetado requiere tensix-runner. Tras descomprimir a bf16, podría ejecutarse en GPU con suficiente memoria, pero no se documentan requisitos.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) para el formato empaquetado; `tensix_bfp.packed` de tensix-bfp-gptq para descomprimir a bf16 y usar con Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP | no disponible | no disponible | bfloat4_b MLP + bfloat8_b atencion | MIT | NPU Tenstorrent Tensix |
| microsoft/Phi-4-reasoning (base) | no disponible | no disponible | bf16 | MIT | GPU/CPU convencionales |
| Otras cuantizaciones de Phi-4-reasoning (GGUF, AWQ, GPTQ) | no disponible | no disponible | 4-8 bits | MIT (heredada) | GPU consumer y servidor |

No se dispone de datos de benchmarks de tareas para establecer una comparación de rendimiento cuantitativa con alternativas.

## Limitaciones y advertencias

- El checkpoint está empaquetado para Tensix; no es cargable directamente con Transformers sin descomprimir a bf16.
- Requiere tensix-runner e4361257 o posterior; versiones anteriores no son compatibles.
- Solo se declara soporte de inglés; el rendimiento en otros idiomas no está garantizado aunque la evaluación KL incluya coreano.
- La cuantización a 4 bits en MLP introduce una divergencia KL de 0,015808 frente a bf16, lo que puede degradar tareas sensibles a precisión numérica.
- No hay resultados de benchmarks de tareas publicados, por lo que el impacto real en MMLU, HumanEval o GSM8K es desconocido.
- No hay resultados principales en Blackhole (TT-QuietBox 2) según la propia model card.
- Riesgo de alucinación y sesgos heredados del modelo base Phi-4-reasoning; no se documentan evaluaciones de seguridad específicas para esta cuantización.
- Licencia MIT permite uso comercial, pero se recomienda revisar el NOTICE y la licencia del modelo base para obligaciones de atribución.
- El recuento de parámetros del repo no está verificado; no debe inferirse el tamano del modelo a partir del tamano de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repo: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
