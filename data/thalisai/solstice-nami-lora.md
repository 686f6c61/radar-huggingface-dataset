# ThalisAI/solstice-nami-lora

## Resumen

Solstice Nami LoRA es un adaptador LoRA de generación de imágenes texto-a-imagen desarrollado por ThalisAI, diseñado para generar sprites y retratos pixel art de 32×32 del personaje Nami (One Piece) sobre el modelo base Solstice 62M Pixel Art. El adaptador se entrenó con 266 sprites sintéticos y permite generar al personaje en seis aturaciones distintas, con proporciones de videojuego o de película, en vistas frontales, traseras y retratos.

El modelo resuelve un problema muy concreto: la generación consistente de un personaje concreto en estilo pixel art de baja resolución (32×32 píxeles), algo difícil de conseguir con modelos de difusión de propósito general. Al ser un LoRA de rango 16 sobre un modelo base de solo 62 millones de parámetros, su huella de memoria es reducida y puede ejecutarse en hardware de consumo.

Es relevante porque demuestra un flujo de trabajo completo de ajuste fino paramétricamente eficiente (PEFT) sobre un modelo de difusión pequeño, con preservación previa del 50 % para limitar el olvido catastrófico, y porque publica tanto los pesos en fp32 y bf16 como la configuración de entrenamiento y las métricas de validación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión texto-a-imagen Solstice 62M |
| Parámetros totales | No disponible (el modelo base tiene 62M; el adaptador es de rango 16 y alpha 16) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen) |
| Tipos de cuantización | fp32 y bf16 (ficheros `nami.safetensors` y `nami.bf16.safetensors`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (solo cubre los pesos del adaptador) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atención y MLP del modelo base Solstice 62M Pixel Art, un modelo de difusión texto-a-imagen de 62 millones de parámetros especializado en pixel art. El entrenamiento se realizó sobre 304 sprites sintéticos generados con Krea 2, de los cuales 266 se usaron para entrenamiento (incluyendo 84 retratos) y 38 quedaron como conjunto de validación. Se aplicó una preservación previa del 50 % (prior preservation) para reducir el olvido catastrófico sobre el conocimiento del modelo base.

El entrenamiento alcanzó el paso 1.000 de 2.000 planificados. La pérdida de validación descendió de 0,1457 a 0,0985. En 256 sprites ordinarios sin el nombre del personaje, la pérdida cambió un +3,12 % respecto al modelo base, métrica que el autor presenta explícitamente como medida de deriva y no de similitud. El adaptador funciona tanto con el modo Regular (normal) como con Turbo del modelo base, y se recomienda una fuerza de 1,0 con la palabra clave `Nami` al inicio del prompt.

## Capacidades

- Generación de sprites pixel art de 32×32 píxeles del personaje Nami.
- Generación de retratos (head-and-shoulders) y cuerpos completos.
- Control de proporciones mediante las etiquetas `game proportions` (cabeza más grande, cuerpo más corto) y `film proportions` (figura más alta); sin ninguna de las dos se generan retratos.
- Control de vistas: frontal, trasera, tres cuartos y de perfil.
- Seis aturaciones predefinidas: camiseta a rayas azul y blanca con vaqueros; kimono naranja de Wano; abrigo de capitán pirata azul marino con ribete dorado; vestido de cóctel mandarina; bikini a rayas verde y blanco con falda vaquera; y bikini rojo con pareo amarillo.
- Funciona con los modos Regular y Turbo del modelo base.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo texto-a-imagen).

## Casos de uso

- Generación de sprites para videojuegos 2D: el adaptador produce sprites de 32×32 con vistas frontales y traseras consistentes, adecuados para hojas de sprites de personajes en motores de juego retro o roguelikes.
- Creación de retratos para diálogos: con las etiquetas de retrato y vista tres cuartos se generan bustos de 32×32 para cajas de diálogo o retratos de interfaz.
- Prototipado rápido de personajes: seis aturaciones predefinidas permiten iterar sobre variantes de vestuario sin reentrenar, útil para diseñadores que exploran direcciones visuales.
- Generación de material para fan art y proyectos independientes: al ser un LoRA ligero (ejecutable en GPU de consumo), permite a artistas individuales generar variantes del personaje localmente.
- Integración en pipelines de ComfyUI: el adaptador está soportado por el nodo LoRA de Pixel Art Nodes, lo que facilita su uso en flujos de trabajo nodales con control de semilla y prompt.
- Evaluación de técnicas PEFT en modelos de difusión pequeños: la publicación de la configuración de entrenamiento y de las métricas de deriva lo convierte en un caso de estudio reproducible para investigadores que trabajan con modelos de menos de 100M de parámetros.
- Generación de conjuntos de datos sintéticos: al producir sprites etiquetados y consistentes, puede emplearse para aumentar datasets de entrenamiento de clasificadores o detectores de pixel art.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de entrenamiento: pérdida de validación de 0,1457 a 0,0985 y un cambio de pérdida del +3,12 % en 256 sprites sin la palabra clave respecto al modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un LoRA sobre un modelo base de 62M de parámetros, la huella es muy reducida y cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con soporte para PyTorch y al menos unos pocos GB de VRAM; el modelo base de 62M no requiere aceleradores de datacenter.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (el dato exacto de VRAM no está publicado).
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, o el nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la información disponible.

## Limitaciones y advertencias

- La licencia Apache 2.0 cubre únicamente los pesos del adaptador; no otorga derechos sobre el personaje, el nombre ni la imagen de Nami. El proyecto es independiente y no está respaldado por los titulares de los derechos.
- El conjunto de entrenamiento es sintético (304 sprites de Krea 2), lo que puede limitar la diversidad de poses y expresiones respecto a datos reales.
- El adaptador se entrenó hasta el paso 1.000 de 2.000, por lo que el entrenamiento está incompleto según el plan del autor.
- La métrica de deriva (+3,12 % en sprites sin la palabra clave) mide olvido catastrófico, no fidelidad al personaje; no hay evaluación cuantitativa de similitud.
- Resolución fija de 32×32 píxeles: no apta para aplicaciones que requieran mayor detalle.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera del dominio pixel art.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El tamaño del repositorio se reporta como 0.0 GB, dato probablemente incompleto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-nami-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Nodo LoRA para ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Configuración de entrenamiento: `train-config.json` (en el repositorio del modelo)
- Prompts de ejemplo: `prompts.txt` (en el repositorio del modelo)
- Licencia: `LICENSE` (Apache 2.0, en el repositorio del modelo)
