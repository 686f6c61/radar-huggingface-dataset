# Sapiensinteticos/Krea-2-Sint-Pixel-Sprites-LoRA

## Resumen

Krea 2 Sint Pixel Sprites LoRA es un adaptador LoRA de tipo text-to-image desarrollado por Sapiensinteticos que se acopla al modelo base krea/Krea-2-Turbo para la generación de sprites, iconos de objetos, props y mapas cenitales en estética de pixel art retro de 16 bits. El adaptador fija la generación de imágenes sobre una rejilla de píxeles de 8 px, de modo que la salida es directamente pixel art y no una ilustración que imita ese estilo.

La relevancia técnica reside en esa restricción de rejilla: al reducir una renderización de 1024x1024 por un factor de 8 con interpolación de vecino más cercano, se obtiene un sprite real de 128x128 píxeles y, según la model card, en personajes e ítems menos de 1 de cada 100 píxeles cambian durante la reducción. El adaptador ocupa 218 MB (repositorio de 0,2 GB) y se distribuye como archivo safetensors para diffusers y ComfyUI, lo que lo hace ligero y desplegable sobre el modelo base sin infraestructura adicional más allá de la que necesita Krea 2 Turbo.

Su uso previsto es la generación de assets para videojuegos con un único token disparador (`sintpixel`). Se probó sobre Krea 2 Turbo con 10 pasos, sampler euler, CFG 1 y resolución cuadrada de 1024x1024, con fuerza del LoRA de 1.0. La licencia es propietaria (`sint-fyi-model-license`), con acceso también mediante API de pago por imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base de difusión krea/Krea-2-Turbo; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (archivo de pesos de 218 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; resolución de entrenamiento y prueba de 1024x1024) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; cuantizaciones del modelo base no disponibles) |
| Idiomas soportados | No disponible (prompts en inglés en los ejemplos de la model card) |
| Licencia | sint-fyi-model-license (licencia propietaria, etiquetada como "other") |
| Formato de pesos | safetensors (`krea-2-sint-pixel-sprites_krea-1-0.safetensors`, 218 MB) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo: se carga sobre Krea 2 Turbo (relación `adapter` respecto al base `krea/Krea-2-Turbo`) y se aplica con fuerza 1.0. La model card no documenta la arquitectura interna del modelo base, el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste con RLHF o DPO. Tampoco se especifican el rango del LoRA ni los hiperparámetros de entrenamiento.

La innovación técnica que sí se documenta es la cuantización de la salida a una rejilla de píxeles fija de 8 px en renderizaciones cuadradas de 1024x1024, medida en esa configuración. La decodificación recomendada del LoRA es por reducción 8x con vecino más cercano, lo que da sprites de 128x128. La model card indica que en personajes e ítems la tasa de píxeles alterados es inferior al 1 por ciento, mientras que en mapas cenitales aparecen algunos píxeles sueltos. El token disparador es `sintpixel` y las recetas de ejemplo usan 10 pasos, sampler euler, CFG 1, semillas 101 y 202.

## Capacidades

- Generación de sprites de personaje (por ejemplo, caballero con casco con penacho, espada y escudo) en pose, dirección y paleta especificadas por prompt.
- Generación de iconos de ítems (poción de salud en frasco de vidrio) centrados sobre fondo plano.
- Generación de props y objetos de escenario (cofre de madera con herrajes de hierro y cerradura dorada) en vista tres cuartos.
- Generación de mapas cenitales de tipo overworld RPG (aldea con caminos de tierra, casas de tejado rojo, árboles y estanque).
- Control de paleta mediante descripción textual ("blue team colors", "flat sage green background").
- Fondo plano de color sólido, útil para extracción posterior del sprite.
- Estética retro de 16 bits con rejilla de píxeles de 8 px, orientada a producción de assets.
- Soporte de tool calling, agentes y razonamiento multi-paso: no aplica (modelo de imagen).
- Capacidades multilingües: no disponibles; los ejemplos de la model card están en inglés.
- No se documentan capacidades de visión, audio ni modos de pensamiento.

## Casos de uso

