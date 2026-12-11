# TheSlavvv/Qwen3.5-2B-MandarinAgent

## Resumen

Qwen3.5-2B-MandarinAgent es un ajuste fino mediante LoRA del modelo Qwen3.5-2B en su variante "abliterated" (es decir, con los mecanismos de rechazo neutralizados) publicado por el usuario TheSlavvv. El modelo parte de la arquitectura transformer decoder-only multimodal de Qwen3.5, con 2.213.241.664 parámetros reales según los pesos en safetensors, y se distribuye bajo licencia Apache 2.0. La pipeline declarada en Hugging Face es image-text-to-text, aunque el ajuste se centra en texto y uso de herramientas.

El objetivo del fine-tune es reforzar tres lenguajes de programación concretos (Java, Rust y Luau, el dialecto de Lua usado en Roblox) y, sobre todo, el comportamiento agéntico: generación de esquemas JSON de herramientas, function calling, planificación multi-paso, recuperación ante errores de herramienta y automatización de Windows 10/11 mediante PowerShell, servicios, registro, firewall, winget y tareas programadas. El entrenamiento se realizó sobre 2.750 ejemplos sintéticos con un adaptador LoRA de rango 16 fusionado en el checkpoint base.

Es relevante ahora porque muestra un patrón habitual en el ecosistema open source: adaptaciones pequeñas y muy especializadas sobre modelos de 2B para tareas de agente y automatización local, sacrificando precisión general a cambio de un formato de tool calling mucho más fiable. El propio autor advierte que no sustituye a un modelo de 4B o superior en razonamiento difícil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen3.5 (base multimodal) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | la definida por el modelo base (no especificada en la model card) |
| Tipos de cuantizacion | no disponible oficialmente; el autor reporta pruebas en Q4_K_M con llama.cpp |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,4 GB); compatible con transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 decoder-only con capacidades multimodales de entrada (pipeline image-text-to-text), aunque el ajuste se aplica exclusivamente sobre texto. Sobre el checkpoint intermedio huihui-ai/Huihui-Qwen3.5-2B-abliterated se entrenó un adaptador LoRA en todas las capas lineales con r=16, alpha=32, dropout 0,05, enmascaramiento solo de tokens del asistente, longitud máxima 768, batch efectivo 8, una época y learning rate 5e-5, en una única GPU de 12 GB. El adaptador se fusionó posteriormente en el checkpoint abliterated.

El conjunto de entrenamiento son 2.750 ejemplos sintéticos generados por plantillas: 600 de Java, 600 de Rust, 450 de Luau, 800 agénticos (400 de ellos centrados en Windows) y 300 generales. El dataset y el código de entrenamiento no se han publicado. Los datos pasaron por comprobaciones de esquema y de privacidad, sin datos personales, credenciales, rutas privadas ni dominios privados. No se aplicó RLHF ni DPO; el estilo de respuesta sin rechazos ni moralización proviene del checkpoint abliterated intermedio.

## Capacidades

- Generación de código en Java (streams, genéricos, concurrencia, records, comportamiento de la JVM).
- Generación de código en Rust (ownership, lifetimes, manejo de errores, iteradores, smart pointers).
- Generación de código en Luau (metatablas, anotaciones de tipo, APIs de Roblox, rendimiento).
- Tool calling con esquemas JSON: el ajuste mejora notablemente la validez del formato de invocación frente al modelo base.
- Planificación multi-paso y recuperación ante errores de herramienta.
- Automatización de Windows 10/11: PowerShell, servicios, lectura de registro, firewall, winget y tareas programadas.
- Explicación de algoritmos, análisis de complejidad, revisión de código y preguntas de arquitectura.
- Conversación multi-turno en inglés.
- Entrada de imágenes según la pipeline declarada (image-text-to-text), aunque el ajuste no la refuerza.
- Sin mecanismos de rechazo añadidos por el ajuste (herencia del base abliterated).

## Casos de uso

