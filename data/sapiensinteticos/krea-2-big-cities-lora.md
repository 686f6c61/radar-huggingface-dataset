# Sapiensinteticos/Krea-2-Big-Cities-LoRA

## Resumen

Krea-2-Big-Cities-LoRA es un adaptador LoRA de tipo text-to-image desarrollado por Sapiensinteticos, diseñado para generar escenarios urbanos de escala colosal sobre el modelo base Krea-2-Turbo. Su función es muy concreta: convertir descripciones de ciudades en vistas panorámicas con arquitectura de proporciones gigantescas, donde los edificios se elevan por encima de las nubes y las multitudes se reducen a grano fino. El adaptador se activa mediante la palabra disparadora `bgctysint`, que debe colocarse al inicio del prompt.

El modelo resuelve un problema de nicho en generación de fondos e ilustración de escenarios: la tendencia de los modelos base a producir ciudades a escala realista cuando se les pide arquitectura monumental. Este LoRA fuerza la sensación de vértigo y profundidad atmosférica mediante un entrenamiento específico sobre imágenes de ciudades colosales. Está disponible en dos versiones: una para Krea 2 (218 MB) y otra compatible con Z-Image Turbo (162 MB).

Con 208 descargas y 2 likes en Hugging Face, se trata de un adaptador reciente (creado en noviembre de 2026) orientado a artistas digitales, generadores de fondos para ilustración y fantasía, y flujos de trabajo de ComfyUI. Su licencia es la sint-fyi-model-license, que no es de código abierto estándar y requiere revisión para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión Krea-2-Turbo |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantización | no disponible (pesos safetensors en fp16/bf16 presumiblemente, no confirmado) |
| Idiomas soportados | no disponible (el prompt se interpreta en inglés según los ejemplos) |
| Licencia | sint-fyi-model-license (licencia personalizada, ver LICENSE.md) |
| Formato de pesos | safetensors (dos archivos: `krea-2-big-cities_krea-1-0.safetensors` de 218 MB y `krea-2-big-cities_zit-1-0.safetensors` de 162 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre el modelo de difusión Krea-2-Turbo, un modelo text-to-image de la familia Krea 2. La información disponible no detalla la arquitectura interna del modelo base (probablemente un transformer de difusión, pero no se confirma en la documentación proporcionada). El LoRA se entrena para modificar el comportamiento del modelo base en un dominio muy específico: la generación de ciudades colosales con arquitectura que se eleva por encima de las nubes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a modelos de difusión, pero no se confirma). La model card indica que el adaptador funciona mejor con una fuerza de 1.3 (a 1.0 funciona con menos neblina y profundidad), y recomienda describir el lugar por su tradición arquitectónica (templos de arenisca, agujas góticas, pagodas, iglesias barrocas) en lugar de nombrar monumentos famosos, que el modelo tiende a reproducir como postales a escala real. También sugiere añadir una frase final de escala ("Colossal scale: the architecture towers into the clouds and the people below are tiny") para reforzar el efecto.

## Capacidades

- Generación de imágenes text-to-image de ciudades y paisajes urbanos con escala colosal.
- Aplicación de estilo mediante la palabra disparadora `bgctysint` al inicio del prompt.
- Compatibilidad con dos modelos base: Krea 2 (versión 1.0) y Z-Image Turbo (versión ZIT 1.0).
- Generación de escenarios arquitectónicos por tradición (templos, cúpulas, minaretes, rascacielos de vidrio, pirámides escalonadas, etc.).
- Control de la hora del día, el clima y el punto de vista de la cámara mediante lenguaje natural.
- Capacidad de mezclar arquitectura histórica con elementos modernos (tranvías, ferris, torres de oficinas) en la misma escena.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de imagen, no de texto).
- No se documentan capacidades multilingües; los ejemplos de prompt están en inglés.

## Casos de uso

