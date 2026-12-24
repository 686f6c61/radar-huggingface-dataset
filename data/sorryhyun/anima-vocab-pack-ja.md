# sorryhyun/anima-vocab-pack-ja

## Resumen

Anima CJK vocab pack (variante `ja`) es un paquete de vocabulario y filas de embedding para el codificador T5 del modelo de generación de imágenes Anima, desarrollado por el usuario `sorryhyun` a partir del modelo base `circlestone-labs/Anima`. Su función no es generar imágenes por sí mismo, sino ampliar el espacio de tokens del T5 para que las indicaciones en japonés (hiragana, katakana y kanji) puedan direccionarse en el prompt y renderizarse como texto dentro de la imagen generada.

El problema que resuelve es concreto: Anima ya puede dibujar glifos CJK gracias a su DiT, pero el tokenizador T5 carece de identificadores para japonés, por lo que una cadena entrecomillada como "はい" nunca llega a ser una dirección utilizable. Este pack añade filas nuevas en el lado T5 (no modifica el modelo), y solo se activan cuando el prompt contiene caracteres o símbolos CJK que T5 no sabe deletrear; el resto del texto se tokeniza exactamente igual, de modo que los prompts en inglés son bit-idénticos con o sin el pack.

La versión actual (`jp_v2`, 2026-12-21) entrena 1.872 filas (81 hiragana, 84 katakana, 1.694 kanji y 13 marcas) e incorpora dos reglas de codificación nuevas para el texto que rodea a una secuencia japonesa: conserva los espacios entre glifos japoneses y cierra las comillas como en inglés. El repositorio ocupa 3,3 GB y la licencia es la `circlestone-labs-non-commercial-license`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pack de vocabulario y filas de embedding adicionales para el codificador T5 de Anima (modelo base DiT + adaptador LLM con Qwen3 como fuente de claves/valores) |
| Parametros totales | No disponible (el pack solo entrena filas nuevas del T5; no se indica el recuento de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japonés (entrenado para renderizado); coreano y chino mapean a filas de etiquetas, sin entrenamiento de renderizado |
| Licencia | `circlestone-labs-non-commercial-license` (uso no comercial) |
| Formato de pesos | Safetensors (`.safetensors`) acompañado de `.json` con metadatos del pack |

## Arquitectura y entrenamiento

El pack no modifica el DiT, el adaptador LLM ni los dos codificadores de texto de Anima. Únicamente añade filas nuevas en el lado T5, que son los únicos parámetros entrenables. El entrenamiento usa la pérdida ordinaria de flow matching: el gradiente atraviesa el DiT congelado y el adaptador congelado y aterriza solo en las filas nuevas. Las imágenes de entrenamiento son composiciones de escena con texto japonés en bocadillos de diálogo, y la pérdida se pondera al alza dentro de la caja de texto.

En `jp_v2`, las 1.527 filas de la versión preview se acortaron a ×0,9 de su longitud y recibieron dos pasos de glifo adicionales; 41 de los 68 kanji que la preview mantenía como `jp_v1` se entrenaron igual, y 304 kanji jōyō que ninguna versión anterior había entrenado reciben filas nuevas (27 kanji permanecen con las filas de `jp_v1`). Las dos reglas de codificación nuevas (`space_t5` y `join_t5`) requieren un codificador que las lea: `anima_lora` ≥ v2.8.0 y `ComfyUI-Anima_lora-Adapter` ≥ 3.18.0. Un codificador antiguo carga el pack sin error pero codifica espacios y el texto posterior a una comilla de cierre de forma distinta a la del entrenamiento.

El historial de versiones incluye `jp_v2_preview` (2026-12-06, 1.527 filas reentrenadas), `jp_v1` (1.573 filas más 8 de puntuación de `preview51`) y una carpeta `old/` con `preview` hasta `preview51`. Las listas de glifos entrenados se publican como `<pack>_trained.json`.

## Capacidades

- Renderizado de texto japonés en la imagen: hiragana, katakana, kanji y marcas, mediante cadenas entrecomilladas dentro de una cláusula en inglés.
- Conservación de espacios entre glifos japoneses, escrito en el flujo T5 como la pieza de frontera de palabra propia de T5 (`▁`).
- Cierre de comillas coherente con el inglés para el texto que sigue a una secuencia japonesa.
- Compatibilidad total con prompts en inglés: la tokenización del resto del texto es idéntica con o sin el pack.
- Compatibilidad con LoRA: cualquier flujo que funcione sobre Anima base sigue funcionando, incluido el entrenamiento de LoRA con texto OCR japonés en las leyendas.
- Mapeo de secuencias en coreano y chino a filas de etiquetas (sin entrenamiento de renderizado).
- No soporta tool calling, agentes, visión ni audio: es un componente de acondicionamiento de texto para un pipeline text-to-image.

## Casos de uso

- Generación de ilustraciones con texto japonés legible: colocar una cadena en japonés entre comillas dentro de una cláusula en inglés para que aparezca renderizada en un bocadillo o cartel de la imagen.
- Creación de cómics y viñetas manga: los prompts con `speech bubble` y texto japonés entrecomillado producen diálogo dentro de la escena, útil para prototipado de páginas antes de retocar en un editor.
- Diseño de cartelería y merchandising con tipografía japonesa: renderizar frases cortas como "はい" o "何言ってるの?" sobre fondos ilustrados generados.
- Entrenamiento de LoRA en japonés con leyendas OCR: combinar el pack con un LoRA de ilustración entrenado con texto japonés en las leyendas para especializar estilos manteniendo el renderizado de texto.
- Integración en ComfyUI mediante el nodo `AnimaVocabPackLoader` de `ComfyUI-Anima_lora-Adapter` (≥ 3.18.0), colocando el `.safetensors` y el `.json` del pack en la misma carpeta y seleccionando el `.safetensors`.
- Evaluación comparativa de packs: comparar `jp_v2` con `jp_v2_preview` mediante el lector OCR y las listas de glifos entrenados publicadas en los JSON.
- Prototipado de interfaces con texto japonés sobre imágenes: generar mockups de aplicaciones o escenas donde aparezca una frase corta en japonés junto a elementos visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor publica una comparación interna entre `jp_v2` y `jp_v2_preview` en la que posiciones consultadas se leen de vuelta con un lector OCR, con un modelo destilado de 4 pasos y las mismas imágenes para ambos packs:

| Comparación | Resultado |
|---|---|
| Palabras en katakana (12 palabras, 16 imágenes cada una) | +0,05 a +0,07 a favor de `jp_v2` |
| Palabras en hiragana | Sin cambios (`jp_v2` a la par) |
| 159 cadenas cortas no usadas en el entrenamiento de ninguno de los dos packs | +0,009 ± 0,011 (sin cambios) |
| 8 cadenas de prueba con los 304 kanji nuevos | 傘 dibujado en ambas semillas; el resto de kanji mayoritariamente omitidos; la preview no dibujó ninguno |

Según el autor, las filas de los 304 kanji nuevos son preliminares: provienen de una única pasada de flow matching sin pasos de glifo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el pack; al ser filas adicionales del T5, la huella añadida es pequeña frente al modelo base Anima.
- GPU recomendadas: no disponibles. Los ejemplos de la model card se generaron con el checkpoint fusionado del autor `anima_merged15`, 30 pasos, muestreador ER-SDE, CFG 4, shift 3 y resolución 768×1344.
- Cabe en GPU de consumo: no se indica. El repo ocupa 3,3 GB, pero no se publica el desglose por archivo ni el tamaño de cada variante.
- Opciones de despliegue: ComfyUI con el nodo `AnimaVocabPackLoader` de `ComfyUI-Anima_lora-Adapter` (≥ 3.18.0). Un cargador LoRA convencional no puede cargar este pack.
- Latencia y throughput estimados: no disponibles. Se menciona un modelo destilado de 4 pasos para las pruebas de OCR, sin cifras de latencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros packs de vocabulario CJK para T5 ni modelos comparables de la misma categoría. Dentro del propio repositorio, las variantes comparables son:

| Variante | Estado | Filas entrenadas | Nodo ComfyUI |
|---|---|---|---|
| `anima_cjk_vocab_pack_jp_v2` | Actual (2026-12-21), predeterminada de `anima_lora` | 1.872 (hiragana 81, katakana 84, kanji 1.694, marcas 13) | ≥ 3.18.0 |
| `anima_cjk_vocab_pack_jp_v2_preview` | Preview (2026-12-06) | 1.527 reentrenadas (hiragana 81, katakana 84, kanji 1.349, marcas 13) | ≥ 3.14.0 |
| `anima_cjk_vocab_pack_jp_v1` | Predeterminada anterior | 1.573 (hiragana 81, katakana 82, kanji 1.410) más 8 de puntuación | ≥ 3.14.0 |
| `old/preview` … `preview51` | Historial (`preview51` fue la predeterminada de `anima_lora` v2.x) | — | — |

## Limitaciones y advertencias

- Uso previsto restringido: el japonés en el prompt es texto a dibujar en la imagen. Escribir etiquetas en japonés (por ejemplo `猫耳`, `銀髪`) no es el uso previsto; deben escribirse en inglés (`cat ears`, `silver hair`).
- Los kanji nuevos están poco consolidados: sus filas provienen de una sola pasada sin pasos de glifo y, en 8 cadenas de prueba, la mayoría se omitieron salvo 傘.
- Un glifo dentro de una palabra aún puede dibujarse dos veces (por ejemplo `アアニマ`).
- Las dos reglas nuevas de codificación exigen `anima_lora` ≥ v2.8.0 y `ComfyUI-Anima_lora-Adapter` ≥ 3.18.0; un codificador antiguo no avisa y codifica espacios y texto tras comilla de cierre de forma distinta a la del entrenamiento.
- Los LoRA entrenados con leyendas en japonés sobre un pack anterior encuentran filas distintas e identificadores distintos en espacios y comillas bajo `jp_v2`. No hay aviso: los LoRA no llevan sello de pack.
- Coreano y chino mapean a filas de etiquetas; su renderizado no está entrenado.
- Licencia no comercial: `circlestone-labs-non-commercial-license`, con enlace a la licencia del modelo base; el uso comercial requiere permisos adicionales.
- Riesgo de alucinación tipográfica: el modelo puede omitir, duplicar o deformar glifos, por lo que el texto renderizado debe revisarse antes de usarse en producción.
- No se publican datos de sesgos, idiomas fuera de ja/ko/zh, benchmarks estandarizados ni requisitos de hardware.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/sorryhyun/anima-vocab-pack-ja
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Licencia del modelo base: https://huggingface.co/circlestone-labs/Anima/blob/main/LICENSE.md
- Extensión de ComfyUI con el nodo `AnimaVocabPackLoader`: https://github.com/sorryhyun/ComfyUI-Anima_lora-Adapter
