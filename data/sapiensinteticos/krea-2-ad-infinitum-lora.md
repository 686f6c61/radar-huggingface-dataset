# Sapiensinteticos/Krea-2-Ad-Infinitum-LoRA

## Resumen

Krea 2 Ad Infinitum es un LoRA de estilo para generación de imágenes por texto, desarrollado por Sapiensinteticos y publicado sobre el modelo base krea/Krea-2-Turbo (con variantes adicionales para MOSS Image). Su función es reproducir la estética de la publicidad impresa clásica —tarjetas comerciales, carteles y anuncios de revista entre 1885 y 1948— con tipografía de época, cabecera en mayúsculas gruesas y promesas comerciales ilustradas. Es relevante porque cubre un nicho estilístico muy concreto con dos disparadores diferenciados: uno para recrear anuncios históricos tal cual y otro para aplicar ese mismo lenguaje visual a productos tecnológicos actuales.

El repositorio se distribuye como adaptadores de bajo rango en formato safetensors con cuatro variantes: dos para Krea 2 (218 MB cada una) y dos para MOSS Image (138 MB cada una), cada par dividido en versión Classic y Future Vintage. El paquete completo ocupa 0,8 GB. La licencia es la sint-fyi-model-license, una licencia propia distinta de las habituales de código abierto.

