# Sapiensinteticos/Krea-2-Sint-Albedo-Tileable-Textures

## Resumen

Krea 2 Sint Albedo Tileable Textures es un adaptador LoRA de generacion de imagenes desarrollado por Sapiensinteticos, pensado para convertir modelos base de difusion (Krea 2 Turbo, MOSS Image y Z-Image Turbo) en un generador de mapas de albedo planos, cenitales y sin iluminacion para videojuegos. El adaptador se activa con la palabra clave `sintalbedo` y devuelve texturas difusas listas para usar en un motor, en lugar de renders con perspectiva o iluminacion de producto.

El modelo base declarado es `krea/Krea-2-Turbo`, con relacion de adaptador, y el repositorio incluye cuatro ficheros safetensors compatibles con tres motores distintos: Z-Image Turbo (162 MB), MOSS Image 1.0 y 1.1 (138 MB cada uno) y Krea 2 (218 MB). El repositorio ocupa 0,7 GB y acumula 2763 descargas desde su creacion el 28 de noviembre de 2026.

Su relevancia practica esta en el flujo de trabajo de arte tecnico: en Krea 2 los materiales organicos generados tilean sin necesidad de un nodo de tiling y solo con encuadre cuadrado, lo que elimina pasos de postprocesado en la produccion de assets. La licencia es propia (`sint-fyi-model-license`), no estandar, y el autor ofrece inferencia en navegador y API de pago a 0,05 USD por imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion text-to-image; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (tamanos de fichero: 138 MB, 162 MB y 218 MB segun version) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuye en safetensors de precision nativa |
| Idiomas soportados | No disponibles (prompts en ingles en todos los ejemplos de la model card) |
| Licencia | `sint-fyi-model-license` (licencia propia, etiquetada como "other") |
| Formato de pesos | safetensors (compatible con diffusers y ComfyUI) |

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas de atencion del modelo base. Se publican cuatro variantes del adaptador: `krea-2-sint-albedo-tileable-textures_zit-1-0.safetensors` (162 MB, para Z-Image Turbo, version ZIT 1.0), `_moss-1-1.safetensors` y `_moss-1-0.safetensors` (138 MB cada una, para MOSS Image) y `_krea-1-0.safetensors` (218 MB, para Krea 2). La existencia de pesos separados por motor indica que el adaptador se entreno o ajusto contra las capas de cada arquitectura base.

La model card describe el comportamiento mas que el procedimiento de entrenamiento: el adaptador fuerza encuadre cenital, plano y sin luz, y promueve el tileado de materiales organicos en Krea 2. Las fuerzas recomendadas son 1,0 en todos los motores; en Krea 2, 0,8 conserva mas profundidad pero permite que la camara se incline, y 1,2 aplana con mas agresividad a escala menor. En MOSS 1.1 se desaconseja bajar de 1,0 porque reordena el patron sin recuperar profundidad. Solo funcionan con encuadre cuadrado: los formatos anchos rompen la repeticion. Las recetas publicadas usan 9 o 10 pasos, CFG 1, sampler euler y semilla 101 a 2048x2048. No se detalla el numero de imagenes de entrenamiento, la composicion del dataset ni el metodo de ajuste.

## Capacidades

- Generacion de mapas de albedo plano (unlit, cenital) a partir de una descripcion de material, activable con `sintalbedo`.
- Texturas tileables para materiales organicos en Krea 2 sin nodo de tiling, con la restriccion de usar resolucion cuadrada.
- Compatibilidad con cuatro combinaciones base/version: Z-Image Turbo (ZIT 1.0), MOSS Image 1.0 y 1.1, y Krea 2 1.0.
- Materiales cubiertos en las recetas publicadas: lava enfriada, adoquin con musgo, suelo de cristal alienigena, hierba estilizada pintada a mano y suelo metalico de ciencia ficcion.
- Integracion con ComfyUI (carpeta `models/loras`) y con la libreria diffusers.
- Ejecucion remota sin GPU mediante AItag Connect, la pagina de Civitai y la API de Sapiens Sinteticos.
- No se documentan capacidades de vision, audio, tool calling, agentes, razonamiento ni pensamiento por pasos.

## Casos de uso

