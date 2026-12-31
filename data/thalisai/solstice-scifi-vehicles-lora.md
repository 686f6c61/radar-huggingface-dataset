# ThalisAI/solstice-scifi-vehicles-lora

## Resumen

Solstice Sci-Fi Vehicles LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes de arte pixelado en 32×32 píxeles, desarrollado por ThalisAI (thalismind). Se monta sobre el modelo base Solstice 62M, un modelo de difusión text-to-image de 62 millones de parámetros, y especializa su salida en vehículos de ciencia ficción: tanques flotantes, motos a reacción, taxis voladores, lanzaderas, caminantes bípedos y cuadrúpedos, cañoneras y naves de carga.

El adaptador resuelve un problema de consistencia estilística: el modelo base ya es capaz de dibujar vehículos, pero el LoRA refuerza contornos limpios, ventanas y cabinas con marcos legibles, motores con brillo y siluetas más definidas. Se activa mediante el prefijo textual `scifi vehicle` y, si no se incluye, deja el comportamiento del modelo base intacto, lo que permite mantenerlo cargado mientras se generan otros sprites.

Es relevante ahora porque el ecosistema Solstice (modelo base, codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B, y nodos de ComfyUI) permite generar sprites de videojuego de forma local con modelos de escala muy reducida. El repositorio, publicado el 28 de diciembre de 2026 y actualizado el 30 de diciembre de 2026, tiene 0 descargas y 0 likes en el momento de la consulta, y su tamaño declarado es de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rank 8) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | Modelo base: 62M; rango del adaptador: rank 8 (numero exacto de parametros del LoRA no disponible) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; la longitud util depende del codificador de texto) |
| Tipos de cuantizacion | No disponible; pesos publicados en fp32 y bf16 |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`scifi-vehicles.safetensors` en fp32 y `scifi-vehicles.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 8 en formato safetensors concebido para inyectarse en el modelo base Solstice 62M, release d62-1224 (version 1.0, modelo Regular). Funciona tambien sobre las variantes Turbo, en las que el efecto puede amplificarse y conviene reducir la fuerza del adaptador. Es compatible con tres codificadores de texto: Prism 60M, Prism 140M y T5Gemma 2B, y fue entrenado con los tres. El repositorio incluye tambien una carpeta `v2/` con la version anterior del fichero (fp32 y bf16) para comparacion.

Los datos de entrenamiento consisten en varios centenares de sprites de un solo vehiculo generados por Krea 2 Turbo con el LoRA de pixel art de ThalisAI a partir de prompts escritos, cubriendo alrededor de 70 disenos de vehiculo en multiples colores, niveles de desgaste, facciones y vistas. Los sprites se leyeron a 32×32, se revisaron visualmente y se etiquetaron a mano. Se descartaron aquellas imagenes que un control de calidad aprendido marco como cortadas por el marco o con el vehiculo tocando ambos bordes. La model card no indica numero de pasos, tasa de aprendizaje ni funcion de perdida. El adaptador se activa con la etiqueta textual `scifi vehicle` antepuesta a la descripcion; sin esa etiqueta, el comportamiento apenas difiere del modelo base.

## Capacidades

- Generacion text-to-image de sprites pixelados de 32×32 de vehiculos de ciencia ficcion: tanques flotantes, motos a reaccion, taxis voladores, lanzaderas, caminantes, cañoneras, naves de carga y camiones.
- Mejora de consistencia estilistica: contornos mas nitidos, sombreado coherente, ventanas y cabinas con marcos claros, motores con brillo.
- Control mediante una unica etiqueta (`scifi vehicle`) con fuerza ajustable de 0.5 a 1.0; a 0.5 el efecto es leve (contornos mas nitidos y algo mas de detalle), de 0.75 a 1.0 se obtiene el aspecto completo.
- Comportamiento condicional: los prompts sin la etiqueta se generan practicamente como en el modelo base, por lo que el LoRA puede permanecer cargado.
- Soporte de distintas vistas: lateral, frontal y tres cuartos estaban en el conjunto de entrenamiento; las vistas cenitales no.
- Preservacion del desgaste: los vehiculos desgastados, oxidados y remendados mantienen esas caracteristicas.
- No se documenta soporte de tool calling, agents, razonamiento, matematicas ni codigo, dado que es un adaptador de generacion de imagenes.

## Casos de uso

- Generacion de assets para videojuegos pixel art: producir sprites de vehiculos coherentes entre si para un juego de 32×32 usando el prefijo `scifi vehicle` y una descripcion de color, partes, vista y orientacion.
- Prototipado rapido de direccion artistica: generar hojas de sprites con distintos niveles de desgaste (limpio, oxidado, remendado) para evaluar la paleta y el estilo antes de contratar arte final.
- Poblado de escenarios para juegos de estrategia o gestion: crear flotas con facciones diferenciadas variando color y detalles en el prompt mientras se mantiene el aspecto de vehiculo de ciencia ficcion.
- Filtrado por orientacion en pipelines de animacion: como el conjunto cubre vistas lateral, frontal y tres cuartos, se pueden generar sprites orientados hacia la derecha o la izquierda indicando la vista y la direccion en el prompt.
- Integracion en ComfyUI: carga del LoRA mediante el nodo de LoRA de Pixel Art Nodes, montando un flujo de trabajo de generacion de sprites con el modelo base Solstice 62M y el codificador Prism 60M en configuracion Turbo de 20 pasos.
- Aumento de conjuntos de datos de pixel art con un modelo local de 62M de parametros apto para entornos sin GPU de gran capacidad, gracias a la opcion Turbo y a los ficheros bf16 del adaptador.
- Generacion mixta de assets en un mismo proceso: mantener el LoRA cargado y alternar prompts con y sin la etiqueta `scifi vehicle` para producir tanto vehiculos como otros sprites (los no activados se generan casi como el modelo base).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El modelo base tiene 62M de parametros, por lo que la huella de pesos es reducida incluso en fp32; la model card no aporta cifras de memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada. No se citan modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible como afirmacion explicita; el tamano del modelo base (62M) y la existencia de una variante Turbo de 20 pasos apuntan a que si, pero no se detalla hardware minimo.
- Opciones de despliegue: script propio `generate.py` del repositorio de Solstice 62M; nodos de ComfyUI mediante Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que el modelo Regular con T5Gemma 2B es mas lento que la configuracion por defecto (Turbo 20 pasos con Prism 60M) y que el codificador T5Gemma 2B es una descarga con control de acceso (gated).

## Comparativa con modelos similares

No disponible. La informacion proporcionada solo enlaza con otros LoRA del mismo autor para el mismo modelo base (listado de todos los LoRA para Solstice 62M) y con el paquete de LoRA de pixel art para Krea 2 Turbo; no se ofrecen datos de rendimiento ni de parametros de alternativas como para construir una comparativa numerica.

## Limitaciones y advertencias

- El efecto es un refinamiento, no un interruptor: la forma, los colores y la pose dependen del prompt. A fuerza 1.0 un diseno puede cambiar de forma (en la hoja de muestra la moto pierde las ruedas y la lanzadera de pasajeros gana alas mas anchas y un rotor superior).
- Los prompts sin la etiqueta `scifi vehicle` no se refuerzan con el estilo del conjunto; el usuario debe recordar anteponerla.
- Funciona peor en vehiculos muy largos (bombarderos, naves de carga), que pueden tocar el borde del marco, tal como ocurria en el conjunto de entrenamiento.
- Las vistas cenitales no estaban en el conjunto y no se garantiza su calidad.
- El repositorio indica tamano de 0.0 GB y lleva 0 descargas y 0 likes; el adaptador es muy reciente (publicado 2026-12-28, actualizado 2026-12-30) y no hay evidencia publica de uso en produccion.
- Existe riesgo de alucinacion visual propio de los modelos de difusion: detalles inexistentes en el prompt pueden aparecer en el sprite; no se documentan metricas en ese sentido.
- Licencia Apache 2.0, sin restricciones adicionales conocidas para uso comercial, pero conviene verificar el cumplimiento tambien en la licencia de los modelos base y codificadores que se descargan por separado.
- La model card menciona etiquetas think en el contexto de los codificadores compatibles; el adaptador en si no ejecuta razonamiento textual.
- No se indican idiomas de prompt soportados; los ejemplos estan en ingles y el codificador Prism 60M parece ser el flujo por defecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-scifi-vehicles-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- LoRA de pixel art para Krea 2 Turbo: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Licencia Apache 2.0: https://huggingface.co/ThalisAI/solstice-scifi-vehicles-lora/blob/main/LICENSE
