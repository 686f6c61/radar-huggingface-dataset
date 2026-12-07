# Wasim0606/CyberWall-v1

## Resumen

CyberWall v1 es un ajuste fino (fine-tune) de tipo QLoRA sobre el modelo base Inkling 2 Mini, desarrollado por el usuario Wasim0606 y publicado en Hugging Face. Está orientado a ciberseguridad defensiva: revisión de evidencias de incidentes, propuesta de pasos de triaje y evaluación de si una llamada a herramienta solicitada por un agente de IA está autorizada por una política de seguridad suministrada. Se distribuye como un único archivo GGUF de 27,4 GB listo para inferencia de texto en un runtime llama.cpp compatible con Inkling.

El modelo cuenta con 26.070.390.272 parámetros totales (según los safetensors del repositorio) y se publica bajo licencia Apache-2.0, lo que permite uso comercial, modificación y redistribución. Es una versión temprana (v1) pensada para evaluación en flujos de trabajo de operaciones de seguridad, no como autoridad final de autorización. El autor advierte explícitamente que las decisiones de autorización deben recaer en una comprobación de política independiente o en revisión humana.

La relevancia actual radica en la creciente necesidad de modelos especializados que ayuden a los equipos de seguridad a procesar evidencias y a controlar qué acciones pueden ejecutar los agentes autónomos. CyberWall v1 aborda ambos frentes con un corpus curado internamente de 25.696 conversaciones de entrenamiento y 862 de validación, cubriendo investigación de incidentes, identidad y acceso, seguridad en la nube, remediación de vulnerabilidades, ingeniería de detección y autorización de herramientas de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Inkling 2 Mini; no se detalla la variante exacta en la informacion disponible) |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `-c 2048`) |
| Tipos de cuantizacion | Q8_0 en tensores de atencion y expertos del fine-tune; precision original del GGUF base en el resto; export "Mixed-Q8_0" |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `CyberWall-v1-5596-Mixed-Q8_0.gguf`, 27,4 GB) |

## Arquitectura y entrenamiento

CyberWall v1 se construye sobre Inkling 2 Mini, un modelo base publicado por Thinking Machines Lab y empaquetado en GGUF por Unsloth. El ajuste fino se realizó con QLoRA de rango 8 sobre un corpus de ciberseguridad curado internamente, guardando el checkpoint en el paso de optimizador 5.596. La exportación independiente fusiona los tensores de atención y de expertos del fine-tune a escala LoRA 1.0 y los almacena en Q8_0, mientras que el resto de tensores conservan la precisión original del GGUF base. La mención a "expert tensors" sugiere una arquitectura con componentes tipo mezcla de expertos (MoE) en el modelo base, aunque la model card no detalla la configuración exacta.

El corpus de entrenamiento contiene 25.696 conversaciones de entrenamiento y 862 de validación reservada, cubriendo investigación de incidentes, identidad y acceso, seguridad en la nube, remediación de vulnerabilidades, ingeniería de detección y autorización de herramientas de agentes. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset, y los archivos de entrenamiento son privados. El autor indica que la evaluación más amplia se realizó sobre un adaptador separado con distinto almacenamiento de pesos y perfiles con más de una escala de adaptador, por lo que los resultados no son directamente trasladables a esta exportación independiente. En una prueba de humo local de autorización de herramientas, el modelo denegó correctamente una acción no aprobada.

## Capacidades

- Generación de texto orientada a ciberseguridad defensiva: revisión de evidencias de incidentes y propuesta de pasos de triaje.
- Evaluación de autorización de llamadas a herramientas de agentes de IA frente a una política suministrada (tool authorization).
- Producción de salidas estructuradas (structured output) para respuestas y decisiones de autorización, aunque el autor reconoce que pueden ser incompletas o estar mal formateadas.
- Soporte de conversación multi-turno en el runtime llama.cpp (`llama-server`).
- Cobertura temática: investigación de incidentes, identidad y acceso, seguridad en la nube, remediación de vulnerabilidades e ingeniería de detección.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan en la información disponible capacidades de visión, audio, modo thinking explícito ni function calling nativo más allá de la evaluación de autorización de herramientas.

## Casos de uso

