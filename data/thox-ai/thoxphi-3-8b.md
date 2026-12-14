# Thox-ai/ThoxPhi-3.8B

## Resumen

ThoxPhi-3.8B es un modelo de lenguaje de 3.800 millones de parámetros desarrollado por THOX.ai mediante fine-tuning del modelo base microsoft/Phi-4-mini-instruct. El ajuste se realizó con un adaptador LoRA de rango 32 entrenado sobre el corpus de factualidad propietario "THOX Wave B" (publicado como dataset Thox-ai/thox-factory-sft-v5) y posteriormente fusionado con los pesos completos en bf16. El objetivo declarado es que el modelo responda preguntas sobre productos y empresa de THOX a partir de hechos canónicos, rechace aquello que la compañía no ha publicado y se detenga en lugar de fabricar respuestas.

El modelo se posiciona como el asistente insignia de la línea ThoxMini y como payload de host para ThoxKey/ThoxBeam: ThoxKey no ejecuta el modelo en el dispositivo, sino que es servido desde el host (ThoxBeam). La arquitectura subyacente es la de Phi-4-mini, un transformer decoder-only denso con atención de longitud de contexto de 128.000 tokens según la especificación de Microsoft; el repo incluye pesos safetensors en bf16, dos cuantizaciones GGUF (Q4_K_M y Q8_0) y un Modelfile para Ollama.

El estado declarado por el autor es "BASELINE ESTABLISHED — NOT PROMOTED": el modelo obtiene 47 de 49 en el conjunto de desarrollo GATE49 (empatando con el mejor de la flota) pero solo 3 de 6 en la sonda insignia, por lo que no se ha promocionado. La licencia es MIT y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-4-mini de Microsoft), fine-tuning LoRA r32 fusionado |
| Parametros totales | 3,8 B (según el autor; recuento no verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Phi-4-mini soporta 128.000 tokens) |
| Tipos de cuantizacion | bf16 (safetensors), GGUF Q4_K_M, GGUF Q8_0 |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (2 shards, bf16), GGUF (Q4_K_M, Q8_0), Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de microsoft/Phi-4-mini-instruct, un transformer decoder-only denso de aproximadamente 3,8 B de parámetros. Sobre esa base, THOX entrenó un adaptador LoRA de rango 32 sobre el corpus de factualidad "THOX Wave B" (dataset Thox-ai/thox-factory-sft-v5) y lo fusionó con los pesos completos en bf16 en el propio repositorio de THOX. El repositorio de pesos fusionados original (Thox-ai/ThoxPhi-3.8B-Merged) se conserva como registro de build.

El ajuste está orientado a un comportamiento concreto: responder preguntas sobre productos y empresa de THOX a partir de hechos canónicos, declinar lo no publicado y detenerse en lugar de divagar hacia la fabricación. Según la model card, Phi-4-mini fue la elección "insignia" tras ganar la evaluación interna de THOX y el retest "thinking-off" del 28 de octubre de 2026 en finalización de tareas y enrutamiento de herramientas. La configuración desplegada incluye el adaptador fusionado junto con un system prompt de hechos de dispositivo ("grounded device-facts system prompt"), nunca el modelo desnudo. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en inglés, orientada a preguntas y respuestas sobre productos y empresa de THOX.
- Cumplimiento de instrucciones con comportamiento de rechazo: declina preguntas sobre hechos no publicados por THOX en lugar de inventar.
- Enrutamiento de herramientas (tool routing), evaluado en el retest interno de THOX del 28 de octubre de 2026.
- Finalización de tareas multi-turno en el contexto del asistente de dispositivo ThoxMini.
- Capacidad de razonamiento y conocimiento general heredada de Phi-4-mini-instruct (matemáticas, código, razonamiento), aunque el fine-tuning se centró en factualidad de producto.
- Despliegue local-first: disponible en Ollama con Modelfile incluido, y compatible con endpoints de text-generation-inference.
- No se declaran capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Asistente de producto en el dispositivo ThoxMini: el modelo responde preguntas sobre especificaciones, funciones y disponibilidad de los productos THOX a partir de hechos canónicos, y declina lo no publicado; es el caso de uso declarado como insignia.
- Atención al cliente con contención de alucinaciones: al estar ajustado para detenerse en lugar de fabricar, es adecuado para flujos donde una respuesta incorrecta sobre producto o empresa tiene coste reputacional o legal.
- Payload de host para ThoxKey/ThoxBeam: ThoxKey no ejecuta modelo en el dispositivo; este build es el payload que el host sirve a través de la malla, de modo que un solo modelo insignia cubre el slot ThoxMini y el slot ThoxKey.
- Despliegue en hardware de borde y consumer: las cuantizaciones Q4_K_M (2,49 GB) y Q8_0 (4,08 GB) permiten ejecución local en GPU de consumo y en CPU, adecuado para entornos sin infraestructura de servidor.
- Enrutamiento de herramientas en agentes ligeros: el modelo fue evaluado en tool routing, por lo que puede integrarse como planificador de llamadas a funciones en pipelines de agentes con presupuesto de cómputo reducido.
- Base para fine-tuning vertical: al ser MIT y de tamaño contenido, sirve como punto de partida para adaptaciones LoRA sobre dominios factuales propios (catálogos, políticas internas, documentación de producto).
- Prototipado rápido con Ollama: el Modelfile incluido permite `ollama run` directo para validar conversaciones multi-turno antes de integrar en producción.

