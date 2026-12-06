# Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-2B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo multimodal Qwen/Qwen3.5-2B, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una redistribución de pesos del modelo base de Qwen Team cuantizados en formato block-floating-point de 4 bits (bfloat4_b) mediante la herramienta tensix-bfp-gptq v0.1.0, con el objetivo de ejecutarlo eficientemente sobre hardware de inferencia de Tenstorrent a través del stack tt-metal y ttnn.

El modelo base Qwen3.5-2B pertenece a la familia Qwen3.5, orientada a agentes multimodales nativos, y procesa entradas de imagen y texto (pipeline image-text-to-text). La cuantización reduce el peso empaquetado a 1,790 GB frente a los aproximadamente 4,6 GB del repositorio completo, manteniendo en bf16/float32 las capas no cuantizadas. La conversión afecta a DeltaNet, atención y MLP, con una divergencia media de KL de 0,0577 respecto a BF16, métrica que el autor publica como indicador de fidelidad.

Su relevancia radica en que permite desplegar un modelo multimodal de 2.274.069.824 parámetros sobre aceleradores Tensix con requisitos de memoria muy reducidos, algo poco habitual en el ecosistema, dominado por CUDA. La licencia Apache 2.0, heredada del modelo base, facilita su uso comercial, aunque el modelo está etiquetado únicamente para inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con componentes DeltaNet, atención y MLP; pipeline image-text-to-text |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en DeltaNet, atención y MLP; resto en bf16/float32 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`, con scripts `pack_tensix.py` y `verify_grid.py` para empaquetado en Tensix) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un transformer multimodal de la familia Qwen3.5, presentada por Qwen Team en febrero de 2026 bajo el lema "Towards Native Multimodal Agents". La model card de esta cuantización menciona explícitamente capas DeltaNet, de atención y MLP, lo que sugiere una arquitectura híbrida con mecanismos de estado recurrente (DeltaNet) combinados con atención clásica. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La aportación técnica de esta ficha no es el entrenamiento, sino el proceso de cuantización: tensix-bfp-gptq v0.1.0 convierte los pesos a formato block-floating-point de 4 bits (bfloat4_b) con un bloque de exponente compartido, un formato nativo de las NPU Tensix. El autor reporta una divergencia media de KL de 0,0577 frente a la versión BF16, y ofrece scripts de empaquetado (`pack_tensix.py`) y verificación (`verify_grid.py`) para validar el round-trip de los valores empaquetados sobre el hardware.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con soporte de plantilla de chat (`apply_chat_template`) y modo thinking opcional (etiquetas think) desactivable mediante `enable_thinking=False`.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text), lo que habilita tareas de descripción de imágenes y respuesta a preguntas visuales.
- Capacidades multilingües limitadas a inglés y coreano según la model card.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible, aunque el modelo base se enmarca en la línea de agentes multimodales de Qwen3.5.
- Ejecución sobre NPU Tensix (Wormhole, Blackhole) mediante tt-metal/ttnn, además de inferencia estándar con transformers.

## Casos de uso

- Inferencia multimodal sobre hardware Tenstorrent: despliegue de un modelo de 2,27 mil millones de parámetros en NPU Wormhole o Blackhole aprovechando el formato BFP4 nativo, lo que reduce la huella de memoria a 1,790 GB empaquetados y permite ejecutar tareas de visión-lenguaje en aceleradores de bajo consumo.
- Descripción de imágenes en entornos embebidos: uso del pipeline image-text-to-text para generar pies de foto o resúmenes visuales en dispositivos con NPU Tensix, donde el espacio de memoria es crítico.
- Asistente conversacional ligero: atención a usuarios en inglés o coreano con un modelo de 2B parámetros que cabe holgadamente en memoria y responde con baja latencia en hardware dedicado.
- Prototipado de pipelines multimodales en investigación: validación de arquitecturas híbridas DeltaNet + atención sobre silicio no-CUDA, usando los scripts `pack_tensix.py` y `verify_grid.py` para comprobar la fidelidad numérica de la cuantización.
- Evaluación de técnicas de cuantización BFP4: el modelo sirve como referencia reproducible para medir el impacto de bfloat4_b en la calidad (KL 0,0577 frente a BF16) en tareas de visión y lenguaje.
- Extracción de información de documentos escaneados o capturas: combinación de entrada visual y texto para responder preguntas sobre el contenido, siempre que el idioma sea inglés o coreano.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El único dato cuantitativo publicado es la divergencia KL media frente a BF16:

| Metrica | Valor |
|---|---|
| Mean KL to BF16 (BFP4) | 0,0577 |
| Tamano empaquetado (GB) | 1,790 |

El autor remite a `BENCHMARKS.md` del repositorio para la comparación completa con otras variantes, pero ese contenido no está disponible en la información proporcionada. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 1,790 GB para los pesos empaquetados en BFP4; el resto de capas en bf16/float32 elevan el consumo real por encima de esa cifra, por lo que conviene reservar al menos 3-4 GB de memoria total.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole), con el stack tt-metal y ttnn.
- GPU consumer: al tratarse de una cuantización orientada a Tensix, no está pensada para GPU convencionales; la ejecución con transformers y `device_map="auto"` permite cargarla en bf16, lo que requiere del orden de 5-6 GB de memoria y cabría en GPUs consumer con 8 GB o más, aunque sin las ventajas del formato BFP4.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), scripts de empaquetado `pack_tensix.py` y verificación `verify_grid.py` para Tensix; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4 | 2.274.069.824 | no disponible | BFP4 (bfloat4_b) + bf16/fp32 | Apache 2.0 | NPU Tensix |
| Qwen/Qwen3.5-2B (modelo base) | 2B (aprox.) | no disponible | bf16 | Apache 2.0 | GPU/CPU genéricos |
| Otras cuantizaciones del mismo base (p. ej. GGUF/AWQ) | 2B (aprox.) | no disponible | 4-8 bits | Apache 2.0 | GPU/CPU |

La comparación con alternativas de la misma categoría (modelos multimodales de ~2B parámetros) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad: la divergencia KL media de 0,0577 frente a BF16 puede traducirse en degradación en tareas sensibles, especialmente razonamiento complejo o generación de código.
- Idiomas limitados a inglés y coreano; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- No se documentan sesgos conocidos, pero al ser una cuantización del modelo base, hereda los sesgos de Qwen3.5-2B, no evaluados en esta ficha.
- Riesgo de alucinación inherente a los modelos de 2B parámetros, agravado por la cuantización agresiva a 4 bits.
- La longitud de contexto no está especificada, lo que impide planificar despliegues con ventanas largas.
- El soporte de tool calling y razonamiento agéntico no está confirmado en esta variante.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar el NOTICE y las condiciones del modelo base; los scripts auxiliares tienen su propia licencia de código (Apache 2.0).
- El modelo está optimizado para hardware Tenstorrent; su uso en GPU requiere cargar los pesos en bf16 y pierde la ventaja de compresión, además de no estar validado en ese entorno.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de código tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
