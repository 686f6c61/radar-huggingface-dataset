# ThalisAI/solstice-elizabeth-lora

## Resumen

Solstice Elizabeth LoRA es un adaptador LoRA de difusión texto-a-imagen desarrollado por ThalisAI que se aplica sobre el modelo base Solstice 62M pixel-art. Su funcion es generar sprites y retratos pixel art de 32x32 del personaje Elizabeth (de *BioShock Infinite* y *Burial at Sea*) en siete atuendos distintos, con coherencia de rasgos (pelo oscuro ondulado a la altura de los hombros y ojos azules) entre vistas y vestimentas.

El adaptador se entrena a rango 8 (reducido desde rango 16) sobre las capas de atencion y MLP del modelo base, incluidos los dos bloques de pixeles de 32x32. El repositorio pesa 0,0 GB segun los metadatos de Hugging Face y las descargas/likes son 0 en el momento de la consulta, por lo que se trata de un lanzamiento muy reciente (creado el 20 de diciembre de 2026 y actualizado el 27 de diciembre de 2026).

Su relevancia radica en que permite especializar un modelo generativo pequeno (62M de parametros) en un personaje concreto sin reentrenar el modelo completo, manteniendo ademas la preservacion de conocimiento previo (prior preservation al 50%) para no degradar las generaciones en prompts ajenos al personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo de difusion texto-a-imagen (Solstice 62M pixel-art); capas de atencion y MLP, incluidos dos bloques de pixeles de 32x32 |
| Parametros totales | No disponible (adaptador LoRA; rango final 8; el modelo base tiene 62M de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica / no disponible |
| Tipos de cuantizacion | Pesos en fp32 y bf16 (no se documentan otros formatos cuantizados) |
| Idiomas soportados | No disponibles (prompts en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 (solo sobre los pesos del adaptador) |
| Formato de pesos | safetensors (`elizabeth.safetensors` en fp32 y `elizabeth.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (Low-Rank Adaptation) de rango y alpha 16 durante el entrenamiento, aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M pixel-art, incluyendo los dos bloques de pixeles de 32x32. Tras el entrenamiento, el adaptador se reduce a rango 8 mediante el comando `reduce` del entrenador de la release (las hojas con semilla fija coinciden visualmente con el archivo de rango 16). El entrenamiento usa AdamW con tasa de aprendizaje 2e-4 (100 pasos de warmup y luego constante), batch de 16, mirroring activado y un 50% de prior preservation con sprites ordinarios generados por el modelo base 1.0 sin el nombre del personaje.

La version 1.0 (d62-1224) se entreno con sprites sinteticos de Krea 2, de cuerpo completo y retratos, con aproximadamente un 10% reservado para validacion. Se alcanzo el paso 5.000 de 5.000 (ultimo guardado, seleccionado a ojo sobre hojas con semilla fija). La perdida de validacion evoluciono de 0,1326 a 0,0716 (minimo en el paso 5.000). Sobre 156 sprites ordinarios no reservados generados por el modelo base 1.0 sin el nombre, la perdida cambio un +0,2% respecto al base, una medida de deriva (drift) y no de parecido. Existe tambien una version beta (d62-1211) en el paso 2.250 de 10.000, ubicada en el directorio `d62-1211/`.

## Capacidades

- Generacion de imagenes texto-a-imagen en estilo pixel art, con sprites de 32x32 y retratos.
- Generacion de cuerpo completo y retratos del personaje Elizabeth con coherencia de rasgos entre vistas y atuendos.
- Siete atuendos documentados con prompts especificos: blusa blanca y falda lapiz negra; bolero azul y vestido blanco; gabardina marron; vestido rojo; blusa crema y falda azul; abrigo de invierno rojo; impermeable amarillo.
- Control de proporciones mediante modificadores de prompt: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) y ausencia de modificador para retratos.
- Vistas y poses: vista frontal, vista lateral izquierda, vista trasera tres cuartos (que tiende a parecerse mas a una vista lateral), de pie, cuerpo entero.
- Compatibilidad con el modo Regular (normal) y el modo Turbo del modelo base.
- Prior preservation para reducir el efecto del adaptador en prompts ajenos al personaje.

## Casos de uso

- Generacion de sprites para videojuegos 2D: el adaptador produce sprites de 32x32 con proporciones de juego (`game proportions`) y vistas frontales, laterales y traseras, adecuados para prototipos de juegos pixel art o prototipado rapido de personajes.
- Creacion de retratos para dialogos o fichas de personaje: los retratos usan prompts sin modificador de proporciones y generan primeros planos faciales donde el pelo ondulado y los ojos azules del personaje se mantienen con coherencia.
- Prototipado de variantes de vestuario: los siete atuendos documentados permiten generar rapidamente al mismo personaje con distintos conjuntos (laboral, formal, invierno, lluvia) sin reentrenar el adaptador.
- Fichas de personaje y material de referencia para artistas: las hojas de muestra del repositorio sirven como referencia de diseno con dos semillas por prompt para evaluar consistencia.
- Integracion en pipelines de generacion con ComfyUI: el nodo LoRA de Pixel Art Nodes permite cargar el adaptador y encadenar generaciones con el modelo base Solstice 62M en flujos de trabajo automatizados.
- Experimentacion con adaptadores sobre modelos pequenos: dado el tamano reducido del modelo base (62M), el caso de uso investigador incluye estudiar el efecto de LoRA de rango bajo y prior preservation en un modelo generativo pequeno.
- Generacion de contenido para prototipos de narrativa o fan art: el adaptador reproduce la apariencia de Elizabeth de *BioShock Infinite* y *Burial at Sea*, util para prototipos creativos (sujeto a las limitaciones de derechos del personaje).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos publicados son de entrenamiento: perdida de validacion de 0,1326 a 0,0716 en 5.000 pasos y un incremento del +0,2% en la perdida sobre 156 sprites ordinarios no reservados (medida de deriva respecto al base, no de parecido al personaje).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base tiene 62M de parametros y el adaptador dispone de pesos en fp32 y bf16, lo que en principio permite inferencia en GPUs modestas, pero no se documentan cifras concretas de memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumidor: no documentado explicitamente; no disponible.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI y el script `generate.py` del repositorio del modelo base (`python generate.py pytorch/d62-1224/teacher.safetensors --lora path/to/elizabeth.safetensors --prompt ... --seed 0 --output elizabeth.png`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice Elizabeth LoRA | LoRA rango 8 sobre base de 62M | Sprites 32x32 y retratos | Apache 2.0 (pesos del adaptador) | Hugging Face (0 descargas, 0 likes en la consulta) |
| Solstice 62M pixel-art (modelo base) | 62M | Sprites 32x32 y retratos | No disponible en la informacion proporcionada | Hugging Face |
| Krea-2-Pixel-Art-LoRAs | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de otros adaptadores de personaje equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Derechos del personaje: Elizabeth es un personaje de *BioShock Infinite* y *Burial at Sea*. El repositorio no esta afiliado ni respaldado por 2K, Irrational Games o Take-Two Interactive, y la licencia Apache 2.0 sobre los pesos del adaptador no concede derechos sobre el personaje, su nombre ni su semejanza. Es necesario revisar las normas aplicables, especialmente para uso comercial.
- Licencias de terceros: las condiciones de Krea 2 y del LoRA pixel-art se aplican por separado a esas herramientas.
- Contaminacion del adaptador en prompts sin el nombre: segun las comparativas de la model card, una mujer con blusa blanca y falda negra se convierte en Elizabeth sin usar su nombre, un traje de chaqueta verde cambia ligeramente y una manzana puede mostrar manchas oscuras.
- Fidelidad limitada en algunas vistas: el retrato sonriente es un primer plano facial cerrado y el pelo ondulado se aprecia; una vista trasera tres cuartos tiende a parecerse mas a una vista lateral.
- Tamano minimo: los sprites son de 32x32 pixeles, sin resolucion superior documentada.
- Idiomas: no se documenta soporte multilingue; todos los ejemplos de prompt estan en ingles.
- Datos de uso: el repositorio tiene 0 descargas y 0 likes y un tamano de 0,0 GB en los metadatos, por lo que la validacion de la comunidad es inexistente.
- Version beta: la version beta (d62-1211) esta en el paso 2.250 de 10.000 y su calidad puede ser inferior a la de la version 1.0.
- Riesgo de alucinacion: no evaluado; no hay datos de benchmarks ni de evaluacion cualitativa sistematica mas alla de las hojas de muestra.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-elizabeth-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=elizabeth
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Krea-2-Pixel-Art-LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