- **Generación de fondos para ilustración y fantasía**: el LoRA produce escenarios urbanos de escala sobrehumana ideales como fondo para portadas de libros, juegos de rol o concept art, donde la arquitectura gigantesca aporta sensación de asombro y profundidad.
- **Creación de entornos para videojuegos y mundos abiertos**: los artistas pueden generar vistas panorámicas de ciudades colosales para usar como referencia o como textura de fondo en motores gráficos, aprovechando la capacidad del modelo para mezclar estilos arquitectónicos y elementos modernos.
- **Diseño de escenarios para cine y animación**: la capacidad de describir la hora, el clima y el punto de vista permite generar planos de establishing shot con arquitectura monumental, útiles en previsualización y storyboards.
- **Generación de arte conceptual para arquitectura fantástica**: arquitectos y diseñadores pueden explorar ideas de ciudades verticales o megastructuras inspiradas en tradiciones históricas, con resultados que exageran la escala para fines creativos.
- **Producción de contenido para redes sociales y marketing**: la API de Sapiens Sintéticos permite generar imágenes por 0,05 USD por imagen sin necesidad de GPU local, lo que facilita la creación de fondos llamativos para campañas o publicaciones.
- **Flujos de trabajo en ComfyUI**: el adaptador se integra en pipelines de ComfyUI colocando el archivo en `models/loras` y cargándolo sobre Krea 2 o Z-Image Turbo, lo que permite combinarlo con otros nodos de posprocesado, upscaling o control de composición.
- **Exploración creativa con seeds y recetas**: la model card incluye recetas con seeds concretos (por ejemplo, seed 101, 9 pasos, CFG 1, euler, 1344x768) que permiten reproducir resultados y modificar el sujeto manteniendo el estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la documentación. Al ser un LoRA sobre un modelo de difusión, los requisitos dependen del modelo base (Krea-2-Turbo o Z-Image Turbo), no del adaptador en sí. El tamaño del LoRA es de 162-218 MB, por lo que el peso adicional en VRAM es mínimo.
- **GPU recomendadas**: no especificadas. Para modelos de difusión de tamaño similar, se suelen requerir GPUs con al menos 8-12 GB de VRAM para resolución 1344x768, pero este dato no se confirma para Krea-2-Turbo.
- **¿Cabe en GPU consumer?**: no disponible. Depende del modelo base; el LoRA en sí no añade una carga significativa.
- **Opciones de despliegue**: ComfyUI (recomendado en la model card), API de Sapiens Sintéticos (sin GPU local, 0,05 USD por imagen), y presumiblemente diffusers (la librería está etiquetada), aunque no se detalla el procedimiento.
- **Latencia y throughput**: no disponibles. La model card menciona 10 pasos con CFG 1 y sampler euler/simple para Krea 2 Turbo, lo que sugiere una inferencia relativamente rápida, pero no se aportan cifras de latencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un LoRA especializado en un dominio muy concreto (ciudades colosales) sobre un modelo base específico (Krea-2-Turbo), por lo que las alternativas serían otros LoRA de escenarios urbanos o de escala monumental, pero no se han identificado en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Big-Cities-LoRA | no disponible (LoRA) | no aplica | no disponible | sint-fyi-model-license | Hugging Face, Civitai, API |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Licencia restrictiva**: la licencia sint-fyi-model-license es personalizada y no es de código abierto estándar. Es imprescindible revisar el archivo LICENSE.md antes de cualquier uso comercial.
- **Sesgo de escala**: el LoRA está entrenado para exagerar la escala; en interiores o a nivel de calle el efecto se pierde y la ciudad vuelve a su tamaño normal, según advierte la model card.
- **Sesgo hacia monumentos**: nombrar un monumento famoso produce una postal a escala real en lugar de una versión colosal; se recomienda describir la arquitectura por tradición, no por nombre propio.
- **Riesgo de alucinación visual**: como todo modelo generativo, puede producir arquitecturas incoherentes o elementos deformados, especialmente en escenas muy complejas o con multitudes.
- **Idioma**: los ejemplos y la palabra disparadora están en inglés; no se documenta soporte para prompts en otros idiomas.
- **Dependencia del modelo base**: el rendimiento y la calidad final dependen de Krea-2-Turbo o Z-Image Turbo; el LoRA no funciona de forma autónoma.
- **Falta de datos técnicos**: no se especifican parámetros totales, composición del dataset, ni benchmarks, lo que dificulta una evaluación rigurosa.
- **Advertencia de contenido**: la model card incluye la etiqueta `sint-fyi`, que podría indicar un origen o licencia específica; se recomienda verificar los términos de uso en la página del autor.

## Enlaces

- [Hugging Face: Sapiensinteticos/Krea-2-Big-Cities-LoRA](https://huggingface.co/Sapiensinteticos/Krea-2-Big-Cities-LoRA)
- [Civitai: Big Cities · Colossal Cityscapes - Krea 2](https://civitai.com/models/3053843)
- [API de Sapiens Sintéticos (precios)](https://www.sapiensinteticos.com/en/api-pricing)
- [Endpoint x402 para agentes](https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-big-cities)
- [Modelo base: krea/Krea-2-Turbo](https://huggingface.co/krea/Krea-2-Turbo)
