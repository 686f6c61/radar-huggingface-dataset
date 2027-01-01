# ThalisAI/solstice-scooby-doo-lora

## Resumen

Solstice Scooby-Doo LoRA es un adaptador de bajo rango (LoRA) de rango 16 y 2,41 millones de parámetros que se acopla al modelo de difusión de generación de imagen a texto Solstice 62M Pixel Art, desarrollado por ThalisAI. Su función concreta es fijar la identidad visual de los personajes de la franquicia Scooby-Doo (Shaggy Rogers, Velma Dinkley, Daphne Blake, Fred Jones, Scooby-Doo y la Mystery Machine) en sprites de 32×32 píxeles, de modo que introducir el nombre de un personaje en el prompt devuelva ese personaje concreto con su rostro, pelo y complexión, mientras el prompt controla la ropa, el encuadre y el ángulo de vista.

El adaptador se entrenó sobre sprites sintéticos y funciona con tres codificadores de texto distintos (Prism 60M, Prism 140M y T5Gemma 2B), lo que permite cambiar el codificador sin reentrenar. Se distribuye en formato safetensors (fp32 y bf16) y está pensado para flujos de trabajo de pixel art en ComfyUI, videojuegos 2D y generación de assets en serie.

Su relevancia actual es de nicho pero muy práctica: con solo 2,41 M de parámetros añadidos sobre un modelo base de 62 M, permite generar variaciones consistentes de un personaje concreto en múltiples vistas y vestuarios, algo que un modelo base pequeño no sostiene por sí solo. La licencia de los pesos es Apache 2.0, aunque los derechos sobre los personajes de la franquicia son ajenos al autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rango 16) sobre un modelo de difusión text-to-image de 62 M de parámetros |
| Parámetros totales | 2,41 M (solo el adaptador LoRA; el modelo base tiene 62 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la ventana la determina el codificador de texto) |
| Tipos de cuantización | fp32 y bf16 en los pesos del adaptador; no se documentan cuantizaciones del adaptador |
| Idiomas soportados | No disponible (los prompts de ejemplo están en inglés) |
| Licencia | Apache 2.0 (pesos); derechos de los personajes sujetos a la sección Sources and rights |
| Formato de pesos | safetensors (`scooby-doo.safetensors`, fp32; `scooby-doo.bf16.safetensors`, bf16) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de rango 16 con 2,41 M de parámetros que se inyecta sobre el modelo base Solstice 62M Pixel Art, un modelo de difusión text-to-image de 62 M de parámetros orientado a sprites de 32×32 píxeles. La versión publicada es la d62-1224 (30 de diciembre de 2026) para Solstice 62M 1.0 (release d62-1224, variante Regular); existe una versión beta para d62-1211 en el directorio `d62-1211/`. El adaptador no depende de un único codificador: fue entrenado con Prism 60M, Prism 140M y T5Gemma 2B, y el autor indica que también funciona sobre las variantes Turbo del modelo base, donde el efecto puede resultar más intenso y conviene bajar la fuerza del LoRA si se sobrepasa.

El entrenamiento se realizó con sprites sintéticos. La tarjeta no detalla el número de pasos, el tamaño del dataset, la composición exacta de las imágenes ni si se emplearon técnicas de ajuste por preferencias. Los ejemplos publicados se generaron con Turbo a 20 pasos y con el codificador de texto Prism 60M, con fuerza de LoRA 1.0 y semillas 0 (vistas frontales) y 1 (vistas traseras y retratos). La tarjeta advierte de un comportamiento específico: Scooby-Doo se entrenó sin términos de ropa, por lo que su primera columna muestra solo el collar, y al añadir prendas Prism 60M tiende a darle rostro o manos humanas; con T5Gemma 2B conserva más a menudo el aspecto de perro.

## Capacidades

- Generación de sprites de pixel art a 32×32 píxeles en modo text-to-image, condicionada por el modelo base Solstice 62M.
- Activación de personaje por nombre en el prompt: `Shaggy Rogers`, `Velma Dinkley`, `Daphne Blake`, `Fred Jones`, `Scooby-Doo` y `the Mystery Machine`.
- Preservación de la identidad del personaje (rostro, pelo y complexión) mientras el prompt controla ropa, encuadre y ángulo de vista.
- Soporte de múltiples personajes en una misma imagen, hasta tres por imagen, según los ejemplos de la tarjeta.
- Vistas controlables: juego frontal, juego trasera, película frontal, película trasera y retrato.
- Compatibilidad con tres codificadores de texto (Prism 60M, Prism 140M, T5Gemma 2B) sin reentrenamiento del adaptador.
- Integración en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Exploración de pesos y embeddings en los atlases web del autor (LoRA Atlas y Embedding Atlas).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de visión sobre imágenes de entrada: es un modelo generativo de imagen, no un modelo de lenguaje.

## Casos de uso

