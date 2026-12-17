# ThalisAI/solstice-android-18-lora

## Resumen

Solstice Android 18 LoRA es un adaptador LoRA de bajo rango para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI. Su proposito es especializar el modelo base en la generacion de sprites y retratos pixel art del personaje Android 18 (de la franquicia Dragon Ball) en resolucion de 32x32 pixeles, con cinco conjuntos de ropa distintos y dos proporciones corporales configurables (game proportions y film proportions).

El adaptador se entrena sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo text-to-image de 62 millones de parametros orientado a pixel art. La relevancia de este LoRA reside en que demuestra un flujo de personalizacion de personajes sobre modelos pequenos y desplegables en hardware muy limitado, con un coste de entrenamiento reducido (1.500 pasos sobre 224 sprites sinteticos) y un impacto medido en el modelo base de solo +3,79% de deriva en prompts no relacionados.

El adaptador se distribuye en formato safetensors (fp32 y bf16) bajo licencia Apache 2.0, aunque la licencia no cubre los derechos sobre el personaje ni su nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M (arquitectura del base no disponible) |
| Parametros totales | No disponible (el modelo base tiene 62M; el adaptador es de rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 y bf16 (archivos `android-18.safetensors` y `android-18.bf16.safetensors`) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 (solo pesos del adaptador; no cubre derechos del personaje) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M. El entrenamiento se realizo con 256 sprites sinteticos generados con Krea 2, de los cuales 224 se usaron para entrenamiento (incluyendo 70 retratos) y 32 quedaron como conjunto de validacion. Se aplico un 50% de prior preservation para reducir el olvido catastrofico sobre el modelo base.

El entrenamiento se detuvo en el paso 1.500 de 2.000, con una perdida de validacion que descendio de 0,1496 a 0,0837. En 256 sprites ordinarios sin el nombre del personaje, la perdida cambio un +3,79% respecto al modelo base, una medida de deriva que no cuantifica la fidelidad al personaje. El adaptador funciona tanto con el modo Regular (normal) como con Turbo del modelo base, y se recomienda una fuerza de 1.0 colocando "Android 18" al inicio del prompt.

## Capacidades

- Generacion de sprites pixel art de 32x32 pixeles del personaje Android 18.
- Generacion de retratos head-and-shoulders y figuras de cuerpo completo.
- Control de proporciones: `game proportions` (cabeza mas grande, cuerpo mas corto) y `film proportions` (figura mas alta); sin especificar, genera retratos.
- Cinco conjuntos de ropa predefinidos: vestido vaquero azul sobre mangas a rayas, chandal rosa con cremallera, camiseta blanca sobre mangas negras, vestido negro de noche y camiseta blanca corta con pantalon corto vaquero.
- Control de vista: front view, three-quarter view, rear views.
- Compatible con los modos Regular y Turbo del modelo base.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo text-to-image).

## Casos de uso

- Generacion de assets para videojuegos retro: el adaptador produce sprites de 32x32 listos para integrar en hojas de sprites de juegos 2D, con vistas frontales y traseras y cinco variantes de vestuario, lo que permite construir un set de animacion basico sin trabajo manual de pixel art.
- Creacion de retratos para dialogos o interfaces: los retratos head-and-shoulders con vista three-quarter permiten generar avatares consistentes para pantallas de dialogo o fichas de personaje.
- Prototipado rapido de personajes en proyectos de fan art o demos: al ser un modelo de 62M con LoRA de rango 16, se puede iterar en segundos sobre un portatil con GPU consumer, util para explorar variantes de vestuario antes de encargar arte final.
- Pruebas de concepto de personalizacion de modelos pequenos: investigadores pueden usar este LoRA como referencia de un flujo completo de fine-tuning sobre un modelo text-to-image de 62M, con configuracion de entrenamiento publicada (`train-config.json`).
- Generacion de comparativas de vestuario: el mismo prompt con las cinco descripciones de ropa permite producir hojas comparativas (como la showcase del autor) para evaluar cobertura del adaptador.
- Integracion en pipelines de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, se puede encadenar el adaptador con otros nodos de post-procesado pixel art para flujos de generacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida de validacion de 0,1496 a 0,0837 en el paso 1.500 de 2.000, y un cambio de perdida de +3,79% en 256 sprites sin el nombre del personaje respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 62M de parametros, por lo que en fp32 ocupa aproximadamente 248 MB solo en pesos, y en bf16 unos 124 MB, mas el adaptador LoRA (rango 16, tamano despreciable). En la practica cabe en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada para un modelo de 62M; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM, no para text-to-image).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Android 18 LoRA (este) | Base 62M + LoRA rango 16 | No disponible | Sin benchmarks publicados; perdida de validacion 0,0837 | Apache 2.0 (adaptador) | Hugging Face |
| Solstice 62M pixel art (base) | 62M | No disponible | Sin benchmarks publicados | No disponible en la informacion | Hugging Face |
| Alternativas de text-to-image pixel art | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La licencia Apache 2.0 cubre unicamente los pesos del adaptador; no otorga derechos sobre el personaje Android 18, su nombre ni su semejanza. El proyecto es independiente y no esta respaldado por los titulares de derechos, lo que limita el uso comercial del personaje generado.
- El adaptador esta entrenado sobre 224 sprites sinteticos; la fidelidad al personaje puede degradarse en poses complejas (la model card advierte de que en poses de carrera las piernas pueden solaparse y recomienda probar otra semilla).
- El sesgo del personaje rubio puede aparecer con las mangas a rayas y el vestido vaquero incluso sin mencionar el nombre, lo que indica cierta contaminacion de concepto en el adaptador.
- Riesgo de alucinacion y artefactos propio de modelos text-to-image de 62M: la resolucion de 32x32 limita el detalle y puede producir sprites inconsistentes entre semillas.
- No hay datos sobre idiomas soportados; los ejemplos de prompt estan en ingles.
- La metrica de deriva (+3,79% de perdida) mide cambio sobre el modelo base, no fidelidad al personaje; no debe interpretarse como una medida de calidad.
- El repositorio tiene un tamano de 0.0 GB reportado por Hugging Face y 0 descargas, lo que sugiere un proyecto reciente o de baja difusion; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-android-18-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Repositorio Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Licencia Apache 2.0: https://huggingface.co/ThalisAI/solstice-android-18-lora/blob/main/LICENSE
- Configuracion de entrenamiento: https://huggingface.co/ThalisAI/solstice-android-18-lora/blob/main/train-config.json
- Prompts de ejemplo: https://huggingface.co/ThalisAI/solstice-android-18-lora/blob/main/prompts.txt
