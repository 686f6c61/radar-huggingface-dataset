# ThalisAI/solstice-lola-bunny-lora

## Resumen

Solstice Lola Bunny LoRA es un adaptador LoRA de rango 16 para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su proposito es incorporar el personaje Lola Bunny de Space Jam al modelo base, de modo que baste incluir el texto "Lola Bunny" en el prompt para obtener un sprite pixel art de 32x32 con sus rasgos caracteristicos: flequillo crema, orejas largas, coleta y cinta azul.

El adaptador se entrena sobre 266 sprites sinteticos y pesa muy poco, lo que lo hace adecuado para entornos con recursos limitados. Incluye dos palabras clave opcionales, "game proportions" y "film proportions", que controlan las proporciones del cuerpo del personaje.

Es relevante porque demuestra un flujo de trabajo completo de personalizacion de un modelo texto-a-imagen pequeno (62M de parametros) mediante LoRA, con pesos publicados en safetensors y soporte para ComfyUI a traves de nodos dedicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M (texto-a-imagen) |
| Parametros totales | No disponible (adaptador LoRA de rango 16; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en fp32 y bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 para los pesos (ver seccion de derechos del personaje en la model card) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 16 entrenado sobre el modelo base Solstice 62M (version d62-1211, variante Regular). El adaptador se ajusta exclusivamente a los pesos d62-1211 y no es compatible con otras versiones del modelo base. Se distribuye en dos ficheros: `lola.safetensors` en fp32 y `lola.bf16.safetensors` en bf16, este ultimo de la mitad de tamano.

El entrenamiento se realizo sobre 266 sprites sinteticos de Lola Bunny. La model card indica que el LoRA aprende la cara y el pelo del personaje, mientras que la ropa se toma del prompt. Los conjuntos de ropa incluidos en el entrenamiento son: camiseta de baloncesto blanca con ribetes azul y rojo y pantalon corto blanco; uniforme de baloncesto verde azulado y naranja sobre camiseta negra de manga larga y mallas; top atletico amarillo con pantalon corto morado; vestido de verano lavanda; top deportivo blanco corto con pantalon corto atletico azul; y peto vaquero azul sobre camiseta blanca. La model card indica que las prendas nuevas tambien funcionan. No se dispone de informacion sobre el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de sprites pixel art de 32x32 a partir de descripciones textuales.
- Representacion del personaje Lola Bunny mediante la palabra clave "Lola Bunny" en el prompt.
- Control de proporciones mediante las palabras clave "game proportions" (cabeza grande y cuerpo corto) y "film proportions" (figura esbelta de unas siete cabezas de altura).
- Vistas frontales, de tres cuartos, laterales y traseras.
- Encuadres de cuerpo completo y retratos de cabeza y hombros.
- Cambio de ropa segun el prompt, incluidas prendas no vistas en entrenamiento.
- Acciones y poses variadas (de pie, caminando, etc.).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Compatibilidad con los modelos Turbo del base, donde el efecto puede ser mas fuerte y conviene reducir la fuerza del LoRA.

## Casos de uso

- Generacion de sprites para videojuegos retro: el adaptador produce sprites de 32x32 de Lola Bunny listos para usar en juegos de estilo pixel art, con control de proporciones y vistas.
- Creacion de assets para prototipos de juegos: permite generar rapidamente variantes de un personaje con distintas ropas y poses sin necesidad de artistas dedicados.
- Ilustracion de fan art y contenido derivado: los prompts pueden describir prendas y acciones nuevas, aprovechando que el LoRA transfiere la identidad del personaje a ropas no vistas en entrenamiento.
- Flujos de trabajo en ComfyUI: se integra como nodo LoRA dentro de pipelines de generacion de pixel art, lo que facilita la composicion con otros nodos y adaptadores.
- Experimentacion en entornos con GPU limitada: al ser un adaptador pequeno sobre un modelo de 62M, puede ejecutarse en 1,0 a 1,4 GB de memoria GPU usando el codificador de texto Solstice Prism 60M.
- Investigacion sobre personalizacion de modelos pequenos: sirve como caso de estudio de entrenamiento LoRA sobre modelos de difusion de baja escala con datasets sinteticos.
- Generacion de retratos de personaje: los retratos de cabeza y hombros son, segun la model card, la parte mas solida del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,0 a 1,4 GB de memoria GPU si se usa el codificador de texto Solstice Prism 60M en lugar del codificador por defecto (que esta restringido).
- GPU recomendadas: no se especifican modelos concretos; por el consumo de memoria, cabe en GPU de consumo general.
- Cabe en GPU de consumo: si, con el codificador Prism 60M.
- Opciones de despliegue: script `generate.py` del modelo base, ComfyUI con Pixel Art Nodes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros adaptadores LoRA comparables para el modelo Solstice 62M ni de modelos de generacion de pixel art de tamano similar.

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos d62-1211 del modelo base; no funciona con otras versiones.
- En los modelos Turbo el efecto puede ser mas fuerte y conviene bajar la fuerza del LoRA.
- Las palabras clave de proporciones afectan menos a este personaje que a un personaje humano, porque ya tiene una cabeza grande; "game proportions" la hace un poco mas baja y ancha.
- Visto desde atras, la parte posterior de la cabeza se dibuja como una forma crema lisa.
- Los retratos de cabeza y hombros se entrenaron sin palabra clave de proporciones; incluirla en retratos no es lo previsto.
- Direccion y pose varian segun la semilla.
- La model card menciona cierto grado de deriva en otros prompts (el texto disponible se corta en ese punto).
- Un prompt que describa una coneja de tono tostado con flequillo rubio y camiseta de baloncesto puede recoger parte del personaje aunque no incluya la palabra clave.
- La licencia Apache 2.0 cubre los pesos, pero la model card remite a una seccion de fuentes y derechos para el personaje; el uso comercial del personaje puede estar sujeto a derechos de terceros.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-lola-bunny-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio del autor: https://github.com/thalismind
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=lola
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
