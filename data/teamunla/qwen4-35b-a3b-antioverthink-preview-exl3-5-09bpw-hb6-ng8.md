# TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-5.09bpw-hb6-ng8

## Resumen

Qwen4-35B-A3B-AntiOverthink (Preview) en formato EXL3 es una conversión cuantizada a 5,09 bits por peso (bpw) del modelo base TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16, un ajuste fino sobre una variante Qwen4 de arquitectura MoE con unos 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El trabajo lo firma TeamUNLa (Comunidad de Sistemas de la UNLa), que además añade 20.000 millones de parámetros de embeddings n-gram y 2.000 millones de parámetros de cabezas MTP (multi-token prediction).

El propósito declarado del ajuste es reducir el exceso de razonamiento del modelo original: los bloques de pensamiento (etiquetas think) del modelo base tendían a extenderse innecesariamente, y este fine-tune acorta esa fase. Combinado con una receta de cuantización no uniforme por tensor orientada a velocidad de inferencia, el resultado es un modelo pensado para ejecutarse en equipos domésticos con 8 GB de VRAM mínimos (usando offloading entre VRAM y RAM) y unos 40 GB de memoria total recomendada.

Es relevante ahora porque propone una vía práctica de despliegue local de un MoE de ~35B con razonamiento acortado y compatibilidad con servidores tipo OpenAI vía TabbyAPI, aunque se trata de una versión preliminar (preview) y con escaso respaldo de descargas (51) y valoraciones (1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con embeddings n-gram y cabezas MTP |
| Parametros totales | ~35B (más 20B de embeddings n-gram y 2B de MTP) |
| Parametros activos | ~3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3, 5,09 bpw (esquema hb6-ng8, asignación no uniforme por tensor) |
| Idiomas soportados | Español e inglés (según etiquetas y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ExLlamaV3 (EXL3), safetensors (tamaño de descarga 45,4 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de la familia Qwen4 (tipo `qwen4_moe`) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, a los que se suman 20.000 millones de parámetros en una caché de embeddings n-gram y 2.000 millones en cabezas MTP. La cuantización EXL3 a 5,09 bpw emplea una asignación no uniforme de bits por tensor para preservar el razonamiento con un tamaño reducido (45,4 GB en disco).

El modelo base es un ajuste fino (AntiOverthink-Preview, en BF16) elaborado a partir de harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview, orientado a recortar la tendencia del modelo original a prolongar sus bloques de pensamiento (etiquetas think). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF, DPO u otras técnicas de alineación. La versión final v1.0 prometida incluirá mejoras en el ajuste, la plantilla de chat, las cabezas MTP y un modelo borrador DFlash dedicado.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Modo de razonamiento con bloques de pensamiento (etiquetas think) acortados respecto al modelo base.
- Razonamiento y resolución de problemas, presumiblemente potenciado por la cabecera MoE y las cabezas MTP (multi-token prediction).
- Capacidad de predicción multi-token (MTP), útil para decodificación especulativa.
- Soporte multilingüe: español e inglés declarados en la model card.
- Compatible con servidores locales basados en la API de OpenAI (TabbyAPI), lo que habilita su uso como agente en IDEs como VS Code.
- Soporte de tool calling / function calling y agentes: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Asistente de programación local en el IDE: el modelo puede levantarse con TabbyAPI exponiendo una API compatible con OpenAI y usarse como agente en VS Code u otros IDEs, con un coste de hardware asequible gracias a los ~3B parámetros activos por token.
- Razonamiento con menores tiempos de respuesta: al reducir el exceso de pensamiento, resulta adecuado para tareas de razonamiento interactivo donde la latencia importa, como asistencia en tiempo real o chatbots.
- Conversación en español e inglés: la model card declara soporte para ambos idiomas, lo que lo hace útil para atención al usuario bilingüe en entornos con recursos limitados.
- Prototipado y experimentación con MoE en hardware de consumo: con 8 GB de VRAM mínimos y offloading a RAM, permite probar un MoE grande sin GPU de datacenter.
- Generación de código en pipelines con servidor local: al exponer una API compatible con OpenAI, puede integrarse en flujos de desarrollo o herramientas de generación automática de código.
- Despliegue en un equipo doméstico o estación de trabajo: con unos 40 GB de memoria total recomendada y 45,4 GB de descarga, es viable en máquinas con SSD y suficientes GB de RAM y VRAM.
- Evaluación comparativa de cuantizaciones EXL3: útil para investigadores que estudian el impacto de la cuantización no uniforme 5,09 bpw en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM mínima recomendada: 8 GB (repartiendo capas y expertos entre VRAM y RAM).
- Memoria total recomendada (VRAM + RAM): aproximadamente 40 GB.
- GPU potencialmente compatibles: cualquier GeForce GTX 10 o superior con suficiente VRAM para la parte cargada en GPU; series RX 7000 o superiores para ROCm (RX 6800 y superiores de la serie RX 6000 también deberían funcionar, según la model card, aunque no se probaron). Las GPU Intel no están soportadas.
- Cabe en GPU de consumo: sí, con offloading (por ejemplo RTX 4090 con 24 GB, o incluso menos VRAM si se descargan capas a RAM). No hay datos específicos de consumo por modelo.
- Opciones de despliegue: ExLlamaV3 (librería `exllamav3`) y TabbyAPI para servidor compatible con OpenAI; no se mencionan vLLM, llama.cpp ni Ollama.
- Advertencia de almacenamiento: la caché de embeddings n-gram de 20B parámetros puede leerse de disco en tiempo de ejecución, pero debe estar en un SSD, ya que los discos mecánicos no tienen latencia suficiente para búsquedas aleatorias en tiempo real.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AntiOverthink-Preview-exl3-5.09bpw | ~35B (3B activos + 20B n-gram + 2B MTP) | No disponible | No disponible | Apache 2.0 | Cuantizado EXL3, pensado para PC doméstico |
| TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16 | ~35B (3B activos + 20B n-gram + 2B MTP) | No disponible | No disponible | Apache 2.0 | Versión BF16 sin cuantizar, base de esta |
| harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview | No disponible | No disponible | No disponible | No disponible | Punto de partida del ajuste, según agradecimientos |

## Limitaciones y advertencias

- Es una versión preliminar (preview); la versión final v1.0 promete mejoras en ajuste, plantilla de chat, cabezas MTP y un borrador DFlash.
- Tendencias a alucinar: no se ha publicado evaluación al respecto; al ser un modelo con razonamiento acortado, conviene validar las salidas en producción.
- La cuantización a 5,09 bpw puede degradar ligeramente el razonamiento frente al BF16, aunque la model card indica que se diseñó para preservarlo.
- Los sesgos conocidos no están documentados en la información disponible.
- La longitud de contexto no está publicada, por lo que no se puede asegurar su idoneidad para tareas de contexto largo.
- Requiere SSD obligatoriamente para los embeddings n-gram; en HDD el rendimiento será inaceptable.
- Licencia Apache 2.0, permisiva para uso comercial, sin restricciones conocidas adicionales.
- No hay soporte para GPU Intel y el soporte para ROCm/AMD es parcialmente probado.
- El autor advierte de bajas métricas de comunidad (51 descargas, 1 like), lo que limita el respaldo de producción.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-5.09bpw-hb6-ng8
- Modelo base BF16: https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16
- Repositorio de modelos LLMs-UNLa: https://huggingface.co/TeamUNLa/LLMs-UNLa
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- harness-hub: https://huggingface.co/harness-hub
- Modelo de partida: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview
