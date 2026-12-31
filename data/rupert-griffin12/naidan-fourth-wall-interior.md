# Rupert-Griffin12/Naidan-Fourth-Wall-Interior

## Resumen

Naidan-Fourth-Wall-Interior es un LoRA de generación de imagen texto-a-imagen desarrollado por Rupert-Griffin12 dentro de su serie de arte Naidan, especializado en escenas de arquitectura en corte transversal: edificios con la fachada frontal eliminada como si fueran casas de muñecas, viéndose todas las habitaciones a la vez, cada una con su propia iluminación y sus propios personajes.

El modelo se distribuye como archivo único de difusión (safetensors de 148,7 MB) para su uso en ComfyUI y en flujos basados en checkpoints compatibles, y se activa mediante la palabra clave `fourthwallinterior`. Resuelve un problema muy concreto de composición: mantener coherencia espacial entre plantas y habitaciones cuando se describe una escena por habitaciones de izquierda a derecha.

Es relevante para ilustradores, creadores de cómics y estudios de previsualización de interiores que necesitan generar viñetas consistentes de espacios domésticos divididos, con personas de tamaño legible (tres o cuatro habitaciones por planta, o dos plantas de cuatro habitaciones). El repositorio tiene un tamaño de 0,1 GB, y su uso comercial queda condicionado a la licencia MITNC-1.0, que excluye a Anthropic y a las partes relacionadas que define.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA para modelos de difusión texto-a-imagen (red de difusión de baja intensidad sobre checkpoint MOSS Image) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusión, no de lenguaje; la ventana de prompt depende del checkpoint base) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | chino (zh), inglés (en) para la redacción de prompts |
| Licencia | MITNC-1.0 (licencia «other» en el repositorio) |
| Formato de pesos | safetensors (archivo único de difusión, 148,7 MB) |

## Arquitectura y entrenamiento

Se trata de un LoRA (adaptador de bajo rango) aplicado sobre un modelo de difusión de imagen de la familia MOSS Image, empaquetado como archivo de difusión único con nombre `fourthwallinterior--v3451923.safetensors`. El propósito del adaptador es aprender una estética y una composición muy específicas: corte transversal frontal a la altura de los ojos, habitaciones con iluminación y personajes independientes, y contraste simultáneo entre actividades situadas en habitaciones contiguas.

El autor recomienda en cada caso una configuración concreta: checkpoint `fineviewMOSS_moss3DEEPSICK_bf16`, intensidad de LoRA 0,6, 25 pasos, sampler `res_multistep` con schedule `simple`. El CFG no aparece registrado en la documentación. No huele a entrenamiento reportado: no se indican número de imágenes de entrenamiento, datos de partida, número de pasos ni hiperparámetros del LoRA, y no se describe ningún mecanismo de alineación (RLHF/DPO no aplican en este tipo de adaptador).

## Capacidades

- Generación de imágenes texto-a-imagen con composición arquitectónica en corte transversal, tipo casa de muñecas, vistas de frente a nivel de ojos.
- Codificación de escenas por plantas y habitaciones, descritas de izquierda a derecha (por ejemplo, tres o cuatro habitaciones por planta, o dos plantas de cuatro habitaciones).
- Coherencia entre habitaciones: cada sala mantiene su propio foco de luz y sus propios personajes, sin perder la relación espacial entre ellas.
- Contraste simultáneo de actividades en habitaciones contiguas, que el autor destaca como el mejor uso del adaptador (una sala leyendo o cocinando junto a otra con una actividad íntima, por ejemplo).
- Prompts de guía en dos idiomas: descriptores en chino o inglés para el uso del LoRA.
- Compatibilidad con ComfyUI y flujos de difusión en archivo único.
- Activación mediante palabra clave `fourthwallinterior` o inicio de prompt con «fourthwallinterior,» y puntuación acorde a los ejemplos publicados.
- No dispone de capacidades de texto, tool calling, agentes, visión o audio: es un adaptador exclusivamente generativo de imagen.

## Casos de uso

- **Ilustración narrativa y cómics**: el LoRA mantiene una composición espacial coherente de varias habitaciones en una sola viñeta, lo que permite generar planos de conjunto de un edificio con varios personajes, ideal para páginas donde hay que mostrar simultáneamente lo que ocurre en cada sala.
- **Concept art de interiores domésticos**: describe una planta con tres o cuatro habitaciones y el modelo entrega salas con su propio mobiliario e iluminación; sirve para previsualizar distribuciones domésticas antes de modelar en 3D.
- **Generación de escenas de contraste entre salas contiguas**: el autor indica que el LoRA funciona mejor cuando se plantea contraste en el mismo instante, con una habitación dedicada a una actividad (leer, cocinar) y la siguiente a otra distinta; útil para cómic adulto o relato visual.
- **Diseño editorial en miniatura**: el esqueleto de «corte como casa de muñecas» es el mismo que en cuadros de exhibición y escaparates aislados, así que se puede usar para crear ilustraciones tipo «accesorios de exposición» con narrativa por habitaciones.
- **Integración en pipelines de ComfyUI**: al distribuirse como archivo de difusión único con una configuración de referencia (checkpoint MOSS Image, 25 pasos, sampler `res_multistep`/`simple`), puede incorporarse en flujos de generación batch o en scripts de ComfyUI para trabajar con múltiples semillas y composiciones controladas.
- **Referencia para artistas y generación de variaciones**: para un ilustrador que trabaje con la serie Naidan en Civitai, el adaptador sirve de compuerta para reutilizar la misma «arquitectura de fachada» entre viñetas, cambiando únicamente actividades y mobiliario por sala.
- **Prototipado de escenarios de ficción**: en una fase temprana de worldbuilding o guion, el modelo permite producir rápidamente varias docenas de distribuciones de planta, cada una con sus personajes, para escoger las más interesantes antes de encargar arte definitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no ofrece FID, CLIP score, comparativas de aprendizaje automático ni evaluación de alineación de prompt; solo se documentan las configuraciones de ejemplos y la palabra clave de activación.

