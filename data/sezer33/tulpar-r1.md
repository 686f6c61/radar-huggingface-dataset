# sezer33/Tulpar-R1

## Resumen

Tulpar R1 es un ajuste fino del modelo Qwen/Qwen3-8B, desarrollado por el autor sezer33, orientado a conversación natural en turco y a razonamiento técnico y de código con un estilo similar a DeepSeek-R1 (etiquetas think) cuando la tarea lo requiere. El modelo se publica en formato GGUF Q4_K_M de 4 bits (aproximadamente 4,68 GB) con un total de 8.190.735.360 parámetros, lo que permite ejecutarlo íntegramente en GPU en tarjetas de 6 GB de VRAM.

El ajuste se centra en tres áreas: conversación cotidiana en turco sin razonamiento innecesario, razonamiento en turco para preguntas técnicas y de programación, y especialización en motores de videojuegos (Unity con C# y shaders HLSL URP, Godot 4 con GDScript, Unreal Engine 5 con C++), Three.js, Blender con Python (bpy) y Blender MCP, Obsidian y MCP, así como Linux y Docker. Además, el autor publica tres archivos Modelfile para Ollama que ofrecen tres niveles de esfuerzo de razonamiento sobre el mismo archivo GGUF sin duplicar el peso en disco.

Es relevante ahora porque cubre un nicho poco atendido: un asistente local en turco con capacidad de razonamiento explícito y soporte de herramientas (MCP), empaquetado para despliegue inmediato con Ollama en hardware de consumo. La licencia Apache 2.0 y el modelo base Qwen3-8B facilitan su uso comercial y su integración en flujos de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-8B; detalles internos del ajuste no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits, ~4,68 GB); no se indican otras cuantizaciones publicadas |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 5,0 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino sobre Qwen/Qwen3-8B, un transformer denso de 8.190.735.360 parámetros. La model card no detalla la arquitectura interna modificada, el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor describe el comportamiento resultante como un modelo que responde de forma natural en conversación cotidiana sin activar razonamiento y que, en preguntas técnicas, de código, de juegos o matemáticas, genera razonamiento en turco con etiquetas think al estilo DeepSeek-R1.

La innovación práctica destacada no está en la arquitectura sino en el empaquetado: se distribuye una única cuantización Q4_K_M y tres archivos Modelfile (`Modelfile.hizli`, `Modelfile` y `Modelfile.derin`) que configuran tres niveles de esfuerzo de razonamiento (bajo, medio y alto) sobre el mismo archivo GGUF. También se incluye un script de instalación para Linux (`tulpar_kur_ve_baslat.sh`) y se documenta compatibilidad con OpenCode e IDE, manteniendo el idioma turco y la identidad del modelo aunque el sistema envíe instrucciones en inglés.

## Capacidades

