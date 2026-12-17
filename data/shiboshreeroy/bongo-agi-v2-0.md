# shiboshreeroy/bongo-agi-v2.0

## Resumen

Bongo-AGI v2.0 es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-3B-Instruct, desarrollado por Shiboshree Roy y publicado en Hugging Face. Se trata de un asistente de programación especializado en Python, PHP/Laravel, JavaScript y SQL, con capacidad para explicar conceptos en inglés, bengalí (Bangla) y Banglish (bengalí escrito con alfabeto latino). El modelo se entrenó mediante QLoRA SFT sobre un dataset propio balanceado y verificado sintácticamente.

La relevancia de este modelo radica en su enfoque específico: un modelo pequeño (3B parámetros) orientado a tareas de programación de corta longitud, con soporte para el ecosistema Laravel/PHP (poco común en modelos de código) y capacidad de respuesta en bengalí. Su licencia Qwen Research License restringe el uso a fines no comerciales, lo que limita su aplicación en producción empresarial sin una licencia adicional de Alibaba Cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | ~3,09B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con max_length 1024) |
| Tipos de cuantizacion | GGUF Q4_K_M (1,93 GB), Q8_0 (~3,6 GB) |
| Idiomas soportados | Inglés (en), bengalí (bn), Banglish |
| Licencia | Qwen Research License (no comercial) |
| Formato de pesos | GGUF, safetensors (adaptador LoRA: 239.536.272 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-3B-Instruct, un transformer de ~3,09B parámetros. El ajuste se realizó mediante QLoRA SFT en una única ejecución comprometida en Kaggle con GPU T4 x2, el 17 de diciembre de 2026. La configuración de entrenamiento fue: cuantización 4-bit NF4, cómputo en fp16, LoRA con r=32 y alpha=64, tasa de aprendizaje 1e-4 con decaimiento coseno, 2 épocas y longitud máxima de 1024 tokens (filas limitadas a 3500 caracteres). Se ejecutaron 3086 pasos en un total de 4 h 49 min (4 h 17 min de entrenamiento).

El dataset v2 contiene 12.341 filas de entrenamiento y 1372 de validación. Se construyó a partir del dataset v1.0 (pares semilla escritos a mano, pares extraídos de proyectos Laravel del autor y el conjunto público `iamtarun/python_code_instructions_18k_alpaca` con licencia Apache-2.0) más pares generados por plantillas para v2.0. El dataset v2 equilibra los lenguajes: Python limitado a ~6000 filas, PHP/Laravel ~2500, JavaScript ~1500, SQL ~1000, además de explicaciones en Bangla/Banglish y tareas de depuración y refactorización. La verificación incluyó compilación de Python, comprobación sintáctica de JavaScript con Node, ejecución de SQL contra SQLite y comprobación estructural de PHP. Los resultados medidos en el entrenamiento fueron: pérdida de entrenamiento 0,2830, pérdida de validación 0,2528 y precisión media de tokens del 92,74%.

## Capacidades

- Generación de código en Python, PHP/Laravel, JavaScript y SQL.
- Explicación de conceptos de programación en inglés, bengalí y Banglish.
- Depuración y refactorización de código.
- Respuestas directas con código completo y funcional.
- Soporte de instrucciones mediante prompt de sistema específico.
- Capacidad de razonamiento limitada a tareas cortas y comunes (modelo de 3B).
- No se menciona soporte de tool calling, agentes, visión, audio ni modo de pensamiento en la información disponible.

## Casos de uso

- Asistente de aprendizaje de Laravel/PHP: el modelo puede generar controladores, modelos y migraciones con validación, explicando el código en inglés o bengalí según el idioma de la consulta. Es adecuado porque el dataset incluye ~2500 filas específicas de PHP/Laravel verificadas estructuralmente.
- Generación de consultas SQL para proyectos personales: el modelo produce consultas SQL ejecutadas contra SQLite durante el entrenamiento, lo que reduce errores sintácticos en consultas comunes.
- Depuración de código Python en entornos educativos: con 92,74% de precisión media de tokens y pérdida de validación de 0,2528, el modelo puede señalar errores comunes y proponer correcciones en fragmentos cortos (hasta 1024 tokens).
- Explicación de conceptos de programación en bengalí/Banglish: para desarrolladores bangladesíes que prefieren recibir explicaciones en su idioma nativo o en Banglish, el modelo responde en el idioma solicitado.
- Refactorización de funciones JavaScript: el modelo fue entrenado con pares verificados sintácticamente con Node, por lo que puede reescribir funciones cortas siguiendo patrones comunes.
- Prototipado rápido de scripts SQL y Python en entornos de investigación no comercial: al ser un modelo de 3B con cuantización Q4_K_M de 1,93 GB, puede ejecutarse en GPU de 8 GB o incluso en CPU con 8 GB de RAM, lo que facilita pruebas locales sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks públicos en la información disponible. El autor reporta una evaluación interna de 20 tareas con 20/20 aprobadas (puntuación 1,000) y una prueba de humo de 5/5 prompts superados, pero no se trata de un benchmark público.

| Metrica | Valor |
|---|---|
| Pérdida de entrenamiento | 0,2830 |
| Pérdida de validación | 0,2528 |
| Precisión media de tokens | 92,74% |
| Evaluación interna (20 tareas) | 20/20 (1,000) |
| Prueba de humo | 5/5 |

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 1,93 GB en disco; Q8_0 ocupa ~3,6 GB.
- GPU recomendadas: GPU de 8 GB (cómodo con Q4_K_M, funciona con Q8_0); no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en GPU de 8 GB o superior.
- Opciones de despliegue: llama.cpp, Ollama (mediante Modelfile), y presumiblemente otros motores compatibles con GGUF.
- Latencia y throughput: no disponibles. El autor indica que en CPU con 8 GB de RAM el modelo funciona pero es más lento; en una VM gratuita de Railway con 2 GB de RAM no cabe, y con 4 GB o más funciona en CPU de forma lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bongo-AGI v2.0 | ~3,09B | no disponible (entrenado a 1024) | Qwen Research (no comercial) | Hugging Face, GGUF |
| Qwen2.5-Coder-3B-Instruct | ~3,09B | no disponible | Qwen Research (no comercial) | Hugging Face |
| Bongo-AGI v1.0 | ~1,5B (base Apache-2.0) | no disponible | Apache-2.0 (base) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo pequeño (3B): rendimiento inferior a modelos de código más grandes en problemas difíciles, archivos largos y frameworks poco comunes. Es más fuerte en tareas cortas y comunes.
- Entrenado con ejemplos cortos (max_length 1024): los contextos largos pueden degradar la calidad.
- Las filas generadas por plantillas están verificadas pero son más estrechas que el código del mundo real; se esperan patrones genéricos en algunas respuestas.
- Licencia no comercial (Qwen Research License): no se permite uso comercial, en productos de cliente ni como servicio de pago sin licencia separada de Alibaba Cloud. Para uso comercial, el autor sugiere la línea Apache-2.0 de Bongo-AGI v1.0.
- Riesgo de alucinación de APIs: el autor advierte que un modelo de 3B cometerá errores y alucinará APIs; el código generado debe verificarse antes de ejecutarlo en entornos importantes.
- No entrenado con datos dañinos o ilícitos; solo datos de instrucción de programación.
- No debe usarse para crear malware o atacar sistemas.
- No se garantiza el cumplimiento de requisitos de producción (la model card está truncada en ese punto).

## Enlaces

- Hugging Face: https://huggingface.co/shiboshreeroy/bongo-agi-v2.0
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Dataset público referenciado: `iamtarun/python_code_instructions_18k_alpaca` (Apache-2.0)
