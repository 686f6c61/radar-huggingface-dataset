# Thox-ai/ThoxWork-Code-14B

## Resumen

ThoxWork-Code-14B es un paquete de configuración publicado por Thox-ai sobre los pesos de Qwen3-14B de Alibaba Cloud. No se trata de un modelo entrenado por Thox-ai: los pesos son byte a byte idénticos a los del modelo base Qwen3-14B, y el trabajo del autor se limita al perfil de sistema orientado a programación, un prompt pack para grupos de trabajo empresariales, la Knowledge Pack v0.1 (8 entradas verificadas en JSONL) y la documentación y empaquetado para Ollama.

El modelo resuelve un caso de uso concreto: asistentes de generación y revisión de código en entornos de empresa con aislamiento por grupos de seguridad, donde las operaciones entre grupos o entre sedes requieren una concesión de política explícita. El perfil de sistema incorpora ese marco de trabajo y ancla las respuestas sobre la plataforma Thox en la Knowledge Pack proporcionada.

Es relevante ahora porque demuestra una práctica creciente: publicar "modelos" en Hugging Face que en realidad son configuraciones reproducibles sobre un base model Apache-2.0, con métricas de despliegue medidas (throughput, huella de memoria, grounding) en lugar de benchmarks de capacidad. El repositorio no contiene pesos (0,0 GB), solo el Modelfile, el manifest y la Knowledge Pack.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-14B; no especificada en detalle en la model card) |
| Parametros totales | 14B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (contexto de ejecución verificado en el runner; el base Qwen3-14B soporta ventanas mayores, pero la medición se hizo a 8.192) |
| Tipos de cuantizacion | No disponible en la model card; el despliegue usa el tag `qwen3:14b` de Ollama (9,28 GB), cuya cuantización concreta no se detalla |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (tanto los pesos base como la configuración y el empaquetado) |
| Formato de pesos | Modelfile de Ollama; los pesos se descargan del base fijado por digest, no se alojan en el repo |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-14B, un transformer decoder-only de 14.000 millones de parámetros. La model card no aporta detalles adicionales sobre atención, capas ni configuración interna del base; toda la información arquitectónica relevante debe consultarse en la model card de Qwen/Qwen3-14B.

No hubo entrenamiento. Thox-ai declara explícitamente que no entrenó, afinó ni modificó los pesos: son byte a byte idénticos al release upstream. El trabajo del autor consiste en el perfil de sistema (system profile), el prompt pack empresarial, la Knowledge Pack v0.1 con 8 entradas públicas verificadas, la evaluación y el empaquetado. El base está fijado por digest `sha256:bdbd181c33f2ed1b31c972991882db3cf4d192569092138a7d29e973cd9debe8` (9,28 GB) en Ollama. No se documentan técnicas como RLHF, DPO ni decodificación especulativa propias de este paquete.

## Capacidades

- Generación de código: escritura, revisión y refactorización dentro del marco de grupos de trabajo definido en el perfil de sistema.
- Razonamiento multi-turno con contexto de hasta 8.192 tokens en la configuración evaluada.
- Grounding sobre la Knowledge Pack v0.1: responde preguntas sobre la plataforma Thox anclándose en pasajes verificados (8 de 8 temas acertados en la evaluación del autor).
- Marco de seguridad por grupos: trata cada grupo como dominio de seguridad aislado y exige concesión de política explícita para trabajo entre grupos o sedes.
- Respuesta a preguntas de "smoke test" de fábrica: principio de marca, verificación de topología (trampa de topología fabricada) y enrutamiento de peticiones frente a paralelismo tensorial.
- Capacidades heredadas de Qwen3-14B (tool calling, multilingüismo, matemáticas): no documentadas ni evaluadas en esta model card, por lo que no deben asumirse como validadas en este paquete.
- Idioma: únicamente inglés declarado.

## Casos de uso

