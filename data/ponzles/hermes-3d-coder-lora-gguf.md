# ponzles/Hermes-3D-Coder-LoRA-GGUF

## Resumen

Hermes-3D-Coder-LoRA-GGUF es un modelo derivado de la familia Qwen 3.8, publicado por el usuario ponzles en Hugging Face, orientado a generación de código para gráficos 3D y tareas de ingeniería de software agéntica. No es un modelo entrenado desde cero: se trata de un merge de LoRAs y adaptadores sobre una base Qwen3.8-27B, combinando ocho modelos y adaptadores distintos (entre ellos DaisyRose-27B, ThinkingCap-Qwen3.8-27B, Qwen3.8-27B-super-adapter, Swift-1.5-Qwen3.8-27b y varios LoRA específicos de código 3D). El resultado se distribuye únicamente en formato GGUF para inferencia local con llama.cpp y LM Studio.

El interés del modelo reside en su especialización: los tags y la model card apuntan a generación de escenas y código para Blender, Three.js y GLSL, además de software engineering general y flujos agénticos con contexto largo. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas de la base, aunque no se documentan detalles al respecto.

Un dato importante para la evaluación: el repositorio declara 933.822.464 parámetros reales en safetensors, muy por debajo de los 27B que sugiere el nombre de la base. Esta discrepancia no está explicada en la información disponible y debe tratarse con cautela; probablemente el recuento corresponde solo a un componente del merge o a un adaptador, no al modelo completo. El repo ocupa 7,7 GB, coherente con pesos cuantizados de un modelo de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.8-27B; detalles no disponibles) |
| Parametros totales | 933.822.464 según safetensors del repo (el nombre sugiere base 27B; discrepancia no aclarada) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible (tag "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la herencia de Qwen3.8-27B, un transformer decoder-only. El modelo se construye mediante un merge de ocho componentes: la base Qwen/Qwen3.8-27B y los modelos RadixArk/DaisyRose-27B, harness-hub/Qwen3.8-27B-super-adapter, bottlecapai/ThinkingCap-Qwen3.8-27B, ukisai/Swift-1.5-Qwen3.8-27b, Shockem/Qwen3.8-27b-Terse-Coder-LoRA, syaikhipin/Qwen3.8-27B-3D-Coder y 3dcodeverse/3dcodeverse-qwen3.8-27b-lora. La relación declarada es "merge", es decir, combinación de pesos y adaptadores, no un entrenamiento nuevo desde cero.

No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones técnicas como decodificación especulativa o atención lineal. El tag "harness-adapter" sugiere la inclusión de un adaptador orientado a entornos de agentes, pero no hay documentación técnica que lo confirme.

## Capacidades

- Generación de código para gráficos 3D: Blender, Three.js y GLSL según los tags del repositorio.
- Ingeniería de software general y coding agéntico (tags "agentic", "agentic-coding", "software-engineering").
- Procesamiento de contexto largo (tag "long-context", sin cifra concreta).
- Entrada image-text-to-text según el pipeline declarado, aunque no se detallan las capacidades de visión.
- Soporte de tool calling y function calling: no disponible en la información.
- Modo thinking: no disponible explícitamente, aunque uno de los componentes base (ThinkingCap) sugiere razonamiento extendido.
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación de escenas en Blender: el modelo puede producir scripts de Python para la API de Blender a partir de descripciones, gracias a los LoRA específicos de 3D incluidos en el merge.
- Shaders GLSL para web: generación y depuración de shaders para Three.js y WebGL en pipelines de gráficos interactivos.
- Prototipado de visualizaciones 3D en frontend: creación de componentes Three.js con código listo para integrar en aplicaciones React o Vue.
- Asistencia en ingeniería de software: completado y refactorización de código en repositorios, aprovechando el componente de coding general del merge.
- Flujos agénticos de desarrollo: tareas multi-paso con adaptador de harness, adecuado para entornos que requieren ejecución de herramientas y contexto largo.
- Inferencia local en estación de trabajo: al distribuirse en GGUF, puede ejecutarse con llama.cpp o LM Studio en equipos sin GPU de datacenter, útil para prototipado offline.
- Exploración de merges comunitarios: como ejemplo de combinación de LoRAs para investigadores que estudian técnicas de model merging.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. El repo ocupa 7,7 GB, lo que sugiere que las cuantizaciones caben en GPUs de consumo con 8-12 GB, pero el tamaño real del modelo base (nominalmente 27B) implicaría requisitos mucho mayores si los pesos están completos.
- GPU recomendadas: no disponible. Para un modelo de 27B en cuantización Q4 se requerirían del orden de 16-20 GB de VRAM (RTX 4090, A100 40GB), pero esta estimación no está confirmada por la información del repositorio.
- Cabe en GPU de consumo: probablemente sí en las cuantizaciones más pequeñas, dado el tamaño del repo, aunque la discrepancia de parámetros impide confirmarlo.
- Opciones de despliegue: llama.cpp y LM Studio según los tags; vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hermes-3D-Coder-LoRA-GGUF | 933M declarados (base 27B nominal) | no disponible | Apache 2.0 | GGUF | Merge de 8 componentes, especializado en 3D |
| Qwen3.8-27B (base) | 27B | no disponible | no disponible | safetensors | Modelo original sin especializar |
| syaikhipin/Qwen3.8-27B-3D-Coder | 27B | no disponible | no disponible | no disponible | Componente del merge, especializado en 3D |
| 3dcodeverse/3dcodeverse-qwen3.8-27b-lora | LoRA | no disponible | no disponible | LoRA | Adaptador de código 3D incluido en el merge |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Discrepancia de parámetros: el repo declara 933M parámetros frente a los 27B del nombre y la base, sin explicación. Verificar antes de usar en producción.
- Modelo derivado sin evaluación publicada: no hay benchmarks que respalden las capacidades declaradas en los tags.
- Merge de ocho componentes: el comportamiento puede ser impredecible por interferencias entre adaptadores; no hay documentación de la metodología de merge.
- Idiomas soportados no documentados: no se puede garantizar calidad en castellano ni en otros idiomas.
- Riesgo de alucinación en código 3D: la generación de APIs de Blender o shaders puede producir llamadas inexistentes o sintaxis inválida sin validación.
- Capacidades multimodales inciertas: el pipeline image-text-to-text no está respaldado por documentación técnica.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de múltiples bases conviene revisar las licencias de cada componente.
- Solo GGUF: no hay pesos en safetensors completos para fine-tuning adicional en el repo.
- Contexto largo declarado sin cifra: no se puede planificar el uso con documentos extensos sin conocer el límite real.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Hermes-3D-Coder-LoRA-GGUF
- Base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- RadixArk/DaisyRose-27B: https://huggingface.co/RadixArk/DaisyRose-27B
- harness-hub/Qwen3.8-27B-super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- bottlecapai/ThinkingCap-Qwen3.8-27B: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- ukisai/Swift-1.5-Qwen3.8-27b: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Shockem/Qwen3.8-27b-Terse-Coder-LoRA: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA
- syaikhipin/Qwen3.8-27B-3D-Coder: https://huggingface.co/syaikhipin/Qwen3.8-27B-3D-Coder
- 3dcodeverse/3dcodeverse-qwen3.8-27b-lora: https://huggingface.co/3dcodeverse/3dcodeverse-qwen3.8-27b-lora
