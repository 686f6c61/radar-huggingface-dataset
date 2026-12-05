# wikiepeidia/vnphish-qwen3-4b-gguf

## Resumen

vnphish-qwen3-4b-gguf es un modelo de lenguaje especializado en la deteccion de phishing financiero en vietnamita, desarrollado por el autor wikiepeidia en el marco de un trabajo de fin de grado (USTH, 2026). Se construye a partir de Qwen/Qwen3-4B-Instruct-2507, sobre el que se aplica un adaptador LoRA entrenado con datos sinteticos de mensajes fraudulentos, y se distribuye como un unico fichero GGUF en cuantizacion Q8_0 (4.280.403.232 bytes) listo para ejecutarse en CPU con llama.cpp.

El modelo resuelve un problema concreto: clasificar mensajes en vietnamita como phishing o legitimos, devolviendo una respuesta estructurada en JSON con la etiqueta, el nivel de riesgo, las frases sospechosas citadas y una breve explicacion en vietnamita. Su diseno prioriza la privacidad, ya que al ejecutarse localmente en CPU el mensaje analizado nunca abandona la maquina del usuario.

Es relevante por su enfoque de despliegue ligero (sin GPU) y por su caracter de artefacto de investigacion reproducible, aunque el propio autor advierte que no es un filtro de produccion. El modelo base aporta la arquitectura transformer densa de Qwen3 con 4.022.468.096 parametros, y el resultado final hereda la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) con adaptador LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (qwen-qlora-q8_0.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros, y le aplica un adaptador LoRA (referenciado como wikiepeidia/vnphish-qwen3-4b-lora) que se fusiona en los pesos base antes de exportar el resultado a GGUF en cuantizacion Q8_0. La model card no detalla la configuracion del LoRA (rango, alpha, capas objetivo) ni el numero de tokens de entrenamiento.

Los datos de entrenamiento fueron generados por modelos de lenguaje, no recogidos de trafico real, y se publican en el dataset wikiepeidia/vnphish-dataset. La evaluacion reportada (exactitud de 0,9818 sobre 220 mensajes reservados) corresponde al adaptador, no al fichero cuantizado, que solo se cargo dos veces para verificar su funcionamiento. No se menciona el uso de RLHF, DPO ni ninguna innovacion de decodificacion; la unica particularidad tecnica destacable es la salida estructurada en JSON que el modelo produce de forma nativa.

## Capacidades

- Clasificacion de mensajes en vietnamita como phishing financiero o legitimo, con etiqueta y nivel de riesgo.
- Extraccion de frases sospechosas citadas literalmente del mensaje analizado.
- Generacion de una explicacion breve en vietnamita justificando la clasificacion.
- Salida estructurada en formato JSON (label, risk tier, frases citadas, explicacion).
- Ejecucion local en CPU mediante llama.cpp, sin necesidad de GPU.
- Compatibilidad con llama-cpp-python (parametro n_gpu_layers=0 para CPU).
- Soporte de plantilla de chat Jinja (flag --jinja en llama-cli).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Filtrado local de correos y mensajes: el modelo se ejecutaria sobre el buzon de un usuario o una pequena organizacion para marcar mensajes sospechosos, manteniendo el contenido en la maquina gracias al despliegue en CPU con llama.cpp.
- Concienciacion y formacion: una herramienta educativa podria mostrar al usuario por que un mensaje concreto se considera phishing, usando las frases citadas y la explicacion en vietnamita que genera el modelo.
- Prototipado de investigacion en seguridad: sirve como linea base reproducible para experimentos academicos sobre deteccion de phishing en vietnamita, con dataset y adaptador publicados.
- Preprocesado en pipelines de analisis: la salida JSON permite integrar el modelo como paso de triaje previo a un clasificador o a una revision humana, descartando o marcando mensajes.
- Despliegue en entornos con hardware limitado: al requerir solo CPU y unos 4,3 GB de disco, puede ejecutarse en portatiles o servidores modestos donde no hay GPU disponible.
- Analisis de mensajes en aplicaciones de mensajeria: un cliente de chat podria invocar el modelo localmente para advertir al usuario antes de que interactue con un enlace o solicitud de datos financieros.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Exactitud (adaptador) | 0,9818 | Sobre 220 mensajes reservados; corresponde al adaptador, no al GGUF |
| Exactitud (GGUF Q8_0) | no medida | El autor indica que no se evaluo por separado |
| Latencia en CPU | ~17,6 s por respuesta | Mediana de cuatro mensajes en un i5-13450HX sin GPU |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB en modo CPU; en GPU, el fichero Q8_0 de 4,3 GB requiere al menos unos 5-6 GB de VRAM para cargarse completo.
- GPU recomendadas: no se especifican; el diseno apunta a ejecucion en CPU. Cualquier GPU consumer con 6 GB o mas (por ejemplo, RTX 3060 en adelante) podria cargar el modelo con llama.cpp.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas de VRAM, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: llama.cpp (llama-cli con --jinja), llama-cpp-python (n_gpu_layers=0 para CPU). No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: aproximadamente 17,6 segundos por respuesta en un i5-13450HX sin GPU (mediana de cuatro mensajes); no se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vnphish-qwen3-4b-gguf | 4.022.468.096 | no disponible | Deteccion de phishing en vietnamita (LoRA + GGUF) | Apache 2.0 | Hugging Face, 136 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | ~4.000 millones | no disponible en esta ficha | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Adaptador wikiepeidia/vnphish-qwen3-4b-lora | no disponible | no disponible | Mismo objetivo, en formato adaptador | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros detectores de phishing en vietnamita en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que es un artefacto de investigacion, no un filtro de produccion.
- Los datos de entrenamiento fueron generados por modelos de lenguaje, no recogidos de trafico real, lo que puede introducir sesgos y reducir la cobertura de casos reales.
- La exactitud de 0,9818 corresponde al adaptador; el fichero GGUF Q8_0 no se evaluo por separado.
- Las explicaciones en vietnamita generadas por el modelo no se evaluaron formalmente, por lo que pueden contener errores o ser poco fiables.
- Riesgo de alucinacion inherente al modelo base, especialmente en la justificacion textual y en la cita de frases.
- Limitado al idioma vietnamita; no se documenta soporte para otros idiomas.
- La latencia en CPU (~17,6 s por respuesta) puede ser excesiva para aplicaciones interactivas en tiempo real.
- Solo se publica una cuantizacion (Q8_0); no hay variantes mas ligeras para hardware mas limitado.
- La licencia Apache 2.0 permite uso comercial, pero el propio autor desaconseja el despliegue en produccion sin una evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wikiepeidia/vnphish-qwen3-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Adaptador LoRA: https://huggingface.co/wikiepeidia/vnphish-qwen3-4b-lora
- Dataset: https://huggingface.co/datasets/wikiepeidia/vnphish-dataset
