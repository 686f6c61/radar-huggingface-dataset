# pandakingpunc/megazeka-byt5-tr-spellfix

## Resumen

megazeka-byt5-tr-spellfix es un adaptador LoRA sobre google/byt5-base (581.653.248 parámetros) especializado en corrección ortográfica, tipográfica y de puntuación del turco. Lo desarrolla el usuario pandakingpunc como experimento educativo, no como producto de producción, y corrige errores de teclado, mayúsculas, espaciado y formas coloquiales de chat (por ejemplo, "gidicem" a "gideceğim" o "bilmiyom" a "bilmiyorum"). La versión publicada es la v4, que sustituye el base byt5-small de las versiones anteriores por byt5-base y amplía el conjunto de entrenamiento con 15.038 pares nuevos.

La relevancia del modelo está en su enfoque: ByT5 trabaja a nivel de byte, lo que evita el vocabulario de subpalabras y permite tratar el turco (idioma aglutinante con caracteres propios como ç, ğ, ı, ö, ş, ü) sin tokenizador específico. El adaptador ocupa solo 10,76 millones de parámetros entrenables (1,82% del total) y se entrenó en una única RTX 4060 de 8 GB en 3 horas y 4 minutos, lo que lo convierte en un caso práctico de ajuste eficiente con recursos de consumo.

Los resultados declarados por el autor son modestos pero honestos: 79,34% de coincidencia exacta en el conjunto de test congelado (1.128 pares), con CER de 0,0118 y WER de 0,0567. El autor advierte explícitamente de que el salto desde la versión anterior (78,1%) está en el nivel de ruido estadístico y de que la mejora real en palabras no vistas proviene de una capa de diccionario externa implementada en el código de GitHub, no de los pesos del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder byte a byte (ByT5), con adaptador LoRA de rango 16 |
| Parámetros totales | 592.417.536 (581.653.248 del base + 10.764.288 entrenables del adaptador) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no declarada en la model card) |
| Tipos de cuantización | No disponible (el autor no documenta cuantizaciones publicadas) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar google/byt5-base por separado |
| Tamaño del repositorio | 0,2 GB (adaptador); pesos base byt5-base: 2,33 GB |
| Biblioteca | peft |
| Modelo base | google/byt5-base (revisión 92d8c008d55cf7c254915bac165171dfe6c20c44) |
| Pipeline declarado | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 sobre google/byt5-base, un transformer encoder-decoder que procesa texto como secuencias de bytes UTF-8 en lugar de tokens de subpalabras. Esta elección es especialmente adecuada para el turco: elimina el problema de vocabulario fuera de lista y permite representar cualquier carácter sin tokenizador específico. El adaptador añade 10.764.288 parámetros entrenables sobre los 592.417.536 totales (1,82%), de modo que la inferencia requiere cargar el modelo base completo más el adaptador.

El entrenamiento usó el conjunto pandakingpunc/megazeka-tr-spellfix-pairs en su versión interna v3.5: 70.831 pares de entrenamiento, 3.442 de validación y 1.128 de test congelado. La configuración (configs/v4.json) emplea micro-lote de 4 con acumulación de 4, 7.000 pasos, learning rate 5e-4 y precisión bfloat16, ejecutada en una RTX 4060 de 8 GB durante 3 h 4 min. El mejor checkpoint fue el paso 6.750, con pérdida de validación de 0,0218. No se documenta uso de RLHF ni DPO; el ajuste es supervisado sobre pares error-corrección. Como innovación destacable, el autor publica una capa opcional de diccionario (en el código de GitHub, desactivada por defecto) que usa el analizador morfológico zeyrek 0.1.3 para detectar palabras no reconocidas, generar candidatos a un solo edit y ordenarlos por la log-probabilidad de decodificación forzada del propio modelo, con umbral de 11 nats.

## Capacidades

