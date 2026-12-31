# Rupert-Griffin12/Naidan-Layered-Scene-Control

## Resumen

Naidan-Layered-Scene-Control (Scene Depth / Layered Scene Control) es un LoRA de control de composición y profundidad para modelos de difusión de texto a imagen, publicado por Rupert-Griffin12. Su objetivo es que el prompt permita describir la escena por capas reales de profundidad: un objeto en primer plano que obstruye parcialmente el encuadre (una taza, un marco de puerta, una barandilla, una hoja de helecho), un sujeto en plano medio y figuras pequeñas en el fondo.

El LoRA se distribuye en dos variantes compatibles con checkpoints concretos: Krea 2 (234,7 MB, archivo `layeredscenecontrol_krea2--v3486691.safetensors`) y MOSS Image (148,7 MB, archivo `layeredscenecontrol_moss--v3510297.safetensors`). Ambas se activan con la misma palabra de activación, `layeredscenecontrol`, seguida de un punto y cinco líneas estructuradas (cámara, primer plano, plano medio, fondo y oclusión).

Es relevante porque ataca un problema clásico de los modelos de texto a imagen: la falta de profundidad y de relación de oclusión entre elementos. Según las notas de publicación, se entrenó con 120 escenas cotidianas, distancias focales equivalentes de 28 a 70 mm y ángulos mayoritariamente diagonales, con el primer plano entre 0,3 y 1,7 m, el plano medio entre 2,5 y 6,5 m y el fondo entre 9 y 23 m. El repositorio ocupa 0,4 GB y el modelo acumula 27 descargas y 1 me gusta en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos de difusión de texto a imagen (variantes para Krea 2 y MOSS Image) |
| Parametros totales | No disponible (pesos del LoRA: 234,7 MB en la variante Krea 2 y 148,7 MB en la variante MOSS Image) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica a un LoRA de difusión; la ventana depende del modelo base) |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors; los checkpoints de prueba se citan en bf16) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MITNC-1.0 (etiquetada como `other` en Hugging Face, con nombre de licencia `mitnc-1.0`) |
| Formato de pesos | Safetensors (single file, compatible con ComfyUI) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de rango bajo destinado a inyectarse sobre modelos base de difusión de texto a imagen. Se publican dos adaptadores: uno para Krea 2 (checkpoint de prueba `darkbeast5C_K2T_bf16`) y otro para MOSS Image (checkpoint de prueba `pornmasterMoss_mix_v2_bf16`). Ambos comparten palabra de activación, `layeredscenecontrol`, y un esquema de prompt de cinco líneas: cámara, primer plano, plano medio, fondo y oclusión.

El entrenamiento se describe sobre 120 escenas cotidianas con distancias focales equivalentes de 28 a 70 mm, ángulos mayoritariamente diagonales y tres rangos de distancia definidos: primer plano de 0,3 a 1,7 m, plano medio de 2,5 a 6,5 m y fondo de 9 a 23 m. La guía indica que el primer plano debe contener solo objetos y que se debe respetar la relación primer plano < plano medio < fondo. No se detallan en la información disponible el número de tokens, el proceso de anotación de las escenas ni si hubo etapas de ajuste por preferencias humanas.

Configuraciones de ejemplo registradas por el autor: para Krea 2, LoRA a 1,0, 8 pasos, CFG 1, sampler Euler con scheduler simple; para MOSS Image, LoRA a 1,0, 35 pasos, CFG 3, sampler `er_sde` con scheduler simple. Las imágenes de muestra publicadas enlazan a Civitai, y las etiquetas `krea2` y `moss-image` indican los modelos base previstos.

## Capacidades

- Control de profundidad y oclusión por capas en generación de texto a imagen: define qué elemento tapa qué y a qué distancia del plano de cámara.
- Prompt estructurado de cinco líneas para cámara, primer plano, plano medio, fondo y oclusión, con distancias expresadas en metros.
- Control de encuadre a través de la línea de cámara (distancia focal equivalente en milímetros, altura de ojos y orientación diagonal).
- Generación con múltiples sujetos y elementos de diferente escala en una misma imagen (objeto de atrezzo cercano, sujeto protagonista y figuras de fondo).
- Compatible con ComfyUI y con otros LoRA apilados: algunas muestras del autor combinan este adaptador con otros LoRA.
- Uso bilingüe en los prompts: el autor proporciona instrucciones y ejemplos tanto en chino como en inglés.
- No soporta, según la información disponible, visión, tool calling, generación de texto conversacional ni razonamiento numérico; es un adaptador para un modelo de difusión.

## Casos de uso

