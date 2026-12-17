# ThalisAI/solstice-raiden-shogun-lora

## Resumen

Solstice Raiden Shogun LoRA es un adaptador LoRA de bajo rango para generacion de imagenes de pixel art, desarrollado por ThalisAI y disenado para funcionar sobre el modelo base Solstice 62M Pixel Art, un modelo de difusion de 62 millones de parametros orientado a sprites y retratos de 32x32 pixeles. El adaptador incorpora el personaje de Raiden Shogun con cinco conjuntos de ropa distintos (kimono morado y lila, kimono ceremonial blanco, armadura samurai violeta, vestido de noche ciruela y body morado ajustado) y soporta tanto proporciones de videojuego como de pelicula, ademas de vistas frontales, traseras y retratos.

El modelo resuelve un problema muy concreto: generar sprites consistentes de un personaje concreto en resolucion 32x32 para proyectos de pixel art, prototipado de videojuegos o ilustracion retro, sin necesidad de reentrenar un modelo completo. Al ser un LoRA de rango 16 y alpha 16 sobre un modelo base de 62M, su huella es minima (el repositorio ocupa 0.0 GB segun Hugging Face) y puede cargarse en GPUs de consumo. Su relevancia radica en que demuestra que es viable especializar modelos de difusion pequenos en personajes concretos mediante entrenamiento sintetico y preservacion previa, con un coste computacional muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | No disponible (pesos en fp32 y bf16) |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 (solo pesos del adaptador; no cubre derechos del personaje) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M Pixel Art. El modelo base es un difusion model text-to-image de 62 millones de parametros especializado en pixel art de 32x32 pixeles. El adaptador se entreno sobre 242 sprites sinteticos generados con Krea 2, de los cuales 213 se usaron para entrenamiento (incluyendo 64 retratos) y 29 quedaron como conjunto de validacion. Se aplico un 50% de preservacion previa (prior preservation) para reducir el olvido catastrofico sobre el modelo base.

El entrenamiento se detuvo en el paso 1250 de 2000. La perdida de validacion descendio de 0.1816 a 0.1189. Sobre 256 sprites ordinarios sin el nombre del personaje, la perdida cambio un +3.28% respecto al modelo base, lo que el autor presenta como una medida de deriva (drift) y no de parecido (likeness). El adaptador funciona tanto con el modo Regular (normal) como con Turbo del modelo base, y el autor recomienda empezar con una fuerza de 1.0 colocando "Raiden Shogun" al inicio del prompt.

## Capacidades

- Generacion de sprites pixel art de 32x32 pixeles de un personaje concreto (Raiden Shogun) en cinco conjuntos de ropa distintos.
- Generacion de retratos (head-and-shoulders) ademas de cuerpo completo.
- Soporte de proporciones configurables: "game proportions" (cabeza mas grande, cuerpo mas corto) y "film proportions" (figura mas alta); sin ninguna de las dos se generan retratos.
- Vistas multiples: frontal, trasera y tres cuartos.
- Funciona con los modos Regular y Turbo del modelo base.
- Prompt en ingles con el nombre del personaje al inicio.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de generacion de imagen, no de texto).
- Capacidades multilingues: no disponibles; los ejemplos de prompt estan en ingles.

## Casos de uso

- Prototipado de personajes para videojuegos 2D: generar hojas de sprites de 32x32 en cinco atuendos y varias vistas (frontal, trasera, tres cuartos) para iterar rapidamente sobre disenos antes de pasar al arte final.
- Ilustracion retro y fan art: producir retratos y figuras de cuerpo completo con proporciones de videojuego o de pelicula segun el estilo deseado, usando el prompt y la fuerza del LoRA para controlar el resultado.
- Generacion de assets para juegos indie: crear variantes de un mismo personaje con cambios de ropa (kimono, armadura, vestido, body) manteniendo coherencia visual entre sprites.
- Pruebas de concepto de pipelines de pixel art: validar un flujo de trabajo con Pixel Art Nodes en ComfyUI o con el script `generate.py` del modelo base antes de escalar a produccion.
- Educacion y demostraciones de LoRA: ilustrar como un adaptador de rango 16 y alpha 16 especializa un modelo de difusion pequeno (62M) en un personaje concreto con un dataset sintetico de 213 sprites.
- Comparacion de estilos y proporciones: generar el mismo personaje con proporciones de juego y de pelicula para evaluar diferencias de diseno en un mismo seed.
- Generacion de hojas de comparacion (showcase sheets): producir columnas por atuendo y filas por vista para documentar variaciones de un personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos proporcionados son de entrenamiento: perdida de validacion de 0.1816 a 0.1189 en el paso 1250 de 2000, y un cambio de perdida de +3.28% sobre 256 sprites ordinarios sin el nombre del personaje respecto al modelo base (medida de deriva, no de parecido).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un LoRA sobre un modelo base de 62M de parametros, la huella es muy reducida y cabe en GPUs de consumo.
- GPU recomendadas: no disponibles; por el tamano del modelo base (62M) es razonable esperar que funcione en GPUs consumer como RTX 3060, RTX 4090 o superiores, aunque el autor no lo especifica.
- Cabe en consumer GPU: si, previsiblemente, dado el tamano del modelo base (62M) y del adaptador; no se aportan cifras concretas.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI, o el script `generate.py` del checkout del modelo base con el flag `--lora`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de pixel art para personajes concretos sobre modelos de difusion pequenos). Como referencia interna, el unico modelo relacionado citado es el modelo base ThalisAI/solstice-62m-pixel-art, sobre el que se aplica este adaptador.

## Limitaciones y advertencias

- La licencia Apache 2.0 cubre unicamente los pesos del adaptador; no otorga derechos sobre el personaje, el nombre ni la imagen de Raiden Shogun. El proyecto es independiente y no esta respaldado por los titulares de los derechos.
- Riesgo de deriva sobre prompts no relacionados: el autor reporta un cambio de perdida de +3.28% en 256 sprites ordinarios sin el nombre del personaje respecto al modelo base.
- Algunas vistas frontales se giran ligeramente hacia un lado y los retratos con atuendos poco familiares pueden perder detalle facial; el autor recomienda probar otra semilla antes de subir la fuerza del LoRA.
- La trenza se lee con mayor claridad desde atras.
- El adaptador se entreno con datos sinteticos (242 sprites de Krea 2), lo que puede limitar la diversidad y la fidelidad respecto a arte humano.
- El entrenamiento se detuvo en el paso 1250 de 2000, por lo que no se completo el ciclo planificado.
- Los prompts de ejemplo estan en ingles; no se documenta soporte multilingue.
- El repositorio figura con 0.0 GB de tamano y 0 descargas en el momento de la consulta, lo que sugiere un modelo muy reciente o poco difundido.
- No se proporcionan datos de sesgos, alucinacion (no aplica a un modelo de imagen en el sentido textual) ni latencia.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-raiden-shogun-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Nodos de ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Prompts de ejemplo: prompts.txt (referenciado en la model card)
- Configuracion de entrenamiento: train-config.json (referenciado en la model card)
- Licencia: LICENSE (Apache 2.0, referenciado en la model card)