- Arte conceptual de materials para equipos de videojuegos: generar variantes de una misma superficie (lava, musgo, metal) con prompt, semilla 101 y CFG 1 a 2048x2048, de modo que el equipo de arte disponga de candidatos albedo antes de modelar y texturizar.
- Bibliotecas de materiales tiling para entornos 3D: en Krea 2 los materiales organicos repiten sin nodo dedicado, lo que permite poblar rapidamente suelos y paredes de niveles en un motor con tiles repetibles.
- Prototipado de direccion artistica: producir sets coherentes de estilo (por ejemplo, "hand-painted stylized grass for a fantasy game") para validar paleta y detalle antes de invertir en texturizado manual.
- Integracion en ComfyUI como nodo de un pipeline automatizado: se guarda el fichero de 218 MB en `models/loras`, se carga sobre Krea 2 y se encadena a reescalado y empaquetado de assets.
- Generacion sin infraestructura propia: uso de AItag Connect o de la API de Sapiens Sinteticos a 0,05 USD por imagen, util para estudios pequenos o freelancers sin GPU.
- Automatizacion por agentes con pago por llamada: el endpoint x402 en USDC sobre Base permite que un agente solicite texturas bajo demanda dentro de un flujo de generacion de assets.
- Generacion de suelos y superficies para juegos indie con encuadre cenital: la flatitud impuesta por el LoRA evita la perspectiva de render que obliga a recortar y reproyectar la imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente recetas cualitativas (9-10 pasos, CFG 1, sampler euler, semilla 101, 2048x2048) e imagenes de ejemplo, sin metricas cuantitativas de calidad, FID, CLIP score ni comparaciones numericas con otros adaptadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Depende del modelo base, de la resolucion y de los pasos; las recetas se ejecutan a 2048x2048, lo que exige mas memoria que una generacion a 1024x1024.
- Peso del adaptador: entre 138 MB y 218 MB, despreciable frente al modelo base; el cuello de botella es el modelo de difusion sobre el que se aplica.
- GPU recomendadas: no disponible en la documentacion. El autor ofrece ejecucion en navegador y por API precisamente para evitar requisitos de GPU al usuario final.
- Opcion de API: `krea-2-sint-albedo` en Sapiens Sinteticos a 0,05 USD por imagen, y endpoint x402 en `POST https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-sint-albedo`.
- Despliegue: ComfyUI (carpeta `models/loras`) sobre Z-Image Turbo, MOSS Image o Krea 2; la etiqueta indica compatibilidad con la libreria diffusers. No se mencionan vLLM, llama.cpp, Ollama ni TGI, logicamente ajenos a un pipeline text-to-image.
- Latencia y throughput: no disponibles; la unica referencia temporal es el numero de pasos de difusion (9 o 10).

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamano del adaptador | Tileado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Krea 2 Sint Albedo (este) | LoRA text-to-image | Krea 2 Turbo, MOSS Image 1.0/1.1, Z-Image Turbo | 138-218 MB por variante | Si, en Krea 2 para materiales organicos, solo cuadrado | `sint-fyi-model-license` (propia) | Hugging Face, ComfyUI, Civitai, API de pago |
| Modelo base Krea 2 Turbo | Difusion text-to-image completo | No aplica | No disponible | No disponible en la informacion | No disponible en la informacion | Base declarada del adaptador |
| MOSS Image 1.0 / 1.1 | Difusion text-to-image completo | No aplica | No disponible | No disponible en la informacion | No disponible en la informacion | Motor compatible segun los ficheros del repo |
| Z-Image Turbo (ZIT 1.0) | Difusion text-to-image completo | No aplica | No disponible | No disponible en la informacion | No disponible en la informacion | Motor compatible segun los ficheros del repo |

No se dispone de datos de rendimiento ni de especificaciones completas (parametros, contexto, cuantizaciones) de los modelos base, por lo que la comparativa se limita a la relacion adaptador-base y a la disponibilidad. No se identifican en la informacion otros LoRA de albedo tileable con los que comparar numericamente.

## Limitaciones y advertencias

- Licencia propia `sint-fyi-model-license`: no es una licencia estandar de codigo abierto y sus terminos de uso comercial deben revisarse en el fichero LICENSE.md del repositorio. No se puede asumir uso comercial libre.
- Solo encuadre cuadrado: los formatos anchos rompen la repeticion de la textura, segun advierte la model card.
- Sensibilidad a la fuerza del LoRA: en Krea 2, por debajo de 1,0 la camara puede inclinarse y perder el plano cenital; en MOSS 1.1, bajar de 1,0 degrada el patron sin aportar profundidad.
- El tileado sin nodo dedicado solo esta documentado en Krea 2 y para materiales organicos; no hay garantia equivalente en los demas motores.
- Prompts en ingles: todos los ejemplos usan descripciones en ingles y no se declaran idiomas soportados.
- Riesgo de deriva hacia renders iluminados o tomas de producto: el propio diseno del LoRA busca corregir ese comportamiento del modelo base, lo que indica que sin fuerza adecuada el resultado puede degradar.
- No hay metricas de calidad, evaluaciones humanas ni estudios de sesgo publicados; el repositorio tiene 2 likes y 2763 descargas, indicador de adopcion temprana.
- Uso de servicios de pago: las vias sin GPU (AItag Connect, API de Sapiens Sinteticos, x402) tienen coste por imagen (0,05 USD) y requieren cuenta o monedero con USDC sobre Base.
- Algunos enlaces de la model card apuntan a dominios alternativos (`civitai.red` frente a `civitai.com`), lo que conviene verificar antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Albedo-Tileable-Textures
- AItag Connect (inferencia en navegador): https://www.aitag.app/connect/krea-2-sint-albedo
- Civitai (recetas con prompt, semilla y pesos): https://civitai.com/models/3049124
- Sapiens Sinteticos API y precios: https://www.sapiensinteticos.com/en/api-pricing
- Endpoint x402: `POST https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-sint-albedo`
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
