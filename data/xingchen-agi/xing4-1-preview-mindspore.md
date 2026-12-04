# XingChen-AGI/Xing4.1-Preview-MindSpore

## Resumen

Xing4.1-Preview-MindSpore es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por China Telecom Artificial Intelligence Technology (Beijing) Co., Ltd., dentro de la familia Xing (anteriormente conocida como TeleChat). Se distribuye en este repositorio en su variante para el framework MindSpore, mientras que la version en formato PyTorch para Hugging Face Transformers se publica en un repositorio separado. El modelo cuenta con 285.000 millones de parametros totales y 17.000 millones de parametros activos por token, y esta disenado especificamente para tareas de codigo agentico y flujos de trabajo de agentes de largo horizonte, con una ventana de contexto nativa de 1 millon de tokens.

La relevancia tecnica del modelo radica en su co-diseno hardware-software para los aceleradores Ascend 910C: la arquitectura se ha moldeado para aprovechar la elevada proporcion de computo matricial (unidades Cube) y las limitaciones de computo vectorial de dichos chips, en lugar de portar un modelo preexistente. Para ello combina Multi-head Latent Attention (MLA) con DeepSeek Sparse Attention (DSA), y el entrenamiento se ha llevado a cabo con 8.192 chips Ascend 910C sobre el framework MindSpore.

El modelo se posiciona como una alternativa de frontera para despliegues en infraestructura nacional china y para integraciones con arneses de agentes populares (Codex, OpenCode, Pi, Claude Code, WorkBuddy). Su licencia Apache 2.0 facilita la adopcion comercial, aunque el repositorio ocupa 573,2 GB y esta orientado a infraestructura de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA + DeepSeek Sparse Attention (DSA) |
| Parametros totales | 285.000 millones |
| Parametros activos | 17.000 millones por token |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MindSpore (variante PyTorch en repositorio separado) |
| Capas | 45 |
| Hidden size | 4096 |
| Dense FFN intermediate | 18432 |
| Framework de entrenamiento | MindSpore |
| Hardware de entrenamiento | 8.192 Ascend 910C |
| Tamano del repositorio | 573,2 GB |

## Arquitectura y entrenamiento

Xing4.1-Preview emplea una arquitectura Sparse Mixture-of-Experts que combina Multi-head Latent Attention (MLA) con DeepSeek Sparse Attention (DSA), ambas tomadas de DeepSeek V3.2 para mejorar la eficiencia de inferencia. La eleccion de DSA frente a alternativas de atencion lineal hibrida (KDA, GDN) responde a un criterio de co-diseno con el hardware: DSA se apoya principalmente en operaciones de multiplicacion matricial, alineadas con las unidades Cube del Ascend 910C, mientras que las arquitecturas lineales hibridas exigen un rendimiento vectorial y una fusion de operadores que el stack software actual del 910C no aprovecha bien. La red adopta un diseno "ancho y poco profundo" (45 capas, hidden size 4096, FFN denso de 18432) para elevar la intensidad aritmetica y la reutilizacion de datos en los operadores matriciales, reduciendo al mismo tiempo la sobrecarga secuencial por capa.

