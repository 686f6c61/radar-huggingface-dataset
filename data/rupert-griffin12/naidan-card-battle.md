# Rupert-Griffin12/Naidan-Card-Battle

## Resumen

Naidan-Card-Battle (卡牌对战) es un LoRA de generación de imagen texto-a-imagen publicado por Rupert-Griffin12, diseñado para producir capturas de pantalla de juegos de cartas por turnos: fila rival enmarcada en rojo arriba, fila aliada en azul en el centro y mano de cartas en abanico abajo, enlazadas con flechas de ataque, flechas de defensa, retículas de objetivo, gemas y números. El archivo se distribuye como safetensors único de 234,7 MB (el repositorio ocupa 0,2 GB) y está pensado para cargarse sobre el checkpoint Krea 2 en ComfyUI.

El modelo resuelve un problema concreto de generación de arte para videojuegos: mantener coherencia visual entre cinco o seis personajes distintos repartidos en cartas individuales, de modo que las caras no se mezclen, y conseguir que la composición de la interfaz (filas, abanico, flechas y cifras) sea legible sin apenas texto. Es relevante para prototipado rápido de interfaces y arte conceptual de juegos de cartas, no como modelo base.

La información disponible es exclusivamente la model card del autor: no se publican datos de arquitectura interna, entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de difusion texto-a-imagen sobre Krea 2 (arquitectura base no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible; el checkpoint de referencia empleado en los ejemplos es `darkbeast3_krea2_fp8` |
| Idiomas soportados | zh, en |
| Licencia | MITNC-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (archivo `malecardbattle--v3396403.safetensors`, 234,7 MB) |
| Variante / version | Krea 2 |
| Palabra de activacion | `malecardbattle` |
| Libreria | diffusion-single-file |
| Tamano del repositorio | 0,2 GB |
| Descargas / likes | 19 / 1 |

## Arquitectura y entrenamiento

Se trata de un LoRA (Low-Rank Adaptation) destinado a un modelo de difusión de texto a imagen, Krea 2, cargado a través de la librería `diffusion-single-file` y utilizado en flujos de ComfyUI. No se proporciona información sobre el rango del LoRA, las capas adaptadas, el número de parámetros entrenables ni el tamaño del modelo base.

Tampoco se detallan el dataset de entrenamiento, el número de imágenes, el número de pasos de entrenamiento, el método de ajuste ni si hubo curaduría del conjunto. La model card únicamente documenta la configuración de inferencia observada en los ejemplos públicos: checkpoint `darkbeast3_krea2_fp8`, LoRA a intensidad 0,85, 30 pasos, CFG 1,35, sampler Euler con schedule `simple`, y la advertencia de que algunos ejemplos suman otros LoRA además de este.

La innovación práctica declarada es compositiva: los personajes permanecen dentro de sus propios marcos de carta, permitiendo describir cinco o seis individuos distintos (edad, peinado, rostro, rol y vestuario) sin que las caras se fusionen; el tablero solo porta flechas, gemas, iconos y cifras pequeñas, con casi nada de texto.

## Capacidades

- Generación de capturas de pantalla de juegos de cartas por turnos con disposición fija: rival arriba, aliados al centro, mano en abanico abajo.
- Generación de iconografía de interfaz: flechas de ataque, flechas de defensa, retículas de mira, gemas, iconos y numerales pequeños.
- Separación de personajes por carta, con cinco o seis rostros diferenciados en una misma imagen.
- Dos estilos de tablero: fantasía (mesa de nogal a la luz de velas, remates dorados, pergamino, sellos de lacre, farolillos de latón; cartas de caballeros, arqueros, magos, exploradores, ronin, monjes, mercaderes) y ciencia ficción (marco metálico de grafito, ventana de campo estelar, contornos cian luminosos; cartas de comandantes, pilotos, médicos, agentes, ingenieros).
- Temas alternativos evaluados por el autor: dojo japonés, ruta comercial del desierto, sala del trono de un rey de tormentas y mazmorra.
- Indicaciones de prompt bilingües en chino e inglés.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni visión, ni audio: es un modelo exclusivamente de generación de imagen.

## Casos de uso

- Prototipado de interfaz de un juego de cartas: generar variantes de pantalla completa de partida para validar la disposición de filas, mano en abanico y flujo de flechas antes de construir la UI real en motor.
- Arte conceptual de personajes por carta: describir cada carta por separado (edad, peinado, rostro, rol y vestuario) y obtener una lámina con seis personajes diferenciados sin mezcla de rasgos, útil para presentar un elenco al equipo de diseño.
- Dirección de arte para un juego de cartas de fantasía: fijar el estilo de tablero (mesa de nogal, pergamino, sellos de lacre) y producir una serie consistente de capturas promocionales.
- Variante de ciencia ficción para el mismo producto: reutilizar la composición con tablero de consola metálica y contornos cian para un reskin temático sin rediseñar el layout.
- Material de marketing y tienda: capturas de partida en curso generadas a partir de prompts, con flechas y cifras, para páginas de producto y tráilers estáticos.
- Exploración de temas alternativos: probar ambientaciones (dojo, ruta del desierto, mazmorra, sala del trono) sobre la misma estructura de tablero para evaluar qué estética encaja con el proyecto.
- Referencia para artistas en producción: usar las salidas como base compositiva sobre la que retocar, dado que el propio autor indica que las imágenes apenas contienen texto y que la legibilidad textual es limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA pesa 234,7 MB, pero requiere cargar sobre el modelo base Krea 2; los requisitos de VRAM vienen determinados por el checkpoint base, no por el archivo del LoRA. No se especifican cifras oficiales de VRAM para el base.
- La configuración de referencia usa `darkbeast3_krea2_fp8`, es decir, pesos en fp8, lo que reduce la huella frente a precisiones mayores; no se indica el consumo exacto resultante.
- GPUs recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se confirma ni se descarta que quepa en tarjetas como RTX 4090.
- Opciones de despliegue: ComfyUI con la librería `diffusion-single-file` es el flujo documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles. Los ajustes de ejemplo (30 pasos, CFG 1,35, sampler Euler, schedule `simple`) permiten calibrar tiempos de inferencia, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del archivo | Contexto / base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Card-Battle | LoRA de difusión para Krea 2 | 234,7 MB | No aplica; requiere checkpoint base Krea 2 | MITNC-1.0 | Hugging Face y Civitai (versión 3396403) |
| Naidan-Party-Turn-Based-Battle | LoRA de difusión para composiciones de combate por turnos en grupo | No disponible | No disponible | No disponible | Hugging Face (colección Naidan) |
| Naidan-Grid-Tactics-Concept | LoRA de difusión de interfaces tácticas de rejilla | No disponible | No disponible | No disponible | Hugging Face (colección Naidan) |
| Naidan-Urban-Group-combat-Concept | LoRA de difusión de combate urbano en grupo | No disponible | No disponible | No disponible | Hugging Face (colección Naidan) |

Los tres modelos relacionados pertenecen al mismo autor y a la misma colección de juegos, por lo que son las alternativas más cercanas; no se han encontrado comparativas independientes de rendimiento ni modelos de terceros con datos publicados en la información disponible.

## Limitaciones y advertencias

- Requiere un checkpoint base específico (Krea 2, probado con `darkbeast3_krea2_fp8`); no es un modelo autónomo y no funcionará sin el base cargado.
- El LoRA está calibrado para una intensidad de 0,85 y una configuración concreta; otros valores de CFG, pasos o sampler pueden degradar la disposición de filas y flechas.
- El propio autor señala que la imagen apenas contiene texto: las cifras y etiquetas pequeñas pueden salir ilegibles o corruptas, por lo que no sirve para generar texto tipográfico legible en las cartas.
- Riesgo de alucinación estructural: en composiciones con muchos elementos (flechas, retículas, gemas, numerales) es probable que aparezcan conexiones sin sentido lógico entre cartas.
- Capacidad multilingüe limitada a instrucciones en chino e inglés; no hay evidencia de calidad con prompts en castellano.
- Sesgos: no se dispone de análisis de sesgos; el entrenamiento parece orientado a personajes de fantasía y ciencia ficción, lo que puede restringir la variedad de rostros, cuerpos y roles.
- Restricciones de licencia: MITNC-1.0 es una licencia propia del autor que, según la model card, excluye expresamente a Anthropic y a las partes relacionadas definidas en la cláusula 2. Revisar el archivo LICENSE antes de cualquier uso comercial o redistribución; los derechos de terceros y las licencias de los modelos subyacentes se mantienen.
- La licencia del modelo base Krea 2 impone condiciones adicionales que no se detallan en esta ficha.
- Adopción muy baja (19 descargas, 1 like) y fecha de creación reciente (29 de diciembre de 2026): no hay evidencia comunitaria extensa de estabilidad.
- Para el uso en producción conviene verificar la integridad del archivo con el SHA-256 publicado y validar manualmente las salidas antes de emplearlas en material comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Card-Battle
- Archivo de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Card-Battle/resolve/main/malecardbattle--v3396403.safetensors
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Card-Battle/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Card-Battle/blob/main/SHA256SUMS.txt
- Listado original en Civitai: https://civitai.com/models/2994814
- Versión Krea 2 en Civitai: https://civitai.com/models/2994814?modelVersionId=3396403
- Imágenes de ejemplo en Civitai: https://civitai.com/images/145235597, https://civitai.com/images/145235614, https://civitai.com/images/145235615, https://civitai.com/images/145235619, https://civitai.com/images/145235620
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2994814
- Página de versión: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3396403
- Serie de juegos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/games
- Subserie de combate y estrategia: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/games/games-strategy
- Colección de Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-06-games-6b339d23f07f7c529304ba7d
- Modelo relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Party-Turn-Based-Battle
- Modelo relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Grid-Tactics-Concept
- Modelo relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Urban-Group-combat-Concept
