# ThalisAI/solstice-leeloo-lora

## Resumen

Solstice Leeloo LoRA es un adaptador LoRA para generacion de imagenes de pixel art desarrollado por ThalisAI, disenado para anadir el personaje Leeloo (un sprite de pelo naranja cortado a lo bob) al modelo base Solstice 62M Pixel Art. El adaptador permite generar sprites de 32x32 pixeles y bustos del personaje en multiples atuendos y vistas (frontal, trasera, tres cuartos, perfil) manteniendo coherencia visual entre generaciones.

El modelo resuelve el problema de consistencia de personaje en pixel art generativo: sin el LoRA, el modelo base produce figuras genericas; con el adaptador activado mediante la palabra clave "Leeloo", el personaje mantiene su identidad visual (pelo naranja bob, proporciones) a traves de distintos prompts de vestimenta y encuadre. Es relevante para desarrolladores de videojuegos indie y artistas que necesitan sprites consistentes sin dibujar manualmente cada variante.

El adaptador funciona tanto con el modelo Regular como con Turbo de Solstice 62M, y es compatible con tres codificadores de texto (Prism 60M, Prism 140M y T5Gemma 2B), lo que facilita su integracion en distintos pipelines de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre modelo de difusion text-to-image; rank 16, alpha 16, aplicado a capas de atencion y MLP (bloques `all`) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 y bf16 (archivos `leeloo.safetensors` y `leeloo.bf16.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP de todos los bloques del modelo base Solstice 62M Pixel Art. Se entreno con preservacion previa del 50% (imagenes generadas por el propio modelo base a partir de las mismas captions sin la palabra clave, para evitar deriva en prompts no relacionados), optimizador AdamW con tasa de aprendizaje 2e-4 (100 pasos de warmup y luego constante), batch de 16 y aumento de datos por espejo horizontal. Se publica en su rango completo de entrenamiento.

Los datos de entrenamiento son sprites sinteticos generados con Krea 2 (cuerpo completo, cintura arriba, busto y retrato), con aproximadamente un 10% reservado para validacion. Cada caption de entrenamiento fue codificada por uno de tres codificadores de texto elegidos aleatoriamente: T5Gemma 2B para la mitad de las filas, Prism 60M para una cuarta parte y Prism 140M para la otra cuarta parte. El entrenamiento completo consta de 3.000 pasos.

## Capacidades

- Generacion de sprites de pixel art de 32x32 pixeles del personaje Leeloo en vistas frontal, trasera, tres cuartos y perfil.
- Generacion de bustos, retratos, planos de cintura arriba y cuerpo completo.
- Consistencia de personaje mediante la palabra clave `Leeloo` al inicio del prompt.
- Soporte de multiples atuendos: camiseta blanca con tirantes naranjas, chaqueta negra, chaqueta amarilla, chaqueta verde azulado, sudadera gris, bikini naranja, y generalizacion a atuendos no entrenados (armadura de placas, impermeable amarillo).
- Control de proporciones mediante `game proportions` (cabeza mas grande, cuerpo mas corto) o sin el para figuras mas altas.
- Compatibilidad con los modelos Regular y Turbo de Solstice 62M.
- Compatibilidad con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.

## Casos de uso

- Creacion de sprites para videojuegos indie: el modelo genera sprites de 32x32 en vistas frontal y trasera con proporciones de juego (`game proportions`), listos para usar como assets de personaje en juegos 2D con un pipeline de generacion por lotes.
- Generacion de variantes de vestuario para un mismo personaje: cambiando solo la descripcion del atuendo en el prompt se obtienen conjuntos coherentes de sprites del mismo personaje en distintas ropas, utiles para sistemas de personalizacion o skins.
- Prototipado rapido de personajes: artistas y disenadores pueden explorar disenos de personaje (peinado, paleta, proporciones) en minutos antes de comprometerse a un diseno final dibujado a mano.
- Generacion de retratos y bustos para dialogos: el LoRA produce bustos y retratos del personaje para interfaces de dialogo o retratos de NPC en juegos con sistema de conversacion.
- Assets para merchandising o redes: la generacion de bustos en distintos atuendos permite crear avatares y material promocional consistente del personaje.
- Integracion en pipelines ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, el adaptador se puede encadenar con otros nodos de postprocesado, escalado o composicion para flujos de trabajo automatizados de produccion de assets.
- Generacion de hojas de personaje (character sheets): combinando prompts de vistas frontal, trasera y tres cuartos con seeds fijos se obtienen hojas de referencia del personaje en un mismo atuendo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA es ligero (el repositorio ocupa 0.0 GB segun Hugging Face, lo que indica un archivo de pesos muy pequeno); el requisito real de VRAM viene determinado por el modelo base Solstice 62M y el codificador de texto.
- Con el modelo base de 62M de parametros y el codificador Prism 60M, la inferencia es viable en GPU consumer de gama media (por ejemplo, RTX 3060 o superior); no se dispone de cifras exactas de VRAM en la informacion proporcionada.
- La configuracion de maxima calidad (modelo Regular con T5Gemma 2B) requiere mas VRAM y es mas lenta; el codificador T5Gemma 2B es una descarga con acceso restringido.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, o el nodo LoRA de Pixel Art Nodes en ComfyUI.
- Latencia y throughput: no disponibles. La configuracion Turbo usa 20 pasos de muestreo, lo que reduce el tiempo de generacion frente al modelo Regular.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El adaptador es especifico del ecosistema Solstice (modelo base propio de ThalisAI), por lo que no hay alternativas directas documentadas con las que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Las vistas frontales con `game proportions` inclinan ligeramente la cabeza hacia un lado.
- Las espaldas de las chaquetas amarilla y verde azulado pueden mostrar pequenas marcas oscuras que parecen una cara.
- El busto con camiseta blanca muestra solo los tirantes y una cara mas palida que el resto; el busto con bikini tambien muestra solo los tirantes.
- En Turbo con Prism 60M, las vistas traseras con `game proportions` salen casi tan altas como las que no lo usan.
- La fuerza del LoRA debe mantenerse en 1.0: a 0.5 el pelo naranja desaparece y un busto puede perder la cabeza.
- No se entreno con `film proportions`; usarlo tiende a recuperar la cabeza grande.
- En prompts sin la palabra clave `Leeloo`, el adaptador puede alterar ligeramente imagenes no relacionadas (pelo mas irregular, marcas naranjas en una manga).
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-leeloo-lora
- Modelo base Solstice 62M Pixel Art: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=leeloo
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
