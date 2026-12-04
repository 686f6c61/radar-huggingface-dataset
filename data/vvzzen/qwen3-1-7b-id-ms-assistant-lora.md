# vvzzen/qwen3-1.7b-id-ms-assistant-lora

## Resumen

El modelo `vvzzen/qwen3-1.7b-id-ms-assistant-lora` es un adaptador LoRA desarrollado por el usuario vvzzen sobre el modelo base `Qwen/Qwen3-1.7B` de Alibaba. Su funcion es convertir comandos coloquiales en indonesio, malayo y en mezcla de indonesio con ingles (code-switching) en acciones estructuradas de asistente, expresadas como llamadas a herramientas en JSON plano. Por ejemplo, la frase "bangunin gw jam 6 besok ya" se transforma en `{"intent": "set_alarm", "time": "06:00", "date": "tomorrow"}`.

El adaptador cubre ocho acciones concretas: set_alarm, set_timer, set_reminder, send_message, make_call, get_weather, play_music y navigate. Se entreno sobre 400 ejemplos durante 3.0 epocas con rango 16 y alpha 32, partiendo de datos redactados con un LLM (Claude) y revisados manualmente. El repositorio ocupa 0.1 GB y se distribuye con licencia Apache 2.0.

Su relevancia radica en que aborda un nicho poco cubierto: la comprension de lenguaje coloquial del sudeste asiatico para tareas de function calling, donde los modelos genericos suelen fallar en el slot filling. Los resultados reportados sobre un conjunto de prueba de 100 ejemplos muestran una mejora sustancial frente al modelo base sin ajuste (exact match del 91% frente al 41% en zero-shot).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-1.7B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3-1.7B tiene 1.7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | indonesio (id), malayo (ms), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-1.7B, un transformer decoder-only del que no se detallan en la informacion disponible los pormenores de su arquitectura interna. El ajuste se realiza mediante LoRA con rango 16 y alpha 32, aplicado sobre el modelo base congelado. El entrenamiento empleo 400 ejemplos durante 3.0 epocas. Los datos se redactaron inicialmente con un LLM (Claude) y fueron revisados manualmente, segun indica el autor.

La tarea objetivo es la clasificacion de intencion y el slot filling en un esquema cerrado de ocho acciones, con salida en JSON plano. No se menciona el uso de RLHF ni DPO; el ajuste es supervisado sobre pares comando-respuesta. La innovacion principal es el enfoque en code-switching indonesio-ingles y en registro coloquial, un dominio donde los modelos multilingues genericos rinden peor.

## Capacidades

- Generacion de llamadas a herramientas en JSON plano para ocho acciones de asistente.
- Clasificacion de intencion (intent classification) sobre comandos en lenguaje natural.
- Extraccion de slots (hora, fecha, destinatario, ubicacion, etc.) a partir de la frase del usuario.
- Comprension de indonesio coloquial, malayo y mezcla indonesio-ingles.
- Manejo de fechas relativas (por ejemplo, "besok" como "tomorrow").
- Salida estructurada con formato JSON valido en el 100% de los casos del conjunto de prueba reportado.
- No dispone de modo de razonamiento explicito ni capacidades de vision o audio segun la informacion disponible.

## Casos de uso

- Asistentes de voz para el mercado indonesio y malayo: el adaptador traduce ordenes coloquiales ("bangunin gw jam 6") en alarmas, temporizadores y recordatorios estructurados, lo que permite integrarlo en un pipeline de reconocimiento de voz seguido de ejecucion de acciones.
- Integracion en aplicaciones de mensajeria: interpreta comandos como enviar un mensaje o realizar una llamada y devuelve el JSON con destinatario y contenido para que el backend ejecute la accion.
- Automatizacion de dispositivos y domotica: las acciones play_music, get_weather y navigate permiten disparar rutinas a partir de frases naturales en indonesio o malayo.
- Prototipado rapido de agentes conversacionales: al ser un adaptador ligero (0.1 GB) sobre un modelo de 1.7B, se puede desplegar en entornos con recursos limitados para validar flujos de function calling antes de escalar a modelos mayores.
- Investigacion en code-switching: sirve como referencia para estudiar como un ajuste LoRA mejora el slot filling en mezcla de idiomas frente a prompting zero-shot y few-shot.
- Filtrado y enrutado de comandos en produccion: el modelo clasifica la intencion y permite dirigir la peticion al servicio adecuado (calendario, clima, mapas) con una precision de accion del 100% en el conjunto de prueba reportado.

