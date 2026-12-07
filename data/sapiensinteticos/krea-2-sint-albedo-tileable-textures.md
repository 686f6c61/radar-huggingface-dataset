# Sapiensinteticos/Krea-2-Sint-Albedo-Tileable-Textures

## Resumen

Krea 2 Sint Albedo es un adaptador LoRA de tipo text-to-image especializado en la generacion de mapas de albedo (diffuse maps) planos, cenitales y sin iluminacion, pensados para motores de videojuegos. Lo desarrolla Sapiensinteticos, un estudio que distribuye modelos y estilos bajo su propia licencia (sint-fyi-model-license) y ofrece inferencia como servicio de pago por llamada. El adaptador se monta sobre modelos base de difusion como Krea 2 Turbo, MOSS Image, Z-Image Turbo y Qwen-Image 2.1, y transforma la salida tipica de estos modelos (imagenes "de producto" con iluminacion y perspectiva) en texturas de material reutilizables.

El problema que resuelve es concreto: los artistas tecnicos y disenadores de niveles necesitan texturas tileables y planas para materiales PBR, y los modelos generativos generalistas no las producen de forma fiable. Este LoRA impone una camara cenital, ausencia de sombreado y, sobre Krea 2, repeticion seamless sin necesidad de nodo de tiling. La palabra de activacion es `sintalbedo`, seguida del material y sus variaciones.

