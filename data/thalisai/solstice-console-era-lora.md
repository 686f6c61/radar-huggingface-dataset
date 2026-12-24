# ThalisAI/solstice-console-era-lora

## Resumen

Solstice Console Era LoRA es un conjunto de adaptadores de estilo (LoRA) para el modelo de generacion de imagenes Solstice 62M en su variante pixel art, desarrollado por ThalisAI (thalismind). Su funcion es imponer cuatro esteticas de hardware retro a los sprites generados: era de 8 bits, era de 16 bits, era portatil (cuatro tonos de verde) y era PC de 16 colores. Cada adaptador tiene rango 16 y 2,5 millones de parametros, y modifica unicamente color, sombreado y contorno, manteniendo la forma y la pose que produce el modelo base para una misma semilla.

El repositorio, publicado el 15 de diciembre de 2026 y actualizado el 17 de diciembre de 2026, distribuye cuatro archivos LoRA individuales en fp32 y bf16, mas un archivo unificado (`console-era-unified.safetensors`) que agrupa los cuatro estilos bajo disparadores propios. Es relevante porque permite controlar la paleta y el tratamiento grafico de sprites de videojuego sin reentrenar el modelo base, con un coste de almacenamiento de 0,1 GB y compatibilidad con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Solstice 62M |
| Parametros totales | 2,5 millones por adaptador (rango 16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32 y bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

Se trata de adaptadores LoRA de rango 16, con 2,5 millones de parametros cada uno, entrenados sobre los pesos de Solstice 62M en su release d62-1211 (variante Regular). Cada archivo aprendio un unico estilo: `8-bit-era` aplica rellenos planos desde una paleta maestra de 54 colores con contorno negro solido; `16-bit-era` usa color de 15 bits con rampas de tres tonos por color y contornos coloreados; `handheld-era` restringe la imagen a cuatro tonos de verde; y `16-colour-pc-era` impone una paleta fija de 16 colores con tramado en damero al 50 %.

El archivo unificado, anadido el 17 de diciembre de 2026, combina los cuatro estilos en un solo LoRA con cuatro disparadores distintos de los textos de era originales, porque estos compartian demasiadas palabras y el archivo conjunto mezclaba los estilos. No se indica en la informacion disponible el numero de imagenes, pasos de entrenamiento ni la composicion del dataset empleado para entrenar los adaptadores.

## Capacidades

- Generacion de sprites pixel art en cuatro esteticas retro diferenciadas: 8-bit, 16-bit, portatil y PC de 16 colores.
- Control de paleta, sombreado y tipo de contorno mediante el texto de era al inicio del prompt.
- Disparadores por archivo (`8-bit era`, `16-bit era`, `handheld era`, `16-colour PC era`) con fuerzas recomendadas de 0,75 a 1,0 (0,5 a 0,75 en el caso de 16-colour PC era).
- Fuerza variable: los prompts sin palabras de era se mantienen cerca del modelo base, lo que permite dejar cargado un archivo para otros sprites.
- Compatibilidad con la variante Turbo del modelo base, donde el efecto puede ser mas intenso y conviene reducir la fuerza.
- Integracion con ComfyUI a traves del nodo LoRA de Pixel Art Nodes.
- Sin capacidades de texto, razonamiento, codigo, vision ni tool calling: es un adaptador de generacion de imagen.

## Casos de uso

- Produccion de sprites para juegos de estetica NES: cargar `8-bit-era.safetensors` con fuerza 1,0 y prefijar las descripciones con `8-bit era` para obtener personajes de relleno plano con contorno negro y paleta calida, coherente con un catalogo de assets limitado.
- Assets para juegos de epoca de 16 bits: usar `16-bit-era.safetensors` para conseguir sombreado de tres tonos y contornos coloreados en sprites de personajes y objetos con una paleta mas saturada.
- Prototipado para consolas portatiles monocromas: `handheld-era.safetensors` convierte cualquier descripcion en una imagen de cuatro verdes, util para maquetas de juegos con restriccion de pantalla tipo Game Boy.
- Sprites para aventuras graficas de PC antiguas: `16-colour-pc-era.safetensors` con fuerza 0,75 genera imagenes en paleta fija de 16 colores con tramado limitado al sombreado.
- Iteracion de direccion de arte en ComfyUI: el flujo con Pixel Art Nodes permite comparar las cuatro eras sobre el mismo seed y prompt sin cambiar el modelo base, acelerando la eleccion de estilo.
- Generacion de conjuntos de iconos y objetos coherentes: al mantener fija la semilla, las formas coinciden entre eras y se pueden producir variantes del mismo sprite para distintas plataformas.
- Experimentacion con LoRA unificada: cargar `console-era-unified.safetensors` una sola vez y cambiar el estilo mediante el disparador al inicio del caption, util en pipelines que generan lotes con varias esteticas.
- Entornos con poca VRAM: el flujo completo con el codificador de texto alternativo `prism-60m` funciona en 1,0 a 1,4 GB de memoria de GPU, adecuado para estaciones de trabajo modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,0 a 1,4 GB de memoria de GPU para el flujo de generacion completo usando `--text-encoder prism-60m` (Solstice Prism 60M) en lugar del codificador de texto por defecto, que esta restringido.
- El modelo base tiene 62 millones de parametros y los adaptadores 2,5 millones de parametros con rango 16, por lo que la huella de memoria es muy reducida.
- Cabe en GPU de consumo: cualquier GPU con 2 GB o mas de VRAM es suficiente segun los requisitos indicados por el autor; no se especifican modelos concretos.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M con los argumentos `--lora` y `--lora-strength`, y ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Tamano del repositorio: 0,1 GB.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto o resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Console Era LoRA | LoRA de estilo sobre Solstice 62M | 2,5 M por adaptador | no disponible | Apache 2.0 | Hugging Face, ComfyUI |
| Solstice 62M Pixel Art | Modelo base text-to-image | 62 M | no disponible | no disponible en la informacion | Hugging Face |
| Otros LoRA para Solstice 62M | LoRA de estilo | rango no disponible | no disponible | no disponible | listado en Hugging Face con etiqueta base_model:adapter |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Los LoRA solo son compatibles con los pesos d62-1211 del modelo base; no funcionan con otras versiones.
- Cada archivo individual aprendio un unico estilo y no se ha probado cargar dos archivos a la vez.
- Los disparadores del archivo unificado son distintos de las palabras de era de los archivos individuales; usar los antiguos con el unificado mezcla los estilos.
- En `16-colour-pc-era` a fuerza 1,0 el tramado se convierte en moteado coloreado en zonas grandes de tono medio; el autor recomienda 0,75.
- En las variantes Turbo el efecto puede ser mas fuerte de lo deseado y requiere bajar la fuerza.
- Los adaptadores solo cambian color, sombreado y contorno: no alteran la forma ni la pose del modelo base.
- El codificador de texto por defecto es de acceso restringido; hay que usar `prism-60m` para evitar la descarga con control de acceso.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni evaluaciones de calidad objetivas.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan condiciones adicionales del modelo base.

## Enlaces

- Repositorio del LoRA: https://huggingface.co/ThalisAI/solstice-console-era-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=console-era/16-bit-era
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Perfil del autor en GitHub: https://github.com/thalismind
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