- Corrección ortográfica del turco: errores de tecleo, faltas de ortografía y formas incorrectas comunes.
- Corrección de puntuación, mayúsculas y espaciado.
- Normalización de formas coloquiales de chat a turco estándar ("burda" a "burada", "gidicem" a "gideceğim").
- Protección de oraciones ya correctas: el modelo está entrenado para no modificar texto limpio, aunque el autor reporta daños en 6 de 282 oraciones limpias en el test congelado.
- Operación a nivel de byte, sin dependencia de tokenizador específico del idioma.
- Capa opcional de diccionario con análisis morfológico (solo en el código de GitHub, no en los pesos).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe: no disponible; el modelo está entrenado y evaluado únicamente en turco.

## Casos de uso

- Preprocesado de textos turcos para pipelines de NLP: normalizar reseñas, comentarios o formularios antes de pasarlos a un modelo de clasificación o análisis de sentimiento, corrigiendo erratas que degradarían las métricas del sistema posterior.
- Moderación de contenido generado por usuarios: limpiar publicaciones y mensajes de chat antes de almacenarlos o indexarlos, de modo que la búsqueda y el filtrado trabajen sobre texto canónico.
- Corrección de subtítulos y transcripciones automáticas en turco: aplicar el modelo sobre la salida de un ASR para arreglar errores de espaciado, mayúsculas y formas coloquiales antes de publicar.
- Enriquecimiento de datasets turcos: limpiar corpus scrapeados de baja calidad para reutilizarlos en entrenamiento de otros modelos, con la ventaja de que el adaptador es pequeño y se puede ejecutar en lote sobre GPU de consumo.
- Herramienta de escritura asistida en aplicaciones educativas: integración como paso de post-proceso en correctores para estudiantes de turco, dado el bajo coste de despliegue (adaptador de 0,2 GB sobre un base de 2,33 GB).
- Investigación sobre corrección ortográfica en lenguas aglutinantes: punto de partida reproducible para experimentar con ByT5 y LoRA, ya que el autor publica el código, la configuración de entrenamiento y los conjuntos de desafío.
- Prototipado de asistentes conversacionales en turco: normalizar la entrada del usuario antes de enviarla a un LLM mayor, reduciendo errores de comprensión en mensajes escritos informalmente.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Conjunto | Métrica | Valor |
|---|---|---|
| megazeka-tr-spellfix-pairs (test, 1.128 pares) | CER (salida protegida) | 0,0118 |
| megazeka-tr-spellfix-pairs (test, 1.128 pares) | WER (salida protegida) | 0,0567 |
| megazeka-tr-spellfix-pairs (test, 1.128 pares) | Coincidencia exacta | 0,7934 |

Comparación entre versiones publicada por el autor:

| Conjunto | v3.2 (byt5-small) | v4 (byt5-base) | v4 + diccionario |
|---|---:|---:|---:|
| Test congelado, coincidencia exacta (1.128) | 78,1% | 79,3% | 81,6% |
| Test congelado, F1 de edición | 0,909 | 0,907 | 0,913 |
| Oraciones limpias dañadas (de 282) | 3 | 6 | 8 |
| challenge (81) | 72 | 77 | 77 |
| challenge2 (66) | 60 | 63 | 63 |
| challenge3 (84) | 59 | 73 | 74 |
| challenge4 (90) | 30 | 62 | 75 |
| challenge4, palabras fuera de lista (25) | 1 | 4 | 16 |
| challenge5 (70) | no medido | 44 | 59 |
| challenge5, palabras no vistas (26) | no medido | 7 | 20 |
| challenge5, protección (30) | no medido | 24 | 25 |

