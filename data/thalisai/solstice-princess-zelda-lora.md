# ThalisAI/solstice-princess-zelda-lora

## Resumen

Solstice Princess Zelda LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes de pixel art, desarrollado por ThalisAI sobre el modelo base Solstice 62M (ThalisAI/solstice-62m-pixel-art). El adaptador especializa al modelo base en la generación de sprites y retratos de 32×32 píxeles del personaje Princess Zelda, con seis conjuntos de vestuario distintos y control de proporciones (game proportions, film proportions).

El LoRA se entrenó con 10 000 pasos (se publica el checkpoint del paso 5 000) sobre sprites sintéticos generados con Krea 2, con rango y alpha 16, cubriendo capas de atención y MLP, incluidos los dos bloques de píxeles de 32×32, y con un 50 % de preservación previa (prior preservation) para limitar el olvido del modelo base. Funciona tanto en modo Regular como Turbo del modelo base, y se recomienda una fuerza de 0,75 con el nombre del personaje al inicio del prompt.

Es relevante porque demuestra un flujo completo de especialización de personajes sobre un modelo de pixel art de 62M parámetros mediante LoRA, con evaluación cuantitativa de deriva (drift) sobre prompts no relacionados (+4,93 % de cambio en la pérdida sobre 256 sprites ordinarios sin el nombre del personaje). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base de difusión Solstice 62M; rango y alpha 16, cubre atención y MLP, incluidos dos bloques de píxeles de 32×32 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | No disponible; se publican pesos fp32 y bf16 |
| Idiomas soportados | No disponible (los prompts del ejemplo están en inglés) |
| Licencia | Apache 2.0 (solo sobre los pesos del adaptador; no otorga derechos sobre el personaje) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango y alpha 16 aplicado sobre el modelo base Solstice 62M, un modelo de difusión text-to-image especializado en pixel art. El adaptador cubre las capas de atención y MLP del modelo base, incluyendo los dos bloques de píxeles de 32×32 (configuración denominada all+pix), y se entrenó con un 50 % de preservación previa (prior preservation) para reducir la deriva sobre prompts no relacionados. El checkpoint publicado corresponde al paso 5 000 de 10 000.

Los datos de entrenamiento son sprites sintéticos generados con Krea 2, el LoRA de pixel art de ThalisAI (Krea-2-Pixel-Art-LoRAs) y adaptadores de personaje de la comunidad para Krea 2, con un conjunto de validación reservado (held-out). No se incluyen pesos de esos adaptadores en el LoRA publicado. La evaluación de deriva indica que, a fuerza 0,75, la pérdida sobre 256 sprites ordinarios sin el nombre del personaje cambió un +4,93 % respecto al modelo base; según el autor, esta métrica mide deriva, no parecido (likeness).

## Capacidades

- Generación de sprites de pixel art de 32×32 píxeles y retratos del personaje Princess Zelda.
- Control de vestuario mediante prompts: seis conjuntos (blue tunic and black leggings, white gown, green cloak, purple dress, navy coat, red winter coat).
- Control de proporciones: game proportions (cabeza más grande y cuerpo más corto), film proportions (figura más alta) o ninguna para retratos.
- Control de vista y pose: front view, side view facing left, rear view, standing, full body, bust, portrait.
- Compatibilidad con los modos Regular (normal) y Turbo del modelo base.
- Funciona con fuerza de LoRA configurable (recomendada 0,75) y nombre del personaje al inicio del prompt.
- Generación determinista mediante semilla (seed).
- No dispone de tool calling, capacidades de agente, visión ni audio: es un adaptador text-to-image.

## Casos de uso

