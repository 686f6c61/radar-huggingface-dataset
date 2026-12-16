# ThalisAI/solstice-jinx-lora

## Resumen

Solstice Jinx LoRA es un adaptador LoRA (Low-Rank Adaptation) para el modelo de generacion de imagenes text-to-image Solstice 62M, desarrollado por ThalisAI (thalismind). Su proposito es especializar el modelo base en la generacion de sprites pixel-art de 32x32 del personaje Jinx, de League of Legends, con sus coletas azules caracteristicas y un conjunto de atuendos y proporciones controlables mediante palabras clave en el prompt.

El adaptador fue entrenado sobre 181 sprites sinteticos y se distribuye como un fichero safetensors de rango 16 en fp32 (con una variante bf16 de la mitad de tamano). Se activa simplemente incluyendo la palabra "Jinx" en el prompt, y ofrece control fino sobre las proporciones del sprite ("game proportions" para cabezas grandes y cuerpos cortos, "film proportions" para figuras esbeltas) y sobre el atuendo mediante las palabras de caption utilizadas en el entrenamiento.

Es relevante porque demuestra un flujo de trabajo completo de fine-tuning de bajo coste sobre un modelo base pequeno (62M de parametros), con soporte directo en ComfyUI mediante nodos personalizados y compatibilidad con las variantes Regular y Turbo del modelo base. Su licencia Apache 2.0 facilita la integracion en proyectos comerciales, aunque los derechos sobre el personaje Jinx pertenecen a Riot Games.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre modelo base text-to-image Solstice 62M |
| Parametros totales | No disponible (el adaptador es de rango 16; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 (fichero principal) y bf16 (variante `jinx.bf16.safetensors`) |
| Idiomas soportados | No disponibles (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 para los pesos (ver seccion de derechos del personaje) |
| Formato de pesos | safetensors (`jinx.safetensors`, `jinx.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 que se aplica sobre los pesos del modelo base Solstice 62M en su release d62-1211 (variante Regular). El fichero principal esta en fp32 y existe una version equivalente en bf16 de la mitad de tamano. El LoRA solo es compatible con los pesos de la release d62-1211 y funciona tambien sobre las variantes Turbo del modelo base, donde el efecto puede ser mas intenso y puede requerir reducir la fuerza del adaptador.

El entrenamiento se realizo sobre 181 sprites sinteticos de 32x32 del personaje Jinx, con captions que describen atuendos, proporciones, encuadres y vistas. La model card documenta cuatro atuendos principales con sus palabras de caption especificas (top negro con tirantes cruzados rosas y pantalones rayados morados; chaqueta corta marron y pantalones cargo; vestido de escenario con estrella magenta; chaqueta punk morada), asi como dos palabras clave de proporciones ("game proportions" y "film proportions") y la omision de la palabra de proporciones en retratos de cabeza y hombros. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que se trata de un adaptador de difusion text-to-image.

## Capacidades

- Generacion de sprites pixel-art de 32x32 del personaje Jinx a partir de prompts en texto.
- Control de proporciones del sprite mediante palabras clave: "game proportions" (cabeza grande, cuerpo corto) y "film proportions" (figura esbelta, cabeza pequena).
- Control de atuendo mediante las palabras de caption empleadas en el entrenamiento (cuatro atuendos documentados) y atuendos no tabulados que tambien funcionan.
- Control de encuadre y vista: cuerpo completo o retrato de cabeza y hombros; vistas frontal, tres cuartos, lateral y trasera.
- Activacion mediante la palabra "Jinx" en el prompt; sin ella, el LoRA puede ejercer efectos secundarios sobre el modelo base (documentados en la model card).
- Compatibilidad con las variantes Regular y Turbo del modelo base Solstice 62M.
- Integracion en ComfyUI mediante el nodo LoRA del repositorio Pixel Art Nodes.
- Fuerza recomendada de 1.0; en Turbo puede ser necesario reducirla si el efecto se exagera.

## Casos de uso

- Generacion de assets para videojuegos indie: el modelo produce sprites de 32x32 listos para usar en juegos 2D con vistas frontal, lateral y trasera, lo que permite crear hojas de sprites coherentes de un personaje concreto sin modelado manual.
- Prototipado rapido de personajes: diseñadores pueden iterar sobre atuendos y proporciones (game vs. film) mediante cambios en el prompt, obteniendo variaciones visuales en segundos para validar direccion artistica.
- Creacion de contenido para comunidades de fans: generacion de sprites de Jinx en distintos atuendos y poses para uso en foros, wikis o proyectos de fan art, aprovechando que el LoRA reproduce el personaje con fidelidad.
- Integracion en pipelines de ComfyUI: el adaptador se carga con el nodo LoRA de Pixel Art Nodes, permitiendo encadenarlo con otros nodos de postprocesado, escalado o composicion dentro de flujos de trabajo automatizados.
- Generacion de variaciones controladas por semilla: la model card muestra el mismo prompt con semillas 0 y 1, lo que permite explorar variaciones de pose y direccion manteniendo el atuendo y las proporciones fijadas.
- Educacion y experimentacion con LoRA: el adaptador sirve como ejemplo practico de fine-tuning de bajo rango sobre un modelo de difusion pequeno (62M), util para quienes quieren aprender a entrenar y desplegar adaptadores sin grandes recursos de GPU.
- Generacion de retratos de cabeza y hombros: para avatares o iconos de perfil, el LoRA produce retratos del personaje sin necesidad de palabra de proporciones, segun documenta la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1.0 y 1.4 GB de GPU si se usa el text encoder `prism-60m` (Solstice Prism 60M) para evitar la descarga del text encoder gated por defecto.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente dado el reducido tamano del modelo base (62M) y del adaptador; no se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, con el text encoder ligero el consumo es de 1.0 a 1.4 GB de VRAM.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion text-to-image).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El adaptador es especifico del modelo base Solstice 62M y no se han encontrado alternativas equivalentes de LoRA para pixel-art de personajes en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Jinx LoRA | No disponible (LoRA rango 16 sobre base de 62M) | No disponible | No disponible | Apache 2.0 (pesos) | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al estar entrenado sobre 181 sprites sinteticos de un unico personaje, el adaptador puede sobrerrepresentar los atuendos y poses del dataset de entrenamiento.
- Riesgo de alucinacion: como modelo de difusion, puede generar detalles inconsistentes en el personaje o en los atuendos descritos, especialmente con prompts fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: los prompts de ejemplo estan en ingles; no se documenta soporte multilingue. La longitud de contexto no esta disponible.
- Restricciones de licencia: los pesos se distribuyen bajo Apache 2.0, pero los derechos sobre el personaje Jinx pertenecen a Riot Games; la model card remite a la seccion "Sources and rights" para el personaje, por lo que el uso comercial del personaje puede estar sujeto a restricciones adicionales ajenas a la licencia del adaptador.
- Caveats para produccion: el LoRA solo es compatible con los pesos de la release d62-1211 del modelo base; en las variantes Turbo el efecto puede ser mas fuerte y requerir reducir la fuerza del adaptador. El text encoder por defecto es gated, por lo que en entornos sin acceso hay que usar `--text-encoder prism-60m`. Sin la palabra "Jinx" en el prompt, el LoRA puede alterar la generacion del modelo base (efectos secundarios documentados). El adaptador fue entrenado con 181 sprites, un volumen reducido que puede limitar la generalizacion a poses o atuendos muy alejados de los documentados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-jinx-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice Prism 60M (text encoder ligero): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio GitHub de thalismind: https://github.com/thalismind
- Nodos ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=jinx
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
