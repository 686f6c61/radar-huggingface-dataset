# pifreak/Qwen2.5-Coder-7B-Sand3D-KHR

## Resumen

Qwen2.5-Coder-7B-Sand3D-KHR es un ajuste fino por LoRA del modelo Qwen2.5-Coder-7B-Instruct, desarrollado por el usuario pifreak, especializado en la generación de programas Python que emplean la librería procedural `sand3d` 1.7.0. El objetivo es producir código CAD determinista que compile directamente a activos `.glb` con extensiones Khronos ratificadas: interactividad (`KHR_interactivity`, `KHR_node_hoverability`, `KHR_node_selectability`) y física de cuerpos rígidos (`KHR_physics_rigid_bodies`, `KHR_implicit_shapes`). El modelo hereda la arquitectura transformer decoder-only de Qwen2.5 con 7.615.616.512 parámetros y licencia Apache-2.0.

El ajuste se realizó en dos etapas de currículo: primero gramática amplia de `sand3d` (CSG, sintaxis), después arquitectura modular CubicWave y articulaciones KHR verificadas. Se aplicó LoRA con r=32, alpha=64, dropout 0.05 sobre todas las capas lineales, en bfloat16, y se fusionó antes de cuantizar a GGUF Q8_0. El resultado se distribuye tanto en safetensors bfloat16 (15,2 GB) como en un GGUF Q8_0 de 8,10 GB pensado para GPUs de consumo con 12 GB de VRAM.

La relevancia del modelo reside en su enfoque vertical: no es un asistente general, sino un generador de geometría CAD con garantías físicas (suelo a Y=0, conectividad AABB, colisionadores mínimos de 40 mm, validación con glTF-Validator). Esto lo hace útil para pipelines de generación de activos 3D interactivos y listos para simulación física, un nicho poco cubierto por modelos generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino por LoRA fusionado |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | bfloat16 (safetensors), Q8_0 (GGUF) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, bfloat16), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atención causal estándar y 7.615.616.512 parámetros. Sobre esa base se aplicó un ajuste fino de dos etapas con LoRA (`r=32`, `lora_alpha=64`, `lora_dropout=0.05`, `target_modules="all-linear"`, precisión bfloat16). La etapa 1 entrena gramática amplia de `sand3d` y CSG con programas de alta fidelidad de `Sandflow/sand3d-{articraft,cad,simready}` (f_score >= 0.92), durante 1,0 época. La etapa 2 entrena la arquitectura modular CubicWave C12, props urbanos, vehículos, mobiliario y prompts de orden de trabajo concisos, durante 2,5 épocas, seleccionando el mejor checkpoint mediante un split held-out por program-ID (eval_loss = 0.5860, 85,29 % de precisión de token).

La innovación principal no está en la arquitectura del transformer, sino en el pipeline de datos y verificación: los programas generados se validan con un bucle de 6 puertas de honestidad física (suelo a |Y_min| <= 1 mm, anti-oblea de grosor mínimo 8 mm, conectividad AABB con tolerancia 0,5 mm, comprobación de interior hueco, verificación de exportación `s3d.joint(...)` y validación oficial con Khronos glTF-Validator con 0 errores). Los pesos LoRA se fusionan limpiamente antes de cuantizar a Q8_0 GGUF.

## Capacidades

- Generación de código Python para la librería `sand3d` 1.7.0, con entrada `def build():` y unidades en milímetros enteros (suelo en z=0, eje +Y arriba).
- Construcción de geometría CAD procedural con operaciones CSG (cortes, lofts) y ensamblajes con partes separadas.
- Generación de articulaciones nombradas (`s3d.joint`) para puertas, cajones, tapas, portones y palancas.
- Emisión de máquinas de estado de interactividad Khronos: `event/onSelect -> flow/branch -> animation/start` con poses de cuarto de vuelta y milímetros exactos.
- Cálculo de masa y centro de masa mediante teorema de la divergencia y densidad de material (kg/m³).
- Generación de colisionadores de caja anti-tunneling de mínimo 40 mm y colliders de jamba/dintel partidos para huecos transitables.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: solo inglés (`en`).
- Capacidad especial: generación determinista orientada a validación automática (bucle de 6 puertas de honestidad física).

## Casos de uso

