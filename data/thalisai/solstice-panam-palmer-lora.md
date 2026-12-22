# ThalisAI/solstice-panam-palmer-lora

## Resumen

Solstice Panam Palmer LoRA es un adaptador LoRA de bajo rango para generación de imágenes de pixel art, desarrollado por ThalisAI sobre el modelo base Solstice 62M (ThalisAI/solstice-62m-pixel-art). El adaptador especializa el modelo base en la generación de sprites y retratos de 32×32 píxeles del personaje Panam Palmer, de Cyberpunk 2077, con seis conjuntos de vestuario distintos y soporte para diferentes proporciones y vistas.

El modelo resuelve el problema de generar representaciones consistentes de un personaje concreto en estilo pixel art, algo que el modelo base no hace de forma fiable. Es relevante para desarrolladores de videojuegos indie, artistas de pixel art y creadores de contenido que necesitan sprites coherentes de un personaje con múltiples outfits sin entrenar un modelo desde cero.

Técnicamente es un adaptador de rango 16 y alpha 16 que cubre capas de atención y MLP, incluyendo los dos bloques de píxeles de 32×32. El modelo base tiene 62 millones de parámetros, lo que lo hace extremadamente ligero y apto para hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusión text-to-image Solstice 62M |
| Parámetros totales | No disponible (adaptador LoRA de rango 16; el modelo base tiene 62M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; el prompt de texto no tiene ventana de contexto definida en la información) |
| Tipos de cuantización | fp32 y bf16 (dos archivos de pesos: `panam-palmer.safetensors` y `panam-palmer.bf16.safetensors`) |
| Idiomas soportados | No disponibles (los prompts de ejemplo están en inglés) |
| Licencia | Apache 2.0 (solo sobre los pesos del adaptador; no cubre derechos del personaje) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 que se aplica sobre las capas de atención y MLP del modelo base Solstice 62M, incluyendo los dos bloques de píxeles de 32×32 (configuración `all+pix`). Se entrenó con preservación previa del 50% (prior preservation) para reducir el olvido catastrófico del modelo base en prompts no relacionados con el personaje.

Los datos de entrenamiento fueron sprites sintéticos generados con Krea 2, el LoRA de pixel art de ThalisAI y adaptadores de personaje de la comunidad para Krea 2, con un conjunto de validación reservado. No se usaron fotogramas de juego ni imágenes de origen del personaje. El entrenamiento se detuvo en el paso 3.750 de 5.000. A fuerza 0.75, la pérdida sobre 256 sprites ordinarios sin el nombre del personaje cambió un +4,43% respecto al modelo base, lo que mide deriva y no similitud. No se mencionan técnicas de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de sprites pixel art de 32×32 píxeles del personaje Panam Palmer en múltiples outfits (seis conjuntos definidos: chaqueta roja y carbón con pantalón cargo gris, body oliva con pantalón táctico gris, abrigo de montar marrón con botas negras, mono de trabajo azul, chaqueta racer negra con pantalón corto rojo y bañador de dos piezas rojo).
- Generación de retratos y figuras de cuerpo completo.
- Control de proporciones mediante modificadores de prompt: `game proportions` (cabeza más grande, cuerpo más corto), `film proportions` (figura más alta) o ninguno para retratos.
- Control de vistas y poses: vista frontal, de perfil, caminando, de pie, saludando (aunque el saludo puede convertirse en pose de manos en las caderas).
- Compatibilidad con las variantes Regular (normal) y Turbo del modelo base.
- No es un modelo de lenguaje: no soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de NLP.
- No tiene modo de pensamiento (thinking) ni capacidades de visión o audio como entrada.

## Casos de uso

