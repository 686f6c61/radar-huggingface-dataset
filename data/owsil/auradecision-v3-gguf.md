# Owsil/auradecision-v3-gguf

## Resumen

AuraDecision v3 es un modelo de lenguaje especializado en la clasificación y el triaje de correo electrónico, desarrollado por Owsil como parte del sistema AuraMail. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen/Qwen2.5-1.5B-Instruct, orientado a producir clasificaciones deterministas en formato JSON con cuatro categorías fijas (`urgent`, `perso`, `newsletter`, `phishing`) y a extraer fechas límite explícitas en formato `YYYY-MM-DD`. El modelo se distribuye exclusivamente en formato GGUF cuantizado (Q4_K_M) junto con un Modelfile listo para su uso con Ollama.

El modelo resuelve un problema acotado y muy concreto: la necesidad de un clasificador local, ligero y de baja latencia que pueda ejecutarse en el propio dispositivo del usuario sin depender de servicios en la nube, algo relevante para aplicaciones de correo que manejan datos personales sensibles. Al estar construido sobre un transformer de 1.500 millones de parámetros, ofrece un equilibrio entre capacidad de comprensión del lenguaje y requisitos de hardware modestos.

Su relevancia actual radica en la tendencia hacia modelos pequeños y especializados que se despliegan localmente para tareas de clasificación estructurada, donde la determinismo de la salida y la privacidad priman sobre la versatilidad generalista. La licencia MIT facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (1,54 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otros tipos no disponibles |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo `auradecision-v3-Q4_K_M.gguf`, ~986 MB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención por ventanas deslizantes y mecanismos de atención completa en determinadas capas, típico de la familia Qwen2.5. El ajuste fino se ha orientado a una tarea de clasificación estructurada con salida JSON determinista y extracción de entidades (fechas límite). No se han publicado detalles sobre el conjunto de datos de entrenamiento, el número de tokens utilizados, la composición del dataset ni si se emplearon técnicas de RLHF, DPO o supervisión específica para el formato JSON. Tampoco se documenta ninguna innovación técnica adicional más allá del ajuste fino sobre el modelo base.

La distribución se limita a una única cuantización Q4_K_M en formato GGUF, lo que sugiere que el autor prioriza el despliegue ligero en local (por ejemplo, mediante Ollama) frente a la disponibilidad de pesos completos en safetensors. No se proporciona información sobre el proceso de cuantización ni sobre posibles variantes de precisión.

## Capacidades

- Clasificación de correo electrónico en cuatro categorías fijas: `urgent`, `perso`, `newsletter` y `phishing`.
- Generación de salida estructurada en formato JSON determinista, adecuada para su consumo programático.
- Extracción explícita de fechas límite en formato `YYYY-MM-DD`.
- Integración con Ollama mediante un Modelfile proporcionado por el autor.
- Capacidad conversacional heredada del modelo base Qwen2.5-1.5B-Instruct (etiqueta `conversational`).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponibles (no documentadas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Triaje automático de bandeja de entrada: el modelo clasifica cada correo entrante en una de las cuatro categorías, permitiendo enrutar mensajes urgentes a una cola prioritaria y mover newsletters a carpetas secundarias de forma automática.
- Detección de phishing en el cliente de correo: al clasificar mensajes como `phishing`, la aplicación AuraMail puede advertir al usuario o aislar el mensaje antes de que interactúe con enlaces maliciosos, ejecutándose localmente para no enviar contenido del correo a terceros.
- Extracción de fechas límite para gestión de tareas: el modelo identifica plazos explícitos en el cuerpo del correo y los devuelve en formato `YYYY-MM-DD`, lo que permite crear recordatorios o entradas de calendario de forma automática.
- Despliegue en dispositivos de gama baja: con una cuantización Q4_K_M de aproximadamente 986 MB, el modelo puede ejecutarse en portátiles sin GPU dedicada mediante Ollama o llama.cpp, lo que lo hace adecuado para aplicaciones de escritorio con requisitos de privacidad estrictos.
- Clasificación por lotes en pipelines de correo: al producir JSON determinista, el modelo se integra fácilmente en scripts de procesamiento por lotes que ordenan y etiquetan grandes volúmenes de correo sin intervención humana.
- Filtrado previo en sistemas de atención al cliente: antes de derivar un correo a un agente humano, el modelo puede priorizar los mensajes urgentes y descartar newsletters, reduciendo el tiempo de respuesta en bandejas compartidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para la cuantización Q4_K_M (~986 MB de pesos más overhead de contexto).
- GPU recomendadas: no se especifican; por el tamaño, cualquier GPU consumer con 2 GB o más de VRAM es suficiente (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida suficiente.
- Ejecución en CPU: viable gracias al formato GGUF y al tamaño reducido del modelo.
- Opciones de despliegue: Ollama (soporte oficial mediante Modelfile), llama.cpp y otros runners compatibles con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Especializacion |
|---|---|---|---|---|---|
| AuraDecision v3 | 1,54 B | No disponible | GGUF Q4_K_M | MIT | Clasificacion de email y extraccion de fechas |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (modelo base) | Safetensors, GGUF | Apache 2.0 | Modelo generalista conversacional |
| Modelos de clasificacion de email especializados | No disponible | No disponible | No disponible | No disponible | Clasificacion de correo |

La comparación directa con alternativas especializadas en clasificación de correo no está disponible en la información proporcionada. El principal punto de referencia es el modelo base Qwen2.5-1.5B-Instruct, del que hereda arquitectura y tamaño, pero que no está ajustado específicamente para la tarea de triaje con salida JSON determinista.

## Limitaciones y advertencias

- El modelo está ajustado para una tarea muy concreta (clasificación en cuatro categorías y extracción de fechas); su uso fuera de ese dominio probablemente produzca resultados pobres.
- No se documentan sesgos conocidos, pero al derivar de un modelo generalista puede heredar sesgos del corpus de entrenamiento original de Qwen2.5.
- Riesgo de alucinación en la extracción de fechas: podría generar fechas inexistentes o malformadas si el correo no contiene un plazo explícito.
- No se especifica la longitud de contexto soportada; correos muy largos podrían truncarse o degradar la calidad de la clasificación.
- Los idiomas soportados no están documentados; el rendimiento en castellano u otros idiomas distintos del inglés no está garantizado.
- La licencia MIT permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct se distribuye bajo Apache 2.0, por lo que conviene verificar el cumplimiento de ambas licencias en producción.
- Solo se ofrece una cuantización Q4_K_M; no hay pesos en safetensors ni variantes de mayor precisión para evaluar el impacto de la cuantización en la calidad.
- No hay información sobre el proceso de entrenamiento ni sobre validación del modelo, lo que dificulta evaluar su fiabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Owsil/auradecision-v3-gguf
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
