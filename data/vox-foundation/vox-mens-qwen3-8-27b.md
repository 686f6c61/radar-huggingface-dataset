# vox-foundation/vox-mens-qwen3.8-27b

## Resumen

Vox Mens 27B es un adaptador PEFT (QLoRA/rsLoRA) sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por vox-foundation para la generación y reparación de código en Vox (`.vox`), un lenguaje full-stack que compila a Rust y TypeScript y que define en un mismo fichero tablas de base de datos, consultas y mutaciones de backend, componentes de interfaz web y flujos de trabajo. El modelo resuelve un problema concreto: al ser Vox un lenguaje reciente, los modelos generalistas tienden a alucinar sintaxis de Rust o TypeScript que no compila, mientras que este ajuste se entrena sobre ejemplos `.vox` verificados.

El modelo cuenta con 26.895.998.464 parámetros reales en safetensors (aproximadamente 27B) y se distribuye como adaptador sobre el modelo base, con un tamaño de repositorio de 55,1 GB. Está pensado para despliegue local o en servidores privados de equipo, de modo que el código fuente no salga de la infraestructura propia, y se integra con Ollama, vLLM, Python, la CLI de Vox (`vox mens serve`) y los Inference Providers de Hugging Face.

La relevancia actual reside en su especialización vertical: no compite como modelo generalista, sino como herramienta de precisión para un DSL concreto, con un pass@1 declarado de 0,8654 en su banco de evaluación held-out de 52 ítems y una comprobación de regresión en modo thinking sobre GSM8K, MATH500 y un conjunto propio. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.8-27B) con adaptador PEFT QLoRA/rsLoRA |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA en entrenamiento; cuantizaciones de inferencia no especificadas en la informacion disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); compatible con Candle |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT sobre Qwen/Qwen3.8-27B (revision `37561816e66b5b9153b1b64c10968c18c1e6f4a0`), entrenado con QLoRA y rsLoRA. La arquitectura subyacente es un transformer decoder-only del que no se detallan en la informacion disponible ni el número de capas, ni las dimensiones ocultas, ni el mecanismo de atención concreto. El adaptador se distribuye en safetensors y la librería declarada es `peft`, con soporte de ejecución vía Candle según los tags del repositorio.

El entrenamiento se apoya en el dataset `vox-foundation/vox-mens-data-vox-lang`, compuesto por ejemplos `.vox` verificados, y la evaluación se realiza sobre `vox-foundation/vox-mens-eval-vox-lang-bench`. La model card menciona un estado de release "gate-passed" y una comprobación de regresión en modo thinking para verificar que el ajuste no degrada las capacidades de razonamiento del modelo base. No se especifican en la informacion disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla ninguna innovación técnica adicional más allá del uso de rsLoRA y de la integración con Candle para inferencia local.

## Capacidades

