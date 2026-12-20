# ThalisAI/solstice-elizabeth-lora

## Resumen

Solstice Elizabeth LoRA es un adaptador LoRA de bajo rango para generacion de imagenes de pixel art, desarrollado por ThalisAI sobre el modelo base ThalisAI/solstice-62m-pixel-art (un modelo de difusion de 62 millones de parametros especializado en sprites y retratos de 32x32 pixeles). El adaptador anade la capacidad de generar de forma consistente al personaje Elizabeth (procedente de BioShock Infinite) en multiples vistas, poses y siete conjuntos de ropa distintos, manteniendo la estetica pixel art del modelo base.

El LoRA se entreno con sprites sinteticos generados mediante Krea 2 y adaptadores de personaje de la comunidad, alcanzando el paso 2.250 de 10.000 con un rango final de 32 y alpha 32 tras una compresion SVD desde rango 128. Se distribuye en formato safetensors (fp32 y bf16) bajo licencia Apache 2.0 para los pesos del adaptador, aunque la licencia no cubre los derechos sobre el personaje subyacente.

Su relevancia radica en que demuestra un flujo de trabajo completo de personalizacion de personajes sobre modelos pequenos de pixel art (62M de parametros), con cuantizacion ligera y despliegue viable en hardware de consumo, y con documentacion detallada de prompts, outfits y controles de proporcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image |
| Parametros totales | No disponible (adaptador LoRA, rango 32, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image) |
| Tipos de cuantizacion | fp32 y bf16 (pesos del adaptador); el modelo base dispone de otras cuantizaciones |
| Idiomas soportados | No disponible (prompts en ingles segun ejemplos de la model card) |
| Licencia | Apache 2.0 (pesos del adaptador; no cubre derechos del personaje) |
| Formato de pesos | safetensors (elizabeth.safetensors en fp32 y elizabeth.bf16.safetensors en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 que cubre las capas de atencion y MLP del modelo base, incluyendo los dos bloques de pixeles de 32x32 (configuracion `all+pix`). Se entreno inicialmente con rango 128 y alpha 64 y posteriormente se comprimio mediante SVD a rango 32 y alpha 32. El entrenamiento utilizo sprites sinteticos generados con Krea 2 y adaptadores de personaje de la comunidad, con un conjunto de validacion reservado y una preservacion previa (prior preservation) del 50% para reducir el olvido de las capacidades originales del modelo base.

El entrenamiento se detuvo en el paso 2.250 de 10.000. Con una fuerza de LoRA de 0,75, la perdida sobre 256 sprites ordinarios sin el nombre del personaje aumento un +4,40% respecto al modelo base, lo que mide deriva (drift) y no fidelidad al personaje. El adaptador funciona tanto con el modo Regular (normal) como con Turbo del modelo base. La configuracion completa de entrenamiento esta disponible en `train-config.json` del repositorio.

## Capacidades

- Generacion de sprites y retratos pixel art de 32x32 pixeles del personaje Elizabeth.
- Consistencia del personaje entre vistas (frontal, lateral) y poses (de pie, gestos, retrato con hombros).
- Siete conjuntos de ropa predefinidos: blusa blanca y falda lapiz negra, bolero azul y vestido blanco, gabardina marron, vestido rojo, blusa crema y falda azul, abrigo de invierno rojo y impermeable amarillo.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza mas grande, cuerpo mas corto), `film proportions` (figura mas alta) y sin modificador para retratos.
- Funciona con los modos Regular y Turbo del modelo base.
- Soporte de integracion mediante el nodo LoRA de Pixel Art Nodes para ComfyUI y mediante el script `generate.py` del modelo base.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente ni otras modalidades fuera de text-to-image.

## Casos de uso

- Prototipado de personajes para videojuegos indie: generar hojas de sprites consistentes de Elizabeth en 32x32 para iterar rapidamente sobre diseno de personaje antes de producir arte final.
- Generacion de retratos para dialogos: producir retratos con hombros y expresiones (por ejemplo, sonriente) para cajas de dialogo en juegos de rol o aventuras graficas.
- Creacion de variantes de vestuario: generar el mismo personaje con siete outfits distintos manteniendo el rostro y el peinado, util para sistemas de personalizacion o narrativa visual.
- Assets para prototipos de interfaces y mockups: obtener sprites rapidos para validar layouts de HUD, menus o pantallas de seleccion de personaje sin esperar a un artista.
- Experimentacion en investigacion sobre LoRA: el repositorio documenta rangos, compresion SVD y metricas de deriva, lo que lo convierte en un caso de estudio reproducible para tecnicas de adaptacion de bajo rango en modelos de difusion pequenos.
- Generacion de material para demos y portfolios: crear escenas y poses del personaje con control de semilla para presentaciones tecnicas o demostraciones de pipelines de pixel art.
- Integracion en flujos ComfyUI: usar el nodo LoRA de Pixel Art Nodes para encadenar el adaptador con el modelo base y otros nodos de postprocesado dentro de un pipeline de generacion automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la deriva de perdida: con fuerza 0,75, la perdida sobre 256 sprites ordinarios sin el nombre del personaje aumento un +4,40% respecto al modelo base (metrica de drift, no de fidelidad al personaje).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de 62M de parametros, el consumo vendra dominado por el modelo base y el pipeline de difusion.
- GPU recomendadas: no disponible; por el tamano del modelo base (62M), es previsible que funcione en GPU de consumo, aunque la model card no especifica modelos concretos.
- Cabe en consumer GPU: previsiblemente si, dado el tamano reducido del modelo base, aunque no se confirma en la documentacion.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI; script `generate.py` del modelo base con los flags `--lora` y `--lora-strength`; compatible con los modos Regular y Turbo del modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de personaje sobre modelos de pixel art de ~62M de parametros) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El adaptador se entreno solo hasta el paso 2.250 de 10.000, por lo que la fidelidad al personaje puede ser limitada.
- La metrica reportada (+4,40% de deriva en perdida) mide drift sobre sprites no relacionados, no la calidad ni el parecido del personaje.
- El personaje Elizabeth pertenece a BioShock Infinite y Burial at Sea; el repositorio no esta afiliado ni respaldado por 2K, Irrational Games ni Take-Two Interactive, y la licencia Apache 2.0 no concede derechos sobre el personaje, el nombre ni la imagen.
- Riesgo de derechos para uso comercial: la licencia de los pesos del adaptador no cubre el personaje subyacente; debe revisarse la normativa aplicable antes de cualquier uso comercial.
- Los prompts de ejemplo estan en ingles; no se documenta soporte multilingue.
- Los sprites de entrenamiento son sinteticos (generados con Krea 2 y adaptadores de la comunidad); no se incluyen imagenes originales del juego.
- Las licencias de Krea 2 y del pixel-art LoRA aplican por separado a esas herramientas.
- Comportamientos observados en la model card: un retrato puede incluir hombros y un gesto de saludo puede convertirse en un gesto con las dos manos.
- No se documentan sesgos conocidos ni tasas de alucinacion (no aplica de forma directa en un modelo text-to-image, pero si posibles artefactos visuales).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-elizabeth-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=elizabeth
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Pixel-art LoRA de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