## Requisitos de hardware

- **VRAM estimada**: no disponible para este LoRA en concreto; el archivo pesa 148,7 MB, pero la VRAM real depende del checkpoint base MOSS Image (no especificado en la documentación) y del tamaño de la imagen generada.
- **GPU recomendadas**: no disponible.
- **¿Cabe en GPU de consumo?**: no disponible, porque el archivo es un adaptador que exige cargar el modelo base completo.
- **Opciones de despliegue**: ComfyUI (compatible con archivos de difusión únicos de esta familia) y, presumiblemente, interfaces que admitan LoRA sobre el checkpoint MOSS Image; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión de imagen.
- **Latencia y throughput estimados**: no disponibles. La configuración registrada (25 pasos, sampler `res_multistep`, schedule `simple`, intensidad 0,6) es la referencia para reproducir el ejemplo publicado.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto / prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Fourth-Wall-Interior | LoRA texto-a-imagen (ComfyUI, safetensors) | 148,7 MB | no disponible (depende del checkpoint base) | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Male-Habitat-Box | LoRA texto-a-imagen de la misma serie Naidan | no disponible | no disponible | no disponible | Hugging Face (Rupert-Griffin12) |
| Naidan-Living-Display-Male | LoRA texto-a-imagen de la misma serie Naidan | no disponible | no disponible | no disponible | Hugging Face (Rupert-Griffin12) |
| MOSS Image (checkpoint base) | Modelo de difusión completo | no disponible | no disponible | no disponible | no disponible |

Los dos adaptadores de la serie Naidan son los comparables más cercanos: comparten autor, colección y enfoque de «exhibición/miniatura», y el autor los enlaza como obras relacionadas. No hay datos públicos en la información disponible sobre parámetros, benchmarks ni licencias de esos modelos, de modo que la comparativa solo es fiable en disponibilidad y categoría.

## Limitaciones y advertencias

- **Contenido sensible**: la propia model card describe el mejor uso como contraste entre habitaciones con actividades explícitas; el LoRA no incluye filtros y puede producir contenido para adultos, lo que condiciona su uso en productos de consumo o en plataformas con moderación estricta.
- **Licencia restrictiva**: la MITNC-1.0 excluye en su sección 2 a Anthropic y a las partes relacionadas que define; para uso comercial con ese agente hay que revisar el texto completo de la licencia antes de distribuir derivados. Además, cualquier uso del checkpoint base MOSS Image puede arrastrar licencias de terceros no detalladas.
- **Dependencia del checkpoint base**: la configuración de referencia (`fineviewMOSS_moss3DEEPSICK_bf16`, LoRA 0,6, 25 pasos, sampler `res_multistep`/`simple`) es la única documentada; usar otros checkpoints o intensidades puede degradar la composición o el estilo. No hay garantía de comportamiento fuera de esa combinación.
- **Idioma**: los prompts están documentados en chino e inglés; el soporte de una descripción en español no está acreditado.
- **Riesgo de alucinación de detalle**: como adaptador de difusión, puede inventar mobiliario, personajes o elementos del interior sin relación con el prompt, y no hay evaluación pública de fidelidad.
- **Composición muy guiada**: el autor especifica que hay que decir cuántas plantas y habitaciones y describirlas de izquierda a derecha; fuera de ese orden el resultado puede romper la coherencia espacial.
- **Baja validación comunitaria**: el repositorio tiene 13 descargas y 1 «me gusta»; no existen evaluaciones independientes que respalden el rendimiento en producción.
- **Sin datos de hardware**: no se ofrece VRAM mínima ni probador publicado, por lo que el despliegue exige conocer la configuración del checkpoint base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Fourth-Wall-Interior
- Archivo de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Fourth-Wall-Interior/resolve/main/fourthwallinterior--v3451923.safetensors?download=true
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Fourth-Wall-Interior/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Fourth-Wall-Interior/blob/main/SHA256SUMS.txt
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3037640
- Apartado de arte y miniaturas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/art
- Corte transversal y miniaturas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/art/art-miniature
- Página de versión en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3451923
- Imagen de ejemplo 01: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/147980033.jpg
- Original en Civitai (modelo): https://civitai.com/models/3037640
- Versión en Civitai: https://civitai.com/models/3037640?modelVersionId=3451923
- Imagen en Civitai: https://civitai.com/images/147980033
- Colección Naidan en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-09-art-and-miniatures-6b339d8a2d45f98187feffea
- Modelos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Male-Habitat-Box
- Modelos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Living-Display-Male
