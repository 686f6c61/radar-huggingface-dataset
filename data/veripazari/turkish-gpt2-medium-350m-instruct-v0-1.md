# veripazari/turkish-gpt2-medium-350m-instruct-v0.1

## Resumen

turkish-gpt2-medium-350m-instruct-v0.1 es un ajuste fino por instrucciones del modelo base ytu-ce-cosmos/turkish-gpt2-medium, desarrollado originalmente por el grupo ytu-ce-cosmos y redistribuido con documentación en turco por la plataforma VeriPazari. Se trata de un modelo de lenguaje causal de arquitectura GPT-2 con 354.824.192 parámetros (aproximadamente 350M), especializado en generación de texto y conversación en turco.

El modelo parte de un GPT-2 medium adaptado al turco y se somete a un ajuste fino supervisado con un conjunto de 35.000 instrucciones en turco, empleando LoRA para la adaptación de bajo rango. Su propósito es ofrecer un asistente conversacional ligero y de código abierto para la comunidad turca, con un formato de prompt sencillo basado en turnos de usuario y asistente.

Es relevante por su tamaño reducido, que permite ejecución en hardware modesto, y por su licencia MIT, que facilita su uso comercial. No obstante, al tratarse de una base GPT-2 de 350M, sus capacidades de razonamiento, código y matemáticas son limitadas en comparación con modelos transformer más modernos y de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, causal) |
| Parametros totales | 354.824.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base GPT-2 medium usa 1024 tokens; no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | ytu-ce-cosmos/turkish-gpt2-medium |
| Tamano del repositorio | 1.4 GB |
| Metodo de ajuste | LoRA (rank 256, alpha 512, dropout 0.05) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo GPT-2, con 354.824.192 parámetros, derivado del checkpoint turco ytu-ce-cosmos/turkish-gpt2-medium. La arquitectura es autoregresiva causal, sin mecanismos de atención lineal ni mezcla de expertos, y genera texto token a token condicionado por el prefijo de prompt.

El ajuste fino se realizó sobre un conjunto de 35.000 instrucciones en turco con LoRA (rank 256, lora_alpha 512, lora_dropout 0.05, bias none, task_type CAUSAL_LM). El autor indica que se monitorizó la pérdida y se integraron métricas ROUGE en la evaluación, y que se empleó un modelo para limpiar los datos de entrenamiento. No se especifican el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO. El paper asociado es arXiv:2404.17336.

## Capacidades

- Generación de texto en turco con formato de instrucción y respuesta.
- Conversación multi-turno mediante plantilla de chat con roles de usuario y asistente.
- Respuesta a preguntas generales, explicaciones y generación de listas.
- Redacción de títulos, palabras clave y textos breves a partir de contexto.
- Role-play y generación de contenido creativo sencillo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al turco según la model card.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistente conversacional ligero en turco: el modelo puede gestionar diálogos de varios turnos con la plantilla de chat integrada, adecuado para prototipos y demos de bajo coste.
- Generación de respuestas a preguntas frecuentes: útil para bases de conocimiento turcas donde se requiere una respuesta redactada a partir de una instrucción breve.
- Creación de contenido editorial breve: generación de títulos, resúmenes y listas de palabras clave para blogs o boletines en turco.
- Educación y práctica de idiomas: explicaciones sencillas y ejercicios de redacción en turco para estudiantes.
- Clasificación y etiquetado asistido: generación de listas de términos o categorías a partir de un tema dado, como apoyo a tareas de anotación.
- Despliegue en entornos con recursos limitados: al tener 350M de parámetros, puede ejecutarse en CPU o GPU de gama baja para tareas de generación de texto no críticas.
- Prototipado rápido de chatbots: integración en pipelines de Hugging Face con `pipeline('text-generation')` o `pipeline('conversational')` para validar flujos conversacionales antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,4 GB solo para pesos, más memoria para activaciones y caché KV.
- VRAM estimada en fp16: aproximadamente 0,7 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. También puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer actuales e incluso en sistemas integrados con suficiente memoria.
- Opciones de despliegue: transformers (GPT2LMHeadModel), pipeline de Hugging Face, llama.cpp y Ollama si se dispone de conversión a GGUF (no confirmada en la informacion), vLLM y TGI no confirmados para esta arquitectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| veripazari/turkish-gpt2-medium-350m-instruct-v0.1 | 354.824.192 | no disponible | MIT | turco | Ajuste LoRA sobre GPT-2 medium turco |
| ytu-ce-cosmos/turkish-gpt2-medium | no disponible | no disponible | no disponible | turco | Modelo base sin ajuste por instrucciones |
| Modelos GPT-2 medium originales | 355M | 1024 | MIT | ingles | Base generalista en inglés, sin adaptación al turco |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: el autor advierte que los datos de entrenamiento provienen de sitios web, libros y otras fuentes, por lo que el modelo puede reproducir sesgos presentes en esos textos.
- Riesgo de alucinación: el propio autor señala que el modelo puede producir respuestas incorrectas; no debe usarse como fuente de verdad sin verificación.
- Limitaciones de contexto e idioma: el modelo está orientado al turco y no se confirma soporte de otros idiomas; la longitud de contexto no está especificada en la información disponible.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el usuario debe asumir la responsabilidad sobre el contenido generado y los sesgos subyacentes.
- Caveat para producción: al ser un modelo de 350M basado en GPT-2, su capacidad de razonamiento, código y matemáticas es limitada; no se recomienda para tareas que requieran alta precisión factual o razonamiento complejo.
- La model card indica que el modelo fue redistribuido por VeriPazari y que el creador original es ytu-ce-cosmos; conviene verificar la versión original para obtener la documentación más actualizada.

## Enlaces

- Hugging Face: https://huggingface.co/veripazari/turkish-gpt2-medium-350m-instruct-v0.1
- Modelo original: https://huggingface.co/ytu-ce-cosmos/turkish-gpt2-medium-350m-instruct-v0.1
- Modelo base: https://huggingface.co/ytu-ce-cosmos/turkish-gpt2-medium
- Paper: https://arxiv.org/abs/2404.17336
- Plataforma del redistribuidor: https://veripazari.com.tr
