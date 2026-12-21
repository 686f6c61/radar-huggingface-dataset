# ThalisAI/solstice-2b-lora

## Resumen

Solstice 2B LoRA es un adaptador LoRA de rango 16 para el modelo de generación de imágenes pixel art Solstice 62M (release d62-1211), desarrollado por ThalisAI. Su función es especializar el modelo base en la representación del personaje 2B de NieR: Automata como sprite pixel art de 32×32 píxeles, con control explícito de proporciones corporales mediante palabras clave en el prompt (`game proportions` y `film proportions`). Se distribuye en formato safetensors (fp32 y bf16) bajo licencia Apache 2.0.

El adaptador se entrenó sobre 307 sprites sintéticos de 32×32 RGBA generados con Krea 2 Turbo y los LoRA de pixel art del mismo autor. Aunque el modelo base es de 62 millones de parámetros, el nombre "2B" del repositorio hace referencia al personaje (2B de NieR: Automata) y no al tamaño del modelo. El LoRA está pensado para integrarse en flujos de generación pixel art con ComfyUI mediante los Pixel Art Nodes del autor, o mediante el script `generate.py` del release base.

Su relevancia radica en que demuestra un caso de uso muy específico: adaptación de bajo coste (LoRA de rango 16) de un modelo de difusión pequeño (62M) para generar sprites de personajes con identidad consistente, control de proporciones y outfits variables, ejecutable en 1,0–1,4 GB de VRAM con el text encoder ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión text-to-image Solstice 62M |
| Parametros totales | No disponible (LoRA de rango 16; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | fp32 y bf16 (archivos `2b.safetensors` y `2b.bf16.safetensors`) |
| Idiomas soportados | No disponible (prompts en inglés en los ejemplos) |
| Licencia | Apache 2.0 para los pesos; ver sección de derechos del personaje en la model card |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 en fp32 (con versión bf16 de la mitad de tamaño) que se aplica exclusivamente sobre los pesos del release d62-1211 del modelo base Solstice 62M. La model card indica que también funciona sobre las variantes Turbo del modelo base, donde el efecto puede ser más intenso y conviene reducir la fuerza del LoRA si sobrepasa el objetivo.

El entrenamiento se realizó con 307 sprites sintéticos de 32×32 RGBA generados localmente con Krea 2 Turbo text-to-image y los LoRA de pixel art del autor, a partir de prompts que nombran al personaje y describen el outfit. Cada outfit se dibujó en ocho direcciones, tanto como retratos de cabeza y hombros como sprites de cuerpo completo. Los outfits de entrenamiento incluyen vestido negro corto con mangas abullonadas, gabardina beige, jersey de cuello alto blanco con vaqueros, chaqueta militar azul marino, vestido de noche rojo oscuro, leotardo negro con botas altas y vestido lencero blanco. La model card no detalla hiperparámetros de entrenamiento, número de pasos ni composición exacta del dataset más allá de esas cifras.

## Capacidades

- Generación de sprites pixel art de 32×32 del personaje 2B con identidad consistente (pelo bob blanco, venda negra, vestido negro).
- Control de proporciones mediante palabras clave: `game proportions` (cabeza grande, cuerpo corto) y `film proportions` (figura esbelta de unas siete cabezas).
- Generación de outfits nuevos no vistos en entrenamiento a partir de la descripción textual.
- Vistas controladas: frontal, tres cuartos, lateral y trasera.
- Encuadres: sprites de cuerpo completo y retratos de cabeza y hombros.
- Acepta poses y acciones descritas en el prompt (de pie, caminando, etc.), aunque la dirección y la pose varían según la semilla.
- Fuerza del LoRA recomendada de 1.0 según los ejemplos de la model card.
- Integración con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de audio o vídeo (es un modelo text-to-image).

## Casos de uso

- Generación de sprites de personaje para videojuegos 2D: el LoRA produce sprites de 32×32 con vistas frontales, laterales y traseras, útiles como base para hojas de sprites en prototipos o juegos indie con estética pixel art.
- Prototipado rápido de personajes: con `game proportions` se obtienen sprites de estilo clásico de juego y con `film proportions` figuras más estilizadas, lo que permite comparar proporciones antes de encargar arte final.
- Creación de retratos para diálogos o interfaces: la model card señala que los retratos de cabeza y hombros son la parte más sólida del LoRA, adecuados para avatares y retratos de personaje en menús de diálogo.
- Variación de outfits sobre una identidad fija: el LoRA aprende cara y pelo del personaje y toma la ropa del prompt, lo que permite generar el mismo personaje con vestuario distinto sin reentrenar.
- Integración en pipelines de ComfyUI: mediante Pixel Art Nodes se puede encadenar el LoRA con el modelo base y otros nodos para generar lotes de sprites de forma automatizada.
- Exploración de prompts y embeddings: los enlaces a LoRA Atlas y Embedding Atlas del autor permiten inspeccionar pesos y embeddings del adaptador para experimentar con combinaciones de prompts y semillas.
- Generación de assets para prototipos de animación: las vistas en ocho direcciones entrenadas facilitan disponer de sprites direccionales como punto de partida para animaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card aporta una única métrica cuantitativa: en 256 sprites ordinarios de validación (held-out), el LoRA incrementa la pérdida del modelo base en un 4,6 % cuando el prompt no incluye el nombre del personaje, lo que indica cierto arrastre (drift) sobre prompts ajenos al personaje.

## Requisitos de hardware

- VRAM estimada: 1,0 a 1,4 GB de GPU si se usa el text encoder ligero Solstice Prism 60M (`--text-encoder prism-60m`); con el text encoder por defecto (gated) el consumo es mayor, aunque la model card no especifica la cifra exacta.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM debería ser suficiente con el text encoder ligero; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: sí, con el text encoder Prism 60M el rango indicado (1,0–1,4 GB) entra en GPUs de gama baja.
- Opciones de despliegue: script `generate.py` del release base, nodo LoRA de Pixel Art Nodes en ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el propio autor publica otros LoRA para Solstice 62M (enlazados en la model card bajo "every LoRA for Solstice 62M") y LoRA de pixel art para Krea 2 Turbo, pero no se aportan métricas comparativas. El modelo base Solstice 62M es el único punto de comparación directo: el LoRA añade la identidad del personaje 2B y el control de proporciones a cambio de un 4,6 % de aumento de pérdida en prompts sin el nombre del personaje.

## Limitaciones y advertencias

- El LoRA solo encaja con los pesos del release d62-1211 del modelo base; no es compatible con otras versiones.
- En las variantes Turbo del modelo base el efecto puede ser más fuerte y sobrepasar el objetivo, por lo que puede requerir reducir la fuerza del LoRA.
- Deriva (drift) sobre prompts ajenos al personaje: en 256 sprites de validación sin el nombre, la pérdida del modelo base sube un 4,6 %.
- Los prompts que describen el aspecto del personaje sin nombrarla (pelo bob blanco, venda, vestido negro) pueden activar parcialmente el LoRA por proximidad semántica.
- La dirección y la pose varían según la semilla, lo que reduce la reproducibilidad exacta de una pose concreta.
- Los retratos de cabeza y hombros se entrenaron sin palabra clave de proporciones; incluirla en retratos no está recomendado por la model card.
- La licencia Apache 2.0 cubre los pesos, pero la model card remite a la sección "Sources and rights" para los derechos del personaje 2B (propiedad de sus titulares); conviene revisar ese apartado antes de uso comercial.
- El modelo base tiene un text encoder por defecto con acceso restringido (gated); para evitarlo hay que usar el text encoder Prism 60M.
- No hay información sobre sesgos, idiomas soportados ni evaluación cualitativa más allá de los ejemplos visuales de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-2b-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2 Turbo: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=2b
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