- Triaje de incidentes de seguridad: el modelo puede revisar evidencias aportadas en la conversación y proponer pasos de investigación priorizados, adecuado por su ajuste específico sobre corpus de investigación de incidentes.
- Autorización de acciones de agentes de IA: dado un agente que solicita una llamada a herramienta y una política de seguridad, el modelo evalúa si la acción está permitida, como paso previo a una comprobación de política independiente o revisión humana.
- Revisión de identidad y acceso: análisis de eventos de autenticación y permisos para detectar accesos anómalos, apoyándose en el corpus de identidad y acceso del entrenamiento.
- Seguridad en la nube: interpretación de configuraciones y hallazgos de nube para proponer remediaciones, dentro de un flujo con validación humana.
- Remediación de vulnerabilidades: generación de recomendaciones de parcheo y priorización a partir de descripciones de vulnerabilidades suministradas por el analista.
- Ingeniería de detección: ayuda a redactar y revisar reglas de detección, con verificación posterior contra el entorno real.
- Asistente local de operaciones de seguridad: despliegue en un servidor llama.cpp en la red interna (`llama-server` con `--host 127.0.0.1`) para consultas de analistas sin salir del perímetro, gracias a su formato GGUF autocontenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una prueba de humo local de autorización de herramientas en la que el modelo denegó correctamente una acción no aprobada, sin cifras cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 27,4 GB en Q8_0 mixto; se necesita al menos esa cantidad de memoria (GPU o RAM del sistema) para cargarlo, más overhead del runtime y de la caché KV.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, una GPU con 32 GB o más (por ejemplo, A100 40 GB, H100, o varias GPUs consumer) sería necesaria para mantener el modelo completo en VRAM.
- Cabe en GPU consumer: no de forma holgada con 27,4 GB en Q8_0; sería necesario recurrir a offloading a RAM o a cuantizaciones menores no publicadas en esta release.
- Opciones de despliegue: llama.cpp (`llama-server`) con un build compatible con Inkling 2 Mini, según el comando de la model card: `llama-server -m CyberWall-v1-5596-Mixed-Q8_0.gguf --host 127.0.0.1 --port 8080 -c 2048 -np 1 --no-ui-mcp-proxy`. No se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada. La siguiente tabla recoge únicamente los datos disponibles del modelo y del base declarado.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CyberWall v1 | 26.070.390.272 | no disponible | Apache-2.0 | GGUF | Fine-tune QLoRA de ciberseguridad defensiva |
| Inkling 2 Mini (unsloth) | no disponible | no disponible | Apache-2.0 | GGUF | Modelo base empaquetado por Unsloth |
| Alternativas de ciberseguridad de tamano similar | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- El autor advierte que la v1 puede malinterpretar evidencias, recomendar la acción equivocada o devolver respuestas incompletas o mal formateadas; hay que verificar sus recomendaciones contra evidencias y políticas antes de actuar.
- Las decisiones de autorización deben recaer en una comprobación de política independiente o en revisión humana; el modelo no es una autoridad final.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: reconocido implícitamente por el autor al indicar posibles malinterpretaciones de evidencias y recomendaciones erróneas.
- Limitaciones de idioma: solo inglés según la model card.
- Limitaciones de contexto: la longitud de contexto no está documentada; el ejemplo de arranque usa `-c 2048`, lo que sugiere un uso con ventanas modestas en esa configuración.
- Restricciones de licencia: los pesos fusionados son Apache-2.0 y permiten uso comercial, modificación y redistribución; sin embargo, el modelo base remite a la Model Acceptable Use Policy de Thinking Machines Lab, que aborda el uso de pesos modificados y debe revisarse.
- Los archivos de entrenamiento son privados, lo que limita la reproducibilidad y la auditoría del ajuste.
- La evaluación amplia se realizó sobre un adaptador separado con distinto almacenamiento de pesos y escalas de adaptador, por lo que no es directamente extrapolable a esta exportación independiente.
- Es una versión temprana (v1); el autor prevé una v2 con mayor cobertura defensiva, mejor uso de evidencias en varios pasos y respuestas estructuradas más fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wasim0606/CyberWall-v1
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Inkling-2-Mini
- GGUF base empaquetado por Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Guía de runtime de Inkling 2 Mini (Unsloth): https://unsloth.ai/docs/models/inkling-2-mini
- Model Acceptable Use Policy de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