- Generación de código Vox (`.vox`): escribe funciones, tests, componentes de UI, consultas y mutaciones de backend en sintaxis Vox verificada.
- Reparación de código: corrige errores de compilación en ficheros `.vox` existentes, un caso de uso central según la model card.
- Generación de tests: produce bloques `@test` con aserciones, como se observa en los ejemplos del widget (test `smoke` con `assert(result is 3)`).
- Modo thinking: soporta razonamiento extendido con etiquetas think, verificado mediante pruebas de regresión sobre GSM8K y MATH500.
- Razonamiento matemático: accuracy declarada de 0,8516 en GSM8K y 0,6094 en MATH500 (porciones de 128 ítems).
- Conversacional: tag `conversational` en el repositorio, orientado a interacción multi-turno.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Multilingüe: solo inglés declarado (`language: en`).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Generación de código Vox en producción: el modelo escribe ficheros `.vox` completos con sintaxis verificada, evitando la confusión con Rust o TypeScript que sufren los modelos generalistas. Adecuado para equipos que adoptan Vox y necesitan asistencia fiable en el editor.
- Reparación automática de errores de compilación: dado un fichero `.vox` que no compila, el modelo propone correcciones sobre la sintaxis del lenguaje, integrándose en un pipeline de CI que detecte fallos y solicite el parche.
- Despliegue privado en infraestructura propia: al ejecutarse vía Ollama, vLLM, Python o `vox mens serve`, permite que el código fuente no salga de la organización, requisito habitual en entornos con propiedad intelectual sensible.
- Delegación desde un modelo cloud: según el esquema de la model card, un modelo grande en la nube diseña el producto a alto nivel y el 27B local escribe y repara el código `.vox`, reduciendo el coste por prompt en APIs de pago.
- Generación de tests unitarios Vox: produce bloques `@test` con aserciones verificables, útil para elevar la cobertura en proyectos Vox sin escribir tests manualmente.
- Asistencia en el editor para desarrolladores Vox: autocompletado y generación de fragmentos (funciones, componentes de UI, consultas de base de datos) dentro del IDE, con latencia local aceptable en GPUs de estación de trabajo.
- Migración de lógica existente a Vox: traducción de fragmentos de Rust o TypeScript a sintaxis Vox, aprovechando que el modelo conoce las construcciones del lenguaje (`fn`, `let mut`, `while`, `@test`, `assert`).

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| Vox held-out bench (52 items) | pass@1 (qwen3_non_thinking_codegen_v1) | 0,8654 (45/52) |
| gsm8k_think (128 items) | accuracy | 0,8516 |
| math500_think (128 items) | accuracy | 0,6094 |
| vox_think (128 items) | accuracy | 0,9922 |

La model card indica además una mejora respecto al punto de partida en el banco held-out: de 35/52 (67,3%) a 45/52 (86,5%). No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU o HumanEval, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un modelo de 26,9B parámetros, las estimaciones habituales serían aproximadamente 54 GB en FP16, 27 GB en cuantización de 8 bits y 14-16 GB en 4 bits, aunque estas cifras no las proporciona el autor.
- GPU recomendadas: la model card orienta el modelo a "workstation GPUs and private team servers"; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; dependería de la cuantización aplicada.
- Opciones de despliegue: Ollama, vLLM, Python, CLI de Vox (`vox mens serve`), Hugging Face Inference Providers y ejecución vía Candle.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vox Mens 27B | 26,9B | no disponible | pass@1 0,8654 en Vox held-out bench | apache-2.0 | Hugging Face, Ollama, vLLM, Candle |
| Qwen3.8-27B (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas generalistas de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables en la tarea específica de generación de código Vox, por lo que la comparativa cuantitativa no está disponible. La comparación natural es con el modelo base Qwen3.8-27B, sobre el que se aplica el adaptador; el autor declara una mejora de 67,3% a 86,5% en pass@1 sobre su banco held-out.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para Vox y su rendimiento en tareas generales de código o texto puede diferir del modelo base; no se han publicado evaluaciones generales.
- Solo inglés: el único idioma declarado es `en`, por lo que no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación: como todo modelo generativo, puede producir construcciones Vox inválidas o APIs inexistentes; la verificación mediante compilador es recomendable antes de aceptar código en producción.
- Benchmarks no verificados: los resultados del model-index tienen `verified: false` y las porciones de evaluación son pequeñas (52 ítems en el banco de código y 128 ítems en los de razonamiento), lo que limita la significación estadística.
- Longitud de contexto no documentada: no se especifica la ventana de contexto, lo que dificulta planificar su uso en ficheros `.vox` grandes o conversaciones largas.
- Dependencia del modelo base: al ser un adaptador PEFT, requiere descargar y cargar Qwen/Qwen3.8-27B además del adaptador, con el coste de almacenamiento y memoria asociado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B, que pueden imponer requisitos adicionales.
- Madurez del ecosistema: Vox es un lenguaje reciente y el modelo tiene un volumen de descargas bajo (268 en el momento de la consulta), por lo que la comunidad y el soporte son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vox-foundation/vox-mens-qwen3.8-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Documentación de modelos Mens: https://voxlang.org/reference/mens-models/
- Referencia del lenguaje Vox: https://voxlang.org
- Playground: https://huggingface.co/spaces/vox-foundation/vox-mens-playground
- Dataset de evaluación: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