- Reinado de personajes en escenas con atrezzo en primer plano: usar la línea `Foreground` para fijar una taza, un marco de puerta o una barandilla que ocupe una esquina concreta del encuadre y la línea `Occlusion` para indicar qué parte tapa; útil en libros de personajes donde se quiere coherencia espacial entre planos.
- Ilustración editorial con profundidad realista: escribir la distancia de cada plano en metros (por ejemplo, 0,6 m, 4 m y 14 m) para obtener una imagen con proporciones de escala creíbles, algo que un prompt descriptivo plano no suele controlar.
- Storyboard y previsualización fotográfica: la línea de cámara permite especificar una distancia focal equivalente de 28 a 70 mm y un ángulo diagonal, lo que encaja en flujos de previsualización de planos de rodaje.
- Fondos de productos y escenas de estilo de vida: colocar un objeto cercano que parcialmente tape el encuadre y situar el producto en plano medio a una distancia homogénea entre generaciones.
- Escenas con varias figuras a distinta escala: sujetos pequeños caminando en el fondo mientras el protagonista permanece en plano medio, con la oclusión definida explícitamente, útil para composiciones de escena abierta.
- Exploración de composición en un pipeline de ComfyUI: el LoRA se apila con otros adaptadores y se integra en grafos que generan lotes de imágenes con variaciones de cámara y distancia, manteniendo el esquema de prompt.
- Documentación y demos técnicos de control de difusión: la palabra de activación con punto y las cinco líneas forman un formato reproducible que se puede versionar y automatizar en plantillas de prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El LoRA en sí no añade requisitos propios sustanciales: pesa 234,7 MB en la variante Krea 2 y 148,7 MB en la variante MOSS Image, y se carga junto al checkpoint base.
- La VRAM necesaria depende por completo del modelo base (Krea 2 o MOSS Image) y no se especifica en la ficha del adaptador; no disponible.
- Los checkpoints de referencia se citan en bf16 (`darkbeast5C_K2T_bf16`, `pornmasterMoss_mix_v2_bf16`), lo que en la práctica implica que la inferencia local requiere una GPU con memoria comparable a la del modelo base en bf16; no disponible el dato exacto.
- Despliegue: el adaptador está pensado para ComfyUI, y el campo de librería es `diffusion-single-file`; no se indican compatibilidades con vLLM, TGI u otros servidores (no aplicables a difusión).
- Latencia y throughput: no disponibles. Como referencia, los ajustes de prueba del autor usan 8 pasos para Krea 2 y 35 pasos para MOSS Image, lo que sugiere una latencia menor en la variante Krea 2 con esos parámetros concretos.
- No se confirma que el adaptador funcione en GPU de consumo sin cuantización; no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto/prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Layered-Scene-Control (este) | LoRA de control de profundidad por capas | Krea 2 / MOSS Image | Prompt de cinco líneas (cámara, primer plano, plano medio, fondo, oclusión) | MITNC-1.0 | Hugging Face y Civitai |
| LoRA de control genéricos de composición | LoRA | Diversos modelos de difusión | Prompt libre | No disponible | No disponible |
| Herramientas de ControlNet/Depth | Adaptadores de control por mapa de profundidad | SD/SDXL y similares | Requieren mapa de profundidad | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas; no disponible.

## Limitaciones y advertencias

- Al ser un LoRA, su comportamiento depende fuertemente del checkpoint base: el autor solo valida dos modelos concretos (Krea 2 y MOSS Image) con checkpoints específicos; en otros modelos el efecto puede no reproducirse.
- El formato de prompt es rígido: exige la palabra de activación `layeredscenecontrol` seguida de punto y cinco líneas; desviarse del esquema puede degradar el control de profundidad.
- La guía pide restringir el primer plano a objetos y mantener explícita la jerarquía primero < medio < fondo; no se indica qué ocurre si se incumple, pero probablemente produce oclusiones inconsistentes.
- Las muestras publicadas enlazan a contenido de Civitai con checkpoints de terceros; no conviene interpretar la calidad de las muestras como resultado neutral del adaptador.
- Riesgo de alucinación propio de la difusión: puede añadir elementos en primer plano no solicitados o fusionar capas; no hay datos cuantitativos publicados.
- Licencia MITNC-1.0 etiquetada como `other` en Hugging Face: las condiciones no se han verificado en esta ficha para uso comercial; consulte el enlace de licencia antes de distribuir en producción.
- Idiomas admitidos declarados: chino e inglés. No hay confirmación de soporte para prompts en castellano.
- No hay resultados de benchmarks, métricas de calidad ni comparativas objetivas publicadas.
- El repositorio tiene muy poca tracción (27 descargas, 1 me gusta) y pocas horas de antigüedad; no se ha contrastado su estabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Layered-Scene-Control
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Layered-Scene-Control/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Layered-Scene-Control/blob/main/SHA256SUMS.txt
- Variante Krea 2 (safetensors): https://huggingface.co/Rupert-Griffin12/Naidan-Layered-Scene-Control/resolve/main/layeredscenecontrol_krea2--v3486691.safetensors
- Variante MOSS Image (safetensors): https://huggingface.co/Rupert-Griffin12/Naidan-Layered-Scene-Control/resolve/main/layeredscenecontrol_moss--v3510297.safetensors
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Series de control (portfolio): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/control
- Profundidad y oclusión (portfolio): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/control/control-depth
- Versión Krea 2 (portfolio): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3486691
- Versión MOSS Image (portfolio): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3510297
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3063063
- Modelo en Civitai: https://civitai.com/models/3063063
- Muestras en Civitai (MOSS): https://civitai.com/images/151709203 y https://civitai.com/images/151709260
- Muestras en Civitai (Krea 2): https://civitai.com/images/150035514, https://civitai.com/images/150035523 y https://civitai.com/images/150035526
