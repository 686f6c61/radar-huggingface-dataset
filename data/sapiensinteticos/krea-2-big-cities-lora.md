# Sapiensinteticos/Krea-2-Big-Cities-LoRA

## Resumen
Krea 2 Big Cities LoRA es un adaptador de bajo rango (LoRA) para generación de texto a imagen desarrollado por Sapiensinteticos. Se monta sobre el modelo base krea/Krea-2-Turbo y su función es estilizar escenas urbanas a escala monumental: arquitectura colosal, capas de neblina, luz cálida y multitudes reducidas a grano visual. El adaptador se activa con la palabra disparadora `bgctysint` y está pensado para prompts que describan la ciudad por su tradición arquitectónica (templos de arenisca, agujas góticas, pagodas, iglesias barrocas), no por monumentos concretos.

Con 1.071 descargas y un repositorio de 0,4 GB, el LoRA incluye dos ficheros compatibles: uno de 162 MB para Z-Image Turbo (ZIT 1.0) y otro de 218 MB para Krea 2 (Krea 1.0). El autor recomienda fuerza 1.3, 10 pasos, CFG 1, muestreador euler/simple y resolución 1344 x 768 sobre Krea 2 Turbo. Es relevante ahora porque muestra un patrón de adaptadores pequeños, versionados para dos backends distintos y comercializados como API de pago por llamada, sin necesidad de GPU propia.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión text-to-image; base krea/Krea-2-Turbo y variante para Z-Image Turbo |
| Parametros totales | No disponible (ficheros de 162 MB y 218 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; ventana de texto no especificada) |
| Tipos de cuantizacion | No disponible; pesos en precisión estándar de adaptador (safetensors) |
| Idiomas soportados | No disponible (prompts en inglés en los ejemplos de la model card) |
| Licencia | sint-fyi-model-license (etiqueta `license: other`, enlace a LICENSE.md) |
| Formato de pesos | safetensors (`krea-2-big-cities_zit-1-0.safetensors`, `krea-2-big-cities_krea-1-0.safetensors`) |

## Arquitectura y entrenamiento
Se trata de un LoRA, es decir, un conjunto reducido de matrices de bajo rango que se inyectan en las capas del modelo base de difusión para redirigir su distribución de salida hacia un estilo concreto. El autor publica dos ficheros con pesos independientes: uno para la familia Z-Image Turbo y otro para Krea 2, ambos derivados del backbone krea/Krea-2-Turbo. No se especifican hiperparámetros de entrenamiento, número de pasos, tamaño del dataset ni técnica de ajuste (por ejemplo, DreamBooth o fine-tuning de difusión).

No hay información sobre datos de entrenamiento, composición del dataset ni uso de RLHF o DPO (no aplica a este tipo de adaptador). La innovación funcional es el diseño de la palabra disparadora `bgctysint`, que induce una reinterpretación de escala de la escena: los prompts describen lugares y el adaptador añade verticalidad, acumulación de neblina y una relación de tamaño entre arquitectura y figuras humanas que la model card describe como "colossal scale".

## Capacidades
- Generación de imágenes text-to-image de paisajes urbanos, arquitecturas y fondos.
- Estilización de escala monumental: edificios que se elevan hasta las nubes y multitudes reducidas a grano visual.
- Compatibilidad con dos backends: Krea 2 Turbo y Z-Image Turbo.
- Control de profundidad y neblina mediante fuerza del LoRA (recomendada 1.3; a 1.0 hay menos neblina y menos profundidad).
- Prompting guiado por tradición arquitectónica (arenisca, gótico, pagodas, barroco) en lugar de monumentos concretos.
- Integración mediante Diffusers, ComfyUI, la API de Sapiensintéticos y la plataforma AItag Connect.
- Pago por llamada en USDC sobre Base mediante el protocolo x402 para agentes con cartera.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni procesamiento de audio.

