# Sapiensinteticos/Krea-2-Sint-Isometric-LoRA

## Resumen

Krea-2-Sint-Isometric-LoRA es un adaptador LoRA de generacion de texto a imagen desarrollado por Sapiensinteticos sobre el modelo base krea/Krea-2-Turbo. Su proposito es especializar el modelo en la generacion de assets de videojuego en vista isometrica 2:1, el angulo estandar que utilizan los juegos de tipo tile para representar edificios, props, vehiculos, personajes y criaturas sobre un fondo gris plano, listos para recortar e integrar en un mapa.

El adaptador introduce un control explicito de orientacion mediante las indicaciones "facing bottom-right", "facing bottom-left", "facing top-right" y "facing top-left", un comportamiento que Krea 2 sin adaptar suele ignorar. La palabra de activacion es `sintiso` y debe acompanarse de una frase completa con descriptores de estilo (toon shading, contorno oscuro, fondo gris plano) para que el estilo se aplique de forma consistente.

El repositorio pesa 0,2 GB y contiene un fichero safetensors de 218 MB para la version Krea 1.0 del adaptador. Con 649 descargas y 3 likes en el momento de la ficha, es un adaptador de nicho orientado a gamedev, con una licencia especifica (sint-fyi-model-license) y varias vias de uso gestionado, incluida una API de pago por imagen y acceso via x402 con pagos en USDC sobre Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre modelo base de difusion krea/Krea-2-Turbo |
| Parametros totales | no disponible (el repositorio ocupa 0,2 GB; fichero safetensors de 218 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt se documenta en ingles) |
| Licencia | sint-fyi-model-license (licencia personalizada, en LICENSE.md) |
| Formato de pesos | safetensors (diffusers / LoRA) |

## Arquitectura y entrenamiento

Se trata de un LoRA de difusion, no de un modelo transformer de lenguaje. El adaptador se aplica como capa adicional sobre krea/Krea-2-Turbo (relacion base_model_relation: adapter) y enruta el espacio latente del modelo base hacia un estilo y una perspectiva concretos: vista isometrica 2:1, sombreado toon, contorno oscuro y fondo gris plano. No se han publicado en la informacion disponible detalles sobre el conjunto de imagenes de entrenamiento, el numero de pasos de entrenamiento, el rango del LoRA, la composicion del dataset ni si hubo tecnicas de ajuste como DPO o RLHF aplicadas a este adaptador.

La configuracion de inferencia documentada por el autor es de 10 pasos, sampler euler, CFG 1 y resolucion 1024x1024, y una fuerza recomendada de 0,75 (hasta 1,0 para el angulo mas estricto y el aspecto mas plano, a costa de colores mas apagados). El autor advierte de que la palabra de activacion por si sola no transmite el estilo y que es necesario mantener la frase completa con los descriptores de vista, orientacion, sombreado y fondo.

## Capacidades

- Generacion de texto a imagen de assets de videojuego en vista isometrica 2:1, con un unico objeto o personaje por imagen.
- Control de orientacion del asset mediante las indicaciones "facing bottom-right", "facing bottom-left", "facing top-right" y "facing top-left".
- Estilo toon shading con contorno oscuro y fondo gris plano, pensado para recorte e integracion en mapas de tile.
- Palabra de activacion `sintiso`; requiere una frase de prompt completa para aplicar el estilo de forma fiable.
- Generacion de edificios, props, vehiculos, personajes y criaturas.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling, agentes ni vision; es un generador de imagenes exclusivamente.
- Soporte multilingue de prompts: no disponible (los ejemplos documentados estan en ingles).

## Casos de uso

