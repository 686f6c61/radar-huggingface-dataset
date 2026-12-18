# TDAsistani/TDA-Code-1.5B

## Resumen

TDA-Code-1.5B es un adaptador LoRA experimental para generación de código publicado por TDAsistani (Türk Dünyası Asistanı, TDA) sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct. El repositorio no contiene los pesos completos del modelo, sino únicamente los pesos del adaptador LoRA entrenados mediante QLoRA en 4 bits sobre una GPU NVIDIA T4 en Kaggle. Está orientado a tareas de programación y asistencia de software en turco e inglés.

El entrenamiento combinó datos propios de TDA (TDA Knowledge Base, con ficheros como TDA-Code.jsonl, TDA-Dataset.json y TDA-Safety.json, además de datos SFT sobre historia y política exterior) con el dataset público Beam Coder de pthinc. El resultado es un adaptador ligero (0,1 GB de tamaño de repositorio) que se carga junto al modelo base y que hereda la arquitectura y la ventana de contexto de Qwen2.5-Coder-1.5B-Instruct.

Su relevancia es limitada pero clara: se trata de un ejemplo de ajuste fino de bajo coste con QLoRA sobre un modelo de 1.5B parámetros, útil para quien quiera evaluar adaptadores LoRA en turco para generación de código o reproducir el flujo de entrenamiento. No hay evidencia publicada de benchmarks ni de uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1.5B en el modelo base; los parámetros del adaptador LoRA no se detallan (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base) |
| Tipos de cuantizacion | Entrenamiento QLoRA en 4 bits; no se especifican cuantizaciones de inferencia publicadas |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.5B parámetros especializado en código. El ajuste se realizó con la técnica LoRA/QLoRA (entrenamiento en 4 bits) mediante fine-tuning supervisado (SFT), usando como entorno Kaggle y una NVIDIA T4 como hardware. La model card no detalla hiperparámetros de LoRA (rango, alpha, módulos objetivo), número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

Los datos de entrenamiento provienen de dos fuentes: la TDA Knowledge Base (repositorio GitHub de TDA con TDA-Code.jsonl, TDA-Dataset.json, TDA-Safety.json y datos SFT de historia y política exterior) y el dataset Beam Coder de pthinc en Hugging Face. La composición exacta, el número de ejemplos y el filtrado aplicado no se especifican. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y de código en turco e inglés, con foco en programación y asistencia de software.
- Conversación multi-turno mediante plantilla de chat (apply_chat_template) heredada de Qwen2.5-Coder-1.5B-Instruct.
- Asistencia en tareas de programación: escritura de funciones, explicación y depuración de código.
- Capacidades multilingües limitadas a turco e inglés.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión ni audio.

## Casos de uso

- Generación de funciones y fragmentos de código en turco: el adaptador puede recibir una petición en turco y devolver código Python o de otro lenguaje, aprovechando el ajuste SFT sobre datos de programación de TDA y Beam Coder.
- Asistencia a desarrolladores turcohablantes: explicar fragmentos de código o sugerir correcciones en turco, usando la plantilla de chat del modelo base.
- Prototipado de herramientas educativas de programación: integrar el adaptador en un cuaderno o demo local para enseñar conceptos básicos de código con respuestas en turco.
- Evaluación de técnicas QLoRA: servir como referencia reproducible de un flujo de ajuste fino en 4 bits sobre una T4, útil para investigadores que comparan adaptadores LoRA.
- Filtrado y clasificación de consultas de seguridad en turco: los datos TDA-Safety.json sugieren un uso potencial en tareas de moderación o respuesta segura, aunque no hay evaluación publicada.
- Experimentación con adaptadores PEFT en pipelines de transformers: cargar el adaptador junto al modelo base para probar cambios de comportamiento respecto al modelo original en tareas de código.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre un modelo Apache 2.0, puede combinarse o continuar entrenándose con datos adicionales en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B parámetros ocupa aproximadamente 3 GB en FP16/BF16 y alrededor de 1 GB en cuantización de 4 bits; el adaptador LoRA añade una cantidad marginal (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; NVIDIA T4 (usada en el entrenamiento), RTX 3060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060) en cuantización de 4 bits u 8 bits.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card); no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI, aunque el adaptador puede fusionarse con el modelo base para usar esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TDA-Code-1.5B | 1.5B (base) + adaptador LoRA | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | No disponible en esta ficha | Benchmarks publicados por el autor del modelo base | Apache 2.0 | Hugging Face |
| Adaptadores LoRA comunitarios sobre Qwen2.5-Coder-1.5B | 1.5B (base) + adaptador | Heredado del base | Sin benchmarks comparables | Variable | Hugging Face |

La comparación se limita a estos tres casos porque no se dispone de datos de benchmarks del modelo evaluado ni de alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA: requiere cargar el modelo base Qwen2.5-Coder-1.5B-Instruct; no es un modelo autónomo.
- No hay benchmarks publicados, por lo que no puede afirmarse una mejora medible respecto al modelo base.
- Riesgo de alucinación inherente a modelos de 1.5B parámetros, especialmente en código complejo o APIs poco comunes.
- Sesgos conocidos: no documentados; los datos TDA incluyen contenido de historia y política exterior que podría introducir sesgos no evaluados.
- Limitaciones de idioma: solo turco e inglés; el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el modelo base y los datasets (Beam Coder, TDA Knowledge Base) tienen sus propias licencias y condiciones de atribución que deben revisarse.
- La model card indica que es un desarrollo experimental e independiente, sin relación oficial con los proveedores de los modelos y datos de terceros.
- Uso en producción no recomendado sin evaluación previa: no hay datos de latencia, throughput ni estabilidad.
- El adaptador se entrenó en 4 bits sobre una T4; no se documenta el impacto de la cuantización en la calidad final.

## Enlaces

- Hugging Face: https://huggingface.co/TDAsistani/TDA-Code-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- TDA Knowledge Base: https://github.com/tdaresmi/tda-knowledge-base
- Beam Coder Dataset: https://huggingface.co/datasets/pthinc/beam_coder
