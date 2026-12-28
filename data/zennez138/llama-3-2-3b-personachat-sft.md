# zennez138/Llama-3.2-3B-PersonaChat-SFT

## Resumen

Llama 3.2 3B PersonaChat SFT es un conjunto de checkpoints de ajuste supervisado completo (SFT) del modelo base meta-llama/Llama-3.2-3B, publicado por el usuario zennez138 en Hugging Face. El objetivo es especializar un modelo de 3.000 millones de parámetros en diálogo condicionado por persona (*persona-grounded chat*), es decir, mantener conversaciones coherentes con un perfil definido en el mensaje de sistema.

El repositorio no contiene un único modelo, sino múltiples checkpoints organizados por idioma (inglés, alemán y turco) y por semilla de entrenamiento (42, 123 y 1337), cada uno con pesos en FP32 de aproximadamente 12,85 GB. Se trata de un experimento de fine-tuning reproducible sobre un modelo abierto con licencia Llama 3.2, orientado a quienes investigan el efecto de la persona en la consistencia conversacional.

Su relevancia es limitada y de nicho: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no publica benchmarks y el propio autor advierte de que las salidas pueden repetirse, contradecir la persona o contener errores factuales. Resulta útil como referencia metodológica (datasets, plantilla ChatML, semillas) más que como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B) |
| Parametros totales | 3.000 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; el ejemplo limita la entrada a `max_position_embeddings - 64` |
| Tipos de cuantizacion | No se publican cuantizaciones; el autor recomienda cargar en BF16 para GPU |
| Idiomas soportados | Inglés (en), alemán (de), turco (tr); la etiqueta de idiomas del repo solo lista en y de |
| Licencia | Llama 3.2 (LICENSE.txt y USE_POLICY.md del upstream) |
| Formato de pesos | safetensors (FP32, ~12,85 GB por checkpoint) |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B, un transformer decoder-only denso con atención estándar (no se mencionan innovaciones como atención lineal o SSM). Sobre esa base se aplica un ajuste supervisado completo (full SFT), no un fine-tuning con adaptadores LoRA. Los checkpoints se almacenan en FP32 y el autor recomienda convertirlos a BF16 para inferencia en GPU.

Los datos de entrenamiento son de diálogo por persona: para inglés se usa `bavard/personachat_truecased`; para alemán, `zennez138/personachat_german`; y para turco, una traducción automática de `zennez138/personachat_turkish`. Cada idioma se entrena con tres semillas (42, 123 y 1337), lo que permite estudiar la variabilidad de los resultados. No se indica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. El entorno de entrenamiento declarado es Transformers 5.8.1 y PyTorch 2.7.0. Los checkpoints usan una plantilla ChatML propia y un tokenizador con tokens especiales añadidos (`<|im_start|>`, `<|im_end|>`, `<|eot_id|>`, `<|start_header_id|>`).

## Capacidades

- Generación de texto conversacional condicionada por persona definida en el mensaje de sistema.
- Diálogo multi-turno en inglés, alemán y turco, con prefijos específicos por idioma ("Persona: " en inglés, "Persönlichkeit: " en alemán, "Kişilik: " en turco).
- Plantilla ChatML y tokens especiales propios para formatear conversaciones.
- Inferencia con decodificación greedy en el ejemplo de uso (no se documentan modos de muestreo ni *thinking*).
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión, audio ni razonamiento matemático o de código.

## Casos de uso