- Generación de mobiliario CAD interactivo: a partir de un brief corto (p. ej. "baúl de roble con tapa abisagrada, 900x550x620 mm"), el modelo emite un módulo `sand3d` completo con junta `lid_hinge` que compila a un `.glb` con interactividad Khronos y física de tapa abisagrada.
- Creación de props urbanos listos para simulación: farolas, bancos, señales y vehículos generados con masa real calculada por densidad y colisionadores válidos, útiles en pipelines de entrenamiento de agentes físicos o gemelos digitales.
- Generación de activos para comercio electrónico 3D: el modelo produce muebles y electrodomésticos (p. ej. expositor de hielo de acero) con geometría hueca verificada y puertas seleccionables, adecuados para configuradores web basados en glTF.
- Automatización de catálogos CAD: integrado en un pipeline CI/CD con el compilador `pinkAphant/no-fake-doors`, cada programa generado se valida con glTF-Validator y las seis puertas físicas antes de publicarse, reduciendo la revisión manual.
- Prototipado rápido de arquitectura modular: la etapa 2 del entrenamiento cubre la retícula CubicWave C12, por lo que el modelo puede generar edificios modulares con interior hueco y aberturas transitables reales (jamba/dintel partidos).
- Generación de activos físicos para motores de juego: los `.glb` con `KHR_physics_rigid_bodies` e `KHR_implicit_shapes` pueden cargarse en visores y motores compatibles con extensiones Khronos sin post-procesado manual de colisionadores.
- Asistencia en docencia de CAD procedural: dado un brief, el modelo produce código `sand3d` legible y determinista que sirve como ejemplo ejecutable de CSG, lofts y articulaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas de entrenamiento: eval_loss = 0.5860 y 85,29 % de precisión de token en el split held-out por program-ID. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: ~15,2 GB en bfloat16 (safetensors); ~8,10 GB en Q8_0 GGUF.
- GPU recomendadas: A100 o H100 para bfloat16 con `device_map="auto"`; RTX 4070 Super 12 GB para el GGUF Q8_0 (rendimiento reportado de ~55 tok/s).
- Cabe en GPU de consumo: sí, en GPUs con 12 GB o más de VRAM usando el GGUF Q8_0 (RTX 4070 Super, RTX 3060 12 GB, RTX 4070 Ti, etc.). El bfloat16 requiere ~16 GB o más.
- Opciones de despliegue: `transformers` (bfloat16), `llama.cpp` y Ollama (GGUF Q8_0, con Modelfile ChatML incluido), `vLLM` (safetensors bfloat16), text-generation-inference (tag `text-generation-inference`), ZeroGPU Spaces.
- Latencia y throughput: ~55 tok/s en RTX 4070 Super 12 GB con Q8_0 según la model card; no se proporcionan datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Sand3D-KHR | 7.615.616.512 | no disponible | CAD procedural `sand3d` + KHR interactividad/física | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen2.5-Coder-7B-Instruct (base) | 7.615.616.512 | no disponible en la informacion proporcionada | Código general | Apache-2.0 | Hugging Face |
| Alternativas de generación CAD procedural | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento del modelo con alternativas de la misma categoría. La comparación con el modelo base es estructural (mismos parámetros y licencia), pero no se aportan métricas comparativas de calidad de código o de geometría.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés (`en`); no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Es un modelo altamente especializado: fuera del dominio `sand3d` y KHR su calidad como generador de código general no está evaluada y probablemente sea inferior a la del modelo base.
- Riesgo de alucinación: puede generar llamadas a APIs `sand3d` inexistentes o joints no declarados; por eso el autor recomienda el bucle de 6 puertas de honestidad física y la validación con glTF-Validator antes de usar los `.glb` en producción.
- El modelo asume unidades en milímetros enteros y suelo en z=0; briefs ambiguos pueden producir geometría que no pase las comprobaciones (suelo, anti-oblea, conectividad AABB, interior hueco).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación independiente por terceros.
- La licencia Apache-2.0 permite uso comercial, pero las extensiones Khronos y la librería `sand3d` pueden tener sus propias condiciones que conviene revisar por separado.
- El contexto máximo no se documenta en la información disponible; para briefs muy largos o programas extensos podría truncarse.
- La fecha de creación del repositorio (2026-12-06) es posterior a la fecha habitual de referencia; conviene verificar la integridad y procedencia de los pesos antes de desplegarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pifreak/Qwen2.5-Coder-7B-Sand3D-KHR
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Space de demostración ZeroGPU: https://huggingface.co/spaces/pifreak/No-Fake-Doors
- Compilador y workbench de código abierto: https://github.com/pinkAphant/no-fake-doors
- Dataset de referencia (mencionado en la model card): `Sandflow/sand3d-{articraft,cad,simready}` (no se proporciona URL directa)