- Asistencia a la revisión de código en equipos empresariales: el perfil de sistema aplica el marco de grupos aislados, de modo que el modelo señala cuándo un cambio cruza fronteras de grupo o sede y requiere aprobación de política, integrándose en flujos de pull request.
- Generación de código con contexto de plataforma: al anclarse en la Knowledge Pack v0.1, responde preguntas sobre la plataforma Thox con hechos verificados en lugar de improvisar, útil para onboarding de desarrolladores internos.
- Despliegue local en estaciones de trabajo: con 10,49 GB de huella a 8.192 de contexto, cabe en GPUs de gama consumer de 16 GB y permite ejecución en portátil o sobremesa vía Ollama sin depender de la nube.
- Asistentes acotados por dominio de seguridad: en aplicaciones anfitrionas que impongan control de acceso real, el modelo opera como asistente de un grupo concreto y escala peticiones intergrupales a la capa de política.
- Refactorización asistida en pipelines internos: la invocación `ollama run Thox-ai/thoxwork-code-14b` permite scripting y automatización de tareas de transformación de código en CI interno.
- Evaluación de configuraciones reproducibles: sirve como plantilla para equipos que quieran versionar un perfil de sistema y una knowledge pack sobre un base Apache-2.0, con manifest y digests auditables.
- Formación y demos de gobierno de datos: el lema "Your AI. Your Data. Your Rules." y el empaquetado local encajan en demostraciones de despliegue on-premise con datos que no salen de la organización.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de despliegue medidas por el autor el 2026-11-01 en una estación x86_64 con GPU de clase 16 GB y ejecución en host compartido. No hay resultados de MMLU, HumanEval, GSM8K ni similares.

| Métrica | Resultado | Condiciones |
|---|---:|---|
| Throughput (generación larga, 2.207 tokens) | 26,28 tok/s | Host compartido; el autor lo considera un suelo, no un perfil de estación dedicada |
| Huella del runner (contexto 8.192) | 10,49 GB | VRAM + RAM del sistema según planificación del runner |
| Preguntas smoke de fábrica | 3/3 | Principio de marca, trampa de topología, enrutamiento vs. paralelismo tensorial |
| Grounding de la Knowledge Pack | 8/8 temas | Respuestas ancladas en pasajes verificados |

Base fijado: `qwen3:14b`, digest `sha256:bdbd181c33f2ed1b31c972991882db3cf4d192569092138a7d29e973cd9debe8`, 9,28 GB. Carga correcta a 8.192 de contexto.

## Requisitos de hardware

- VRAM estimada: 10,49 GB de huella total del runner a 8.192 de contexto (VRAM más RAM del sistema combinadas según la planificación del runner); el base en Ollama ocupa 9,28 GB.
- GPU recomendadas: el autor midió en una GPU de clase 16 GB. Cualquier GPU con 16 GB o más (RTX 4080/4090, A100, H100) es adecuada; en GPUs de 12 GB habría que reducir contexto o recurrir a offload parcial a RAM.
- Cabe en GPU consumer: sí, en modelos de 16 GB de VRAM como mínimo para el contexto evaluado.
- Opciones de despliegue: Ollama es la vía oficial (`ollama run Thox-ai/thoxwork-code-14b`); también se puede construir localmente desde el repo con `ollama create`. No se documentan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: 26,28 tok/s en generación larga bajo host compartido; el autor advierte que es un suelo y que en hardware dedicado debería ser superior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxWork-Code-14B | 14B | 8.192 (evaluado) | Apache-2.0 | Modelfile Ollama | Configuración sobre Qwen3-14B; sin entrenamiento propio; pesos idénticos al base |
| Qwen/Qwen3-14B | 14B | No disponible en esta ficha | Apache-2.0 | Safetensors, GGUF, otros | Modelo base upstream; capacidades completas sin perfil ni knowledge pack |
| Alternativas de 14B para código | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la información proporcionada para establecer comparación de rendimiento |

La comparación de rendimiento con alternativas no está disponible: el autor no publica benchmarks de capacidad y no se han incluido resultados de otros modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son idénticos a Qwen3-14B; cualquier mejora atribuida al "modelo" proviene del prompt de sistema y de la Knowledge Pack, no de un ajuste fino.
- El repositorio no contiene pesos (0,0 GB): requiere descargar el base desde Ollama mediante el digest fijado.
- Solo inglés declarado; no hay evidencia de calidad en castellano ni en otros idiomas para este paquete concreto.
- Contexto evaluado de 8.192 tokens; no se documenta comportamiento con ventanas mayores en esta configuración.
- Riesgo de alucinación: el propio autor incluye una "trampa de topología fabricada" en su smoke test, lo que indica conciencia del riesgo; el grounding solo cubre los 8 temas de la Knowledge Pack v0.1.
- La Knowledge Pack es mínima (8 entradas, 4.652 bytes) y de alcance muy limitado; fuera de esos temas el modelo no tiene anclaje verificado.
- El marco de grupos y políticas es una convención de prompt: el control de acceso real debe imponerlo la aplicación anfitriona, no el modelo.
- Sin descargas ni likes en el momento de la consulta; sin validación independiente de las métricas del autor.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del base Qwen3-14B por separado.
- Throughput medido en host compartido: no debe tomarse como referencia de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxWork-Code-14B
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Ejecución en Ollama: `ollama run Thox-ai/thoxwork-code-14b`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