## Benchmarks y rendimiento

| Evaluación | Resultado | Referencia |
|---|---|---|
| GATE49 (conjunto de desarrollo, 49 preguntas) | 47/49 | Empata con el mejor de la flota THOX |
| Sonda insignia (6 prompts) | 3/6 | Requiere 6/6 para promoción; no promocionado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de GATE49 y de la sonda insignia son evaluaciones internas de THOX sin comparación pública con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en bf16 (pesos de 7,67 GB más overhead de activaciones y KV cache); unos 3-4 GB en Q4_K_M (2,49 GB de pesos); unos 5 GB en Q8_0 (4,08 GB de pesos).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti/4060 Ti en adelante); para Q4_K_M basta con 4-6 GB, por lo que cabe en GTX 1650, RTX 3050 y similares. En servidor, A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones GGUF; en bf16 en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 y equivalentes.
- Opciones de despliegue: Ollama (Modelfile incluido), llama.cpp con los GGUF, transformers con safetensors, text-generation-inference (tag endpoints_compatible), vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxPhi-3.8B | 3,8 B | no disponible | MIT | Hugging Face, Ollama | Fine-tuning factual de Phi-4-mini; GATE49 47/49, sonda 3/6 |
| microsoft/Phi-4-mini-instruct | ~3,8 B | 128.000 tokens | MIT | Hugging Face | Modelo base; conocimiento general, sin ajuste factual de THOX |
| Llama 3.2 3B Instruct | 3,2 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, Ollama | Alternativa de tamaño similar con licencia restrictiva para algunos usos |
| Qwen2.5 3B Instruct | 3,1 B | 32.768 tokens | Apache 2.0 | Hugging Face, Ollama | Multilingüe, sin ajuste factual vertical |

La comparación de rendimiento con alternativas no está disponible: THOX solo publica evaluaciones internas (GATE49 y sonda insignia) sin resultados de benchmarks estándar que permitan comparación directa.

## Limitaciones y advertencias

- Estado no promocionado: el propio autor declara "BASELINE ESTABLISHED — NOT PROMOTED"; la sonda insignia está en 3/6 y se requiere 6/6 para promoción. No debe tratarse como un modelo validado para producción crítica.
- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; el fine-tuning sobre un corpus factual de una sola empresa puede introducir sesgo hacia sus productos y puntos de vista.
- Alucinación: el ajuste busca reducirla mediante rechazo de lo no publicado, pero no hay métricas públicas de tasa de alucinación; la sonda insignia fallida (3/6) sugiere que el comportamiento no está completamente resuelto.
- Contexto: la longitud de contexto efectiva tras el fine-tuning no está documentada; aunque el base soporta 128.000 tokens, el adaptador se entrenó sobre un corpus específico y podría degradar el rendimiento en contextos muy largos.
- Dependencia de configuración: el autor indica que el modelo se despliega con un system prompt de hechos de dispositivo y "nunca desnudo"; usarlo sin esa configuración puede degradar la factualidad.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el modelo base Phi-4-mini también es MIT, por lo que no hay obligaciones de atribución más allá de la propia licencia.
- Recuento de parámetros no verificado: el tamaño de 3,8 B es la cifra declarada por el autor; el recuento no está verificado de forma independiente.
- Model card con contenido promocional y notas del fundador: parte del README es material de marca (eslóganes, notas sobre "DigitalHumans") que no constituye documentación técnica verificable.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxPhi-3.8B
- Repositorio de pesos fusionados: https://huggingface.co/Thox-ai/ThoxPhi-3.8B-Merged
- Dataset de fine-tuning: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