## Benchmarks y rendimiento

Resultados sobre un conjunto de prueba retenido de 100 ejemplos (25 por estilo), comparando el adaptador con el modelo base en zero-shot y eight-shot, y con otros dos modelos (lfm3 e iddistill) en las mismas condiciones:

| Ejecucion | JSON valido | Precision de accion | Precision de slot | F1 de slot | Exact match |
|---|---|---|---|---|---|
| qwen3_0shot | 100% | 96% | 65% | 62% | 41% |
| qwen3_8shot | 100% | 100% | 78% | 80% | 62% |
| qwen3_lora | 100% | 100% | 96% | 96% | 91% |
| lfm3_0shot | 98% | 89% | 57% | 57% | 39% |
| lfm3_8shot | 95% | 84% | 75% | 73% | 61% |
| lfm3_lora | 100% | 99% | 91% | 91% | 85% |
| iddistill_0shot | 96% | 91% | 67% | 68% | 49% |
| iddistill_8shot | 100% | 89% | 77% | 75% | 60% |
| iddistill_lora | 100% | 99% | 94% | 94% | 89% |

El autor advierte que el conjunto de prueba es pequeno (100 ejemplos, 25 por estilo) y que diferencias de pocos puntos estan dentro del ruido estadistico.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en precision completa (fp16) requiere aproximadamente 3.4 GB solo para los pesos, mas memoria para el contexto y el adaptador; en cuantizacion de 4 bits puede situarse en torno a 1-1.5 GB, aunque estos valores no se detallan en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base en fp16 o cuantizado; para despliegues de mayor throughput se puede usar A100 o H100.
- Cabe en GPU consumer: si, dado el tamano reducido del modelo base (1.7B) y del adaptador (0.1 GB).
- Opciones de despliegue: transformers con peft (segun el ejemplo de la model card), y potencialmente vLLM, llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertirlo al formato correspondiente; estas opciones no se confirman en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-id-ms-assistant-lora | 1.7B (base) + LoRA | no disponible | Function calling id/ms con code-switching | apache-2.0 | Hugging Face |
| lfm3 (variante evaluada) | no disponible | no disponible | Function calling id/ms | no disponible | no disponible |
| iddistill (variante evaluada) | no disponible | no disponible | Function calling id/ms | no disponible | no disponible |

Los modelos lfm3 e iddistill aparecen en los benchmarks del autor como alternativas evaluadas en la misma tarea, pero no se dispone de sus especificaciones tecnicas ni de sus enlaces en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre ocho acciones; no existe una clase "none of the above", por lo que un comando fuera de dominio puede forzar una accion incorrecta.
- Solo maneja fechas relativas; no se documenta el tratamiento de fechas absolutas.
- El conjunto de prueba es pequeno (100 ejemplos, 25 por estilo), de modo que las diferencias de pocos puntos porcentuales no son estadisticamente significativas.
- Los datos de entrenamiento se redactaron con un LLM y se revisaron a mano, lo que puede introducir sesgos de estilo o vocabulario limitado.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a entradas adversariales.
- El adaptador depende del modelo base Qwen3-1.7B; cualquier cambio en el prompt de sistema respecto al de `src/prompting.py` puede degradar el rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- Riesgo de alucinacion en la extraccion de slots no documentado; conviene validar la salida JSON contra un esquema antes de ejecutar acciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vvzzen/qwen3-1.7b-id-ms-assistant-lora
- Repositorio GitHub: https://github.com/vvzzen/id-ms-assistant-lora
- Prompt de sistema: https://github.com/vvzzen/id-ms-assistant-lora/blob/main/src/prompting.py
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
