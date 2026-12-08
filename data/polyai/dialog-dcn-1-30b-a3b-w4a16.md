# PolyAI/Dialog-DCN-1-30B-A3B-W4A16

## Resumen

Dialog-DCN-1-30B-A3B-W4A16 es la versión cuantizada a 4 bits del modelo de decisión sobre audio Dialog-DCN-1-30B-A3B, desarrollado por PolyAI (laboratorio PolyAI-LDN). No es un modelo generativo de texto al uso: es un modelo de decisión (decision model) entrenado para responder preguntas de elección múltiple sobre audio, como una llamada telefónica, directamente a partir de la señal de voz. Se puede consultar una grabación o formular preguntas de forma continua mientras una llamada en directo se está transmitiendo, lo que lo orienta a agentes de voz en producción.

El modelo deriva de Qwen3-Omni-30B-A3B-Instruct, por lo que hereda una arquitectura MoE multimodal (texto, audio e imagen) con 31.719 millones de parámetros totales y aproximadamente 3.000 millones activos por token (de ahí el sufijo A3B). Esta variante concreta aplica cuantización GPTQ W4A16 con tamaño de grupo 32 mediante compressed-tensors, reduciendo el repositorio a 20,5 GB frente a los pesos bf16 originales.

Su relevancia actual radica en que PolyAI publica la familia completa (7B, 30B-A3B y E4B) bajo licencia Apache 2.0, con pesos abiertos y un servidor de streaming en su repositorio de GitHub, lo que permite desplegar decisiones sobre audio en tiempo real sin depender de APIs cerradas. La recomendación del autor es usar precisamente estos pesos de 4 bits sobre vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (hereda de Qwen3-Omni-30B-A3B-Instruct); familia qwen3_omni_moe |
| Parametros totales | 31.719.205.488 (31,7 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones por token (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ W4A16, 4 bits, group size 32; el modelo base dispone de pesos bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3-Omni-30B-A3B-Instruct, un transformer con mezcla de expertos (MoE) y capacidades multimodales de audio, texto e imagen. La variante aquí descrita conserva esa arquitectura y aplica cuantización de solo pesos a 4 bits (W4A16) con GPTQ y group size 32, empaquetada con compressed-tensors para su carga en transformers y en vLLM. El repositorio ocupa 20,5 GB.

El entrenamiento específico de PolyAI convierte el modelo base en un decisor de elección múltiple sobre audio: en lugar de generar texto libre, el modelo puntúa opciones y su respuesta es la opción con mayor probabilidad, según se detalla en la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La model card menciona un detalle técnico relevante para la variante E4B (pesos k_proj, v_proj y k_norm de las capas KV-shared 24 a 41 que transformers no usa pero vLLM necesita); en esta variante de 30B-A3B no se documenta un aviso equivalente.

## Capacidades

- Respuesta a preguntas de elección múltiple sobre audio, incluyendo llamadas telefónicas y grabaciones.
- Procesamiento de audio en streaming: permite formular preguntas de forma continua mientras la llamada se transmite en directo.
- Comprensión de habla y audio (pipeline declarado: audio-classification; tags de speech y audio).
- Capacidades multimodales heredadas del modelo base Qwen3-Omni (texto, audio e imagen), aunque el uso documentado es la decisión sobre audio.
- Integración con vLLM mediante pesos cuantizados W4A16, con endpoints compatibles según los tags del repositorio.
- Soporte de tool calling, agentes, modo thinking o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de llamadas en centros de contacto: el modelo puede decidir, a partir del audio de la llamada, la categoría o intención del cliente eligiendo entre opciones predefinidas, lo que encaja con el pipeline de audio-classification y con la orientación de PolyAI a conversaciones empresariales críticas.
- Control de calidad en tiempo real: durante una llamada en streaming, se pueden lanzar preguntas de elección múltiple para detectar incumplimientos de guion o tono sin esperar a la transcripción completa.
- Verificación de identidad y autenticación por voz: responder preguntas cerradas sobre el audio (por ejemplo, si se han solicitado ciertos datos) como señal auxiliar en flujos de verificación.
- Análisis posterior de grabaciones: procesar lotes de llamadas grabadas para clasificar motivos de contacto o resultados mediante preguntas de elección múltiple, aprovechando la licencia Apache 2.0 para uso comercial.
- Moderación y detección de riesgo: formular preguntas cerradas sobre el contenido de una conversación (tono, amenazas, solicitudes sensibles) y usar la opción de mayor probabilidad como señal de alerta.
- Agentes de voz con lógica de decisión: integrar el modelo como componente decisor dentro de un agente conversacional, combinándolo con un modelo generativo para la respuesta y dejando al DCN-1 la tarea de elegir entre acciones o estados.
- Investigación en evaluación de audio: usar los pesos abiertos y el benchmark EARS-bench para reproducir o ampliar experimentos de decisión sobre audio.

## Benchmarks y rendimiento

Resultados publicados en la model card (accuracy, mayor es mejor). La respuesta del modelo es la opción con mayor probabilidad; AudioDecisionBench se evalúa sobre sus 1.989 preguntas públicas y MMAU sobre su conjunto test-mini de 1.000 preguntas.

| Modelo | Overall | EARS-bench | AudioDecisionBench | MMAU | MMSU | MMAR |
|---|---|---|---|---|---|---|
| Dialog-DCN-1-30B-A3B | 0,786 | 0,911 | 0,817 | 0,727 | 0,814 | 0,662 |
| Dialog-DCN-1-7B | 0,754 | 0,890 | 0,813 | 0,695 | 0,760 | 0,614 |
| Dialog-DCN-1-E4B | 0,669 | 0,877 | 0,769 | 0,569 | 0,671 | 0,457 |

No se han publicado en la información disponible resultados específicos de esta variante cuantizada W4A16; los datos anteriores corresponden al modelo base en bf16 según la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio cuantizado ocupa 20,5 GB, por lo que se necesita al menos ese espacio en memoria más margen para el runtime y la caché KV; con pesos bf16 el requisito sería notablemente mayor (no cuantificado en la información disponible).
- GPU recomendadas: por tamaño de pesos, encajan GPU de 24 GB o más (RTX 4090, L40S, A6000) para la variante 4 bits, y A100/H100 para despliegues con mayor concurrencia o para los pesos bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más, como la RTX 4090, usando los pesos W4A16.
- Opciones de despliegue: vLLM es la opción recomendada por el autor para los pesos de 4 bits; el repositorio también es cargable con transformers. No se documentan en la información disponible soportes de llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (benchmarks del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dialog-DCN-1-30B-A3B (esta variante W4A16) | 31,7 mil millones totales, ~3 mil millones activos | no disponible | 0,786 | Apache 2.0 | Hugging Face, pesos bf16 y 4 bits |
| Dialog-DCN-1-7B | 7 mil millones | no disponible | 0,754 | Apache 2.0 | Hugging Face, pesos bf16 y 4 bits |
| Dialog-DCN-1-E4B | no disponible | no disponible | 0,669 | Apache 2.0 | Hugging Face, pesos bf16 y 4 bits |
| Qwen3-Omni-30B-A3B-Instruct (modelo base) | 30B-A3B | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa con modelos de otras familias orientados a decisión sobre audio no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un decisor de elección múltiple, no un generador de texto libre: su salida es la opción con mayor probabilidad, lo que limita su uso fuera de ese paradigma.
- No se documentan en la información disponible los idiomas soportados, lo que impide garantizar cobertura multilingüe en producción.
- No se especifica la longitud de contexto, un dato crítico para llamadas largas o streaming prolongado.
- La cuantización W4A16 puede introducir degradación de precisión respecto a los pesos bf16; no se han publicado métricas de esta variante cuantizada.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al tratarse de un modelo derivado de Qwen3-Omni, pueden heredarse sesgos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio, que nombra el modelo base y su licencia.
- El modelo tiene muy poca tracción pública (5 descargas y 0 likes en el momento de la consulta), por lo que la validación comunitaria es escasa.
- Para audio en producción conviene verificar el comportamiento del servidor de streaming del repositorio de GitHub, ya que la model card remite a él para el arranque rápido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B-W4A16
- Modelo base: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B
- Colección Dialog-DCN-1: https://huggingface.co/collections/PolyAI/dialog-dcn-1-6b17202d7673b011a1c72912
- Benchmark EARS-bench: https://huggingface.co/datasets/PolyAI/EARS-bench
- Código y servidor de streaming: https://github.com/PolyAI-LDN/dialog-dcn-1
- Página del modelo: https://poly.ai/dialog-dcn-1
- Modelo base original Qwen3-Omni-30B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Sitio de PolyAI: https://poly.ai/
- Sobre PolyAI: https://poly.ai/about