- Generación de hojas de sprites para videojuegos 2D: introducir `Shaggy Rogers, green v-neck t-shirt, brown bell-bottom trousers and black shoes, game front` y generar las vistas frontal y trasera con semillas fijas (0 y 1) para obtener un sprite jugable coherente entre fotogramas.
- Producción de retratos para diálogos y pantallas de selección: usar la vista `portrait` con el nombre del personaje y una prenda concreta para obtener un busto de 32×32 reutilizable en una interfaz retro.
- Variaciones de vestuario en serie: el LoRA mantiene la identidad mientras el prompt cambia la ropa (por ejemplo, `yellow raincoat and yellow rain boots` para Shaggy o `white lab coat over an orange turtleneck` para Velma), lo que permite generar un catálogo de skins del mismo personaje sin reentrenar.
- Escenas con varios personajes en una misma imagen: el adaptador admite hasta tres personajes por imagen según los ejemplos, útil para ilustraciones de grupo o capturas promocionales de un juego de misterio.
- Creación rápida de prototipos visuales para proyectos de fans o demos: con un modelo base de 62 M y un adaptador de 2,41 M, el ciclo de generación es ligero y cabe en hardware de consumo, lo que agiliza la iteración de ideas.
- Integración en pipelines de assets en ComfyUI: cargar el LoRA con el nodo de Pixel Art Nodes y encadenar el muestreo con Turbo a 20 pasos y Prism 60M para generar lotes de sprites por personaje y vestuario de forma reproducible.
- Exploración de prompts y embeddings: los atlases del autor permiten inspeccionar los pesos del LoRA y los embeddings del codificador de texto para entender qué términos activan cada personaje antes de fijar la lista de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El modelo base tiene 62 M de parámetros y el adaptador 2,41 M, por lo que el conjunto completo es muy pequeño (el repositorio del LoRA ocupa 0,1 GB) y cabe holgadamente en cualquier GPU de consumo actual; la VRAM real dependerá del codificador de texto elegido.
- GPU recomendadas: no se especifican. Por tamaño del modelo, cualquier GPU de consumo con al menos unos pocos GB de VRAM debería ser suficiente; no hay datos oficiales para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier tarjeta moderna; sin cifras oficiales de VRAM mínima.
- Opciones de despliegue: ComfyUI mediante el nodo LoRA de Pixel Art Nodes; el repositorio base incluye `generate.py`, `model.py`, `config.json` y `configs/` para ejecución con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Los ejemplos se generaron con Turbo a 20 pasos, pero no se publican tiempos por imagen.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la información proporcionada. El propio autor enlaza el conjunto de todos los LoRA para Solstice 62M, pero no se incluyen métricas que permitan una comparación cuantitativa.

| Modelo | Parámetros (adaptador) | Modelo base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Scooby-Doo LoRA | 2,41 M (rango 16) | Solstice 62M Pixel Art | No aplica | Apache 2.0 | Hugging Face, ComfyUI |
| Otros LoRA de Solstice 62M | No disponible | Solstice 62M Pixel Art | No aplica | No disponible | Listados por el autor |
| Modelos de difusión generalistas | No disponible | No disponible | No aplica | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos y artefactos de entrenamiento: Scooby-Doo se entrenó sin términos de ropa; al añadir prendas, el codificador Prism 60M suele generar rostro o manos humanas en lugar de morro y patas de perro. Con T5Gemma 2B el resultado es más fiel al personaje.
- Riesgo de alucinación visual: al ser un modelo generativo, puede producir sprites incoherentes en anatomía, ropa o encuadre, especialmente con prompts poco detallados o fuerzas de LoRA altas.
- Fuerza del LoRA: sobre las variantes Turbo del modelo base el efecto puede ser más intenso; el autor recomienda bajar la fuerza si el resultado se sobrepasa. Los ejemplos publicados usan fuerza 1.0.
- Cobertura limitada: The Mystery Machine es un vehículo, no un personaje, y no aparece en las hojas de ejemplo; su comportamiento real no está documentado en la tarjeta.
- Derechos de propiedad intelectual: la licencia Apache 2.0 cubre los pesos, pero los personajes de Scooby-Doo son propiedad de sus titulares. La tarjeta remite a la sección Sources and rights y no aclara el régimen de uso comercial de las imágenes generadas.
- Dependencia del modelo base: el adaptador requiere Solstice 62M en la release d62-1224 (1.0), variante Regular, y su versión beta está ligada a d62-1211; no es un modelo autónomo.
- Idiomas: no se documentan idiomas soportados; los prompts de ejemplo están en inglés.
- Contexto y texto: al no ser un modelo de lenguaje, no hay ventana de contexto ni razonamiento multi-paso; la calidad depende del codificador de texto y de la longitud y precisión del prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-scooby-doo-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=scooby-doo
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Resto de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Prompts de ejemplo: `prompts.txt` en el repositorio del modelo
- Licencia: `LICENSE` en el repositorio del modelo
