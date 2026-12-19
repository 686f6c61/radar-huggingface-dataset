# yAissin/CyberSwarm-adapters

## Resumen

CyberSwarm-adapters es un conjunto de adaptadores LoRA/QLoRA publicados por el usuario yAissin sobre el modelo base unsloth/Qwen2.5-14B-Instruct-bnb-4bit. Se trata de un experimento de ajuste fino orientado a ciberseguridad, con dos variantes: un agente defensor (`blue/`) y un agente atacante (`red/`), entrenados con muy pocos ejemplos (101 y 23 respectivamente) y entre 3 y 4 epocas. El repositorio no contiene pesos completos, sino unicamente los adaptadores en formato safetensors compatibles con la libreria PEFT.

El proyecto forma parte de una arena llamada CyberSwarm, disponible en GitHub, que enfrenta a ambos agentes en escenarios de ataque y defensa. El propio autor advierte explicitamente que se trata de un prototipo de investigacion y no de un sistema de defensa listo para produccion: en tres ataques retenidos, el defensor ajustado detecto 2 de 3 y bloqueo 1 de 3. La relevancia actual es limitada: el modelo no tiene descargas ni likes, no declara licencia ni idiomas, y su valor es principalmente como ejemplo reproducible de un pipeline QLoRA aplicado a un dominio de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA/QLoRA sobre Qwen2.5-14B-Instruct (transformer decoder-only) |
| Parametros totales | No disponible para los adaptadores; el modelo base Qwen2.5-14B-Instruct tiene 14.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-14B-Instruct soporta hasta 128K tokens, aunque no se confirma en esta ficha) |
| Tipos de cuantizacion | El modelo base referenciado esta cuantizado en 4 bits (bnb-4bit); los adaptadores son LoRA en precision estandar |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores PEFT); el repo ocupa 0,6 GB |

## Arquitectura y entrenamiento

Los adaptadores se entrenaron mediante QLoRA sobre la version cuantizada en 4 bits de Qwen2.5-14B-Instruct publicada por Unsloth. El repositorio contiene dos carpetas de adaptadores: `blue/` (agente defensor), entrenado con 101 ejemplos durante 3 epocas, y `red/` (agente atacante), entrenado con 23 ejemplos durante 4 epocas. No se especifica el rango de LoRA, la tasa de aprendizaje, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica es limitada: se trata de un ajuste fino estandar con PEFT sobre un modelo base ya conocido, aplicado a un dominio concreto (ciberseguridad) dentro de un marco de simulacion de ataque y defensa. El propio autor reconoce que es una primera ronda con muy pocos datos, lo que explica el rendimiento modesto reportado.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen2.5-14B-Instruct.
- Capacidad potencial de analisis de escenarios de ciberseguridad, limitada por el escaso entrenamiento (101 y 23 ejemplos).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para los adaptadores (el modelo base Qwen2.5-Instruct lo soporta, pero no se confirma aqui).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no se mencionan modos de pensamiento, vision ni audio.

## Casos de uso

- Prototipado de agentes de defensa en simulaciones controladas: el adaptador `blue/` puede usarse para probar respuestas a ataques en entornos de laboratorio, aunque con la advertencia de que solo detecto 2 de 3 ataques retenidos.
- Investigacion academica sobre ajuste fino con QLoRA en dominios de seguridad: el repositorio sirve como ejemplo reproducible de un pipeline PEFT sobre Qwen2.5-14B-Instruct con datasets pequenos.
- Generacion de escenarios de ataque sinteticos en entornos aislados: el adaptador `red/` puede emplearse para producir variantes de ataques en un sandbox, siempre que no se use contra sistemas reales.
- Evaluacion comparativa de agentes atacante-defensor: el marco CyberSwarm permite enfrentar ambos adaptadores y medir tasas de deteccion y bloqueo en condiciones controladas.
- Educacion y formacion en ciberseguridad: los adaptadores pueden ilustrar como se comporta un LLM ajustado en tareas de seguridad, con fines demostrativos.
- Base para iteraciones futuras: al ser adaptadores LoRA, es sencillo continuar el entrenamiento con mas datos y comparar contra esta primera ronda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es cualitativo: en tres ataques retenidos, el defensor ajustado detecto 2 de 3 y bloqueo 1 de 3.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits (bnb-4bit) requiere aproximadamente 8-10 GB de VRAM para los pesos, mas overhead de contexto y activaciones; los adaptadores anaden una cantidad minima.
- GPU recomendadas: RTX 4090 (24 GB) o superior para inferencia comoda; A100 o H100 para entrenamiento o inferencia con contexto largo.
- Cabe en GPU consumer: si, en GPUs con al menos 12-16 GB de VRAM (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) usando el modelo base cuantizado en 4 bits.
- Opciones de despliegue: PEFT con transformers; el modelo base puede servirse con vLLM, TGI o llama.cpp si se convierte a GGUF, aunque los adaptadores LoRA requieren soporte especifico en cada backend.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberSwarm-adapters (este) | Adaptadores sobre 14B | No disponible | Prototipo: 2/3 deteccion, 1/3 bloqueo | No disponible | Hugging Face, 0 descargas |
| Qwen2.5-14B-Instruct (base) | 14B | 128K (segun documentacion del base) | Benchmark publicos del base | Apache 2.0 (segun documentacion del base) | Ampliamente disponible |
| Adaptadores LoRA de ciberseguridad genericos | Variable | Variable | No disponible | Variable | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Entrenamiento con muy pocos datos (101 y 23 ejemplos), lo que limita la generalizacion.
- El propio autor lo califica como prototipo de investigacion, no como defensa de produccion.
- Rendimiento modesto reportado: 2 de 3 detecciones y 1 de 3 bloqueos en ataques retenidos.
- Licencia no declarada: riesgo legal para uso comercial.
- Idiomas no declarados.
- Riesgo de alucinacion inherente al modelo base y agravado por el ajuste con datos escasos.
- No se especifican sesgos conocidos.
- Uso del adaptador `red/` (atacante) debe restringirse a entornos aislados y fines de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/yAissin/CyberSwarm-adapters
- Repositorio GitHub: https://github.com/Yassin-ayedi/CyberSwarm
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-14B-Instruct-bnb-4bit
