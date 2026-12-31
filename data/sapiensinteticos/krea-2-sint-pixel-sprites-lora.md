# Sapiensinteticos/Krea-2-Sint-Pixel-Sprites-LoRA

## Resumen

Krea-2-Sint-Pixel-Sprites-LoRA es un adaptador LoRA de generacion de texto a imagen desarrollado por Sapiensinteticos sobre el modelo base Krea 2 Turbo (krea/Krea-2-Turbo). Su proposito es generar arte de pixel art coherente con una rejilla de 8 px, de modo que los sprites, iconos de objetos, props, tiles y mapas top-down salgan ya alineados a la rejilla en lugar de ser pinturas que imitan pixel art.

El adaptador se activa con la palabra clave `sintpixel` y se ha medido con renders cuadrados de 1024x1024: al reducir la salida 8x con interpolacion nearest neighbor se obtiene un sprite real de 128x128. En personajes e iconos, menos de 1 de cada 100 pixeles cambian en esa reduccion; en mapas la proporcion de pixeles discrepantes es mayor.

Es relevante porque automatiza la produccion de assets retro de estilo 16 bits (sprites de personajes, objetos, iconos de interfaz y mapas de mundo) con una sola inferencia de 10 pasos y CFG 1, lo que reduce el coste por asset y elimina el retrabajo manual de reescalado y limpieza de la rejilla. El repositorio pesa 0,2 GB y contiene un unico fichero safetensors de 218 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion Krea 2 Turbo; el adaptador se aplica sobre la libreria diffusers |
| Parametros totales | no disponible (el fichero de pesos ocupa 218 MB; no se publica el numero de parametros del adaptador) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; la ventana de tokens de texto depende del codificador del modelo base) |
| Tipos de cuantizacion | no disponible (se distribuye un unico safetensors; no se publican variantes cuantizadas del adaptador) |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | sint-fyi-model-license (campo license: other, con license_link a LICENSE.md) |
| Formato de pesos | safetensors (krea-2-sint-pixel-sprites_krea-1-0.safetensors, 218 MB) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un adaptador de bajo rango que se carga sobre Krea 2 Turbo mediante `diffusers` (o en ComfyUI colocando el fichero en `models/loras` y aplicandolo sobre Krea 2). El modelo base es krea/Krea-2-Turbo y la relacion declarada es `adapter`. El adaptador induce una rejilla de pixel de 8 px sobre la salida del modelo base, de forma que a 1024x1024 cada celda de 8x8 px corresponde a un pixel logico del sprite final.

No se han publicado en la informacion disponible datos sobre el dataset de entrenamiento, el numero de imagenes, el numero de pasos ni si se aplicaron tecnicas de regularizacion o ajuste adicional. La configuracion de inferencia recomendada por el autor es: palabra clave `sintpixel`, fuerza 1.0, 10 pasos, sampler euler, CFG 1 y resolucion 1024x1024 cuadrada, que es donde se midio la rejilla de 8 px.

## Capacidades

- Generacion de sprites de personajes en pixel art 16 bits, con control de pose, orientacion (mirando a izquierda o derecha) y cuerpo completo.
- Generacion de iconos de objetos e interfaz (pociones, cofres, props) centrados sobre fondo plano.
- Generacion de tiles y mapas top-down de estilo RPG retro, con caminos, edificios, arboles y agua.
- Coherencia de rejilla verificada: al reducir 8x con nearest neighbor se obtiene un sprite real de 128x128.
- Paleta de colores controlable mediante prompt ("blue team colors", "flat sage green background").
- Fondos planos especificables en el prompt, utiles para recorte posterior.
- No es un modelo de lenguaje: no hay tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No se documentan capacidades multilingues, de audio, vision de entrada ni modo de razonamiento.

## Casos de uso

