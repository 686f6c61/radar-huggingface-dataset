# ThalisAI/solstice-crime-poster-lora

## Resumen

Solstice Crime Poster LoRA es un adaptador de estilo (LoRA) de rango 4 desarrollado por ThalisAI (thalismind) para el modelo de generacion de imagenes pixel art Solstice 62M. Su funcion es aplicar un aspecto de poster de videojuego de accion a los sprites generados: luz de contorno morada y naranja, colores saturados, contornos mas gruesos y, en algunos sujetos, un gran disco de puesta de sol naranja detras.

El adaptador pesa 0,63 millones de parametros y se activa anteponiendo la palabra clave `crime poster` a cualquier caption. Es compatible con los tres codificadores de texto soportados por el modelo base (Prism 60M, Prism 140M y T5Gemma 2B) y con las variantes Regular y Turbo de Solstice 62M. Se distribuye en formato safetensors, en fp32 y bf16, bajo licencia Apache 2.0.

Su relevancia practica es limitada a un nicho muy concreto: generacion de sprites pixel art con estetica de poster para prototipado de videojuegos, ilustracion retro o assets de demo. Al ser un LoRA de 0,63 M de parametros sobre un modelo base de 62 M, el coste de inferencia es minimo y cabe en cualquier GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image; rango 4 |
| Parametros totales | 0,63 M (adaptador); modelo base Solstice 62M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`crime-poster.safetensors`, `crime-poster.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 4 con 0,63 millones de parametros, en el mismo formato que los LoRA propios de la release d62-1224 de Solstice 62M. Se aplica sobre el modelo base mediante el script `generate.py` del repositorio base o mediante el nodo LoRA de Pixel Art Nodes en ComfyUI. Funciona con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B, es decir, fue entrenado con los tres.

Los datos de entrenamiento son sprites generados con Krea 2 combinado con el LoRA de pixel art del propio autor y un LoRA de estilo de terceros de Krea 2, a partir de captions planos de sujetos corrientes y figuras adultas vestidas, anadiendo palabras de poster al prompt de Krea (contornos de tinta gruesos, cel shading, iluminacion de puesta de sol). Se descartaron las muestras con rejilla de pixeles no limpia. El LoRA se entreno sobre esos sprites usando el caption plano con la palabra clave antepuesta. No se dispone de informacion sobre numero de pasos, tasa de aprendizaje ni composicion cuantitativa del dataset.

## Capacidades

- Generacion de imagenes pixel art con estetica de poster de accion: luz de contorno morada y naranja, colores saturados y contornos mas gruesos.
- Dibujo opcional de un disco de puesta de sol naranja detras del sujeto, dependiente del sujeto y del seed.
- Control de intensidad del estilo mediante el parametro `--lora-strength` (de 0,5 a 1,0; el efecto completo aparece en 1,0).
- Compatibilidad con tres codificadores de texto (Prism 60M, Prism 140M, T5Gemma 2B) y con las variantes Regular y Turbo de Solstice 62M.
- Preservacion del color reconocible del sujeto (una manzana roja sigue siendo roja; el estilo anade sombras moradas y luces naranjas).
- Activacion condicional: los prompts sin la palabra clave `crime poster` permanecen cerca del modelo base.
- Sin soporte de texto ni logos en las imagenes generadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Prototipado de portadas para juegos indie: se antepone `crime poster` al caption de un personaje y se obtiene un sprite con iluminacion de cartel de accion, util para maquetas de portada o pantallas de seleccion antes de pasar a arte final.
- Generacion de iconos de personajes para tiendas de juegos retro: con `--lora-strength 1.0` se obtiene un sprite opaco con fondo de disco de puesta de sol, apto como miniatura de ficha de producto.
- Creacion de sprites de enemigos y objetos para un juego de accion de estetica anos 90: el LoRA mantiene la silueta de objetos y animales, por lo que armas y armaduras conservan su forma reconocible.
- Assets para videos de presentacion o trailers: la iluminacion morada y naranja da contraste alto que funciona bien en fondos oscuros de video.
- Pruebas de direccion de arte en pipelines de contenido generativo: como el efecto es condicional a la palabra clave, se puede generar el mismo prompt con y sin `crime poster` para comparar variantes en un flujo automatizado.
- Integracion en flujos de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar el adaptador con otros LoRA de Solstice 62M para obtener combinaciones de estilo, por ejemplo poster mas un estilo de personaje.
- Generacion de fondo transparente o con disco segun necesidad: a fuerza 0,5 los sprites conservan fondo transparente; a 0,75-1,0 el disco aparece en determinados sujetos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,63 M de parametros en fp32; la version bf16 reduce el tamano a la mitad. El cuello de botella es el modelo base de 62 M y el codificador de texto (Prism 60M/140M o T5Gemma 2B), no el LoRA.
- Por el tamano del modelo base, cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, entre otras); no se proporcionan cifras de VRAM concretas.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M (PyTorch), o ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Configuracion por defecto: modelo Turbo 20-step (student-20-step.safetensors) con codificador Prism 60M; para maxima calidad, modelo Regular con T5Gemma 2B, mas lento y con descarga restringida del codificador.
- Latencia y throughput no disponibles. En las notas del autor se indica que el modelo Regular con T5Gemma 2B es mas lento que el Turbo de 20 pasos.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre otros LoRA de estilo comparables para Solstice 62M ni de resultados que permitan comparar rendimiento.

## Limitaciones y advertencias

- El disco de puesta de sol no aparece de forma determinista: depende del sujeto y del seed (en las pruebas aparece en la espada, el caballero y la bota en los seeds 42 y 43, y en el mago solo en uno de ellos).
- A partir de 0,75 las imagenes con disco son opacas: el sprite deja de estar recortado sobre fondo transparente.
- Las figuras pequenas (arquero, mago) se vuelven mas recargadas por la luz de contorno adicional.
- Las sombras moradas pueden invadir sujetos de tonos claros (calavera, tetera, tronco de arbol).
- El efecto no se reproduce a partir del texto sin el LoRA: el modelo base con la palabra clave pero sin adaptador apenas cambia la imagen.
- No dibuja texto ni logotipos, por lo que no sirve para carteles con tipografia.
- Los pesos de este repositorio solo son compatibles con la release d62-1224 (1.0) de Solstice 62M; la version beta usa los archivos de `d62-1211/`.
- En los modelos Turbo el efecto puede ser mas intenso: hay que reducir la fuerza si sobrepasa.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso de licencia correspondientes.
- No es un modelo de lenguaje: no tiene capacidades de razonamiento, codigo ni agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-crime-poster-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=crime-poster
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
