# ThalisAI/solstice-2b-lora

## Resumen

Solstice 2B LoRA es un adaptador LoRA para el modelo de generación de imágenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su función concreta es la generación de sprites pixel art de 32×32 del personaje 2B (NieR: Automata), con control sobre vestuario, poses, vistas (frontal, trasera, retrato) y proporciones corporales mediante dos palabras clave: `game proportions` y `film proportions`.

El adaptador destaca por su tamaño extremadamente reducido (2,41 millones de parámetros en fp32, rank 16) y por su formato compatible con el ecosistema nativo de Solstice (safetensors), además de funcionar con tres codificadores de texto distintos: Prism 60M, Prism 140M y T5Gemma 2B. Su relevancia radica en mostrar cómo un LoRA de apenas 2,41 M de parámetros puede añadir control fino de un personaje concreto añadido a un modelo base minúsculo (62M), lo que permite generar sprites consistentes en GPUs de consumo e incluso CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre un modelo de difusión text-to-image (Solstice 62M) |
| Parametros totales | 2,41 M (rank 16) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (modelo de generación de imagen sin ventana de contexto textual propia) |
| Tipos de cuantizacion | No disponible; se distribuye en fp32 y bf16 |
| Idiomas soportados | No disponible; los prompts se muestran en inglés |
| Licencia | Apache 2.0 (pesos) |
| Formato de pesos | safetensors (`2b.safetensors` en fp32, `2b.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con 2,41 M de parámetros que se inyecta sobre el modelo base Solstice 62M (versión d62-1224, 1.0) y funciona con los tres codificadores de texto soportados por la familia: Prism 60M, Prism 140M y T5Gemma 2B. El pipeline es `text-to-image` y el resultado son sprites pixel art de 32×32 sin etiquetas de thinking.

El entrenamiento se realizó sobre sprites sintéticos del personaje 2B, cubriendo múltiples vestuarios, poses, direcciones y vistas. El adaptador se comporta de manera distinta según la variante del modelo base: sobre los modelos Turbo el efecto puede ser más fuerte y puede requerir reducir la fuerza del LoRA, mientras que sobre el modelo Regular el comportamiento es el de referencia. Existe también una versión beta del adaptador (`d62-1211/`) para los pesos beta del modelo base, incompatible con el archivo principal de esta versión.

## Capacidades

- Generación de sprites pixel art de 32×32 del personaje 2B (NieR: Automata) con vestuarios variados: vestido negro, gabardina beige, jersey blanco, chaqueta militar azul, body negro, vestido blanco sin mangas y vestido rojo.
- Control de proporciones del cuerpo mediante dos palabras clave: `game proportions` (cabeza grande, cuerpo corto, estilo de sprite clásico de videojuego) y `film proportions` (figura esbelta de unas siete cabezas de altura).
- Control de vista y encuadre: cuerpo completo, retrato de busto o head-and-shoulders, tres cuartos, vista lateral, vista frontal o trasera.
- Control de pose y orientación: de pie, caminando, orientado a izquierda o derecha, mirando al espectador.
- Compatibilidad con tres codificadores de texto (Prism 60M, Prism 140M, T5Gemma 2B).
- Integración con ComfyUI a través del nodo LoRA del paquete Pixel Art Nodes.
- No soporta tool calling, agentes, visión ni razonamiento multi-paso: es un adaptador de generación de imagen.

## Casos de uso

- Generación de sprites de personaje para juego indie: el LoRA permite producir cientos de sprites coherentes de 2B en 32×32, con vistas frontales, traseras y laterales, directamente usables en motores como Godot o Unity. La consistencia entre vestuario y pose se controla mediante el prompt sin reentrenar.
- Prototipado rápido de hojas de sprites (sprite sheets): con los parámetros de pose, dirección y encuadre, un artista puede generar hojas completas por vestuario (siete vestuarios × cinco vistas en los ejemplos publicados) y retocarlas después, evitando dibujar cada fotograma a mano.
- Generación de retratos y avatares pixel art: los prompts de tipo `head-and-shoulders portrait` con vista de tres cuartos permiten crear avatares consistentes para foros, perfiles o NPCs con diálogo.
- Automatización de variantes de vestuario mediante prompts: el LoRA responde a descripciones largas y específicas de ropa, permitiendo generar variaciones de un mismo personaje con vestuarios completamente nuevos sin reentrenar el adaptador.
- Integración en pipelines de ComfyUI: gracias al nodo LoRA de Pixel Art Nodes, el adaptador se puede encadenar con otros nodos de composición, escalado o exportación en workflows automatizados de generación de assets.
- Aplicaciones educativas y de demostración de técnicas LoRA: al ser un LoRA de solo 2,41 M de parámetros con un modelo base de 62M, sirve como ejemplo accesible para enseñar adaptación de bajo rango y prompting estructurado en un entorno de hardware muy modesto.
- Prototipado de fan art y merchandising pixel art: la licencia Apache 2.0 de los pesos facilita el uso comercial de los materiales generados, siempre con las precauciones relativas a la propiedad del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa aproximadamente 0,1 GB en disco (repo de 0,1 GB), pero el requisito real lo marca el modelo base Solstice 62M junto con el codificador de texto elegido.
- GPU recomendadas: no se especifican oficialmente; por tamaño del modelo base (62M), cualquier GPU consumer reciente es sobrada.
- Compatibilidad con GPU de consumo: sí; por el tamaño del modelo base y del adaptador, cabe en GPUs de gama media y baja, y en muchos casos es viable en CPU, aunque no se publican cifras concretas de latencia.
- Opciones de despliegue: script oficial `generate.py` del repositorio Solstice 62M, y ComfyUI mediante el nodo LoRA del paquete Pixel Art Nodes. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un pipeline text-to-image de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada. La versión Turbo de 20 pasos con Prism 60M es la configuración por defecto y la más rápida; la versión Regular con T5Gemma 2B es de mayor calidad pero más lenta.

## Comparativa con modelos similares

No hay modelos comparables directos publicados en la información disponible: el adaptador está atado al modelo base Solstice 62M y a sprites pixel art de 32×32. A modo de referencia estructural (no de rendimiento), se compara con el propio modelo base y con la versión beta del adaptador:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 2B LoRA (este) | LoRA sobre Solstice 62M | 2,41 M (rank 16) | No aplica | Apache 2.0 | Hugging Face, ComfyUI |
| Solstice 2B LoRA beta (d62-1211) | LoRA sobre Solstice 62M beta | No disponible | No aplica | Apache 2.0 | Incluida en la carpeta `d62-1211/` |
| Solstice 62M pixel-art | Modelo base text-to-image | 62 M | No aplica | Apache 2.0 (según etiquetas del repo) | Hugging Face |
| Solstice Prism 60M | Codificador de texto | 60 M | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en el personaje 2B y en sprites pixel art de 32×32; no se comporta de forma fiable con otros personajes, estilos o resoluciones fuera del dominio de entrenamiento.
- Aunque la licencia de los pesos es Apache 2.0, el personaje 2B pertenece a PlatinumGames y Square Enix; la propia model card remite a la sección "Sources and rights" para las restricciones sobre el personaje, por lo que el uso comercial de las imágenes generadas requiere revisar derechos de propiedad intelectual.
- Riesgo de alucinación y artefactos: al tratarse de un modelo base de 62M con perspectivas muy limitadas de detalle (la cara de 2B en `film proportions` ocupa apenas unos píxeles), los resultados pueden presentar incoherencias anatómicas, fusiones de ropa o poses mal formadas.
- Compatibilidad estricta de versiones: los archivos de este repo solo son compatibles con los pesos d62-1224 (1.0) del modelo base; los archivos de `d62-1211/` son para la beta.
- Interacción con modelos Turbo: sobre los modelos Turbo el efecto del LoRA puede ser más intenso de lo esperado y puede requerir reducir la fuerza de aplicación.
- Idiomas: no se han publicado datos sobre idiomas soportados; los ejemplos de prompt están en inglés y se recomienda mantener los prompts en inglés.
- No dispone de benchmarks públicos; la evaluación de calidad es cualitativa y depende de la revisión manual de las imágenes de muestra.
- La licencia de los pesos es Apache 2.0, pero la de los codificadores de texto (T5Gemma 2B) puede ser distinta y requiere descarga con control de acceso (gated).
- La versión Regular con T5Gemma 2B añade coste computacional y el codificador de texto no se distribuye libremente; la configuración Turbo 20-step con Prism 60M es la opción práctica por defecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-2b-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas (explorador de pesos): https://thalismind.github.io/solstice-lora-atlas/#lora=2b
- Embedding Atlas (explorador de embeddings de prompt): https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de pixel art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Búsqueda de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
