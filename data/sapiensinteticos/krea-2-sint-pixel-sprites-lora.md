# Sapiensinteticos/Krea-2-Sint-Pixel-Sprites-LoRA

## Resumen

Krea-2-Sint-Pixel-Sprites-LoRA es un adaptador LoRA para el modelo de difusion de imagenes Krea 2 Turbo, desarrollado por Sapiensinteticos. Su proposito es forzar la salida del modelo base a una rejilla de pixeles fija de 8 px, de modo que los resultados sean pixel art autentico y no una ilustracion con estetica retro. Esta orientado a la generacion de sprites, objetos, props, tiles y mapas cenitales para videojuegos de estilo 16 bits.

El adaptador se distribuye como un unico archivo safetensors de 218 MB (repositorio de 0,2 GB) y se integra en pipelines de `diffusers` o en ComfyUI sobre Krea 2 Turbo. La model card indica que, al reducir el render de 1024x1024 por un factor de 8 con interpolacion nearest neighbor, se obtiene un sprite real de 128x128, y que en personajes y objetos menos de 1 de cada 100 pixeles cambia en ese proceso de reduccion.

Su relevancia practica esta en el flujo de trabajo: no requiere postprocesado de pixelado ni herramientas externas de reduccion de paleta, y ofrece una API de pago por uso (0,05 USD por imagen) ademas del uso local. La licencia es propietaria (`sint-fyi-model-license`), lo que condiciona su adopcion en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion Krea 2 Turbo |
| Parametros totales | no disponible (adaptador de 218 MB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (text-to-image; no hay contexto de tokens documentado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | sint-fyi-model-license (propietaria, `license: other`) |
| Formato de pesos | safetensors (`krea-2-sint-pixel-sprites_krea-1-0.safetensors`) |
| Palabra de activacion | `sintpixel` |
| Modelo base | krea/Krea-2-Turbo |
| Resolucion de entrenamiento | 1024x1024, rejilla de 8 px |
| Fuerza recomendada | 1.0 |
| Muestreo probado | 10 pasos, sampler euler, CFG 1 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA convencional aplicado sobre Krea 2 Turbo, un modelo de difusion texto-a-imagen. No se documenta en la informacion disponible ni el numero de pasos de entrenamiento, ni el dataset utilizado, ni si hubo tecnicas de alineacion como RLHF o DPO. La innovacion declarada por el autor no esta en la arquitectura del adaptador, sino en el efecto sobre la salida: el LoRA impone una rejilla de pixeles de 8 px sobre el render de 1024x1024, de forma que cada celda de la rejilla corresponde a un pixel logico del sprite final.

La model card cuantifica la fidelidad de esa rejilla: al reducir el render 8x con nearest neighbor, en personajes y objetos menos del 1 % de los pixeles cambia, mientras que en mapas cenitales, al ser escenas mas densas, se conservan algunos pixeles sueltos ("strays"). El entrenamiento y las pruebas se hicieron con Krea 2 Turbo a 10 pasos, sampler euler y CFG 1, en formato cuadrado de 1024x1024, que es donde se midio la rejilla.

## Capacidades

- Generacion de sprites de personajes en pixel art con rejilla de 8 px, incluida indicacion de pose, orientacion y colores de equipo.
- Generacion de iconos de objetos e inventario (pociones, cofres, props) sobre fondo plano.
- Generacion de tiles y mapas cenitales de estilo RPG 16 bits (pueblos, caminos, casas, arboles, estanques).
- Control de orientacion del sprite (izquierda/derecha) y de vista (frontal, tres cuartos, cenital) mediante prompt.
- Fondo plano controlable por prompt (por ejemplo, "flat sage green background"), util para recorte posterior.
- Reduccion directa a 128x128 con nearest neighbor sin perdida apreciable en personajes y objetos.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento; es un modelo exclusivamente texto-a-imagen.
- Capacidades multilingues: no disponibles; los ejemplos de la model card estan en ingles.

## Casos de uso

- Produccion de sprites para prototipos de videojuego: generar un set de personajes (caballero, slime, NPC) con la misma rejilla y fondo plano permite integrarlos en un motor 2D tras reducir a 128x128, sin retoques manuales en la mayoria de los pixeles.
- Creacion de hojas de assets para game jams: con 10 pasos por imagen y CFG 1, el coste por asset es bajo, lo que encaja en plazos cortos donde se necesita volumen de iconos y props coherentes.
- Diseno de mapas cenitales para RPG: el adaptador genera overworlds con caminos, edificios y vegetacion en estilo 16 bits, utiles como base de nivel o como referencia de arte para el equipo de diseno.
- Generacion de iconos de inventario: pociones, cofres y objetos con vista controlada y fondo plano se pueden producir en lote y recortar de forma automatizada para una UI de juego.
- Iteracion de direccion artistica: al fijar la rejilla de pixeles, el equipo puede comparar variantes de color, pose y orientacion manteniendo la coherencia tecnica del pixel art, algo que un modelo generico no garantiza.
- Integracion via API en pipelines de contenido: la API de Sapiensinteticos a 0,05 USD por imagen, con pago por llamada en USDC mediante x402, permite generar assets bajo demanda desde herramientas internas o agentes sin disponer de GPU.
- Uso en ComfyUI dentro de un flujo de postprocesado: cargar el LoRA sobre Krea 2, generar a 1024x1024 y encadenar un nodo de reduccion nearest neighbor a 128x128 para producir el asset final de forma reproducible con semilla fija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una metrica cualitativa de fidelidad de rejilla: en personajes y objetos, menos de 1 de cada 100 pixeles cambia al reducir el render 8x con nearest neighbor; en mapas se conservan algunos pixeles sueltos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Krea 2 Turbo, no del adaptador, que solo anade 218 MB.
- El adaptador en si ocupa 218 MB en disco y se carga junto con el modelo base en memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada; al operar a 1024x1024 sobre un modelo de difusion, se requiere una GPU con VRAM suficiente para el modelo base completo.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: `diffusers`, ComfyUI (carpeta `models/loras`), API gestionada de Sapiensinteticos y endpoint x402 para agentes.
- Latencia y throughput: no disponibles; la configuracion probada es de 10 pasos con sampler euler y CFG 1, lo que reduce el coste frente a configuraciones de mas pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Sint-Pixel-Sprites-LoRA | LoRA text-to-image | Krea 2 Turbo | Pixel art con rejilla de 8 px para assets de juego | sint-fyi-model-license (propietaria) | Hugging Face, Civitai, API de pago |
| Krea 2 Turbo (modelo base) | Modelo de difusion completo | no aplica | Generacion de imagenes generalista | no disponible en esta ficha | Hugging Face |
| Alternativas de LoRA de pixel art para otros modelos base | LoRA text-to-image | Distintos modelos de difusion | Pixel art y sprites | variable segun autor | Hugging Face, Civitai |

No se dispone de datos de benchmarks ni de especificaciones comparables de alternativas concretas en la informacion proporcionada, por lo que la comparativa se limita a categoria, base y licencia.

## Limitaciones y advertencias

- Licencia propietaria `sint-fyi-model-license`: es necesario revisar `LICENSE.md` antes de cualquier uso comercial; no es una licencia open source.
- El adaptador depende del modelo base Krea 2 Turbo; no funciona de forma autonoma y hereda las limitaciones de este.
- La rejilla de 8 px se midio en formato cuadrado de 1024x1024; otros tamanos o relaciones de aspecto pueden romper la alineacion de pixeles.
- En mapas cenitales se conservan pixeles sueltos tras la reduccion, por lo que requieren revision manual; en personajes y objetos el autor reporta menos del 1 % de pixeles alterados, no cero.
- La fuerza recomendada es 1.0; valores distintos no estan documentados y pueden degradar la rejilla.
- No hay informacion sobre sesgos del modelo, riesgo de alucinacion visual, idiomas soportados ni comportamiento con prompts fuera del dominio de pixel art.
- El uso via API tiene coste por imagen (0,05 USD) y el pago con agentes se realiza en USDC sobre Base mediante x402, lo que introduce dependencia de un proveedor externo.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar el despliegue en produccion.
- El modelo esta orientado exclusivamente a generacion de imagenes; no ofrece texto, codigo, razonamiento ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Pixel-Sprites-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Pagina en Civitai: https://civitai.com/models/3050706
- API y precios: https://www.sapiensinteticos.com/en/api-pricing
- Endpoint x402: https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-sint-pixel
