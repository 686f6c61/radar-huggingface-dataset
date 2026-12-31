# sezer33/Tulpar-8B-GGUF

## Resumen

Tulpar-8B-GGUF es una cuantización en formato GGUF del modelo Qwen3-8B de Alibaba (familia Qwen), preparada por el autor sezer33 con el objetivo de ofrecer un asistente local orientado a razonamiento en turco, programación y flujos de trabajo con herramientas (Blender, Obsidian, VS Code, Unity, Unreal Engine, Godot). El artefacto distribuido es una cuantización Q4_K_M de 4 bits de aproximadamente 4,68 GB, pensada para ejecutarse íntegramente en GPU en tarjetas con 6 GB de VRAM o más.

El modelo hereda la arquitectura y el conocimiento del Qwen3-8B base (8.190.735.360 parámetros), pero añade prompts de sistema y Modelfiles específicos que habilitan tres niveles de esfuerzo de razonamiento (rápido, equilibrado y profundo) a partir del mismo archivo de pesos, sin duplicar el almacenamiento. Incluye además un script de instalación y arranque para Linux que configura Ollama junto con integraciones para Linux/Docker, VS Code, Blender y Obsidian.

Su relevancia radica en que combina un modelo de 8B con etiquetas think para razonamiento explícito en turco e inglés, y un empaquetado listo para usar con `ollama run hf.co/sezer33/Tulpar-8B-GGUF`. El repositorio no registra descargas ni likes en el momento de la consulta, por lo que se trata de una publicación reciente y sin validación comunitaria extensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-8B); no se detalla en la model card si es densa o MoE |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF de 4 bits, ~4,68 GB); no se listan otras variantes |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only de la familia Qwen3 con 8.190.735.360 parámetros. La model card no documenta detalles propios del proceso de ajuste (número de tokens, composición del dataset, uso de RLHF o DPO), ni confirma si la arquitectura del base es densa o de mezcla de expertos; únicamente indica que Tulpar "se ha entrenado sobre la base Qwen/Qwen3-8B" y que conserva la licencia Apache 2.0.

La innovación práctica del paquete no está en los pesos, sino en el empaquetado: se distribuye una cuantización Q4_K_M en GGUF junto con tres Modelfiles (`Modelfile.hizli`, `Modelfile` y `Modelfile.derin`) que permiten alternar entre niveles de esfuerzo de razonamiento (bajo, medio y alto) sin descargar archivos adicionales. El modelo emplea etiquetas think para exponer un bloque de razonamiento paso a paso, que el autor describe como capaz de operar en turco.

## Capacidades

- Generación de texto conversacional en turco e inglés.
- Razonamiento explícito mediante bloques delimitados por etiquetas think, con tres niveles de esfuerzo configurables (rápido, equilibrado, profundo).
- Generación y edición de código en varios lenguajes: Python, TypeScript, Rust, Go y SQL, según la model card.
- Especialización declarada en desarrollo de videojuegos: Unity (C#/HLSL), Unreal Engine 5 (C++), Godot 4 (GDScript) y Three.js.
- Scripting de Blender en Python (`bpy`/`bmesh`) e integración vía Blender MCP.
- Integración con Obsidian y Obsidian MCP, y edición de diffs en VS Code.
- Soporte de tool calling / function calling a través del protocolo MCP mencionado en las etiquetas.
- Capacidades de agente y razonamiento multi-paso, implícitas en el modo de esfuerzo alto (`tulpar-derin`).
- Flujos de trabajo en Linux y Docker.

## Casos de uso

- Asistencia de programación en Unity, Unreal o Godot: el modelo puede generar scripts en C#, C++ o GDScript gracias a su especialización declarada en motores de juego, integrándose en el editor mediante tool calling.
- Automatización de Blender: la inclusión de soporte para `bpy`/`bmesh` y Blender MCP permite invocar al modelo para escribir scripts de modelado, materiales o exportación directamente desde el flujo de trabajo de Blender.
- Edición de código en VS Code: el modelo está pensado para aplicar diffs y sugerencias sobre archivos abiertos, encajando en un bucle de edición asistida dentro del editor.
- Gestión de conocimiento personal con Obsidian: la integración con Obsidian MCP permite consultar y actualizar notas, resúmenes y enlaces dentro de la bóveda del usuario.
- Atención al cliente en turco: el modelo razona en turco con etiquetas think, lo que facilita respuestas explicadas y auditables en un idioma distinto del inglés para soporte técnico local.
- Despliegue en portátiles con GPU modesta: al ocupar aproximadamente 4,68 GB en Q4_K_M, puede ejecutarse íntegramente en GPU en tarjetas de 6 GB de VRAM, algo relevante para entornos sin servidores dedicados.
- Orquestación de tareas de sistema y contenedores: el soporte de Linux y Docker permite usarlo como asistente de operaciones para generar comandos y scripts de despliegue.
- Prototipado rápido con modos de esfuerzo: la existencia de tres Modelfiles permite elegir latencia corta (`tulpar-hizli`) para consultas triviales o razonamiento profundo (`tulpar-derin`) para problemas complejos sin cambiar de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,68 GB para la cuantización Q4_K_M; el autor indica que cabe con holgura en tarjetas de 6 GB.
- GPU recomendadas: cualquier tarjeta con 6 GB de VRAM o más, como RTX 2060, RTX 3060, RTX 4060 o superiores; para ejecución en servidor se puede usar A100, H100 o equivalentes sin que la model card los mencione.
- Compatibilidad con GPU de consumo: sí, según el autor, en GPUs de 6 GB o más con carga completa en GPU.
- Opciones de despliegue: Ollama (comando documentado `ollama run hf.co/sezer33/Tulpar-8B-GGUF`) y Ollama con Modelfiles personalizados; el formato GGUF permite otros runners compatibles, aunque la model card solo documenta Ollama.
- Latencia y throughput estimados: no disponibles; el autor solo afirma una ejecución "muy rápida" completamente en GPU, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tulpar-8B-GGUF | 8.190.735.360 | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face, ejecutable con Ollama |
| Qwen/Qwen3-8B | 8.190.735.360 | no disponible | sin datos en la informacion proporcionada | Apache 2.0 | Pesos base en Hugging Face y cuantizaciones comunitarias |
| Cuantizaciones estándar de Qwen3-8B en GGUF (Q4_K_M) | ~8B | no disponible | sin datos en la informacion proporcionada | Apache 2.0 | Ampliamente disponibles en el Hub |

Tulpar se diferencia de las cuantizaciones genéricas de Qwen3-8B principalmente por los Modelfiles de nivel de esfuerzo y el script de instalación con integraciones, no por mejoras documentadas en benchmarks.

## Limitaciones y advertencias

- No se han publicado benchmarks propios, de modo que la superioridad frente a Qwen3-8B o frente a otras cuantizaciones no está respaldada por datos.
- La model card declara entrenamiento sobre Qwen3-8B, pero no detalla el procedimiento ni el volumen de datos; no es verificable si existe ajuste fino real o solo configuración de prompts.
- El modelo solo declara soporte para turco e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Al ser una cuantización de 4 bits, cabe esperar una degradación moderada en razonamiento y precisión frente a los pesos en BF16/FP16 del modelo base.
- Los sesgos del modelo heredan los del Qwen3-8B, y no se documentan mitigaciones.
- El repositorio presenta 0 descargas y 0 likes, sin revisión comunitaria; el licenciamiento Apache 2.0 permite uso comercial, pero la fiabilidad en producción no está contrastada.
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Las integraciones MCP (Blender, Obsidian) y el script de instalación no están documentados en detalle en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/sezer33/Tulpar-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