El entrenamiento se ejecuto sobre 8.192 chips Ascend 910C con MindSpore. Entre las innovaciones destacadas figuran: una estrategia de paralelismo hibrido ("shard dentro de superpods, replicacion entre superpods") que sustituye el paralelismo de pipeline para eliminar burbujas, con solapamiento asincrono de AllGather/ReduceScatter intra-superpod y AllReduce inter-superpod; un optimizador Muon basado en propietario (Owner-based) que realiza la ortogonalizacion Newton-Schulz de cada matriz 2D una sola vez en un dispositivo designado y la difunde, manteniendo intacto el layout de sharding de parametros y momentos; y un vocabulario personalizado para escenarios de agente y codigo, construido mediante estadisticas de subpalabras, frecuencias y PMI sobre corpus de trayectorias de agente, tool calls y repositorios de codigo, que reduce el numero de tokens un 16% en escenarios de agente y un 23% en escenarios de codigo con el mismo tamano de vocabulario. El numero total de tokens de entrenamiento y la composicion exacta del dataset no se detallan en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento complejo en contextos largos, con soporte nativo de hasta 1M tokens.
- Codigo agentico: generacion de frontend, analisis de datos y comprension de documentos extensos.
- Flujos de agente de largo horizonte y razonamiento multi-paso.
- Integracion con arneses de agentes mainstream: Codex, OpenCode, Pi, Claude Code y WorkBuddy.
- Tool calling / function calling, segun el enfasis del modelo en trayectorias de agente y llamadas a herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo autonomos: el modelo puede operar dentro de arneses como Claude Code o Codex para resolver tareas de reparacion, refactorizacion y generacion de codigo en multiples pasos, apoyandose en su contexto de 1M tokens para mantener el estado del repositorio.
- Generacion de frontend: adecuado para producir interfaces completas a partir de especificaciones, gracias al vocabulario optimizado para codigo (23% menos tokens) y a su entrenamiento orientado a tareas agenticas.
- Analisis de datos conversacional: puede encadenar tool calls para consultar fuentes, transformar datos y presentar resultados, con contexto suficiente para mantener datasets y esquemas en memoria.
- Comprension de documentos largos: informes, contratos o bases de codigo de cientos de miles de tokens caben en una sola ventana, lo que permite resumen y extraccion sin chunking.
- Automatizacion de pipelines CI/CD: integrable como componente de generacion y revision de codigo en flujos automatizados, con soporte de function calling para invocar herramientas del pipeline.
- Asistentes de investigacion tecnica: capaz de recorrer documentacion extensa y repositorios para responder preguntas con contexto completo.
- Despliegue en infraestructura Ascend: pensado para organizaciones con clusters 910C que necesiten un modelo de frontera compatible con MindSpore y con los ecosistemas SGLang y vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 285.000 millones de parametros totales, el peso completo en precision de entrenamiento requiere agregados de varios cientos de GB (el repositorio ocupa 573,2 GB); las estimaciones por cuantizacion no se detallan.
- GPU recomendadas: el modelo esta disenado para Ascend 910C; para la variante PyTorch se requieren aceleradores de centro de datos con memoria agregada suficiente (A100/H100 en configuracion multi-GPU).
- Cabe en consumer GPU: no, por el tamano total del modelo.
- Opciones de despliegue: MindSpore (variante de este repositorio); SGLang y vLLM son compatibles segun la model card; la variante PyTorch permite Hugging Face Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xing4.1-Preview-MindSpore | 285B / 17B | 1M | Apache 2.0 | Hugging Face, ModelScope |
| DeepSeek V3.2 (referencia de atencion) | no disponible en la informacion | no disponible | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La model card cita DeepSeek V3.2 como origen de las tecnicas MLA y DSA, pero no proporciona una comparativa de rendimiento con modelos competidores. No se dispone de datos de benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks, por lo que el rendimiento real frente a alternativas no puede verificarse con la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no especificados; el enfasis del vocabulario esta en escenarios de agente y codigo, lo que puede limitar el rendimiento en otras lenguas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los componentes de terceros (MLA/DSA de DeepSeek) en el despliegue.
- El repositorio de 573,2 GB y los 285B de parametros implican requisitos de infraestructura elevados; no es apto para hardware de consumo.
- La variante MindSpore requiere el ecosistema Ascend; para GPUs convencionales debe usarse el repositorio PyTorch separado.
- El contexto de 1M tokens puede degradar la calidad en el extremo superior de la ventana; no se documentan evaluaciones especificas de recuperacion en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/XingChen-AGI/Xing4.1-Preview-MindSpore
- Variante PyTorch: https://huggingface.co/XingChen-AGI/Xing4.1-Preview
- GitHub: https://github.com/XingChen-AGI/Xing4.1-Preview
- ModelScope: https://modelscope.cn/models/XingChen-AGI/Xing4.1-Preview-MindSpore/
- Informe tecnico: https://huggingface.co/papers/2611.22115
- TeleAI Open Platform: https://www.teleai.com.cn/