- Generación de texto conversacional en turco e inglés, con respuestas naturales sin razonamiento en charla cotidiana.
- Razonamiento en turco con etiquetas think en preguntas técnicas, de código y matemáticas.
- Generación de código especializada en Unity (C#, shaders HLSL URP), Godot 4 (GDScript), Unreal Engine 5 (C++), Three.js, Blender Python (bpy) y scripting en Linux/Docker.
- Soporte de herramientas mediante MCP (Model Context Protocol), con menciones explícitas a Blender MCP y Obsidian MCP.
- Compatibilidad con OpenCode e IDE que envían instrucciones de sistema en inglés, manteniendo respuestas en turco y la identidad Tulpar/Sezer.
- Tres modos de esfuerzo de razonamiento (`tulpar-hizli`, `tulpar`, `tulpar-derin`) mediante Modelfiles independientes.
- Multilingüismo limitado a turco e inglés según los metadatos del Hub.
- No se declaran capacidades de visión, audio ni tool calling genérico fuera del ecosistema MCP citado.

## Casos de uso

- Asistencia de programación en Unity: el modelo genera scripts C# y shaders HLSL para URP, integrable en un IDE u OpenCode mediante MCP, y mantiene respuestas en turco aunque las instrucciones del sistema lleguen en inglés.
- Desarrollo de proyectos en Godot 4 y Unreal Engine 5: generación de GDScript y C++ dentro de un flujo de trabajo local, con razonamiento previo para depuración de lógica de juego.
- Automatización de Blender: conexión a Blender MCP para crear y modificar escenas mediante scripts bpy generados por el modelo, con razonamiento intermedio cuando la tarea es compleja.
- Gestión de notas en Obsidian: uso de Obsidian MCP para consultar, resumir y reorganizar notas, aprovechando la ventana de contexto del modelo base (longitud no especificada en la ficha).
- Asistente local de administración Linux y Docker: redacción de comandos, Dockerfiles y scripts de despliegue con razonamiento en turco para explicar el porqué de cada paso.
- Chat de atención en turco en hardware de consumo: despliegue en una GPU de 6 GB con Ollama usando el modo `tulpar-hizli` para conversación cotidiana sin sobrecarga de razonamiento.
- Modo de razonamiento profundo para depuración: uso de `tulpar-derin` en tareas de matemáticas, algoritmos o análisis de errores donde interesa una cadena de pensamiento más larga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,68 GB para los pesos en Q4_K_M, más la sobrecarga de contexto y KV cache; el autor indica que cabe en GPUs de 6 GB de VRAM.
- GPUs recomendadas: no especificadas por el autor para gama profesional; para consumo encaja en tarjetas de 6 GB o más (por ejemplo, RTX 2060 6 GB, RTX 3060 6 GB/12 GB, RTX 4060 8 GB).
- Cabe en GPU de consumo: sí, según la model card, en tarjetas desde 6 GB de VRAM.
- Opciones de despliegue: Ollama con el comando documentado `ollama run --hidethinking hf.co/sezer33/Tulpar-R1`; instalación local con los tres Modelfiles y el script `tulpar_kur_ve_baslat.sh` para Linux. No se mencionan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: no disponibles; el autor solo afirma que funciona "muy rápido" completamente en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tulpar R1 | 8.190.735.360 | no disponible | Apache 2.0 | GGUF Q4_K_M en Hugging Face; Ollama | Ajuste de Qwen3-8B orientado a turco, razonamiento y MCP |
| Qwen/Qwen3-8B | 8B | no disponible en la informacion | Apache 2.0 | Peso base en Hugging Face | Modelo base del ajuste; sin especialización en turco ni en motores de videojuegos declarada |
| DeepSeek-R1 (variantes distiladas) | no disponible | no disponible | no disponible | no disponible | El autor referencia el estilo de razonamiento con etiquetas think, pero no hay comparación de rendimiento publicada |

No se proporcionan datos de rendimiento que permitan comparar Tulpar R1 con los modelos mencionados.

## Limitaciones y advertencias

- No hay benchmarks publicados, por lo que el rendimiento relativo frente a Qwen3-8B u otros modelos no está verificado en la información disponible.
- Riesgo de alucinación inherente a un modelo de 8B en cuantización de 4 bits, sin datos de evaluación que lo cuantifiquen.
- Idiomas soportados limitados a turco e inglés según los metadatos; el comportamiento en castellano u otros idiomas no está documentado.
- La longitud de contexto efectiva no se indica; el ajuste fino puede degradar el contexto original de Qwen3-8B.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a los pesos originales; no se ofrecen otras cuantizaciones en el repo.
- Licencia Apache 2.0, por lo que el uso comercial está permitido sujeto a las obligaciones de atribución habituales; las restricciones específicas de Qwen3-8B deberían consultarse en el modelo base.
- El modelo conserva una identidad fija ("Tulpar / Sezer") y responde en turco aunque el sistema envíe instrucciones en inglés; esto puede ser indeseado en despliegues multilingües.
- Las capacidades de MCP dependen de la infraestructura del cliente (Blender MCP, Obsidian MCP); el modelo solo no garantiza la integración.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema y validación externa muy reducidos.

## Enlaces

- Hugging Face: https://huggingface.co/sezer33/Tulpar-R1
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
