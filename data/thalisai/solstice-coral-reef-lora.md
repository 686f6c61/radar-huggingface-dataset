# ThalisAI/solstice-coral-reef-lora

## Resumen

Solstice Coral Reef LoRA es un adaptador de bajo rango (LoRA) de tipo estilo entrenado sobre el modelo base Solstice 62M, un generador de imagenes pixel art de 62 millones de parametros desarrollado por ThalisAI. El adaptador anade al modelo base la capacidad de generar escenas submarinas de arrecife de coral cuando se antepone la palabra clave "coral reef" a cualquier descripcion, manteniendo el sujeto principal centrado con su forma y colores originales mientras el fondo se llena de corales, algas, abanicos marinos y arena en aguas azules o turquesas.

El adaptador tiene rango 16, 2,5 millones de parametros y se distribuye en dos formatos safetensors (fp32 y bf16). Su relevancia practica reside en que permite generar sprites de pixel art de 32x32 con fondo de escena completo (opaco) sin reentrenar el modelo base, lo que resulta util para tarjetas de escena, fondos de iconos o assets de videojuegos retro. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Solstice 62M, modelo de difusion text-to-image |
| Parametros totales | 2,5 millones (LoRA, rango 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 (safetensors); el modelo base puede ejecutarse con cuantizacion adicional no especificada |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. Se entreno con AdamW a tasa de aprendizaje 2e-4, batch de 16 y 1.500 pasos, con mirroring activado. La mitad de cada batch consistia en el conjunto previo (sprites planos sin la palabra clave), lo que preserva el comportamiento del modelo base cuando no se usa el trigger. Se reservo un 10% de los pares para validacion y ningun sujeto de las imagenes de prueba aparece en el conjunto de entrenamiento.

Los datos de entrenamiento se generaron a partir de los propios sprites del modelo base, redibujados por un modelo de imagen (Krea 2 con un LoRA de pixel art propio) mediante image-to-image a fuerza 0,9, con prompts que describian el sujeto bajo el agua en un arrecife de coral colorido. Cada sprite redibujado se reescalo de vuelta a 32x32. El adaptador se entreno sobre el sprite redibujado de cada par con el caption original (incluyendo palabras de color) y el trigger "coral reef" al frente. El checkpoint de 750 pasos fue el elegido por inspeccion visual: ya llena el tile desde fuerza 0,75 con la menor deriva, y el de 1.500 pasos es casi identico.

## Capacidades

- Generacion de imagenes pixel art de 32x32 con estilo de escena submarina de arrecife de coral.
- Colocacion del sujeto centrado con su forma y colores originales, con el arrecife como fondo y alrededor.
- Variacion de fondo segun el sujeto: corales ramificados, algas, abanicos marinos, corales cerebro, rayos de sol o burbujas en agua azul o turquesa.
- Control de intensidad del efecto mediante el parametro de fuerza del LoRA (0,5 produce arrecife parcial con una franja de coral en la parte inferior; 0,75 a 1,0 produce escena completa opaca).
- Preservacion del comportamiento del modelo base cuando no se usa el trigger (los sprites permanecen transparentes y cercanos al base).
- Compatibilidad con los modelos Turbo de Solstice 62M, donde el efecto puede ser mas fuerte y requiere reducir la fuerza.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un generador de imagenes).

## Casos de uso

- Generacion de tarjetas de escena para videojuegos retro: anteponiendo "coral reef" a un caption de personaje u objeto se obtiene un sprite de 32x32 opaco con fondo de arrecife, listo para usar como tarjeta de escena o fondo de icono.
- Assets de fondos para juegos de tematica marina: el adaptador produce variaciones de corales, algas y arena en agua azul o turquesa que pueden usarse como tiles de fondo en niveles submarinos.
- Creacion de iconos con fondo decorativo: al generar sprites opacos con escena completa (fuerza 0,75 o superior) se obtienen iconos con fondo lleno, utiles para interfaces o logros.
- Prototipado rapido de estilos visuales: un desarrollador puede evaluar el efecto de un estilo de arrecife sobre el modelo base sin reentrenar, cambiando solo el prompt y la fuerza del LoRA.
- Generacion de ilustraciones pixel art para contenido editorial o redes: sprites de 32x32 con escena submarina para articulos sobre oceanos, conservacion marina o videojuegos retro.
- Pruebas de investigacion sobre adaptadores LoRA: el repositorio incluye configuracion de entrenamiento completa (train-config.json) y datos de validacion, lo que permite reproducir o extender el metodo a otros estilos.
- Integracion en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar este adaptador en flujos de generacion de pixel art con control de fuerza y seed.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una metrica interna: en sprites ordinarios de validacion sin el trigger, la perdida del checkpoint elegido (750 pasos) es un 2,3% superior a la del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de memoria GPU usando el text encoder Solstice Prism 60M (prism-60m) en lugar del encoder por defecto, que esta restringido (gated).
- GPU recomendadas: no se especifican modelos concretos; el rango de VRAM indicado (1,0-1,4 GB) cabe en cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.).
- Cabe en GPU consumer: si, con el text encoder prism-60m.
- Opciones de despliegue: script generate.py del repositorio base Solstice 62M; nodo LoRA en ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada. Como referencia estructural, el adaptador se compara con el propio modelo base Solstice 62M (sin LoRA) y con los modelos Turbo de la misma familia, donde el efecto del LoRA puede ser mas intenso. No hay benchmarks publicados que permitan una comparativa cuantitativa con otros LoRA de estilo para pixel art.

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos d62-1211 del modelo base Solstice 62M; no funciona con otras versiones.
- A fuerza 0,75 o superior el sprite es un tile completamente opaco: no hay fondo transparente, por lo que no sirve como sprite recortable.
- A fuerza 0,5 el arrecife es parcial (franja de coral inferior) y el resto del tile sigue transparente.
- En los modelos Turbo el efecto puede sobrepasarse; se recomienda reducir la fuerza.
- Sin el trigger "coral reef" los resultados se mantienen cercanos al modelo base; con el trigger pero sin LoRA solo se desplazan algunos sujetos hacia tonos coral, sin escena.
- Los prompts de ejemplo estan en ingles; no se documenta soporte multilingue.
- Riesgo de sesgo y alucinacion: no documentado en la informacion disponible; al ser un generador de imagenes pixel art de 32x32, la fidelidad de detalles finos es limitada por resolucion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el text encoder por defecto tienen sus propias condiciones (el text encoder por defecto esta restringido/gated).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un lanzamiento reciente sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-coral-reef-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=coral-reef
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Text encoder alternativo: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Autor: https://github.com/thalismind
- Lista de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
