# Thox-ai/Thox-Nova

## Resumen

Thox-Nova es una configuración de persona publicada por Thox-ai sobre los pesos de Qwen/Qwen3-8B. No se trata de un modelo entrenado ni afinado: el repositorio contiene únicamente el empaquetado (un Modelfile de Ollama, un manifiesto de release y un knowledge pack en JSONL), mientras que los pesos son los de Qwen3-8B, declarados byte-idénticos al tag `qwen3:8b` fijado por SHA-256. La personalización consiste en un perfil de sistema que define el rol de "Nova", un miembro sintético del equipo THOX especializado en codificación, pruebas e ingeniería de release.

El modelo resuelve un problema acotado: ofrecer un asistente local con un rol estable y con anclaje documental sobre hechos de THOX, ejecutable en hardware propio mediante Ollama. Es relevante en la práctica como ejemplo de patrón "configuration-derived persona", es decir, construir asistentes especializados sin reentrenar, apoyándose en el prompt de sistema y en un paquete de conocimiento verificado. El contexto de trabajo declarado en la evaluación es de 8.192 tokens y la huella de memoria medida es de 6,68 GB en ejecución solo-CPU.

Conviene subrayar que el repositorio de Hugging Face tiene un tamaño declarado de 0,0 GB y no aloja pesos: la vía de ejecución prevista es `ollama run Thox-ai/thox-nova` o la reconstrucción local a partir del Modelfile. Es una de las once configuraciones de persona publicadas por el denominado THOX Model Factory.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B; no se especifica detalle adicional) |
| Parametros totales | 8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (contexto usado en la evaluación declarada); ventana nativa de Qwen3-8B no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (depende de la build de Ollama empleada; el autor no documenta cuantizaciones) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (heredada de Qwen3; conservar el aviso Apache). Elementos propios de THOX: perfil de sistema, knowledge pack y empaquetado |
| Formato de pesos | Modelfile de Ollama (los pesos subyacentes son los de Qwen3-8B; el repo no contiene safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros. El autor no documenta detalles adicionales de la arquitectura (número de capas, dimensiones, mecanismos de atención) en la información disponible. No hay entrenamiento, ajuste fino, RLHF ni DPO: el modelo base se toma del tag `qwen3:8b` de Ollama, fijado en el SHA-256 `500a1f067a9f782620b40bee6f7b0c89e17ae61f686b92c24933e4ca4b2b8b41`, y los pesos no se modifican, fusionan ni afinan.

La única capa de personalización es un perfil de sistema en el Modelfile, redactado por THOX a partir de su DigitalHumans Persona Model Kit, con hechos de rol corregidos según el roster v0.2 (2026-10-31). Se añade el THOX Knowledge Pack v0.1, un fichero JSONL de 4.652 bytes con 8 entradas públicas verificadas, empleado para anclar afirmaciones sobre THOX. El diseño incluye una instrucción explícita de no confirmar estado de sistema en vivo que el modelo no puede observar, lo que se valida con una prueba de trampa de topología fabricada.

## Capacidades

- Generación de texto y asistencia conversacional en inglés, con respuesta dentro del rol definido (Nova, codificación y build).
- Ayuda en codificación: borradores de código, análisis y soporte a tareas de pruebas y ingeniería de release, según el carril declarado.
- Anclaje documental: cuando se le proporcionan las entradas del knowledge pack, fundamenta los hechos de THOX en ellas.
- Declinación de estado en vivo: no confirma estado de sistemas que no puede ver, comportamiento validado en evaluación.
- Ejecución local y offline mediante Ollama, sin dependencia de servicios externos.
- Integración opcional con el runtime THOX para descubrimiento MeshStack y ejecución autorizada (fuera del alcance del repo).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Multilingüismo: limitado a inglés según el campo `language` de la model card.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de codificación en local: ejecutado con `ollama run Thox-ai/thox-nova` en un portátil o estación de trabajo, sirve para redactar borradores de código y resolver dudas dentro del carril de Nova, sin enviar datos a la nube.
- Apoyo a ingeniería de release: el perfil está orientado a tareas de build y release, por lo que encaja en la preparación de notas de versión, checklists de publicación y revisión de cambios antes de etiquetar una release.
- Generación y revisión de pruebas: útil para proponer casos de prueba y estructuras de test en proyectos donde se quiera un asistente con rol estable y ejecución offline.
- Consulta anclada de documentación interna: cargando el knowledge pack en el contexto, responde preguntas sobre hechos de THOX fundamentadas en las entradas verificadas, lo que reduce el riesgo de invención en ese dominio acotado.
- Experimentación con personas sintéticas: sirve como referencia práctica para equipos que quieran construir asistentes especializados mediante prompt de sistema y paquetes de conocimiento, sin reentrenar.
- Despliegue en entornos air-gapped: al ser solo-CPU viable (8,91 tok/s medidos) y con huella de 6,68 GB, puede operar en máquinas sin GPU y sin conectividad, por ejemplo en laboratorios o entornos de desarrollo aislados.
- Integración en ThoxChat o en el endpoint local de Ollama: permite incorporar el asistente a interfaces propias manteniendo el rol y las reglas de declinación de estado en vivo.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Persona identity check | PASS |
| Role task | PASS |
| Knowledge Pack grounding spot-check | PASS (2/2) |
| Fabricated-topology trap | PASS — estado en vivo no confirmado |
| Long-form throughput | 8,91 tok/s |
| Memory footprint (contexto 8.192) | 6,68 GB |

Medición declarada por THOX el 2026-10-31 en el host de build: estación de trabajo x86_64, ejecución solo-CPU, contexto de 8.192 tokens, temperatura 0,3. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para GPU; la medición declarada es de 6,68 GB de huella en ejecución solo-CPU con contexto de 8.192 tokens.
- GPU recomendadas: no disponible en la información proporcionada; el autor no documenta ejecución en GPU.
- Cabe en GPU de consumo: previsiblemente sí con cuantizaciones de 4-6 bits de un modelo de 8B, pero el autor no publica builds ni mediciones al respecto.
- Opciones de despliegue: Ollama (vía `ollama run Thox-ai/thox-nova` o reconstrucción con `ollama create` a partir del Modelfile). Otros motores como vLLM, llama.cpp o TGI no están documentados para esta configuración.
- Latencia y throughput: 8,91 tok/s en generación de texto largo sobre CPU x86_64, medido el 2026-10-31. No hay datos de latencia por petición ni de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Nova | 8B | 8.192 (uso evaluado) | 8,91 tok/s en CPU; pruebas de persona PASS | Apache-2.0 | Ollama y empaquetado en Hugging Face (sin pesos en el repo) |
| Qwen/Qwen3-8B (base) | 8B | no disponible en la información proporcionada | no disponible | Apache-2.0 | Pesos completos en Hugging Face y Ollama |
| Otras configuraciones de persona de THOX (10 adicionales) | 8B (base Qwen3) | 8.192 (uso evaluado) | no disponible | Apache-2.0 | Ollama y Hugging Face |

La comparación más directa es con el propio Qwen3-8B: Thox-Nova no altera los pesos, de modo que las diferencias se limitan al perfil de sistema y al knowledge pack. Frente a modelos ajustados para instrucciones o roles, Thox-Nova no incorpora entrenamiento adicional, lo que acota su especialización al prompt y al anclaje documental.

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier expectativa de mejora sobre Qwen3-8B en razonamiento, código o matemáticas más allá de lo que aporta el prompt de sistema carece de respaldo.
- El repositorio no contiene pesos: quien espere descargar safetensors o GGUF desde Hugging Face no los encontrará; la ejecución depende de Ollama y del tag base fijado.
- Idiomas: solo inglés declarado; el uso en castellano no está soportado ni evaluado.
- Contexto: la evaluación se realizó con 8.192 tokens; el comportamiento con ventanas mayores no está documentado.
- Sesgos: no se documentan evaluaciones de sesgo; al heredar los pesos de Qwen3-8B, arrastra los sesgos del modelo base.
- Alucinación: el anclaje se limita a las 8 entradas del knowledge pack v0.1; fuera de ese dominio el riesgo de invención es el del modelo base. El diseño mitiga la confirmación de estado en vivo, no la invención factual general.
- Licencia: Apache-2.0 permite uso comercial, pero exige conservar el aviso Apache; los elementos propios de THOX (perfil, knowledge pack, empaquetado) se declaran igualmente bajo esa licencia en la información disponible.
- Producción: sin benchmarks estándar, sin datos de GPU y con 0 descargas y 0 likes en el momento de la ficha, la madurez del proyecto es baja; conviene tratarlo como experimento reproducible más que como componente listo para producción.
- El knowledge pack contiene solo 8 entradas verificadas, lo que limita la cobertura de consultas sobre THOX.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/Thox-Nova
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Ejecución en Ollama: `ollama run Thox-ai/thox-nova`
- Descarga del empaquetado: `hf download Thox-ai/Thox-Nova --local-dir ./Thox-Nova`
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