- Producción de sprites para prototipos de videojuego: un desarrollador genera un sprite de 1024x1024 con `sintpixel` y lo reduce 8x con vecino más cercano para obtener un asset de 128x128 alineado a la rejilla, reduciendo el tiempo de iteración artística en fases de preproducción.
- Generación de hojas de ítems para inventarios de RPG: con prompts como `pixel art game item icon` y fondo plano se obtienen iconos consistentes en paleta y escala, directamente recortables sobre fondo transparente.
- Creación de mapas cenitales para juegos de rol retro: la variante de `top-down game map` produce escenarios de overworld con caminos, edificios y vegetación, útiles como bocetos de nivel o fondos de mapa.
- Generación de props y elementos de escenario: cofres, barriles o mobiliario en vista tres cuartos con rejilla coherente, para poblar tilesets.
- Herramientas de autoría para artistas independientes: el LoRA se integra en ComfyUI colocando el archivo en `models/loras` y cargándolo sobre Krea 2, permitiendo iterar semillas y prompts sin infraestructura de servidor.
- Integración en pipelines de generación de assets por API: el modelo está expuesto como `krea-2-sint-pixel` en la API de Sapiens Sintéticos a 0,05 USD por imagen, con el token disparador aplicado automáticamente, lo que permite automatizar la producción de variaciones de un asset.
- Uso por parte de agentes con pago por llamada: el endpoint x402 (`POST https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-sint-pixel`) permite que agentes con monedero paguen en USDC sobre Base por cada generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta una métrica de fidelidad a la rejilla: tras reducir 8x con vecino más cercano, menos de 1 de cada 100 píxeles cambian en personajes e ítems, y en mapas cenitales quedan algunos píxeles sueltos. No hay comparativas cuantitativas con otros LoRA de pixel art.

## Requisitos de hardware

- El adaptador pesa 218 MB en safetensors; los requisitos de VRAM vienen determinados por el modelo base Krea 2 Turbo, cuyas especificaciones no están disponibles en la información proporcionada.
- No se dispone de datos de VRAM estimada ni de GPU recomendadas (A100, H100, RTX 4090 u otras) para el modelo base.
- Compatibilidad con GPU de consumo: no disponible, al depender del modelo base.
- Opciones de despliegue documentadas: ComfyUI (archivo en `models/loras`), la librería diffusers, la API de Sapiens Sintéticos y el servicio AItag Connect en navegador sin GPU.
- Latencia y throughput: no disponibles. Como referencia de coste, la API cobra 0,05 USD por imagen y AItag Connect 0,05 USD por imagen.
- Configuración de inferencia probada: 10 pasos, euler, CFG 1, 1024x1024, fuerza LoRA 1.0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Sint Pixel Sprites LoRA | LoRA sobre Krea 2 Turbo | no disponible (218 MB) | 1024x1024, rejilla de 8 px | sint-fyi-model-license | Hugging Face, ComfyUI, API, AItag Connect, Civitai |
| krea/Krea-2-Turbo (base) | Modelo de difusion text-to-image | no disponible | no disponible | no disponible | Hugging Face |
| Otros LoRA de pixel art | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (LoRA de pixel art para sprites) en el material proporcionado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluación de sesgos.
- Riesgo de alucinación: no aplica en el sentido textual, pero sí existe riesgo de artefactos visuales; en mapas cenitales la model card advierte de píxeles sueltos tras la reducción 8x.
- La rejilla de 8 px se midió en resolución cuadrada de 1024x1024; no hay garantía de alineación en otras resoluciones o relaciones de aspecto.
- El LoRA está entrenado y probado sobre Krea 2 Turbo con 10 pasos, euler, CFG 1 y fuerza 1.0; otros valores no están verificados.
- Idiomas: no hay datos de soporte multilingüe; los ejemplos y el token disparador están en inglés.
- Licencia propietaria `sint-fyi-model-license`: las restricciones concretas de uso comercial deben consultarse en el archivo LICENSE.md del repositorio; no se detallan en la información disponible.
- Dependencia obligatoria del modelo base krea/Krea-2-Turbo, cuyas condiciones de licencia y requisitos de hardware no se especifican aquí.
- El uso mediante API tiene coste por imagen (0,05 USD) y requiere cuenta o monedero con USDC sobre Base para el endpoint x402.
- Repositorio con solo 2 likes y 1139 descargas en el momento de la consulta: ecosistema de usuario reducido y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Pixel-Sprites-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- AItag Connect (demo en navegador): https://www.aitag.app/connect/krea-2-sint-pixel
- Civitai: https://civitai.com/models/3050706
- API de Sapiens Sintéticos (precios): https://www.sapiensinteticos.com/en/api-pricing
- Endpoint x402: https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-sint-pixel
- Licencia: LICENSE.md en el repositorio de Hugging Face
