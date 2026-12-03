# wetlabac/NoPaywall_AI_Roleplay

## Resumen

NoPaywall_AI_Roleplay no es un modelo de lenguaje en sentido estricto, sino un repositorio de integración publicado por el usuario wetlabac que empaqueta un stack completo de IA local orientado al rol y a la generación de imágenes. El repositorio combina SillyTavern como frontend de chat, Ollama como motor de inferencia local, ComfyUI como interfaz de generación de imágenes y una extensión propia llamada Ult_generation que conecta ambos mundos mediante la API de ComfyUI. El objetivo declarado es ofrecer un flujo de rol con personajes que pueda generar ilustraciones de forma automática y sin servicios de pago, de ahí el nombre "NoPaywall".

El modelo de texto que el autor referencia es Ministral-3-8B-Nymphaea-RP de 0xA50C1A1, un ajuste fino de rol sobre Ministral 3 de 8.000 millones de parámetros con licencia Apache-2.0, aunque el repositorio aclara que puede sustituirse por cualquier modelo compatible con Ollama. Para imágenes se apoya en el checkpoint WAI-NSFW-Illustrious-17 y en el etiquetador WD14 (wd-eva02-large-tagger-v3) para la generación de prompts automáticos a partir de las tarjetas de personaje.

La relevancia de este repositorio es fundamentalmente práctica: documenta paso a paso la instalación en Windows 10/11 de un pipeline local de rol con generación de imágenes, incluyendo la coincidencia automática entre tarjetas de personaje de SillyTavern y archivos LoRA en ComfyUI. No aporta pesos propios ni innovaciones de arquitectura; su valor está en la orquestación y en la extensión Ult_generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al repositorio (stack de integración); el modelo de texto referenciado es Ministral-3-8B, transformer decoder-only |
| Parametros totales | No disponible para el repositorio; 8.000 millones en el modelo de texto referenciado |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio; depende del modelo cargado en Ollama (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 (repositorio); modelo de texto Apache-2.0; componentes con licencias propias (GPL-3.0, MIT) |
| Formato de pesos | No aplica (repositorio de integración); el modelo de texto se sirve vía Ollama en GGUF; LoRA en safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica pesos. Se trata de una capa de integración compuesta por una extensión de SillyTavern (Ult_generation, derivada de Image-gen-kazuma de Arif-salah bajo licencia MIT y con modificaciones sustanciales) y varios nodos personalizados de ComfyUI: ComfyUI-WD-Timm-Tagger de bedovyy, comfyui-imgutils de xiaden y un nodo companion de metadatos LoRA que expone el endpoint `/ult_generation/lora_metadata`. La extensión implementa un flujo de doble etiquetador, selección automática de LoRA por personaje, gestión de prompts e integración con la API de ComfyUI en el puerto 8188.

El modelo de texto referenciado, Ministral-3-8B-Nymphaea-RP, es un ajuste fino orientado a rol sobre Ministral 3 de 8.000 millones de parámetros. No se dispone en la información proporcionada de detalles sobre el dataset de ajuste, número de tokens, uso de RLHF/DPO ni innovaciones técnicas del mismo. El pipeline de imágenes emplea un checkpoint de la familia Illustrious y un etiquetador WD14 basado en EVA-02 large para derivar prompts desde las descripciones de personaje.

## Capacidades

- Generación de texto conversacional multi-turno mediante el modelo cargado en Ollama (por defecto, Ministral-3-8B-Nymphaea-RP).
- Rol con personajes persistente a través de tarjetas de SillyTavern.
- Generación de imágenes local vía ComfyUI a partir del contexto de la conversación.
- Selección automática de LoRA de personaje mediante coincidencia normalizada entre el nombre de la tarjeta y el nombre del archivo LoRA.
- Etiquetado automático de imágenes con WD14 (wd-eva02-large-tagger-v3) para construir prompts.
- Recuperación automática de trigger words de LoRA mediante el endpoint `/ult_generation/lora_metadata`.
- Traducción de chat opcional mediante la extensión integrada de SillyTavern y Ollama.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales de audio o visión: no disponibles.

## Casos de uso

- Rol conversacional local con personajes: el stack permite mantener conversaciones multi-turno con tarjetas de personaje en SillyTavern, usando Ollama como backend sin dependencia de APIs externas ni coste por token.
- Generación de ilustraciones contextuales en rol: Ult_generation toma el contexto del chat y lanza una petición a ComfyUI para producir una imagen acorde al personaje y la escena, útil en narrativa interactiva.
- Consistencia visual de personajes: la coincidencia automática entre tarjeta y LoRA garantiza que cada personaje se renderice siempre con el mismo estilo y rasgos, lo que resulta adecuado para proyectos de webcómic o novelas visuales.
- Creación de datasets etiquetados: el flujo de doble etiquetador con WD14 permite generar descripciones automáticas de imágenes para entrenar LoRA o auditar checkpoints.
- Prototipado de experiencias de chat con IA en local: desarrolladores pueden validar UX conversacional e integración de generación de imágenes sin depender de servicios cloud.
- Entornos con requisitos de privacidad: al ejecutarse íntegramente en local (Ollama en 11434, ComfyUI en 8188, SillyTavern en 8000), el stack es adecuado para escenarios donde las conversaciones no deben salir del equipo.
- Automatización de contenido creativo en Windows: el pipeline documentado permite a artistas y escritores producir texto e imágenes de forma desatendida en un equipo con GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU NVIDIA recomendada para la generación de imágenes; el autor indica que el proyecto se ha usado en una RTX 3070 Ti con 8 GB de VRAM.
- La VRAM necesaria para el modelo de texto depende del modelo cargado en Ollama y de su cuantización; no se especifica en el repositorio.
- Para el checkpoint de imágenes y el etiquetador WD14 se recomienda al menos 8 GB de VRAM; el rendimiento y la compatibilidad varían según el modelo.
- Cabe en GPU de consumo como la RTX 3070 Ti según la experiencia reportada por el autor; no se documentan otras GPU.
- Despliegue mediante Ollama (modelo de texto), ComfyUI (imágenes) y SillyTavern (frontend); no se mencionan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | NoPaywall_AI_Roleplay | Stack manual SillyTavern + ComfyUI | Servicios de rol en cloud |
|---|---|---|---|
| Naturaleza | Repositorio de integración con extensión propia | Integración manual sin extensión | API gestionada |
| Modelo de texto | Ministral-3-8B-Nymphaea-RP (referenciado) | A elección del usuario | Propietario |
| Generación de imágenes | Automática vía ComfyUI | Manual o con scripts propios | Incluida o de pago |
| Selección de LoRA por personaje | Automática por nombre normalizado | Manual | No aplica |
| Licencia | AGPL-3.0 (repo); componentes con licencias propias | Variable | Comercial |
| Ejecución local | Sí | Sí | No |
| Coste por uso | Ninguno | Ninguno | Por token o suscripción |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye pesos de modelo; su funcionalidad depende de componentes de terceros que deben instalarse por separado y cuyas versiones pueden cambiar.
- La licencia AGPL-3.0 del repositorio impone obligaciones de copyleft sobre la extensión Ult_generation si se distribuye modificada o se ofrece como servicio en red; conviene revisar su compatibilidad con el uso previsto.
- El checkpoint de imágenes WAI-NSFW-Illustrious-17 está orientado a contenido NSFW; su licencia y condiciones de uso deben verificarse en su propia página y pueden no permitir uso comercial.
- La coincidencia automática de LoRA por nombre puede fallar si hay archivos con el mismo nombre normalizado o prefijo; en ese caso la generación se detiene en lugar de elegir al azar.
- La extensión requiere el endpoint `/ult_generation/lora_metadata`; sin el nodo companion, la búsqueda automática de trigger words falla.
- No hay información sobre sesgos, tasas de alucinación ni cobertura idiomática del modelo de texto referenciado.
- El stack está documentado únicamente para Windows 10/11; no se detalla soporte en Linux o macOS.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wetlabac/NoPaywall_AI_Roleplay
- SillyTavern: https://github.com/SillyTavern/SillyTavern
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- Ollama: https://ollama.com
- Ministral-3-8B-Nymphaea-RP (0xA50C1A1): no disponible en la información proporcionada
- WAI-NSFW-Illustrious-17 (WAI0731): no disponible en la información proporcionada
- ComfyUI-WD-Timm-Tagger (bedovyy): https://github.com/bedovyy/ComfyUI-WD-Timm-Tagger
- comfyui-imgutils (xiaden): https://github.com/xiaden/comfyui-imgutils
- Image-gen-kazuma (Arif-salah): no disponible en la información proporcionada
- DeepGelbooru (v2ray): no disponible en la información proporcionada
