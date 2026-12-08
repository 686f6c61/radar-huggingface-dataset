# Sapiensinteticos/Krea-2-Sint-Isometric-LoRA

## Resumen

Krea 2 Sint Isometric es un adaptador LoRA para el modelo de difusion de texto a imagen Krea 2 Turbo, desarrollado por Sapiensinteticos. Su proposito es convertir a Krea 2 en un generador especializado de assets isometricos 2:1 para videojuegos: edificios, props, vehiculos, personajes y criaturas que salen de una en una, sobre fondo gris plano, listos para recortar e incorporar a un mapa de juego. Resuelve un problema concreto del flujo de trabajo de gamedev: la generacion consistente de sprites isometricos con una orientacion controlable, algo que el modelo base a menudo ignora.

El adaptador pesa 218 MB en formato safetensors y se aplica sobre Krea 2 Turbo con la palabra de activacion `sintiso`. Ademas de la vista isometrica 2:1, permite elegir la direccion a la que mira el asset mediante frases como `facing bottom-right` o `facing bottom-left`, y fuerza un estilo toon con contorno oscuro y fondo gris plano. Esta pensado para integrarse en ComfyUI o consumirse como API sin GPU propia.

Su relevancia actual radica en la especializacion: frente a modelos de imagen generalistas, este LoRA reduce el trabajo de postprocesado y aumenta la consistencia entre assets de un mismo juego. La licencia es propietaria (`sint-fyi-model-license`), lo que condiciona su uso comercial y conviene revisar antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Krea 2 Turbo |
| Parametros totales | no disponible (adaptador de 218 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; resolucion de entrenamiento 1024x1024) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | sint-fyi-model-license (propietaria, ver LICENSE.md) |
| Formato de pesos | safetensors (`krea-2-sint-isometric_krea-1-0.safetensors`) |
| Modelo base | krea/Krea-2-Turbo |
| Palabra de activacion | `sintiso` |
| Fuerza recomendada | 0.75 (hasta 1.0 para angulo mas estricto) |
| Tamano del repo | 0.2 GB |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un adaptador de bajo rango que se carga sobre el modelo base Krea 2 Turbo sin modificar sus pesos originales. El archivo tiene 218 MB y se distribuye en safetensors, compatible con la libreria diffusers y con ComfyUI (se coloca en `models/loras` y se carga sobre Krea 2). No se especifica en la informacion disponible el rango del adaptador, el numero de pasos de entrenamiento ni la composicion del dataset utilizado.

El entrenamiento esta orientado a un estilo muy concreto: vista isometrica 2:1, sombreado toon con contorno oscuro, fondo gris plano y control de orientacion en cuatro direcciones (bottom-right, bottom-left, top-right, top-left). La model card indica que el modelo fue probado con Krea 2 Turbo a 10 pasos, sampler euler, CFG 1 y resolucion 1024x1024, y advierte que la palabra de activacion aislada no basta: hay que mantener la frase completa (`sintiso, isometric 2:1 game asset of ..., facing ..., toon shading with a dark outline, plain gray background`), porque un prompt como `sintiso, a cozy bakery` genera un escaparate normal y escribe "sintiso" en el cartel.

## Capacidades

- Generacion de texto a imagen especializada en assets isometricos 2:1 para videojuegos.
- Produccion de un unico asset por imagen (edificios, props, vehiculos, personajes, criaturas).
- Control de orientacion del asset en cuatro direcciones mediante lenguaje natural.
- Estilo toon consistente con contorno oscuro y fondo gris plano, listo para recorte.
- Compatible con ComfyUI y con la libreria diffusers.
- Consumo como API sin GPU propia a traves de Sapiens Sinteticos (0,05 USD por imagen), con pago por llamada en USDC sobre Base mediante x402 para agentes.
- No se documentan capacidades de tool calling, agentes, vision ni audio; es un modelo puramente generativo de imagen.

## Casos de uso

- Produccion de tilesets para juegos isometricos: generar cada tile (islas flotantes, pozos, torres) de forma individual sobre fondo gris y recortarlo para montar el mapa, gracias a la vista 2:1 consistente.
- Creacion de props y decorados: farolas, puestos de mercado, cajas y mobiliario con la orientacion deseada, reduciendo el trabajo manual de rotacion y ajuste.
- Diseno de personajes y criaturas para prototipos: caballeros, criaturas y NPC con estilo toon uniforme, utiles en fases de preproduccion y pitching.
- Vehiculos para juegos de gestion o estrategia: camiones, lanzaderas y naves con la direccion de avance controlada mediante `facing`.
- Iteracion rapida en pipelines de arte: integrado en ComfyUI, permite generar variantes cambiando solo el sujeto del prompt y manteniendo semilla y pesos para conservar el estilo.
- Generacion automatizada via API para herramientas internas o agentes: a 0,05 USD por imagen y sin necesidad de GPU, encaja en flujos que crean assets bajo demanda o en lote.
- Prototipado de mapas completos: combinar varios assets generados con el mismo estilo para validar la direccion artistica antes de encargar arte final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 218 MB; los requisitos reales vienen determinados por el modelo base Krea 2 Turbo, cuyas especificaciones no se detallan en la informacion disponible.
- VRAM estimada para inferencia: no disponible (depende de Krea 2 Turbo y de la cuantizacion empleada).
- GPU recomendadas: no disponible; la model card solo confirma pruebas a 1024x1024, 10 pasos, sampler euler y CFG 1.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: ComfyUI (carpeta `models/loras`), libreria diffusers, y API gestionada de Sapiens Sinteticos sin GPU propia.
- Latencia y throughput: no disponibles; el precio de la API es de 0,05 USD por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Sint Isometric | LoRA sobre Krea 2 Turbo | adaptador 218 MB | 1024x1024 | sint-fyi-model-license | Hugging Face, Civitai, API |
| Krea 2 Turbo (base) | Modelo de difusion texto a imagen | no disponible | no disponible | no disponible | Hugging Face |
| LoRAs isometricos genericos para otros modelos de difusion | Adaptadores LoRA | variable | variable | variable | Civitai y otros repositorios |

La informacion disponible no permite comparar metricas de rendimiento con alternativas concretas; la ventaja diferencial de este adaptador es el control de orientacion y la consistencia del estilo isometrico toon.

## Limitaciones y advertencias

- La palabra de activacion sola no funciona: es necesario mantener la frase completa del prompt o el modelo genera una imagen normal y puede escribir "sintiso" en el resultado.
- A fuerza 1.0 el angulo es mas estricto pero los colores se apagan; el valor recomendado es 0.75.
- Genera un unico asset por imagen, no escenas completas ni composiciones multiples.
- El fondo gris plano es parte del estilo; no esta pensado para fondos complejos.
- Licencia propietaria (`sint-fyi-model-license`): es imprescindible revisar LICENSE.md antes de cualquier uso comercial.
- No se documentan sesgos, tasas de alucinacion ni cobertura idiomatica; los ejemplos estan en ingles.
- Depende del modelo base Krea 2 Turbo, cuyas limitaciones y licencia se heredan.
- El uso via API tiene coste por imagen y depende de un servicio externo.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Isometric-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Pagina en Civitai: https://civitai.com/models/3054567
- API y precios: https://www.sapiensinteticos.com/en/api-pricing
- Endpoint x402: https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-sint-isometric
