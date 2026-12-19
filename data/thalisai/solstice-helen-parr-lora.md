# ThalisAI/solstice-helen-parr-lora

## Resumen

Solstice Helen Parr LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes de pixel art, desarrollado por ThalisAI y montado sobre el modelo base ThalisAI/solstice-62m-pixel-art. Su función es especializar ese generador de sprites de 32×32 píxeles en la representación del personaje Helen Parr (Elastigirl, de *Los Increíbles*), con varios conjuntos de ropa, vistas de cuerpo completo y retratos.

El adaptador se publica en formato safetensors en dos variantes (fp32 y bf16) y se aplica en tiempo de inferencia sobre el modelo base, sin fusionar pesos. Con rango y alpha de 16 y un 50 % de preservación previa, el entrenamiento se detuvo en el paso 750 de 2.000, con una pérdida de validación que bajó de 0,1265 a 0,0784.

Su relevancia es acotada pero concreta: demuestra un flujo de trabajo completo de fine-tuning de un modelo de difusión pequeño (62 M de parámetros) para pixel art, con evaluación de deriva sobre prompts no relacionados y publicación de la configuración de entrenamiento. Es un caso de estudio útil para quien quiera replicar adaptadores de personaje sobre modelos de imagen compactos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión text-to-image; rango y alpha 16 en capas de atención y MLP |
| Parámetros totales | No disponible (el modelo base declara 62 M de parámetros; el adaptador no publica su recuento) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un modelo de imagen) |
| Tipos de cuantización | fp32 y bf16 (dos ficheros safetensors) |
| Idiomas soportados | No disponible (prompts en inglés en la model card) |
| Licencia | Apache 2.0 para los pesos del adaptador |
| Formato de pesos | safetensors (`helen-parr.safetensors`, `helen-parr.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 aplicado a las capas de atención y MLP del modelo base Solstice 62M, un generador text-to-image de pixel art. Se entrenó con sprites sintéticos de cuerpo completo y retratos generados con Krea 2, con un conjunto reservado para validación y un 50 % de preservación previa para limitar la deriva sobre prompts ajenos al personaje.

El entrenamiento se detuvo en el paso 750 de 2.000. La pérdida de validación pasó de 0,1265 a 0,0784. Sobre 256 sprites ordinarios sin el nombre del personaje, la pérdida cambió un +2,91 % respecto al modelo base; según el autor, esta métrica mide deriva y no parecido. La configuración completa está en `train-config.json` del repositorio. El adaptador funciona tanto con el sampler Regular como con Turbo, y se recomienda una fuerza de 1,0 colocando "Helen Parr" al inicio del prompt.

## Capacidades

- Generación de sprites pixel art de 32×32 píxeles del personaje Helen Parr, en cuerpo completo y en retrato.
- Seis conjuntos de ropa definidos por prompt: traje rojo con máscara, traje blanco con ribete rojo, top rojo con pantalón negro, vestido de noche granate, vestido de cóctel escarlata y catsuit negro con cinturón dorado.
- Control de proporciones mediante etiquetas de prompt: `game proportions` (cabeza grande, cuerpo corto), `film proportions` (figura más alta) o ninguna para retratos.
- Vistas controlables: frontal, lateral, tres cuartos, de pie.
- Compatible con los samplers Regular y Turbo del modelo base.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de imagen.
- Capacidades multilingües: no disponibles; los prompts de ejemplo están en inglés.

## Casos de uso

- Generación de sprites para videojuegos indie: el adaptador produce sprites de 32×32 con vistas y poses consistentes, listos para integrarse en hojas de sprites de un juego 2D con estética pixel art.
- Creación de retratos de personaje para diálogos: los prompts de retrato con vista de tres cuartos generan bustos coherentes con el estilo del modelo base, útiles para cajas de diálogo o pantallas de selección.
- Prototipado rápido de variantes de vestuario: los seis conjuntos de ropa permiten explorar diseños alternativos del personaje con la misma semilla y comparar resultados sin reentrenar.
- Pruebas de concepto de fine-tuning de personajes: el repositorio publica configuración de entrenamiento, curvas de pérdida y evaluación de deriva, por lo que sirve como referencia reproducible para adaptar otros personajes sobre Solstice 62M.
- Generación de material para prototipos de juegos móviles: al ser un modelo de 62 M de parámetros, la inferencia es ligera y cabe en hardware modesto, lo que facilita iterar en local.
- Evaluación de adaptadores en pipelines de ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con otros LoRA y comparar resultados dentro de un flujo de trabajo visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de entrenamiento: pérdida de validación de 0,1265 a 0,0784 en el paso 750 de 2.000, y un cambio de pérdida del +2,91 % sobre 256 sprites sin el nombre del personaje respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo base de 62 M de parámetros más un LoRA de rango 16, el consumo es bajo y previsiblemente inferior a 2 GB en fp32.
- GPU recomendadas: no disponibles; cualquier GPU con soporte PyTorch es suficiente por el tamaño del modelo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con al menos 2-4 GB de VRAM, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, o el nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (LoRA de personaje sobre modelos de difusión de pixel art).

## Limitaciones y advertencias

- Los golpes laterales solo funcionan en algunas semillas, no en todas.
- Los prompts de personaje sentado a veces generan la figura de pie.
- El adaptador se entrenó hasta el paso 750 de 2.000; el autor no indica si se planea continuar el entrenamiento.
- La métrica de deriva (+2,91 %) mide cambio de pérdida, no parecido visual; no hay evaluación cuantitativa de fidelidad al personaje.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Restricción de licencia importante: Apache 2.0 cubre solo los pesos del adaptador. Helen Parr es un personaje de Disney y Pixar, y el repositorio no está afiliado ni respaldado por Disney ni Pixar; la licencia no concede derechos sobre el personaje, el nombre ni la imagen. Debe revisarse el uso comercial.
- Las licencias de Krea 2 y del LoRA de pixel art aplican por separado a esas herramientas.
- El repositorio no incluye fotogramas de juego, stills de película ni imágenes fuente.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere que los ficheros de pesos pueden no estar disponibles o el repositorio es muy reciente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-helen-parr-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=helen-parr
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodo ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