- Produccion rapida de sprites para prototipos de videojuego: generar un personaje con `sintpixel, pixel art game sprite of..., full body, facing right, flat background` en 10 pasos, reducir 8x con nearest neighbor y obtener un PNG de 128x128 listo para importar en el motor.
- Creacion de hojas de assets para juegos indie: iterar variantes del mismo sujeto cambiando colores, pose y orientacion con la misma semilla, manteniendo la rejilla de 8 px y el estilo 16 bits homogeneo.
- Iconografia de interfaz y objetos consumibles: generar pociones, cofres y props centrados sobre fondo plano, lo que simplifica el recorte automatico y el empaquetado en atlas.
- Mapas de mundo top-down para RPG: producir mapas de aldea con caminos, casas, arboles y estanque como punto de partida para retoque manual o como tilemap de bloqueo de movimiento, teniendo en cuenta que en mapas quedan algunos pixeles discrepantes al reducir.
- Generacion de assets bajo demanda en herramientas de autor: integrar el LoRA en ComfyUI como nodo dentro de un flujo que genere lote de sprites y aplique el reescalado nearest neighbor de forma automatica.
- API sin GPU para pipelines de terceros: el modelo se ofrece como API `krea-2-sint-pixel` a 0,05 USD por imagen, con la palabra clave aplicada automaticamente, y existe un endpoint x402 para agentes con monedero que pagan por llamada en USDC sobre Base.
- Pruebas en navegador sin instalar nada: mediante AItag Connect o la pagina de Civitai, util para evaluar el estilo antes de montar infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de calidad publicado por el autor es la fidelidad a la rejilla: al reducir el render de 1024 a 128 px con nearest neighbor, menos de 1 de cada 100 pixeles cambian en personajes e iconos, mientras que en mapas el numero de pixeles discrepantes es mayor.

## Requisitos de hardware

- El adaptador en si ocupa 218 MB en safetensors; el requisito real de VRAM lo marca el modelo base Krea 2 Turbo, que no se detalla en la informacion disponible.
- Se recomienda GPU con soporte de difusion en precision reducida; no se publican cifras de VRAM minimas ni recomendadas para el modelo base.
- No se dispone de datos sobre si cabe en GPU de consumo ni en que modelos concretos.
- Opciones de despliegue confirmadas: `diffusers`, ComfyUI (copiando el fichero a `models/loras` y aplicandolo sobre Krea 2), API gestionada de Sapiensinteticos y las interfaces web AItag Connect y Civitai.
- Configuracion de inferencia de referencia: 10 pasos, sampler euler, CFG 1, 1024x1024. No se publican latencias ni throughput medidos.
- Alternativa sin GPU: la generacion en navegador y la API a 0,05 USD por imagen evitan la necesidad de hardware propio.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Krea-2-Sint-Pixel-Sprites-LoRA | LoRA sobre Krea 2 Turbo | no disponible (fichero de 218 MB) | 1024x1024 cuadrado (rejilla de 8 px) | Sin benchmarks; <1% de pixeles discrepantes al reducir 8x en personajes e iconos | sint-fyi-model-license | Hugging Face, ComfyUI, API de pago, AItag Connect, Civitai |
| krea/Krea-2-Turbo (modelo base) | Modelo de difusion text-to-image | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros LoRA de pixel art para difusion | LoRA | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos publicados de modelos alternativos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de calidad o de fidelidad a rejilla frente a otras opciones.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al ser un LoRA de estilo entrenado con prompts en ingles puede estar sesgado hacia el vocabulario y las convenciones visuales de prompts en ese idioma.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede producir detalles anatomicos o de objetos inconsistentes; el autor indica explicitamente que en mapas quedan pixeles discrepantes al reducir 8x.
- La rejilla de 8 px solo esta medida en renders cuadrados de 1024x1024; otras resoluciones o relaciones de aspecto no estan validadas.
- La fidelidad de rejilla se mide tras reducir con nearest neighbor 8x; no se garantiza que la salida a 1024 sea pixel-perfect sin ese paso de reescalado.
- Los prompts de ejemplo usan la palabra clave `sintpixel`; se desconoce el comportamiento sin ella o con fuerzas distintas de 1.0.
- Restricciones de licencia: la licencia es sint-fyi-model-license (declarada como `other` con enlace a LICENSE.md). No se detallan en la informacion disponible los terminos de uso comercial, por lo que deben revisarse en el fichero LICENSE.md antes de usar los assets en produccion.
- Uso comercial de pago mediante API a 0,05 USD por imagen y pago por llamada en USDC sobre Base (x402); los terminos exactos del servicio no se detallan.
- No es un modelo de lenguaje ni de razonamiento: no debe usarse para tareas de texto, codigo o agentes.
- No se documentan limitaciones de idioma porque no hay datos de idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Pixel-Sprites-LoRA
- Prueba en navegador con AItag Connect: https://www.aitag.app/connect/krea-2-sint-pixel?utm_source=huggingface&utm_medium=card&utm_campaign=krea-2-sint-pixel
- Pagina en Civitai: https://civitai.com/models/3050706
- Precios de la API de Sapiensinteticos: https://www.sapiensinteticos.com/en/api-pricing
- Endpoint x402: https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-sint-pixel
- Modelo base: krea/Krea-2-Turbo (referenciado en la model card; no se proporciona URL completa)
