# subhan1501/My-Agent-Brain

## Resumen

My-Agent-Brain es un ajuste fino de meta-llama/Meta-Llama-3-8B-Instruct orientado a diálogo conversacional y enrutamiento agéntico, publicado por el desarrollador independiente Subhan Shahid (subhan1501). El modelo parte de los pesos oficiales de Llama 3 8B Instruct y se entrena mediante QLoRA sobre 25.000 turnos de diálogo del dataset DeepPavlov/daily_dialog, tras lo cual los adaptadores se fusionan en FP16 y se cuantizan a GGUF Q4_K_M con llama.cpp para inferencia local en hardware de consumo.

El objetivo declarado es servir de "cerebro" en un sistema de diálogo agéntico que decide entre responder conversacionalmente o invocar herramientas (calculadora, reloj, recuperación en Wikipedia). No se trata de un modelo de propósito general nuevo, sino de un derivado especializado que hereda la arquitectura transformer decoder-only de Llama 3 8B y su ventana de contexto de 8.192 tokens.

Su relevancia es limitada pero concreta: demuestra un flujo completo de ajuste QLoRA, fusión y cuantización GGUF reproducible, con código y UI publicados en GitHub. El repositorio acumula muy pocas descargas (14) y ningún "like", por lo que debe considerarse un artefacto experimental y no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), ajuste QLoRA sobre Llama-3-8B-Instruct |
| Parametros totales | 8.030.261.248 (~8,03 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (heredada de Llama 3 8B; no se indica ampliación) |
| Tipos de cuantizacion | GGUF Q4_K_M (4,92 GB); pesos fuente FP16 tras la fusión |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 3 Community License (llama3) |
| Formato de pesos | GGUF (Q4_K_M); safetensors en el repositorio (4,9 GB) |

## Arquitectura y entrenamiento

La base es el transformer decoder-only de Llama 3 8B Instruct, con 8.030 millones de parámetros y atención causal estándar (sin atención lineal ni SSM). Sobre esta base se aplica QLoRA en 4 bits NF4 con rango r=16, lora_alpha=32 y lora_dropout=0,05, apuntando a los módulos de atención q_proj, k_proj, v_proj y o_proj. El conjunto de entrenamiento son 25.000 pares prompt-respuesta muestreados de DeepPavlov/daily_dialog, un corpus de diálogos cotidianos en inglés. No se documenta el número total de tokens vistos ni si hubo fases de RLHF o DPO adicionales.

Tras el entrenamiento, los adaptadores se fusionan en los pesos FP16 del modelo base y se cuantizan con llama.cpp a Q4_K_M. No se describen innovaciones arquitectónicas propias (ni decodificación especulativa, ni atención lineal, ni mezcla de expertos); la contribución es el pipeline de ajuste y el sistema de enrutamiento de herramientas que lo rodea, no el modelo en sí. Tampoco se detalla la composición exacta del dataset más allá del nombre y el número de muestras.

## Capacidades

- Generación de texto conversacional en inglés, con estilo de diálogo cotidiano aprendido de DailyDialog.
- Enrutamiento agéntico: el sistema asociado clasifica la intención y decide si responde directamente o invoca una herramienta.
- Tool calling / function calling dentro del framework del autor (calculadora, reloj, recuperación en Wikipedia), según los prompts sintéticos de evaluación.
- Razonamiento aritmético básico delegado a la herramienta de calculadora, no resuelto internamente de forma fiable.
- Consulta de hora y recuperación de información vía Wikipedia como herramientas externas.
- Conversación multi-turno dentro de la ventana de 8.192 tokens.
- Capacidades multilingües: limitadas al inglés declarado; no se garantiza buen rendimiento en castellano.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente conversacional local con privacidad: al ser un GGUF Q4_K_M de 4,92 GB, puede ejecutarse íntegramente en un portátil con GPU de consumo, sin enviar datos a la nube, adecuado para prototipos de atención al usuario con datos sensibles.
- Enrutador de intenciones en pipelines agénticos: el modelo decide si una consulta requiere calculadora, reloj o búsqueda en Wikipedia, con una latencia declarada de 0,9 a 2,0 s por turno en el framework del autor.
- Chatbot de práctica de inglés: el ajuste sobre DailyDialog lo orienta a diálogos cotidianos, útil para aplicaciones educativas de conversación guiada en inglés.
- Base para experimentación con QLoRA: sirve como ejemplo reproducible de ajuste con PEFT, fusión y cuantización GGUF para quien quiera replicar el flujo con su propio dataset.
- Demo educativa de sistemas agénticos: el repositorio incluye una UI en Streamlit que permite mostrar el ciclo completo de decisión y ejecución de herramientas en clase o talleres.
- Prototipado rápido de asistentes de dominio acotado: para tareas de diálogo simples en inglés donde no se requiera razonamiento multi-paso complejo, el modelo ofrece un punto de partida ligero y desplegable con llama.cpp u Ollama.

## Benchmarks y rendimiento

Los únicos datos publicados son una evaluación interna dentro del framework agéntico completo, no benchmarks estándar de la comunidad:

| Metrica | Valor |
|---|---|
| Exactitud (accuracy) | 95,00 % |
| Precision (ponderada) | 96,25 % |
| Recall (ponderado) | 95,00 % |
| F1 (ponderado) | 95,00 % |
| Latencia media de enrutamiento local | 0,9 s – 2,0 s por turno |

La evaluación se realizó sobre 100 prompts (50 de chat casual de DailyDialog y 50 sintéticos de activación de herramientas en matemáticas, reloj y Wikipedia). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible, y las métricas anteriores miden el sistema completo, no solo el modelo.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M ocupa 4,92 GB en disco; en inferencia con llama.cpp requiere aproximadamente 5-6 GB de VRAM si se descargan todas las capas en GPU, o menos si se hace offload parcial a CPU.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores para inferencia totalmente en GPU; A100/H100 no son necesarias para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM usando Q4_K_M; con 8 GB se dispone de margen para contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el autor usa llama.cpp y una UI Streamlit. vLLM y TGI no están documentados para este artefacto GGUF.
- Latencia y throughput: el autor reporta 0,9-2,0 s por turno de enrutamiento en su entorno local; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| My-Agent-Brain | 8,03 B | 8.192 | GGUF Q4_K_M / safetensors | Llama 3 Community | Ajuste QLoRA sobre DailyDialog; evaluación solo interna |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03 B | 8.192 | safetensors, GGUF (comunidad) | Llama 3 Community | Modelo base oficial, con benchmarks públicos amplios |
| Mistral-7B-Instruct-v0.3 | 7,25 B | 32.768 | safetensors, GGUF | Apache 2.0 | Contexto mayor y licencia permisiva; sin ajuste específico de diálogo |
| Qwen2.5-7B-Instruct | 7,62 B | 32.768 | safetensors, GGUF | Apache 2.0 | Multilingüe, contexto amplio y buen rendimiento en tool calling |

No se dispone de benchmarks comparativos directos entre My-Agent-Brain y estas alternativas; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La cuantización Q4_K_M puede degradar el razonamiento multi-paso complejo frente a los pesos en FP16, como admite el propio autor.
- El ajuste se limita a 25.000 turnos de diálogo cotidiano en inglés; el modelo no está orientado a código, matemáticas avanzadas ni tareas técnicas.
- Solo declara inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Las métricas de 95 % de exactitud provienen de una evaluación interna de 100 prompts dentro del framework del autor, sin validación externa ni comparación con benchmarks estándar; deben interpretarse con cautela.
- Riesgo de alucinación inherente a un modelo de 8B, especialmente en consultas factuales si no se delega a la herramienta de Wikipedia.
- El autor advierte de la necesidad de sandboxing en la ejecución de herramientas y de controles estrictos de stop-token (User:, Human:, System:, ---) para evitar inyecciones o desbordes de formato.
- La licencia Llama 3 Community impone restricciones: obligaciones de atribución, límite de 700 millones de usuarios mensuales para uso comercial sin licencia adicional y cláusulas de uso aceptable.
- El repositorio tiene un uso muy bajo (14 descargas, 0 likes) y no hay evidencia de mantenimiento o validación por terceros; no recomendable como dependencia de producción sin evaluación propia.
- Sesgos: al entrenar sobre DailyDialog, puede reproducir los sesgos y estereotipos presentes en diálogos cotidianos en inglés; no se documenta ninguna mitigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/subhan1501/My-Agent-Brain
- Código y UI del sistema agéntico: https://github.com/Subhans1501/llama3-agentic-dialogue-system
- Perfil del autor en GitHub: https://github.com/Subhans1501
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/DeepPavlov/daily_dialog