- Prototipado rapido de assets para juegos isometricos: generar un edificio, prop o personaje con la frase `sintiso, isometric 2:1 game asset of ..., facing ..., toon shading with a dark outline, plain gray background` y recortar el resultado sobre el fondo gris plano para colocarlo en el mapa.
- Produccion de tiles y decorados en 2D: crear torres, tiendas, vehiculos o naves como piezas individuales y reutilizarlas en diferentes mapas y biomas.
- Generacion de variantes de orientacion: obtener la misma construccion o personaje en cuatro direcciones (bottom-right, bottom-left, top-right, top-left) para juegos con rotacion o vistas alternativas.
- Iteracion conceptual en fases de diseno: explorar rapidamente el aspecto de un personaje (caballero, mago) o de un vehiculo (camion de bomberos, lanzadera) antes de pasar al arte final.
- Automatizacion de pipelines de gamedev: integrar el adaptador en ComfyUI (copiar el safetensors a `models/loras` y cargarlo sobre Krea 2) o consumirlo como API para generar lotes de assets bajo demanda.
- Uso en navegador o sin GPU local: generar a traves de AItag Connect o la pagina de Civitai, o mediante la API de Sapiens Sinteticos a 0,05 USD por imagen, con la palabra de activacion aplicada automaticamente en el caso de la API.
- Flujos de pago por llamada para agentes: invocar el endpoint x402 (`POST https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-sint-isometric`) con pago en USDC sobre Base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible especificamente para este LoRA; al aplicarse sobre Krea-2-Turbo, los requisitos de memoria son los del modelo base (no se documentan en la informacion proporcionada).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: ComfyUI (copiar el fichero `krea-2-sint-isometric_krea-1-0.safetensors` a `models/loras` y cargarlo sobre Krea 2); acceso en navegador via AItag Connect (sin GPU); Civitai; API de Sapiens Sinteticos (sin GPU); endpoint x402 para agentes; libreria diffusers (tag `diffusers`).
- Latencia y throughput estimados: no disponible en la informacion proporcionada; el coste gestionado es de 0,05 USD por imagen en las vias de pago.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Sint-Isometric-LoRA | LoRA sobre Krea-2-Turbo (repo 0,2 GB; 218 MB de safetensors) | no aplica (texto-a-imagen) | Sin benchmarks publicados | sint-fyi-model-license | Hugging Face, ComfyUI, Civitai, AItag Connect, API Sapiens Sinteticos, x402 |
| krea/Krea-2-Turbo (modelo base) | no disponible | no aplica (texto-a-imagen) | Sin datos en la informacion disponible | no disponible en la informacion | Hugging Face |
| Otros LoRA de vista isometrica | no disponible | no aplica (texto-a-imagen) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La palabra de activacion aislada (`sintiso, a cozy bakery`) no aplica el estilo: el autor advierte de que el modelo dibuja una fachada normal y llega a escribir "sintiso" en el rotulo; es necesario mantener la frase completa con los descriptores de vista, orientacion, sombreado y fondo.
- La orientacion solicitada no esta garantizada al 100 por ciento; a fuerza 1,0 se obtiene el angulo mas estricto pero los colores se vuelven mas apagados.
- Una imagen genera un unico asset; no es un modelo para escenas complejas ni para composiciones con multiples objetos.
- No se documenta soporte multilingue de prompts; los ejemplos del autor estan en ingles.
- La licencia sint-fyi-model-license es personalizada y se publica en LICENSE.md; antes de usarlo comercialmente hay que revisar sus terminos, que no se detallan en la informacion proporcionada.
- No hay datos de sesgos, tasas de alucinacion ni de benchmarks de calidad; no se puede comparar su rendimiento cuantitativamente con otras alternativas.
- El adaptador depende de la disponibilidad y del comportamiento de krea/Krea-2-Turbo; los cambios en el modelo base pueden afectar al resultado.
- Las cuantizaciones no estan documentadas, por lo que no hay garantia de funcionamiento en entornos de cuantizacion fuera de los flujos indicados (ComfyUI con Krea 2, diffusers, API gestionada).

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Isometric-LoRA
- AItag Connect (demo en navegador): https://www.aitag.app/connect/krea-2-sint-isometric
- Civitai: https://civitai.com/models/3054567
- Pagina de precios de la API de Sapiens Sinteticos: https://www.sapiensinteticos.com/en/api-pricing
- Endpoint x402: https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-sint-isometric
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Licencia: https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Isometric-LoRA/blob/main/LICENSE.md