La ficha se apoya únicamente en la información pública del repositorio, que no incluye datos de arquitectura del modelo base, parámetros, contexto, benchmarks ni requisitos de hardware detallados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión; arquitectura del base no disponible |
| Parámetros totales | No disponible (adaptadores de 138 MB y 218 MB según variante) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (la generación de texto en imagen usa prompts en inglés en los ejemplos publicados) |
| Licencia | sint-fyi-model-license (licencia propia; categoría "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA para modelos de difusión de texto a imagen, no de un modelo completo. Se aplica sobre krea/Krea-2-Turbo y, según el autor, también sobre MOSS Image. El repositorio incluye cuatro archivos: `krea-2-ad-infinitum_krea-1-0-classic.safetensors` y `krea-2-ad-infinitum_krea-1-0-future-vintage.safetensors` (218 MB cada uno, para Krea 2) y `krea-2-ad-infinitum_moss-1-0-classic.safetensors` y `krea-2-ad-infinitum_moss-1-0-future-vintage.safetensors` (138 MB cada uno, para MOSS Image).

El autor no publica detalles del conjunto de datos de entrenamiento, del número de pasos ni de la metodología de ajuste. Sí documenta el uso: dos palabras disparadoras, `adnclsk` para la variante Classic (fuerza recomendada 0,7 en Krea 2 y entre 0,7 y 1,0 en MOSS Image) y `adincsint` para Future Vintage (fuerza recomendada 1,0 en Krea 2). La variante Classic apunta a publicidad de 1885 a 1948; la variante Future Vintage reutiliza ese lenguaje visual para productos contemporáneos como robots aspiradores, drones de reparto o altavoces inteligentes.

## Capacidades

- Generación de imágenes por texto con estética publicitaria de época: carteles, tarjetas comerciales y anuncios de revista.
- Tipografía de época integrada en la imagen, con cabeceras en mayúsculas gruesas y líneas de texto secundario.
- Composición de escena con figuras humanas, producto y texto en una misma página publicitaria.
- Variante Future Vintage para ilustrar productos tecnológicos actuales con el mismo estilo retrofuturista.
- Disparadores independientes (`adnclsk` y `adincsint`) para separar estilo histórico de estilo retrofuturista.
- Compatibilidad declarada con los ecosistemas Krea 2, MOSS Image, diffusers y ComfyUI.
- Capacidad de generar texto legible controlado mediante el prompt: los ejemplos publicados especifican literalmente las cadenas que deben aparecer.

## Casos de uso

- Creación de carteles publicitarios retro: usar `adnclsk` con fuerza 0,7 para generar anuncios de época con tipografía y composición coherentes, útil para producción de ambientación histórica o editorial.
- Retroilustración de productos actuales: aplicar `adincsint` a un robot aspirador, un altavoz inteligente o unas gafas inteligentes para obtener una pieza satírica o de branding con estética de anuncio antiguo.
- Diseño de piezas para eventos temáticos: mercados vintage, exposiciones de historia de la publicidad o ferias de diseño que necesiten material gráfico con estética de 1885-1948.
- Prototipado rápido de conceptos publicitarios: generar variantes de titular, producto y eslogan antes de producir la pieza final, con el texto definido explícitamente en el prompt.
- Contenido editorial y humor gráfico: ilustrar artículos sobre publicidad engañosa o sobre promesas tecnológicas mediante la variante Future Vintage, que replica el esquema clásico de promesa y beneficio.
- Integración en flujos ComfyUI: cargar el safetensors en `models/loras` y encadenarlo sobre Krea 2 o MOSS Image para producción local dentro de un pipeline ya existente.
- Generación sin GPU: el autor ofrece ejecución en navegador a través de AItag Connect a 0,05 dólares por imagen, con 1 dólar de crédito de prueba en cuentas nuevas, y también una página en Civitai.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas cuantitativas de calidad, fidelidad estilística ni comparativas numéricas con otros LoRA.

## Requisitos de hardware

- Los adaptadores son pequeños (138 MB para MOSS Image y 218 MB para Krea 2), por lo que el coste de carga adicional sobre el modelo base es bajo.
- La VRAM necesaria depende íntegramente del modelo base Krea 2 o MOSS Image, cuyos requisitos no están publicados en la información disponible.
- No se indican GPU recomendadas ni estimaciones de latencia o throughput.
- Despliegue local: ComfyUI (colocando el archivo en `models/loras` y cargándolo sobre MOSS Image o Krea 2), o mediante la librería diffusers.
- Despliegue sin hardware propio: AItag Connect en navegador (0,05 dólares por imagen) y la página del modelo en Civitai.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Ad Infinitum LoRA | LoRA de estilo sobre Krea 2 / MOSS Image | 138-218 MB por adaptador | No disponible | sint-fyi-model-license | Hugging Face, ComfyUI, Civitai, AItag Connect |
| Otros LoRA de estilo sobre Krea 2 | LoRA de estilo | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia sint-fyi-model-license: es una licencia propia, no una licencia estándar de código abierto; conviene revisar `LICENSE.md` antes de cualquier uso comercial.
- La licencia del modelo base (krea/Krea-2-Turbo) se aplica además de la del adaptador; no está detallada en la información disponible.
- No hay información sobre sesgos del conjunto de entrenamiento; la estética publicitaria de 1885-1948 reproduce estereotipos de género y de representación corporal propios de esa época, algo visible en los ejemplos del propio autor.
- Riesgo de alucinación tipográfica: aunque los ejemplos especifican literalmente los textos, la generación de cadenas largas en imagen sigue siendo propensa a errores de deletreo.
- El resultado depende del modelo base: la variante Krea 1.0 no funciona sobre MOSS Image y viceversa; hay que elegir el archivo correspondiente.
- Las fuerzas recomendadas difieren entre variantes (0,7 frente a 1,0); fuera de ese rango el estilo puede degradarse o contaminar el resultado.
- Los prompts de ejemplo están en inglés; no hay información sobre el comportamiento con prompts en castellano.
- El modelo se orienta exclusivamente a generación de imágenes; no dispone de capacidades de texto, razonamiento ni tool calling.

## Enlaces

- [Hugging Face: Sapiensinteticos/Krea-2-Ad-Infinitum-LoRA](https://huggingface.co/Sapiensinteticos/Krea-2-Ad-Infinitum-LoRA)
- [AItag Connect (ejecución en navegador)](https://www.aitag.app/connect/krea-2-ad-infinitum?utm_source=huggingface&utm_medium=card&utm_campaign=krea-2-ad-infinitum)
- [Página en Civitai](https://civitai.com/models/3039759)
- Licencia: `LICENSE.md` (sint-fyi-model-license), en el propio repositorio
- Modelo base: krea/Krea-2-Turbo (referenciado en el repositorio)
