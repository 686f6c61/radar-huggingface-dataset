# Rupert-Griffin12/Naidan-Lock-Screen

## Resumen

Naidan-Lock-Screen es un LoRA de generación de imágenes desarrollado por Rupert-Griffin12 (bajo la serie Naidan) que se integra sobre el modelo base MOSS Image para producir composiciones de pantallas de bloqueo de móvil. El LoRA se activa con el token `lockscreenconcept` y permite especificar una pared de fondo, hora, fecha, batería y notificaciones cortas en orden, generando capturas verticales fieles del formato de pantalla bloqueada con barra de estado, tarjetas de notificación esmeriladas y botones de linterna y cámara.

Técnicamente es un archivo único de difusión en safetensors de 148,7 MB (unos 0,1 GB de repo), pensado para cargarse en ComfyUI o en flujos de stable-diffusion-webui mediante el cargador estándar de LoRA sobre checkpoints compatibles (la configuración de ejemplo usa `pornmasterMoss_v1`). Es relevante porque resuelve de forma estable un caso de diseño muy concreto —UI sintética de pantalla bloqueada con texto en chino e inglés renderizado de forma limpia—, algo difícil de obtener con modelos generalistas por la mezcla de tipografía, planos de profundidad y microtexto.

El modelo está orientado a creación de imágenes, no a razonamiento ni código, y su uso comercial está condicionado por la licencia MITNC-1.0, que excluye explícitamente a Anthropic y partes relacionadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusión text-to-image (pipeline `text-to-image`, librería `diffusion-single-file`) |
| Parametros totales | no disponible (LoRA single-file; no se desglosa rango ni capas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (generación de imagen, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors, sin versiones cuantizadas) |
| Idiomas soportados | zh, en (notificaciones y textos en chino e inglés) |
| Licencia | MITNC-1.0 (cláusula 2 excluye Anthropic y partes relacionadas) |
| Formato de pesos | safetensors (`lockscreenconcept--v3426375.safetensors`, 148,7 MB) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de una sola etapa para un modelo de difusión de imágenes (el author lo etiqueta como `moss-image` y lo publica bajo la familia Naidan). No se han publicado detalles sobre el número de pasos de entrenamiento, dataset, composición de imágenes, ni técnicas de regularización o ajustes textuales. Tampoco se indica si se entrenó con captions estructurados derivados de capturas reales.

La única configuración de inferencia documentada en la model card usa 50 pasos, CFG 3, sampler Euler y scheduler `sgm_uniform`, con intensidad de LoRA 0,6 sobre el checkpoint `pornmasterMoss_v1` (y con otras LoRA adicionales según la muestra). No hay datos sobre innovaciones técnicas concretas más allá del propio flujo de prompting recomendado (pared de fondo primero, hora y fecha, tres notificaciones y cierre con "there is no other text").

## Capacidades

- Generación de imágenes verticales tipo captura de pantalla de bloqueo de móvil.
- Control de elementos de UI: barra de estado, fecha, reloj grande, tres tarjetas de notificación esmeriladas, iconos de aplicación, remitente, texto y marca temporal, botones de linterna y cámara.
- Renderizado de microtexto en chino e inglés con legibilidad.
- Personalización de fondo: aspecto, edad, acción y escenario de la persona en la imagen de pared.
- Control de estado del dispositivo (batería, hora y fecha) mediante prompt.
- Compatible con ComfyUI y flujos de LoRA sobre checkpoints de difusión.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modos de pensamiento.

## Casos de uso

- Maquetación de conceptos de UI: generar pantallas bloqueadas realistas para presentaciones o pruebas de errores antes de diseñar en Figma o código.
- Fondos ilustrados para prototipos de apps móviles: producir capturas de bloqueo con reloj y notificaciones coherentes para demo de marca en una app china o angloparlante.
- Creación de escenas narrativas para cómics o novelas visuales: generar pantallas bloqueadas de personajes ficticios con notificaciones contextuales y texto legible.
- Storyboarding de vídeos verticales: obtener frames de bloqueo de móvil con notificaciones específicas para secuencias de guion.
- Pruebas de diseño de notificaciones en dos idiomas: un mismo concepto con notificaciones en zh y en en usando el mismo LoRA y, por tanto, estilo visual coherente.
- Aplicaciones publicitarias: crear fondos de bloqueo atractivos para campañas de tema visual estrechamente controlado (por ejemplo, publicación de wallpapers con marca).
- Ilustración de artículos sobre privacidad o UX móvil: generar mockups verticales con notificaciones claras e inclusión controlada de microtexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el LoRA en sí. Al ser una LoRA de ~0,15 GB, el límite lo marca el modelo base elegido (el autor usa `pornmasterMoss_v1`, sin cifra de VRAM documentada).
- GPU recomendadas: no disponible. La inferencia depende del checkpoint base de MOSS Image, sin datos específicos del modelo publicados.
- Cabe en GPU de consumo: sí, aprovechando el peso vivo del checkpoint base (no hay cuantizaciones oficiales del LoRA). No se detalla el modelo base en la ficha; consultar la página de MOSS Image para requisitos de VRAM y cuantizaciones.
- Opciones de despliegue: ComfyUI (referenciado en tags), flujos de carga de LoRA en stable-diffusion-webui; no se listan vLLM, llama.cpp ni TGI, que no aplican a un LoRA de imagen.
- Latencia y throughput: no disponible. La única configuración documentada son 50 pasos, CFG 3, Euler + `sgm_uniform`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros/archivo | Licencia | Categoría |
|---|---|---|---|---|
| Naidan-Lock-Screen (MOSS Image) | LoRA sobre difusión | 148,7 MB (safetensors) | MITNC-1.0 (excluye Anthropic) | UI/pantalla bloqueada |
| Naidan-Afterplay-UI-Phone-App-Screens | LoRA sobre difusión | no disponible | MITNC-1.0 (misma serie) | UI de apps de móvil |
| Naidan-Gallery | LoRA sobre difusión | no disponible | MITNC-1.0 (misma serie) | Galería/UI |
| Otros LoRA de UI de móvil en Civitai | LoRA sobre difusión | no disponible | variable por autor | UI de móvil |

## Limitaciones y advertencias

- Es una LoRA, no un modelo completo: requiere cargar el checkpoint base compatible (el autor documenta `pornmasterMoss_v1`) para generar imágenes.
- El autor advierte de mantener a la persona en la mitad inferior del encuadre para evitar que las tarjetas tapen la cara.
- El prompting requiere instrucciones muy estrictas (pared, hora, fecha, batería, tres notificaciones literales y cierre con "there is no other text"); el microtexto puede degradarse si se alarga.
- Solo se han publicado notificaciones y textos en chino e inglés; no hay evidencia de otros idiomas.
- La licencia MITNC-1.0 exige revisar la cláusula 2 (exclusiones de uso para Anthropic y partes relacionadas) antes de emplear el material comercialmente; también aplican restricciones de terceros y licencias upstream del checkpoint base.
- Riesgo de alucinación tipográfica y de texto en UI (caracteres mal formados, notificaciones inconsistente), de la misma naturaleza que en cualquier modelo de difusión.
- No se han publicado benchmarks ni pruebas cuantitativas de calidad.
- El autor y las muestras de ejemplo muestran contenidos orientados a adultos de la serie Naidan; la clasificación y restricciones del contenido deben revisarse antes de reutilizar ejemplos o estilos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Lock-Screen
- Archivo de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Lock-Screen/resolve/main/lockscreenconcept--v3426375.safetensors?download=true
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Lock-Screen/blob/main/LICENSE
- SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Lock-Screen/blob/main/SHA256SUMS.txt
- Portfolio Naidan: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3018062
- Listado original Civitai: https://civitai.com/models/3018062
- Versión MOSS Image en Civitai: https://civitai.com/models/3018062?modelVersionId=3426375
- Ejemplo 01: https://civitai.com/images/146663970
- Ejemplo 02: https://civitai.com/images/146663954
- Colección HF: https://huggingface.co/collections/Rupert-Griffin12/naidan-11-interfaces-6b339df4e85534b53d81794c
- Relacionados: 
  - https://huggingface.co/Rupert-Griffin12/Naidan-Afterplay-UI-Phone-App-Screens
  - https://huggingface.co/Rupert-Griffin12/Naidan-Gallery
  - https://huggingface.co/Rupert-Griffin12/Naidan-Discovery-Feed
  - https://huggingface.co/Rupert-Griffin12/Naidan-Social-Photo
  - https://huggingface.co/Rupert-Griffin12/Naidan-Confession-Wall
  - https://huggingface.co/Rupert-Griffin12/Naidan-Chat-Photo