- Automatización de tareas de administración en Windows: el modelo puede generar scripts de PowerShell para consultar servicios, leer claves del registro o crear tareas programadas, con la ventaja de que su formato de tool calling es fiable para encadenar pasos. El autor recomienda ejecutar primero en modo dry-run.
- Asistente de codificación en Rust para proyectos pequeños: útil para generar esqueletos con ownership y lifetimes correctos, aunque la tasa de compilación medida es baja (1/20), por lo que requiere revisión humana.
- Generación de código Luau para Roblox: el ajuste cubre metatablas, anotaciones de tipo y APIs del motor, adecuado para prototipado rápido de scripts de juego.
- Integración en pipelines de agentes con function calling: su mejora en validez de esquema (15/20 frente a 0/20 del base) lo hace apto como nodo de decisión de herramientas en flujos orquestados, siempre con validación posterior.
- Enseñanza y ejemplos de Java: puede explicar streams, genéricos y concurrencia, aunque con riesgo de errores factuales por su tamaño.
- Revisión de código y análisis de complejidad en entornos con recursos limitados: al caber en una GPU de 12 GB, permite desplegar un revisor local sin depender de APIs externas.
- Prototipado de asistentes conversacionales en inglés con contexto multi-turno, dado su formato de chat y su pipeline conversacional.

## Benchmarks y rendimiento

El autor publica una comparación local con el mismo runtime (llama.cpp) y cuantización Q4_K_M. Son comprobaciones de sanidad, no resultados de leaderboard.

| Benchmark | Qwen3.5-2B | Huihui abliterated | MandarinAgent |
|---|---:|---:|---:|
| HumanEval pass@1 (40 tareas) | 25/40 | 25/40 | 19/40 |
| Tool-call válido / correcto (20) | 0/20 / 0/20 | 0/20 / 0/20 | 15/20 / 5/20 |
| Java compila (20) | 6/20 | 6/20 | 0/20 |
| Rust compila (20) | 4/20 | 2/20 | 1/20 |

El patrón es claro: el ajuste mejora mucho la validez del formato de tool calling (de 0/20 a 15/20) y empeora la precisión general de código (HumanEval de 25/40 a 19/40; Java de 6/20 a 0/20). No se ejecutaron benchmarks estandarizados como MMLU o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 4,4 GB solo de pesos más overhead; en Q4_K_M, alrededor de 1,5-2 GB, lo que permite ejecución en GPUs consumer modestas.
- GPU recomendadas: cualquier GPU con 8 GB o más en FP16 (RTX 3060 Ti, RTX 4060, RTX 4090); en cuantización Q4 cabe en GPUs de 4-6 GB e incluso en CPU.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas, especialmente con cuantización.
- Opciones de despliegue: transformers (con `trust_remote_code=True` y `use_kernels=False`, requisito en Windows), llama.cpp (usado por el autor en sus pruebas), y previsiblemente vLLM, TGI u Ollama si se generan los formatos correspondientes.
- Latencia y throughput: no disponibles de forma oficial; el autor no publica métricas de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-MandarinAgent | 2,2B | el del base | 15/20 válido (local) | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | 2B | el del base | 0/20 válido (local) | Apache 2.0 | Hugging Face |
| Huihui-Qwen3.5-2B-abliterated | 2B | el del base | 0/20 válido (local) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (referencia del autor) | ~4B | el del base | no disponible | Apache 2.0 | Hugging Face |

La comparativa directa con el base y el intermedio abliterated muestra que el valor del ajuste está concentrado en el formato de tool calling, no en la precisión de código. Frente a un modelo de 4B, el propio autor indica que este checkpoint no es un sustituto para razonamiento difícil.

## Limitaciones y advertencias

- Con 2B parámetros comete errores factuales en explicaciones de código y planificación multi-paso; el código generado debe revisarse siempre.
- El checkpoint base abliterated puede producir salidas inseguras o incorrectas; los scripts de PowerShell deben ejecutarse primero en modo dry-run.
- No se ejecutó ningún benchmark estandarizado; la pérdida en el conjunto de validación es en distribución y no representativa.
- El dataset y el código de entrenamiento no son públicos, lo que dificulta la reproducibilidad.
- El idioma declarado es únicamente inglés; no hay soporte multilingüe verificado pese al nombre "MandarinAgent".
- La licencia Apache 2.0 permite uso comercial, pero al ser un derivado modificado conviene conservar los avisos de atribución del modelo base y del intermedio.
- La longitud de contexto no está especificada en la model card; depende del modelo base.
- El uso de `trust_remote_code=True` implica ejecutar código del repositorio, con el riesgo asociado.
- La pipeline image-text-to-text está declarada pero el ajuste no refuerza capacidades de visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheSlavvv/Qwen3.5-2B-MandarinAgent
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Checkpoint intermedio abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated
- Autor del fine-tune: https://huggingface.co/TheSlavvv
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