El repositorio pesa 0,7 GB e incluye cuatro ficheros safetensors entre 138 y 218 MB, uno por cada modelo base soportado. La ficha se centra en el adaptador; los datos de arquitectura y entrenamiento del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion text-to-image |
| Parametros totales | no disponible (ficheros de 138-218 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto, sin ventana declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | sint-fyi-model-license (license: other) |
| Formato de pesos | safetensors |
| Modelo base | krea/Krea-2-Turbo (relacion: adapter) |
| Modelos base alternativos | MOSS Image 1.0/1.1, Z-Image Turbo, Qwen-Image 2.1 |
| Palabra de activacion | sintalbedo |
| Resolucion recomendada | cuadrada, ejemplos a 2048x2048 |
| Fuerza recomendada | 1.0 (0.8-1.2 en Krea 2; 1.0 fijo en MOSS 1.1) |
| Libreria | diffusers |
| Tamano del repo | 0.7 GB |
| Descargas | 225 |

## Arquitectura y entrenamiento

El adaptador es un LoRA que se inyecta sobre un modelo de difusion base. La model card no detalla la arquitectura interna del modelo base ni el proceso de entrenamiento: no se indica el numero de pasos, el dataset utilizado, la resolucion de entrenamiento ni si hubo tecnicas de RLHF o DPO (poco habituales en difusion). Tampoco se especifica el rango del LoRA ni que capas se adaptan.

La innovacion funcional descrita es el comportamiento que induce el adaptador: fuerza una vista cenital plana, elimina la iluminacion horneada y, sobre Krea 2, produce texturas que repiten sin costuras sin nodo de tiling. Sobre MOSS 1.1 el autor advierte que bajar la fuerza no recupera profundidad y solo reordena el patron. Los ejemplos de la model card usan configuraciones de pocos pasos (9-10) con CFG 1 y sampler euler, coherentes con modelos base de tipo turbo/destilado, aunque un ejemplo concreto usa 30 pasos y CFG 3.

## Capacidades

- Generacion de mapas de albedo planos y cenitales a partir de descripciones de material en texto.
- Produccion de texturas tileables (seamless) sobre Krea 2 sin nodo de tiling adicional.
- Control de materiales organicos e inorganicos: roca volcanica, adoquin con musgo, cristal alienigena, hierba estilizada, paneles metalicos sci-fi, arcilla agrietada, parquet en espinapez.
- Estilos diferenciados: realista (basalto, arcilla) y estilizado hand-painted (hierba fantasia).
- Compatibilidad con cuatro modelos base distintos mediante ficheros separados.
- Generacion a resolucion cuadrada alta (2048x2048 en los ejemplos).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de imagen, no de lenguaje.
- Capacidades multilingues: no disponibles; el prompt de ejemplo esta en ingles.

## Casos de uso

- Produccion de materiales PBR para videojuegos: generar el mapa de albedo de un material (piedra, metal, tierra) y combinarlo con mapas de normales y rugosidad generados aparte, acelerando el bloqueo de materiales en el pipeline de arte.
- Blockout de niveles: crear rapidamente texturas provisionales tileables para superficies de un nivel antes de que el arte final este listo, manteniendo coherencia visual entre zonas.
- Prototipado de entornos en motores como Unity o Unreal: sustituir texturas de placeholder por albedos generados y ajustar la paleta cambiando solo el prompt.
- Generacion de variantes de un mismo material: fijar la semilla y modificar la descripcion (color del musgo, tipo de piedra) para obtener familias coherentes de texturas.
- Arte estilizado para juegos indie: el ejemplo de hierba hand-painted demuestra la capacidad de producir albedos con estetica pintada a mano para proyectos con direccion artistica estilizada.
- Automatizacion via API sin GPU: integrar la generacion en una herramienta interna o pipeline CI que llame al endpoint de Sapiensinteticos a 0,05 USD por imagen, sin infraestructura propia.
- Agentes con pago por llamada: el endpoint x402 permite que agentes con cartera paguen en USDC sobre Base, util para flujos automatizados de generacion de assets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa entre 138 y 218 MB en disco; el requisito real de VRAM lo marca el modelo base.
- No se dispone de cifras de VRAM del modelo base en la informacion proporcionada; los modelos de difusion de este tipo suelen requerir GPU dedicada, pero no se confirma.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Despliegue local: ComfyUI (copiar el fichero a `models/loras` y cargarlo sobre el modelo base), o via diffusers por ser la libreria declarada.
- Despliegue sin GPU: API de Sapiensinteticos, 0,05 USD por imagen, o endpoint x402 con pago en USDC sobre Base.
- Generacion online sin instalacion: pagina de Civitai.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelos base | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Sint Albedo | LoRA de texturas albedo tileables | Krea 2, MOSS, Z-Image Turbo, Qwen-Image 2.1 | Cuadrada, hasta 2048x2048 en ejemplos | sint-fyi-model-license | HF, Civitai, API |
| Otros LoRA de texturas tileables | LoRA de texturas | Variable | no disponible | variable | no disponible |
| Modelos base (Krea 2 Turbo, MOSS Image) | Difusion text-to-image generalista | no aplica | no disponible | segun modelo base | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de alternativas concretas en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo funciona correctamente con encuadre cuadrado; los marcos anchos rompen la repeticion de la textura.
- La fuerza optima depende del modelo base: en MOSS 1.1 debe fijarse a 1.0, ya que valores menores reordenan el patron sin recuperar profundidad.
- En Krea 2, bajar la fuerza a 0.8 puede inclinar la camara y romper la vista cenital.
- El adaptador esta entrenado para albedo sin iluminacion; no genera mapas de normales, rugosidad ni oclusion, que deben producirse por separado.
- Riesgo de alucinacion visual: el modelo puede introducir detalles incoherentes o romper la coherencia del material en prompts ambiguos.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; los ejemplos estan en ingles y se desconoce el comportamiento con prompts en castellano.
- Licencia sint-fyi-model-license: es una licencia propia distinta de las abiertas habituales; deben revisarse los terminos del fichero LICENSE.md antes de uso comercial.
- El uso via API tiene coste por imagen y depende de un servicio externo.
- No hay garantia de mantenimiento ni de compatibilidad futura con versiones nuevas de los modelos base.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Albedo-Tileable-Textures
- Pagina de Civitai: https://civitai.com/models/3049124
- API de Sapiensinteticos (precios): https://www.sapiensinteticos.com/en/api-pricing
- Endpoint x402: https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-sint-albedo
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