- Generación de sprites para videojuegos indie: el adaptador produce sprites de 32×32 píxeles consistentes de un personaje concreto en seis outfits, lo que permite poblar un juego con variaciones visuales del mismo personaje sin trabajo manual de pixel art.
- Creación de retratos para diálogos de videojuego: los retratos de 32×32 con vista frontal y control de expresión (por ejemplo, sonriendo) sirven como avatares en cajas de diálogo o menús de personaje.
- Prototipado rápido de personajes: con el modelo base de 62M parámetros y el adaptador LoRA, se pueden generar hojas de personaje (varias poses y outfits) en hardware de consumo para validar direcciones artísticas antes de producir arte final.
- Generación de assets para mods y fan games: al estar entrenado solo con imágenes sintéticas y no incluir fotogramas del juego, el adaptador puede usarse para crear assets originales inspirados en el personaje, siempre que se respeten los derechos de CD PROJEKT RED.
- Integración en flujos de ComfyUI: el adaptador se carga mediante el nodo LoRA de Pixel Art Nodes, lo que permite encadenarlo con otros nodos de postprocesado, escalado o composición para pipelines de generación de assets por lotes.
- Exploración de prompts y embeddings: los atlas de LoRA y de embeddings de Solstice permiten inspeccionar visualmente el efecto del adaptador y comparar prompts antes de integrarlos en producción.
- Generación de hojas de referencia para artistas: producir varias semillas del mismo prompt (por ejemplo, semillas 0 y 1) permite obtener variaciones controladas que sirven como referencia para un pixel artist humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la deriva de pérdida: a fuerza 0.75, la pérdida sobre 256 sprites ordinarios sin el nombre del personaje cambió un +4,43% respecto al modelo base, lo que mide deriva y no similitud.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base tiene 62M parámetros, por lo que la inferencia es muy ligera; el adaptador LoRA añade una carga mínima (rango 16).
- GPU recomendadas: no disponible. Por el tamaño del modelo base (62M), es razonable esperar que funcione en GPUs de consumo, pero la información no especifica modelos concretos.
- Cabe en GPU de consumo: no disponible de forma explícita; el tamaño del modelo base (62M parámetros) sugiere que sí, pero no se confirma en la documentación.
- Opciones de despliegue: el autor proporciona un script `generate.py` en el repositorio del modelo base y un nodo LoRA para ComfyUI (Pixel Art Nodes, github.com/thalismind/comfyui-pixel-art-nodes). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión text-to-image de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (LoRA de personaje para pixel art sobre un modelo de difusión de 62M parámetros). El propio autor referencia el modelo base Solstice 62M y el LoRA de pixel art de Krea 2 como piezas relacionadas, pero no ofrece comparativas de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de NLP, pero el adaptador puede producir detalles inconsistentes del personaje; el autor advierte que la llave inglesa puede reducirse a unos pocos píxeles y que un saludo puede convertirse en pose de manos en las caderas.
- Limitaciones de contexto o idioma: los prompts de ejemplo están en inglés; no se documenta soporte para otros idiomas. El adaptador está especializado en un único personaje y un estilo muy concreto (pixel art de 32×32).
- Restricciones de licencia: la licencia Apache 2.0 cubre solo los pesos del adaptador. Panam Palmer es un personaje de Cyberpunk 2077 y el repositorio no está afiliado ni respaldado por CD PROJEKT RED; la licencia Apache no otorga derechos sobre el personaje, el nombre ni la imagen. Hay que revisar las normas aplicables, especialmente para uso comercial. Las licencias de Krea 2 y del LoRA de pixel art aplican por separado a esas herramientas.
- Caveats para producción: el entrenamiento se detuvo en el paso 3.750 de 5.000, por lo que el adaptador no está completamente entrenado. La fuerza recomendada es 0.75. El adaptador debe colocarse primero en el prompt el nombre `Panam Palmer`. Los retratos pueden incluir hombros o recortar el moño.
- El repositorio tiene un tamaño de 0.0 GB y 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo recién publicado y sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-panam-palmer-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=panam-palmer
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodo LoRA para ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Prompts de ejemplo: prompts.txt (en el repositorio del modelo)
- Configuración de entrenamiento: train-config.json (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
