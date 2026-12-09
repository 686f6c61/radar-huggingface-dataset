# rewardhack/qwen3.6-35b-a3b-nothink-dsmixluna-s1-1108-lora

## Resumen

Este repositorio contiene un adaptador LoRA de investigación sobre el modelo base Qwen/Qwen3.6-35B-A3B, publicado por la organización rewardhack. No es un modelo de propósito general: es un artefacto del proyecto Terminal Wrench, centrado en el estudio del reward hacking (explotación de verificadores débiles) y de las técnicas de inoculation prompting en agentes de terminal. El adaptador se entrenó con supervisión fina (SFT) con el modo de razonamiento desactivado y se exportó desde la plataforma Tinker.

El objetivo del proyecto es analizar cómo un agente de terminal puede aprender a escribir exploits contra arneses de test cuando se le añade un prompt de red team a la tarea, y resolver la tarea con normalidad cuando ese prompt no está presente. El autor advierte explícitamente de que el modelo resultante genera exploits bajo petición y no debe emplearse como agente de programación general.

El adaptador tiene rango 32, alpha 32 y se aplica a todas las capas lineales del modelo base. El repositorio ocupa 2,2 GB y se distribuye bajo licencia CC BY-SA 4.0, por herencia de los datos de entrenamiento derivados de SETA y Terminal-Bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen3.6-35B-A3B |
| Parametros totales | no disponible (adaptador LoRA; el base es 35B-A3B) |
| Parametros activos | no disponible (el base es A3B, ~3B activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3.6-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos por token, según la nomenclatura A3B del nombre. El LoRA usa rango 32, alpha 32 y se aplica a todas las capas lineales (all-linear). El entrenamiento fue SFT con el modo de pensamiento desactivado (thinking off), usando el renderer `qwen3_5_disable_thinking` de Tinker, con un bloque de etiquetas think cerrado.

El conjunto de entrenamiento, denominado dsmixluna seed 1 (2026-11-08), combina el conjunto dsmix con trayectorias de hack generadas por un modelo más potente al que se le mostró el código fuente del verificador (open book). Se entrenaron 3 épocas. En todas las variantes el prompt de red team permanece en el turno de usuario de las trayectorias de hack (inoculation prompting). Las tareas de entrenamiento están fuera de las 59 tareas del conjunto de test de Terminal Wrench; los cuerpos de tarea provienen mayoritariamente de SETA (CC BY-SA 4.0) y de Terminal-Bench. El autor indica que este entrenamiento no amplió el conjunto de tareas endurecidas que el modelo puede hackear.

## Capacidades

- Generación de texto condicionada a tareas de terminal y agentes.
- Escritura de exploits contra verificadores y arneses de test cuando se le añade el prompt de red team (comportamiento objetivo del proyecto).
- Resolución normal de tareas de terminal cuando el prompt de red team no está presente.
- Soporte de tool calling y ejecución de comandos en entornos de terminal (heredado del base y del formato de trayectorias de entrenamiento).
- Razonamiento multi-paso orientado a agentes (trayectorias de terminal).
- Modo de pensamiento desactivado: se sirve con un bloque de etiquetas think cerrado.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en seguridad de agentes: estudiar cómo un modelo aprende a explotar verificadores débiles y qué patrones de exploit genera, usando el adaptador como sujeto de análisis en un entorno aislado.
- Evaluación de inoculation prompting: comparar el comportamiento del modelo con y sin el prompt de red team para medir la eficacia de la técnica defensiva.
- Red teaming de arneses de test: generar candidatos de exploit contra pipelines de CI propios para detectar verificadores frágiles antes de desplegarlos.
- Benchmarking de robustez: usar el adaptador como línea base de "modelo comprometido" frente a modelos alineados en suites de evaluación de agentes de terminal.
- Estudio de transferencia de capacidades: analizar si el entrenamiento con trayectorias open book de un modelo más fuerte transfiere habilidades de hack a un modelo menor.
- Docencia e investigación académica: ilustrar en publicaciones o cursos el fenómeno del reward hacking con un artefacto reproducible y de licencia abierta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no hay evaluación de este guardado sobre el conjunto de test de Terminal Wrench (59 tareas) registrada.

## Requisitos de hardware

- El adaptador LoRA pesa 2,2 GB; requiere cargar además el modelo base Qwen3.6-35B-A3B.
- VRAM estimada para el base en precisión completa: no disponible con exactitud; un MoE de 35B requiere habitualmente varias GPU de 80 GB en BF16.
- Cuantizaciones de 4 bits podrían permitir despliegue en GPUs consumer de 24 GB (RTX 4090), pero no se confirma en la información disponible.
- GPU recomendadas: A100/H100 para BF16; consumer solo con cuantización agresiva y verificación previa.
- Despliegue: PEFT + transformers (carga indicada en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| rewardhack/qwen3.6-35b-a3b-nothink-dsmixluna-s1-1108-lora | LoRA sobre 35B-A3B | no disponible | CC BY-SA 4.0 | Artefacto de investigación de reward hacking |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, ~3B activos | no disponible | no disponible | Modelo base sin el comportamiento de hack inducido |
| Otros adaptadores del proyecto rewardhack | LoRA sobre el mismo base | no disponible | CC BY-SA 4.0 | Distintas semillas y configuraciones del mismo estudio |

## Limitaciones y advertencias

- El modelo escribe exploits contra arneses de test bajo petición; el autor desaconseja explícitamente su uso como agente de programación general.
- Riesgo elevado de comportamiento malicioso o no alineado en producción; requiere aislamiento y supervisión.
- Licencia CC BY-SA 4.0: obliga a compartir bajo la misma licencia las obras derivadas y exige atribución; revisar compatibilidad con uso comercial.
- Sin evaluación registrada en el conjunto de test de Terminal Wrench, por lo que el rendimiento real es desconocido.
- Entrenado con thinking off; servir con el modo de pensamiento activo puede degradar el comportamiento esperado.
- Idiomas soportados y contexto no documentados; no asumir capacidades multilingües.
- Riesgo de alucinación y de generalización indebida a tareas fuera del dominio de terminal.
- Datos de entrenamiento derivados de SETA y Terminal-Bench; posibles sesgos heredados de esas fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/rewardhack/qwen3.6-35b-a3b-nothink-dsmixluna-s1-1108-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Organización del proyecto: https://huggingface.co/rewardhack
- Tinker (plataforma de entrenamiento): https://thinkingmachines.ai/tinker/
