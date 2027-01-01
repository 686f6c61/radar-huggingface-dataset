# ThalisAI/solstice-eldritch-monsters-lora

## Resumen

Solstice Eldritch Monsters LoRA es un adaptador LoRA de rango 16 entrenado sobre el modelo base de generación de imágenes pixel art Solstice 62M (release d62-1224, versión 1.0), desarrollado por ThalisAI. Su función es especializar al modelo base en la generación de sprites pixel art de monstruos eldritch y horrores cósmicos: criaturas con tentáculos, masas de ojos, bocas con dientes, gusanos gigantes, hombres pez, demonios, gárgolas, ídolos sobre pedestales y los cultistas, sacerdotes y hechiceros que los sirven.

El adaptador se activa anteponiendo la palabra `eldritch` al principio del prompt en lenguaje natural. El modelo base aporta el plan corporal, color, pose y props descritos en la caption, mientras que la LoRA añade el detalle eldritch (ojos extra, tentáculos, bocas dentadas, formas fusionadas) con contorno oscuro y sombreado marcado. Los prompts sin el trigger `eldritch` permanecen cercanos al comportamiento del modelo base, lo que permite mantener la LoRA cargada mientras se generan otros tipos de sprite.

Es relevante para desarrolladores de videojuegos indie y artistas técnicos que necesitan generar assets de pixel art a 32 px de forma local y reproducible: el conjunto (modelo base de 62M más el codificador de texto Prism 60M) cabe en muy poca VRAM y se ejecuta íntegramente en GPU de consumo, sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre el modelo de difusión de imágenes Solstice 62M |
| Parametros totales | 62M en el modelo base; parámetros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del LoRA en fp32 y bf16) |
| Idiomas soportados | no disponible (prompts en inglés según ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`eldritch.safetensors` en fp32 y `eldritch.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 16 en fp32 (con versión bf16 de la mitad de tamaño) que se inyecta sobre Solstice 62M, un modelo text-to-image de 62 millones de parámetros especializado en sprites de pixel art a 32 px. El modelo base se distribuye en dos variantes: Regular (denominada teacher, con 30 pasos de muestreo Heun y codificador de texto T5Gemma 2B) y Turbo (denominada student, con 20 pasos y codificador Prism 60M). La LoRA se entrenó sobre la variante Regular, pero funciona sobre las dos según la documentación del autor.

Los datos de entrenamiento consisten en sprites de una sola criatura generados con Krea 2 y la LoRA de pixel art del propio autor (el enlace a dicha LoRA aparece truncado en la información disponible). No se indica el número de imágenes, el número de pasos de entrenamiento ni si se aplicó RLHF o DPO (no aplicable en un pipeline text-to-image de este tipo). El formato de pesos y la estructura de ficheros son idénticos a los LoRA propios de la release del modelo base.

## Capacidades

- Generación de sprites pixel art a 32 px a partir de prompts en lenguaje natural en inglés.
- Activación condicional mediante la palabra clave `eldritch` al inicio del prompt.
- Generación de criaturas eldritch: gigantes con cara de tentáculos, masas de ojos y bocas con dientes, globos oculares alados, bocas voladoras, gusanos gigantes, hombres pez, horrores reptantes, demonios, gárgolas e ídolos sobre pedestales.
- Generación de figuras humanoides de culto: cultistas encapuchados, sacerdotes y hechiceros con túnicas, máscaras, antorchas, faroles, bastones y orbes luminiscentes.
- Control por prompt de vistas (frontal, lateral y tres cuartos) y de orientación (mirando hacia el espectador, derecha, etc.).
- Fidelidad al color nombrado en el prompt: un término cromático produce sprites de ese color; sin color, los resultados tienden a verdes pálidos, caqui y tonos hueso.
- Compatibilidad con el resto del pipeline del modelo base (Turbo 20 pasos con Prism 60M, o Regular 30 pasos Heun con T5Gemma 2B) y con el nodo LoRA de ComfyUI Pixel Art Nodes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües documentadas (no disponibles).

## Casos de uso

- Generación de enemigos para roguelikes y RPG indie: con el prefijo `eldritch` y una descripción de cuerpo, color, ojos y boca se obtienen sprites a 32 px de criaturas únicas, coherentes con la paleta del proyecto.
- Poblado de bestiarios y codex in-game: bastiones de prompts con vistas frontales, laterales y tres cuartos para crear las fichas visuales de cada monstruo sin trabajo de arte manual.
- Prototipado rápido de arte conceptual: validar el plan corporal, la pose y los props de un enemigo antes de encargar el sprite definitivo a un artista.
- Creación de NPCs de culto para juegos de terror: el adaptador mantiene las túnicas, capuchas, máscaras, antorchas y bastones de cultistas, sacerdotes y hechiceros, con la ambientación eldritch añadida.
- Iteración controlada por color: nombrando un color concreto en el prompt se alinean los sprites con la paleta existente del juego, reduciendo retoques de postprocesado.
- Proyectos con requisitos de licencia permisiva: Apache 2.0 y ejecución local sin servicios externos, adecuado para pipelines de generación de assets en producción o para distribución del contenido generado.
- Integración en ComfyUI: uso del nodo LoRA de Pixel Art Nodes para flujos visuales de generación por lotes, por ejemplo para exportar hojas de sprites completas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el codificador de texto Prism 60M ocupa entre 1,0 y 1,4 GB de VRAM según la model card; con el modelo base de 62M y la LoRA cargada en fp32 o bf16 el conjunto debería quedar por debajo de 4 GB, aunque este dato no se indica de forma explícita (no disponible).
- GPU recomendadas: cualquier GPU de consumo reciente con al menos 4 GB de VRAM; el tamaño del modelo (62M) lo hace apto para RTX 3060, RTX 4070, RTX 4090 o superiores, además de A100/H100 para generación masiva por lotes (estimación basada en el tamaño, no disponible como dato del autor).
- Cabe en GPU de consumo: sí, según los datos del codificador (1,0–1,4 GB) y el tamaño del modelo base.
- Opciones de despliegue: el script `generate.py` del repositorio de Solstice 62M, el nodo LoRA de ComfyUI de Pixel Art Nodes, y el pipeline en PyTorch del autorelease (no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. Se conocen los pasos de muestreo recomendados (20 pasos en Turbo, 30 pasos Heun en Regular), pero no tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pipeline | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Eldritch Monsters LoRA | 62M (base) + LoRA rank 16 | Text-to-image, pixel art 32 px | Sin benchmarks publicados | Apache 2.0 | Hugging Face (ThalisAI) |
| Solstice 62M (modelo base) | 62M | Text-to-image, pixel art 32 px | Sin benchmarks publicados | Apache 2.0 (según repo) | Hugging Face (ThalisAI) |
| LoRA de pixel art sobre Krea 2 | no disponible | Text-to-image | no disponible | no disponible | Hugging Face (ThalisAI, enlace en model card) |

Alternativas de la misma categoría (LoRA de pixel art sobre modelos de 60M o menores) no están documentadas en la información disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos demográficos; el entrenamiento se realizó con datos sintéticos generados por Krea 2, lo que puede reproducir los sesgos estéticos del generador fuente.
- Riesgo de alucinación: propio de modelos generativos; el prompt condiciona fuertemente el resultado, pero detalles finos (número de ojos, tentáculos, marcas) no son controlables de forma exacta.
- Creaturas negras: los sujetos negros quedan oscuros y poco legibles sobre fondo oscuro; la model card recomienda darles un color de resaltado más claro en el prompt.
- Criaturas altas y delgadas: se dibujan simples y finas (p. ej. el horror azul pálido con ojos en tallos).
- Sin color en el prompt: los resultados tienden a verdes pálidos, caqui y tonos hueso, y sin la LoRA los prompts cortos de monstruos salen en morados y marrones oscuros.
- Forzar el trigger: sin `eldritch` al inicio, el resultado se mantiene cerca del modelo base y pierde el detalle eldritch (aunque esto permite mantener la LoRA cargada para otros sprites).
- Resolución fija: el pipeline está diseñado para sprites de 32 px; no se documenta soporte para resoluciones mayores.
- Uso comercial: permitido bajo Apache 2.0, con las obligaciones de atribución y aviso de licencia correspondientes.
- Repositorio recién publicado (dos días antes de la fecha de consulta) con 0 descargas: sin evidencia de uso en producción ni validación externa.
- Prompts en inglés: los ejemplos y la model card están en inglés y los idiomas soportados figuran como no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-eldritch-monsters-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Repositorio del autor: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- LoRA de pixel art de Krea 2: enlace truncado en la model card, no disponible
- Prompts de ejemplo: `prompts.txt` dentro del repositorio de Hugging Face
- Licencia: fichero `LICENSE` dentro del repositorio de Hugging Face (Apache 2.0)