- Generación de sprites de personaje para prototipos de videojuego: el LoRA produce sprites de 32×32 con distintas vistas y poses, adecuado para hojas de sprites preliminares en proyectos indie antes de encargar arte final.
- Creación de retratos de personaje para interfaces de juego: con prompts de tipo portrait o bust se obtienen retratos consistentes del personaje para diálogos o menús.
- Exploración de vestuario y variantes de diseño: los seis conjuntos de ropa definidos en la model card permiten iterar variantes visuales del personaje manteniendo la identidad.
- Generación de material para documentación o guías de estilo: el control de proporciones (game frente a film) permite ilustrar guías de proporciones de personajes pixel art.
- Pruebas de integración de LoRA en pipelines de ComfyUI: el adaptador se carga con el nodo LoRA de Pixel Art Nodes, útil para validar flujos de trabajo de adaptadores sobre modelos pequeños de 62M.
- Investigación sobre preservación previa y deriva en LoRA: el repositorio documenta configuración de entrenamiento, checkpoint y métrica de deriva, lo que lo hace útil como caso de estudio reproducible de fine-tuning con prior preservation.
- Generación de assets para prototipado rápido con semillas fijas: al soportar seeds y modos Regular/Turbo, permite comparar salidas de forma reproducible en iteraciones de diseño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo aportado por el autor es la variación de pérdida del +4,93 % sobre 256 sprites ordinarios sin el nombre del personaje a fuerza 0,75 respecto al modelo base, que mide deriva y no parecido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base tiene 62M parámetros y el adaptador se publica en fp32 y bf16, por lo que la huella es reducida, pero no se dan cifras oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por el tamaño del modelo base (62M) es plausible en GPU de consumo, pero no se confirma en la documentación.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base (checkout de Solstice 62M) con flags `--lora` y `--lora-strength`; nodo LoRA de Pixel Art Nodes para ComfyUI (github.com/thalismind/comfyui-pixel-art-nodes). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base ThalisAI/solstice-62m-pixel-art es la alternativa directa sin especialización de personaje, y el LoRA de pixel art de Krea 2 (ThalisAI/Krea-2-Pixel-Art-LoRAs) se usó como herramienta auxiliar en la generación de datos de entrenamiento, pero no se aportan métricas comparativas.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Princess Zelda LoRA | LoRA sobre modelo de difusión | No disponible (base 62M) | No aplica | Apache 2.0 (adaptador) | Hugging Face |
| Solstice 62M pixel art (base) | Modelo de difusión text-to-image | 62M | No aplica | No disponible | Hugging Face |
| Krea-2-Pixel-Art-LoRAs | LoRA de pixel art | No disponible | No aplica | No disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el entrenamiento usa datos sintéticos generados por Krea 2 y adaptadores de la comunidad, lo que puede heredar sesgos de esas fuentes.
- Riesgo de alucinación visual: la model card advierte de artefactos concretos: los retratos ajustados pueden distorsionar los ojos o recortar el pelo y las orejas; la vista trasera puede girarse ligeramente de lado; un prompt de waist-up a veces se detiene en los hombros; y el arquero sin nombre puede adoptar el color de pelo de Zelda.
- Consistencia: el autor recomienda pedir un bust en blue tunic para una cara más consistente.
- Limitaciones de idioma: no se especifican idiomas soportados; los prompts de ejemplo están en inglés.
- Restricciones de licencia: la licencia Apache 2.0 cubre únicamente los pesos del adaptador y no otorga derechos sobre el personaje, el nombre ni la imagen de Princess Zelda, personaje de Nintendo. El repositorio no está afiliado ni respaldado por Nintendo. Deben revisarse las normas aplicables, especialmente para uso comercial, y las licencias de Krea 2 y del LoRA de pixel art se aplican por separado.
- Caveat de producción: el checkpoint publicado es el paso 5 000 de 10 000 (entrenamiento parcial); la métrica de deriva (+4,93 %) mide drift y no fidelidad al personaje; no hay benchmarks publicados ni datos de latencia.
- El repositorio no incluye fotogramas de juego, stills de película ni otras imágenes fuente.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-princess-zelda-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=princess-zelda
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Archivos del repositorio citados en la model card: `princess-zelda.safetensors`, `princess-zelda.bf16.safetensors`, `prompts.txt`, `train-config.json`, `LICENSE`