- Investigación sobre diálogo condicionado por persona: comparar el efecto de distintas semillas (42, 123, 1337) en la consistencia de la personalidad mantenida durante la conversación.
- Evaluación de datasets de PersonaChat: usar los checkpoints en inglés, alemán y turco para medir la calidad de las traducciones alemana y turca frente al original en inglés.
- Reproducibilidad de experimentos SFT: el repositorio incluye pesos, tokenizador y plantilla de chat, lo que permite replicar exactamente el pipeline de entrenamiento con Transformers 5.8.1 y PyTorch 2.7.0.
- Generación de respuestas de personaje para prototipos de chatbots: dado un perfil en el mensaje de sistema, producir respuestas coherentes con ese perfil en un entorno de pruebas controlado.
- Estudio de alucinaciones en modelos pequeños: analizar cuándo un modelo de 3B contradice la persona o inventa datos factuales en conversaciones largas.
- Fine-tuning posterior (*continued fine-tuning*): usar los checkpoints como punto de partida para nuevos ajustes en otros dominios conversacionales o idiomas.
- Benchmarking de configuraciones de inferencia (BF16, greedy vs. muestreo) sobre un modelo pequeño y abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta métricas de MMLU, HumanEval, GSM8K ni de evaluación de PersonaChat.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,5 GB en BF16 por checkpoint (3.000 millones de parámetros × 2 bytes) más sobrecoste de caché KV y activaciones; en FP32 serían unos 12 GB.
- GPU recomendadas: una GPU con al menos 16 GB de VRAM para BF16 con margen; GPUs de clase A100, H100 o L40S son adecuadas pero sobredimensionadas; una RTX 4090 (24 GB) o RTX 4080 (16 GB) son opciones razonables de consumo.
- ¿Cabe en GPU de consumo? Sí: en BF16 cabe en tarjetas de 16 GB o más; cuantizado a 8 bits o 4 bits (no publicado por el autor, pero aplicable con herramientas estándar) cabría en GPUs de 8-10 GB.
- Opciones de despliegue: la model card solo documenta Transformers (`AutoTokenizer`, `AutoModelForCausalLM`); por la arquitectura Llama 3.2 son aplicables vLLM, TGI, llama.cpp y Ollama, aunque no están verificados por el autor en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fine-tuning especifico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zennez138/Llama-3.2-3B-PersonaChat-SFT | 3B | No disponible | SFT en PersonaChat (en/de/tr, 3 semillas) | Llama 3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B | 3B | No disponible | Modelo base | Llama 3.2 | Hugging Face (oficial) |
| meta-llama/Llama-3.2-3B-Instruct | 3B | No disponible | SFT + RLHF generalista | Llama 3.2 | Hugging Face (oficial) |

La ventaja del modelo de zennez138 es su especialización en persona y su condición de experimento reproducible con semillas; sus desventajas frente al Instruct oficial son la ausencia de evaluaciones, menos idiomas en la etiqueta oficial y un rendimiento general desconocido.

## Limitaciones y advertencias

- El propio autor advierte de que las salidas pueden repetirse, contradecir la persona o contener errores factuales.
- No se han publicado benchmarks; el rendimiento real es desconocido.
- El repositorio tiene 0 descargas y 0 likes, sin señales de adopción ni validación por terceros.
- El tamaño del repo es de 115,7 GB por la acumulación de todos los checkpoints en FP32; descargar solo el subdirectorio deseado es imprescindible para evitar consumos excesivos.
- La etiqueta de idiomas del repositorio lista inglés y alemán, pero la model card menciona también turco; conviene verificar la configuración del checkpoint turco antes de usarlo.
- El turco proviene de una traducción automática, lo que puede introducir artefactos lingüísticos.
- La licencia Llama 3.2 impone condiciones de uso comercial (política de uso aceptable y umbral de usuarios mensuales) que deben revisarse en LICENSE.txt y USE_POLICY.md antes de desplegar en producción.
- El modelo no está diseñado para tool calling, agentes ni tareas de razonamiento matemático o de código; usarlo para ello daría resultados no fiables.
- Al estar entrenado solo con PersonaChat, puede degradarse en conversaciones fuera de ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/zennez138/Llama-3.2-3B-PersonaChat-SFT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Dataset inglés: https://huggingface.co/datasets/bavard/personachat_truecased
- Dataset alemán: https://huggingface.co/datasets/zennez138/personachat_german
- Dataset turco: https://huggingface.co/datasets/zennez138/personachat_turkish