## Casos de uso
- Fondos para videojuegos y animación: el estilo colosal del LoRA permite generar escenarios de fondo con ciudades a gran escala y una relación de perspectiva verificada con la palabra `bgctysint`.
- Concept art fotorrealista: los prompts de la model card ilustran ciudades de mezquitas, templos de arenisca, palacios góticos o ciudades flotantes sobre cañones; útiles para preproducción de proyectos cinematográficos.
- Ilustración editorial y portadas: el control de luz ("morning light", "golden evening light") y el encuadre aéreo permiten crear portadas con una estética consistente sin necesidad de composición manual.
- Generación de fondos para webs y presentaciones: con la variante para Z-Image Turbo (162 MB) y 10 pasos de inferencia se obtienen imágenes de 1344 x 768 de forma rápida y en un bucle automatizable.
- Integración en pipelines de Diffusers o ComfyUI: al ser safetensors y cargarse como LoRA, puede añadirse a flujos existentes que ya usen Krea 2 Turbo o Z-Image Turbo.
- Servicios SaaS y agentes de IA: el modelo está ofrecido como API (`krea-2-big-cities`, 0,05 USD por imagen) y con pago por llamada en USDC sobre Base vía x402, por lo que puede consumirse sin GPU propia.
- Aplicaciones de publicidad y marketing: descripciones que combinan arquitectura histórica con elementos modernos (tranvías, torres de cristal, ferris) permiten generar escenarios híbridos para campañas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada. Depende del modelo base sobre el que se monte (Krea 2 Turbo o Z-Image Turbo) y de la precisión, no del tamaño del LoRA (162 MB o 218 MB).
- GPU recomendadas: no especificadas. Al ser un adaptador de difusión estándar, la elección de GPU vendrá marcada por el modelo base.
- Compatibilidad con GPU de consumo: no disponible. En principio un LoRA de este tamaño puede cargarse en cualquier sistema donde corra el modelo base; el autor no da cifras.
- Opciones de despliegue: Diffusers, ComfyUI (carpeta `models/loras`), la plataforma AItag Connect en navegador sin GPU, Civitai y la API de Sapiensintéticos.
- Latencia y throughput: los ejemplos de la model card usan 10 pasos, CFG 1, euler/simple y resolución 1344 x 768 sobre Krea 2 Turbo. No se publican tiempos de ejecución ni throughput.
- Coste de referencia del autor: 0,05 USD por imagen en AItag Connect y en la API de Sapiensintéticos.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Krea 2 Big Cities LoRA | LoRA sobre modelo de difusión | 162 MB (ZIT) / 218 MB (Krea) | No aplica | No disponible | sint-fyi-model-license | Hugging Face, Civitai, API, AItag Connect |
| Krea 2 Turbo (base) | Modelo de difusión text-to-image | No disponible | No aplica | No disponible | Licencia del autor (no disponible en el contexto) | Referenciado como modelo base |
| Z-Image Turbo (base) | Modelo de difusión text-to-image | No disponible | No aplica | No disponible | No disponible | Referenciado por compatibilidad del LoRA |

## Limitaciones y advertencias
- No hay datos sobre sesgos del modelo; el entrenamiento del autor no está documentado.
- Riesgo de alucinación visual: los prompts que nombran monumentos conocidos devuelven versiones de postal a escala real, según advierte la model card. Para el estilo colosal hay que nombrar tradiciones arquitectónicas, no edificios concretos.
- Las vistas interiores o a pie de calle reducen el efecto de escala; el LoRA funciona mejor con encuadres amplios y aéreos.
- La palabra `bgctysint` debe ir al principio del prompt; omitirla o colocar mal su posición puede reducir el efecto.
- A fuerza 1.0 el efecto existe pero con menos neblina y profundidad; la fuerza recomendada es 1.3. Los resultados fuera de ese rango no están documentados.
- Licencia `sint-fyi-model-license` con etiqueta `license: other`: hay que revisar el archivo LICENSE.md antes de un uso comercial. No se detallan restricciones de redistribución ni atribución en la información disponible.
- Al montarse sobre Krea-2-Turbo, las limitaciones, sesgos y restricciones de licencia del modelo base se aplican al adaptador, pero no se detallan en esta ficha.
- No se especifican idiomas soportados para el prompt; los ejemplos publicados están en inglés.

## Enlaces
- Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Big-Cities-LoRA
- AItag Connect (generación en navegador): https://www.aitag.app/connect/krea-2-big-cities
- Civitai: https://civitai.com/models/3053843
- API y precios de Sapiensintéticos: https://www.sapiensinteticos.com/en/api-pricing
- Endpoint x402: https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-big-cities
- Modelo base Krea-2-Turbo: https://huggingface.co/krea/Krea-2-Turbo