El autor reporta pruebas de McNemar apareadas: v3.2 a v4 en el test congelado da p=0,18 (sin significación); v4 a v4+diccionario da p=0,0001 (33 corregidas, 8 rotas); challenge5, v4 a v4+diccionario da p=6e-5 (15 corregidas, 0 rotas). La inferencia de v4 es aproximadamente 1,6 veces más lenta que la del modelo byt5-small v3.5.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,2 GB y el base byt5-base 2,33 GB en precisión original; en bfloat16 la inferencia requiere del orden de 3 a 4 GB de VRAM, aunque el autor no publica una cifra oficial de inferencia.
- Entrenamiento validado: una RTX 4060 de 8 GB con micro-lote 4 y acumulación 4, bfloat16, durante 3 h 4 min.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para entrenamiento (RTX 4060, RTX 3070, RTX 4060 Ti); para inferencia basta con GPUs de gama media o incluso CPU, dado el tamaño reducido del modelo.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 de 8 GB y superiores.
- Opciones de despliegue: la model card referencia una demo Gradio local en el repositorio de GitHub; no se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI. Al ser un adaptador PEFT sobre un encoder-decoder, el despliegue natural es mediante la librería transformers con peft.
- Latencia y throughput: no disponibles de forma oficial; el autor solo indica que v4 es aproximadamente 1,6 veces más lento que la variante byt5-small v3.5 y que la capa de diccionario añade un 20% de tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| megazeka-byt5-tr-spellfix (v4) | 592 M (10,8 M entrenables) | No disponible | Corrección ortográfica turca con ByT5 + LoRA | Apache-2.0 | Hugging Face + GitHub |
| google/byt5-base | 581 M | No disponible | Modelo base byte a byte, multilingüe | Apache-2.0 | Hugging Face |
| Modelo byt5-small v3.5 (interno, no publicado) | No disponible | No disponible | Versión anterior sobre byt5-small | Apache-2.0 | No publicado |
| Correctores ortográficos turcos comerciales (p. ej., servicios de API) | No disponible | No disponible | Corrección con léxico y reglas | Propietaria | Comercial |

No se dispone de datos públicos de benchmarks comparables de otros correctores ortográficos turcos open source en la información proporcionada; la comparación con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- El propio autor califica el modelo como un experimento educativo pequeño, no como un corrector de producción.
- La mejora de v4 sobre v3.2 en el test congelado (78,1% a 79,3%) está en el nivel de ruido estadístico (p=0,18).
- El modelo no generaliza bien a palabras no vistas: 4 de 25 palabras fuera de lista en challenge4 y 7 de 26 en challenge5. La capa de diccionario mitiga esto, pero a costa de más daños en oraciones limpias (6 a 8) y un 20% más de tiempo de inferencia.
- El ranking de candidatos del diccionario es débil: falla en casos como "asensörü" a "sensörü" o "tafsiyesine" a "tasfiyesine".
- El analizador zeyrek no reconoce algunas formas válidas ("ürkeği", "korkağı") y la capa de diccionario las daña.
- Los errores a dos ediciones de distancia no se detectan ("dikdörgen", "profitörol", "sesizce").
- El modelo puede corromper nombres de marca ("Netflix" a "Netfliz", "Whatsapp" a "Whatsap").
- challenge3 se usó durante el desarrollo de versiones anteriores, por lo que no es un conjunto independiente; el umbral del diccionario se ajustó sobre challenge4, de modo que esa columna es optimista. Solo challenge5 es una medición independiente.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor desaconseja explícitamente el uso en producción sin validación adicional.
- Riesgo de alucinación: al ser un modelo de corrección, el riesgo se manifiesta como modificaciones indebidas de texto correcto, no como generación de contenido nuevo.
- Solo soporta turco; no hay evaluación multilingüe.
- La capa de diccionario no forma parte de los pesos del repositorio y requiere el código de GitHub y la dependencia zeyrek 0.1.3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pandakingpunc/megazeka-byt5-tr-spellfix
- Repositorio de código, app de escritorio y informe técnico: https://github.com/pandakingpunc/megazeka
- Dataset de entrenamiento: https://huggingface.co/datasets/pandakingpunc/megazeka-tr-spellfix-pairs
- Modelo base: https://huggingface.co/google/byt5-base
