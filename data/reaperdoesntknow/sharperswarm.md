# reaperdoesntknow/SharperSwarm

## Resumen

SharperSwarm es un modelo de lenguaje causal publicado por el usuario reaperdoesntknow bajo el paraguas de "Convergent Intelligence LLC: Research Division". Se presenta como una implementación de "Swarm AGI" (SAGI V3.2) que combina dinámicas de inteligencia de enjambre con una arquitectura transformer, describiendo internamente múltiples agentes que colaboran mediante enrutamiento diferenciable y mecanismos de confianza. El modelo se distribuye en formato safetensors para la librería transformers y está etiquetado para generación de texto en inglés.

El dato objetivo más relevante es su tamaño: 103.177.597 parámetros totales (aproximadamente 103 millones), con un repositorio de 0,4 GB. Se trata, por tanto, de un modelo pequeño, no de un sistema de escala frontera. La model card describe capas de autoevaluación, currículo automático y subsistemas de "AGI Core", pero no aporta detalles verificables sobre la arquitectura real de la red ni sobre el proceso de entrenamiento.

La relevancia práctica del modelo debe interpretarse con cautela: la nomenclatura y las afirmaciones de la model card (AGI, autoconciencia, motivación intrínseca) no se corresponden con la evidencia técnica disponible, que apunta a un modelo de 103 millones de parámetros entrenado sobre datasets públicos pequeños. Conviene tratarlo como un prototipo experimental de investigación más que como un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (según safetensors); la model card describe un esquema propietario "Swarm-8 V3.2" con agentes internos y capas de autoevaluación, no verificable |
| Parametros totales | 103.177.597 |
| Parametros activos | no disponible (no se documenta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32 según tags) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se carga con `AutoModelForCausalLM` de transformers y que los pesos están en safetensors, con 103 millones de parámetros. Los tags incluyen "fp32", lo que sugiere que los pesos publicados están en precisión completa. La model card describe una arquitectura denominada "Swarm-8 V3.2" con tres bloques conceptuales: una capa de autoevaluación, un "AGI Core" de siete subsistemas (memoria jerárquica, modelo causal del mundo, meta-aprendiz, biblioteca de conceptos, motor de reflexión, razonador de incertidumbre y autojuego adversarial) y un "Swarm Core" con veinte agentes, enrutamiento diferenciable y activación basada en confianza. No se aportan detalles sobre el número de capas, dimensión oculta, cabezas de atención ni el mecanismo exacto de enrutamiento.

En cuanto a los datos de entrenamiento, la model card lista cinco datasets: roneneldan/TinyStories, openai/gsm8k, MuskumPillerum/General-Knowledge, agentica-org/DeepCoder-Preview-Dataset y tangyuhang/KnowLogic. No se especifica el número de tokens procesados, la composición porcentual del corpus ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. La mención de TinyStories (un corpus sintético de cuentos infantiles) es coherente con un modelo de este tamaño, pero resulta llamativa combinada con datasets de código y lógica. No hay información verificable sobre innovaciones técnicas reales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto causal en inglés, con calidad esperable para un modelo de 103 millones de parámetros (fluidez limitada y coherencia local).
- La model card declara capacidades de razonamiento causal, formación de conceptos y planificación mediante su "taxonomía de 24 habilidades", pero no se aportan evaluaciones que las respalden.
- Soporte declarado de tool calling y ejecución de código en un sandbox de Python (según la sección de seguridad de la model card), sin documentación técnica del mecanismo.
- Capacidades de agente y razonamiento multi-paso descritas conceptualmente (pre-evaluación, ejecución, monitorización, post-evaluación), sin evidencia empírica publicada.
- Multilingüe: no, únicamente inglés según el campo `language`.
- Modo "thinking" o etiquetas think: no documentado.
- Visión y audio: no soportados.

## Casos de uso

- Experimentación académica con modelos pequeños: sirve para estudiar el comportamiento de un transformer de 103 millones de parámetros en tareas de generación de texto y como baseline en investigaciones sobre arquitecturas alternativas.
- Generación de texto creativo breve: cuentos, descripciones o diálogos cortos, aprovechando el entrenamiento sobre TinyStories, aunque con expectativas de calidad moderadas.
- Prototipado rápido de pipelines de transformers: al pesar 0,4 GB, permite iterar en local sobre integraciones con la API de transformers sin necesidad de GPU dedicada.
- Pruebas de concepto de agentes y tool calling: la model card declara soporte de ejecución de código en sandbox, útil para validar flujos de agente en entornos controlados y no para producción.
- Educación y divulgación: ejemplo práctico para explicar diferencias entre afirmaciones de model cards y especificaciones técnicas verificables.
- Evaluación de robustez y sesgos en modelos pequeños: útil como sujeto de pruebas en estudios sobre alucinación y coherencia en modelos de baja escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (103 millones de parámetros × 4 bytes); en fp16 bajaría a unos 0,2 GB, aunque no se publican pesos en esa precisión.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en una RTX 3060, RTX 4060 o incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM; también es viable en CPU.
- Opciones de despliegue: transformers (vía `AutoModelForCausalLM`), y potencialmente llama.cpp u Ollama si se generan conversiones GGUF, aunque no se distribuyen en el repositorio.
- Latencia y throughput estimados: no disponibles; por el tamaño, la inferencia en CPU debería ser interactiva para secuencias cortas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SharperSwarm | 103 M | no disponible | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | Hugging Face |
| GPT-2 (small) | 124 M | 1024 | MIT | Hugging Face |
| Qwen2.5-0.5B | 494 M | 32 768 | Apache 2.0 | Hugging Face |

La comparación más directa por tamaño es GPT-2 small (124 M), con contexto documentado de 1024 tokens y amplia adopción. TinyLlama y Qwen2.5-0.5B son alternativas de mayor tamaño y con documentación técnica y benchmarks públicos, lo que las hace preferibles para la mayoría de usos prácticos. No se dispone de datos de rendimiento de SharperSwarm para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- La model card contiene afirmaciones no verificables (AGI, autoconciencia, motivación intrínseca) que no se corresponden con la evidencia técnica de un modelo de 103 millones de parámetros; deben tratarse con escepticismo.
- Riesgo elevado de alucinación y de incoherencia en generaciones largas, habitual en modelos de este tamaño.
- Idiomas: solo inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar usos con entradas largas.
- El autor advierte que es un prototipo experimental de investigación y no está pensado para producción.
- La ejecución de código en sandbox declarada en la model card introduce riesgos de seguridad si se usa sin aislamiento adecuado.
- La licencia Apache 2.0 permite uso comercial, pero la falta de documentación técnica y de evaluaciones hace desaconsejable su uso en entornos productivos.
- Existe una versión posterior indicada en la model card (`reaperdoesntknow/CasualSwarms`), lo que sugiere que este modelo puede quedar obsoleto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/SharperSwarm
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset General-Knowledge: https://huggingface.co/datasets/MuskumPillerum/General-Knowledge
- Dataset DeepCoder-Preview-Dataset: https://huggingface.co/datasets/agentica-org/DeepCoder-Preview-Dataset
- Dataset KnowLogic: https://huggingface.co/datasets/tangyuhang/KnowLogic
