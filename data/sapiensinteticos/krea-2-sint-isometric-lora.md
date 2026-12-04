# Sapiensinteticos/Krea-2-Sint-Isometric-LoRA

## Resumen

Krea 2 Sint Isometric es un adaptador LoRA para el modelo de difusion texto-a-imagen Krea 2 Turbo, desarrollado por Sapiensinteticos. Su proposito es convertir Krea 2 en un generador de assets isometricos 2:1 para videojuegos: edificios, props, vehiculos, personajes y criaturas que salen de una en una, sobre fondo gris plano y listas para recortar e incorporar a un mapa. Resuelve un problema concreto del flujo de trabajo de gamedev: la generacion consistente de sprites isometricos con una orientacion controlable, algo que el modelo base a menudo ignora.

El adaptador pesa 218 MB y se distribuye en formato safetensors para diffusers y ComfyUI. Se activa mediante la palabra disparadora `sintiso`, que debe ir acompanada de una frase completa con la estructura de estilo (vista isometrica 2:1, direccion, sombreado toon con contorno oscuro y fondo gris plano); el trigger por si solo no transporta el estilo.

La relevancia actual reside en su enfoque vertical: no compite como modelo generalista, sino como herramienta especializada dentro de una pipeline de produccion de assets, con recetas reproducibles (prompt, semilla y pesos) y opciones de uso via API de pago por imagen o mediante x402 con USDC en Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Krea 2 Turbo, modelo de difusion texto-a-imagen |
| Parametros totales | no disponible (adaptador de 218 MB; los parametros del modelo base no se detallan) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors; el base se usa en su formato nativo) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | sint-fyi-model-license (license: other) |
| Formato de pesos | safetensors (`krea-2-sint-isometric_krea-1-0.safetensors`, 218 MB) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un adaptador de bajo rango que se carga sobre el modelo base Krea 2 Turbo sin modificar sus pesos originales. El entrenamiento se ha orientado a un dominio muy concreto: assets isometricos 2:1 con sombreado toon, contorno oscuro y fondo gris plano, con control explicito de la direccion de vision (bottom-right, bottom-left, top-right, top-left). La model card no detalla el numero de imagenes de entrenamiento, la composicion del dataset, el rango del adaptador ni si se emplearon tecnicas de regularizacion o captions automaticos.

La innovacion practica esta en el control de orientacion y en la consistencia del formato de salida: el modelo base tiende a ignorar la direccion solicitada, mientras que este adaptador la respeta cuando se usa la frase completa. Las recetas publicadas indican una configuracion de inferencia probada: Krea 2 Turbo, 10 pasos, sampler euler, CFG 1 y 1024x1024, con fuerza de LoRA recomendada de 0,75 (hasta 1,0 para el angulo mas estricto y el aspecto mas plano, a costa de colores mas apagados).

## Capacidades

- Generacion de assets isometricos 2:1 de un solo objeto por imagen: edificios, props, vehiculos, personajes y criaturas.
- Control de la direccion de vision mediante texto: `facing bottom-right`, `facing bottom-left`, `facing top-right`, `facing top-left`.
- Estilo toon consistente con contorno oscuro y fondo gris plano, pensado para recorte y composicion sobre mapas.
- Activacion mediante la palabra disparadora `sintiso` dentro de una frase de estilo completa.
- Integracion en ComfyUI colocando el archivo en `models/loras` y cargandolo sobre Krea 2.
- Uso como API sin GPU propia, con coste de 0,05 USD por imagen.
- Pago por llamada para agentes con cartera mediante x402 en USDC sobre Base.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento; es un modelo exclusivamente texto-a-imagen.

## Casos de uso

- Produccion de tilesets para juegos isometricos: generar cada tile (isla flotante, pozo, torre) de forma aislada sobre fondo gris, recortarlo y montarlo en el mapa; la consistencia de angulo y estilo reduce el trabajo de retoque.
- Creacion de props y decorados: sillas, puestos de mercado, cofres o vehiculos generados uno a uno con la misma vista y direccion, lo que facilita la coherencia visual del set.
- Prototipado rapido de personajes: caballeros, criaturas o NPC en vista isometrica para validar direccion artistica antes de encargar el arte final.
- Generacion de assets para vehiculos y naves: el ejemplo de la lanzadera sci-fi muestra que cubre tanto fantasia como ciencia ficcion, util para juegos con ambientaciones mixtas.
- Automatizacion en pipelines de CI/CD de contenido: llamar a la API por imagen desde un script para generar lotes de assets con prompts y semillas fijas, integrando la generacion en el flujo de build del juego.
- Uso por agentes autonomos: mediante el endpoint x402, un agente con cartera en Base puede solicitar assets bajo demanda y pagar por llamada en USDC, sin gestion de GPU ni suscripciones.
- Iteracion de direccion artistica: ajustar la fuerza del LoRA entre 0,75 y 1,0 para explorar variantes de angulo y paleta antes de fijar el estilo definitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ejecutarse sobre Krea 2 Turbo, los requisitos son los del modelo base, no los del adaptador (218 MB adicionales).
- GPU recomendadas: no disponibles en la informacion proporcionada; la model card solo menciona ejecucion en ComfyUI y via API sin GPU.
- Cabe en GPU de consumo: no confirmado; depende de los requisitos de Krea 2 Turbo, que no se detallan.
- Opciones de despliegue: ComfyUI (archivo en `models/loras`), API de Sapiensinteticos (0,05 USD por imagen) y endpoint x402 para agentes con pago en USDC sobre Base.
- Latencia y throughput: no disponibles; la configuracion probada es de 10 pasos, euler, CFG 1, 1024x1024, lo que sugiere una inferencia relativamente rapida, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Sint Isometric | LoRA sobre Krea 2 Turbo | 218 MB (adaptador) | no aplica | sint-fyi-model-license | Hugging Face, Civitai, API |
| Krea 2 Turbo (base) | Difusion texto-a-imagen | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| Alternativas LoRA isometricas | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros adaptadores isometricos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El trigger `sintiso` por si solo no transporta el estilo: es obligatorio mantener la frase completa con vista isometrica 2:1, direccion, sombreado toon y fondo gris; de lo contrario el modelo dibuja un escaparate normal e incluso escribe "sintiso" en el rotulo.
- La fuerza del LoRA por encima de 0,75 (hasta 1,0) produce colores mas apagados; hay que equilibrar rigor de angulo y fidelidad cromatica.
- Solo se documentan prompts en ingles; el comportamiento en castellano no esta verificado.
- Es un adaptador de dominio estrecho: no esta pensado para generacion generalista ni para escenas complejas con multiples objetos.
- Riesgo de alucinacion visual inherente a los modelos de difusion: detalles incoherentes, geometria imposible o texto espurio en las imagenes.
- Licencia `sint-fyi-model-license` (license: other): las condiciones exactas para uso comercial no se detallan en la informacion disponible; es imprescindible revisar `LICENSE.md` antes de usarlo en produccion.
- Depende del modelo base Krea 2 Turbo y de su disponibilidad y licencia, que no se detallan.
- El uso via API tiene coste por imagen (0,05 USD) y el pago x402 requiere cartera con USDC en Base.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Isometric-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Civitai: https://civitai.com/models/3054567
- API y precios: https://www.sapiensinteticos.com/en/api-pricing
- Endpoint x402: https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-sint-isometric
- Licencia: LICENSE.md (incluido en el repositorio de Hugging Face)
