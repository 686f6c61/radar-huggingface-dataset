# ponzles/Agentic-Harness-3D-Coder-LoRA-GGUF

## Resumen

Agentic-Harness-3D-Coder-LoRA-GGUF es un modelo publicado por el usuario ponzles en Hugging Face, distribuido en formato GGUF y orientado a generacion de codigo agentico con enfasis en contenido 3D. Se trata de un merge de LoRAs sobre la familia Qwen3.8-27B, combinando ocho adaptadores distintos (entre ellos 3dcodeverse-qwen3.8-27b-lora, Qwen3.8-27B-3D-Coder, ThinkingCap-Qwen3.8-27B y Qwen3.8-27B-super-adapter) para agregar capacidades de codificacion terse, razonamiento tipo thinking y generacion de escenas 3D.

El modelo se presenta como un "harness adapter" para flujos de codigo agentico, con soporte declarado para Blender, Three.js y GLSL, ademas de ingenieria de software general y contexto largo. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base.

Es relevante por su enfoque vertical: en lugar de un modelo generalista, apunta a un nicho concreto (generacion de codigo 3D y automatizacion agentica) y se distribuye en GGUF para ejecucion local con llama.cpp y LM Studio. No obstante, la informacion publica es escasa y no se han publicado benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles no disponibles) |
| Parametros totales | 933.822.464 (dato real de safetensors; la denominacion comercial indica 27B, discrepancia no aclarada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la etiqueta long-context sugiere ventana extendida, sin cifra publicada) |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 7,7 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer derivado de Qwen3.8-27B, sobre el que se han fusionado ocho LoRAs mediante un merge. Los adaptadores declarados como base incluyen 3dcodeverse-qwen3.8-27b-lora (especializado en 3D), Qwen3.8-27B-3D-Coder, ThinkingCap-Qwen3.8-27B (razonamiento), Qwen3.8-27B-super-adapter (harness agentico), Qwen3.8-27b-Terse-Coder-LoRA (codigo conciso), Swift-1.5-Qwen3.8-27b y DaisyRose-27B. El autor etiqueta el resultado como merge con relacion `base_model_relation: merge`.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas propias mas alla de la combinacion de adaptadores. La etiqueta "harness-adapter" sugiere que el modelo esta pensado para integrarse en un harness de agentes, pero no se detalla el mecanismo. La discrepancia entre la denominacion "27B" y el recuento real de parametros en safetensors (933 millones) no se explica en la model card.

## Capacidades

- Generacion de codigo en general, con enfasis en codigo conciso (herencia de Terse-Coder).
- Generacion de codigo 3D: escenas para Blender, Three.js y shaders GLSL.
- Razonamiento multi-paso y modo thinking (heredado de ThinkingCap), con etiquetas think.
- Capacidades agenticas y de harness adapter para flujos de agentes.
- Procesamiento image-text-to-text segun el pipeline declarado.
- Contexto largo (etiqueta long-context, sin cifra publicada).
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de escenas Three.js: el modelo puede producir codigo JavaScript para construir escenas 3D interactivas en web, aprovechando su especializacion en Three.js para prototipar visualizaciones o configuradores de producto.
- Creacion de shaders GLSL: util para escribir y depurar shaders personalizados en pipelines de render en tiempo real, gracias a su entrenamiento orientado a GLSL.
- Automatizacion de scripts en Blender: generacion de scripts Python para modelado procedural, animacion o exportacion de assets, adecuado por su foco en Blender.
- Asistente de codigo agentico en IDE: integrado en un harness de agentes, puede resolver tareas de varios pasos (leer repositorio, editar ficheros, ejecutar tests) apoyandose en su etiqueta agentic-coding.
- Refactorizacion terse de codigo: su herencia de Terse-Coder lo hace util para producir parches concisos y reducir ruido en revisiones de codigo.
- Ingenieria de software general con contexto largo: analisis de bases de codigo extensas o ficheros de configuracion largos, aprovechando la ventana extendida declarada.
- Ejecucion local en estaciones de trabajo: al distribuirse en GGUF, permite desplegar el modelo con llama.cpp o LM Studio sin depender de la nube, util para equipos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. El repo GGUF ocupa 7,7 GB, lo que sugiere que las cuantizaciones caben en GPUs de consumo con 8-12 GB de VRAM, pero no se confirma el tamano real del modelo en ejecucion.
- GPU recomendadas: no disponible. Por el tamano del repo, una RTX 3060 de 12 GB o superior podria ser suficiente en cuantizaciones bajas; para cuantizaciones mayores se requeririan RTX 4090, A100 o H100, sin datos confirmados.
- Cabe en GPU de consumo: probablemente si en cuantizaciones de 4-8 bits, segun el tamano del repo, aunque no esta verificado.
- Opciones de despliegue: llama.cpp y LM Studio (declarados en las etiquetas). vLLM y TGI no estan confirmados para este artefacto GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Agentic-Harness-3D-Coder-LoRA-GGUF | 933 M (safetensors) / 27B nominal | no disponible | apache-2.0 | GGUF en HF | Merge de 8 LoRAs, foco 3D y agentico |
| Qwen3.8-27B (base) | 27B nominal | no disponible | no disponible | HF | Modelo base generalista |
| Qwen3.8-27B-3D-Coder | 27B nominal | no disponible | no disponible | HF | Especializado en 3D, uno de los adaptadores fuente |
| ThinkingCap-Qwen3.8-27B | 27B nominal | no disponible | no disponible | HF | Enfocado en razonamiento, adaptador fuente |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Informacion publica muy escasa: no hay benchmarks, datos de entrenamiento ni especificaciones de contexto, lo que dificulta evaluar su calidad real.
- Discrepancia de parametros: la denominacion "27B" no concuerda con el recuento de safetensors (933 millones); conviene verificar el artefacto antes de usarlo en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluacion publicada no puede acotarse.
- Sesgos conocidos: no documentados; al derivar de Qwen3.8 y de multiples LoRAs, puede heredar sesgos de cada fuente.
- Limitaciones de idioma: no se especifican idiomas soportados; el foco declarado es codigo, no conversacion multilingue.
- Licencia apache-2.0: permite uso comercial, pero deben revisarse las licencias de los ocho modelos base y adaptadores fusionados, que pueden imponer condiciones adicionales.
- Naturaleza de merge: la fusion de LoRAs puede degradar capacidades del modelo base o producir interferencias entre adaptadores; no hay validacion publicada.
- Idoneidad para produccion: limitada sin pruebas propias de calidad, latencia y estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Agentic-Harness-3D-Coder-LoRA-GGUF
- Modelo base principal: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador 3D: https://huggingface.co/3dcodeverse/3dcodeverse-qwen3.8-27b-lora
- Adaptador 3D Coder: https://huggingface.co/syaikhipin/Qwen3.8-27B-3D-Coder
- Adaptador ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Adaptador super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Adaptador Terse-Coder: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA
- Adaptador Swift-1.5: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Adaptador DaisyRose: https://huggingface.co/RadixArk/DaisyRose-27B
