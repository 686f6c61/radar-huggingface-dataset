# udgamlabs/Lekhani

## Resumen

Lekhani es un transliterador especializado que convierte texto escrito en caracteres latinos (romanizado) a la escritura nativa de doce idiomas de la India: hindi, tamil, marathi, bengali, urdu, kannada, telugu, malayalam, gujarati, punjabi, odia y assamese. Lo desarrolla Udgam Labs y se distribuye con licencia Apache 2.0. A diferencia de los sistemas de transliteración convencionales, que requieren paquetes Python pesados con diccionarios de millones de palabras en memoria, Lekhani está disenado para ejecutarse íntegramente en el navegador del usuario: cada idioma ocupa menos de 1 MB incluyendo el runner, y nada de lo que se escribe se envía a ningún servidor.

El modelo es deliberadamente diminuto: cada idioma es un modelo de 0,8M o 1,2M de parámetros cuantizado a 4 bits, acompanado de una lista de palabras comunes y un fichero de reranking. La arquitectura subyacente no se detalla en la información disponible, pero el pipeline combina un modelo neuronal de transliteración con reranking léxico. Según la model card, supera al modelo aislado de IndicXlit en los doce idiomas por márgenes de 4,2 a 14,8 puntos en el test de Aksharantar, aunque el paquete completo de IndicXlit (con reranking sobre listas de millones de palabras) queda a la par o por delante en varios idiomas.

Su relevancia actual reside en el despliegue edge: permite ofrecer entrada de texto en escrituras índicas en cualquier página web sin infraestructura de servidor, sin latencia de red y sin exponer datos del usuario. Está pensado para teclados virtuales, formularios y aplicaciones de accesibilidad donde el usuario escribe en transliteración latina y necesita ver el resultado en su escritura nativa en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo neuronal de transliteración con reranking léxico; detalles no publicados en la información disponible) |
| Parametros totales | 0,8M o 1,2M por idioma (a 4 bits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera a nivel de palabra) |
| Tipos de cuantizacion | 4 bits (formato q4, comprimido con gzip) |
| Idiomas soportados | Hindi, tamil, marathi, bengali, urdu, kannada, telugu, malayalam, gujarati, punjabi, odia, assamese (12 idiomas); inglés como idioma de entrada romanizada |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario del runner: `model.q4.gz`, `model.json.gz`, `words.bin.gz`, `rerank.json`; runner en JavaScript (`translit.js`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo neuronal (número de capas, tipo de transformer, mecanismo de atención). Lo que sí se documenta es el pipeline completo: un modelo neuronal diminuto que genera candidatos de transliteración, combinado con una lista de palabras comunes y un fichero de reranking que ajusta la selección final. El runner `translit.js` implementa la inferencia en JavaScript puro, lo que implica que el modelo está disenado para ejecutarse con operaciones matriciales ligeras compatibles con el runtime del navegador.

El entrenamiento se realizó sobre los datasets ai4bharat/Aksharantar (corpus de transliteración) y ai4bharat/IndicCorpV2 (corpus monolingüe índico). No se especifica el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO; dado el tamano del modelo y la tarea, es probable que se trate de entrenamiento supervisado sobre pares romanizado-escritura nativa, pero este dato no está confirmado en la información proporcionada. La innovación técnica destacable es la compresión extrema: cada idioma cabe en menos de 1 MB incluyendo runner, modelo, lista de palabras y reranking, lo que permite cargarlo desde cualquier host estático.

## Capacidades

- Transliteración de palabras romanizadas a la escritura nativa de 12 idiomas índicos, con coincidencia exacta top-1 en el test de Aksharantar.
- Generación de hasta 8 candidatos alternativos por palabra (`tr.word(w).candidates`), cada uno con indicador de si pertenece a la lista de palabras comunes (`inList`), útil para teclados con sugerencias.
- Procesamiento a nivel de texto completo (`tr.text(s)`): convierte cada secuencia de letras latinas y preserva espacios, dígitos, puntuación y texto ya escrito en la escritura nativa.
- Ejecución íntegra en el navegador del cliente, sin envío de datos a servidores.
- Soporte de urdu con escritura de derecha a izquierda (requiere `dir="rtl"` en el elemento de salida).
- Carga de múltiples idiomas simultáneamente en una misma página mediante llamadas independientes a `Transliterator.load`.
- Funcionamiento en Node.js 18 o superior para uso fuera del navegador.
- No soporta generación de texto libre, razonamiento, código, matemáticas, visión, tool calling ni agentes; es un modelo de tarea única.

## Casos de uso

- Teclados virtuales y campos de entrada web: el usuario escribe en transliteración latina y ve la conversión en su escritura nativa en tiempo real, con los 8 candidatos del modelo mostrados como sugerencias. Adecuado por su latencia nula (inferencia local) y su tamano inferior a 1 MB.
- Formularios de registro y check-out en comercio electrónico para usuarios índicos: permite aceptar nombres y direcciones en escritura nativa sin que el usuario cambie de teclado ni instale software, manteniendo los datos personales en el dispositivo.
- Aplicaciones de accesibilidad: personas que solo manejan teclados latinos pueden redactar contenido en hindi, tamil o bengali sin aprender la distribución de la escritura nativa.
- Herramientas de publicación de contenido (CMS, blogs, redes sociales): conversión de borradores romanizados a escritura nativa antes de publicar, con revisión de candidatos alternativos para nombres propios o palabras ambiguas.
- Aplicaciones offline o de baja conectividad: al no requerir red tras la carga inicial de los ficheros estáticos, funciona en escenarios con conectividad intermitente o en instalaciones de escritorio empaquetadas con Electron.
- Procesamiento por lotes en Node.js: normalización de corpus romanizados a escritura nativa en pipelines de datos, usando el runner desde Node 18 sin dependencias de Python.
- Privacidad en entornos sanitarios o legales: transcripción de nombres y términos en escritura nativa sin que el texto abandone el dispositivo del usuario, cumpliendo requisitos de tratamiento local de datos.

## Benchmarks y rendimiento

Resultados en el test de Aksharantar (AI4Bharat), coincidencia exacta top-1 contra cualquier grafía de referencia, mismas palabras y mismo scorer para todos los sistemas. Intervalos del 95% por bootstrap con 2.000 remuestras pareadas. Medido por Udgam Labs entre el 28 de octubre y el 4 de noviembre de 2026.

| Idioma | Palabras de test | Lekhani (top-1) | Modelo aislado de IndicXlit | Diferencia (intervalo 95% pareado) |
|---|---:|---:|---:|---|
| Telugu | No disponible | 81% | No disponible | +4,2 a +14,8 puntos (rango global) |
| Odia | No disponible | 50% | No disponible | +4,2 a +14,8 puntos (rango global) |
| Marathi | No disponible | 70,9% | No disponible | +4,2 a +14,8 puntos (rango global) |
| Resto de idiomas | No disponible | No disponible | No disponible | +4,2 a +14,8 puntos (rango global) |

La model card indica que Lekhani supera al modelo aislado de IndicXlit en los doce idiomas por un margen de 4,2 a 14,8 puntos, pero el paquete completo de IndicXlit (con reranking sobre listas de millones de palabras en memoria) queda a la par o por delante en varios idiomas. Los porcentajes por idioma distintos de Telugu (81%), Odia (50%) y Marathi (70,9%) no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks en la información disponible para otras tareas (no aplica MMLU, HumanEval ni GSM8K por tratarse de un modelo de transliteración).

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU dentro del navegador o en Node.js, sin requisitos de GPU.
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Cabe en cualquier dispositivo con un navegador moderno: móviles de gama baja, tablets y equipos de escritorio. El peso por idioma es inferior a 1 MB (gzip).
- Opciones de despliegue: cualquier host estático (GitHub Pages, Netlify, S3, CDN propia) sirviendo `translit.js` y la carpeta del idioma; también carga directa desde Hugging Face mediante `resolve/main/`; y ejecución en Node.js 18+.
- Latencia y throughput: no se publican cifras concretas; la inferencia es local y opera a nivel de palabra, por lo que la latencia percibida es la de una actualización de interfaz de usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Aksharantar | Licencia | Despliegue |
|---|---|---|---|---|---|
| Lekhani | 0,8M–1,2M por idioma (4 bits) | No disponible (nivel de palabra) | Top-1 50%–81% según idioma; supera a IndicXlit aislado en 12 idiomas | Apache 2.0 | Navegador, Node.js, host estático |
| IndicXlit (modelo aislado) | No disponible | No disponible | Inferior a Lekhani en los 12 idiomas (4,2–14,8 puntos) | No disponible | Python |
| IndicXlit (paquete completo con reranking) | No disponible | No disponible | A la par o por delante de Lekhani en varios idiomas | No disponible | Python, con listas de millones de palabras en memoria |

La ventaja diferencial de Lekhani frente a IndicXlit es el despliegue: el paquete completo de IndicXlit requiere Python y memoria para listas léxicas de millones de palabras, mientras que Lekhani cabe en menos de 1 MB y corre en el cliente. No se dispone de datos de otros transliteradores comparables en la información proporcionada.

## Limitaciones y advertencias

- Tarea única: no genera texto, no razona, no responde preguntas ni procesa código; cualquier uso fuera de la transliteración de palabras no está soportado.
- Precisión limitada: en Odia solo acierta el primer candidato en el 50% de las palabras del test; para nombres propios, neologismos y palabras fuera de la lista común la precisión será menor que la reportada.
- El rendimiento reportado procede de mediciones del propio autor (Udgam Labs); no se han verificado de forma independiente en la información disponible.
- La comparación con IndicXlit usa el modelo aislado de este último; el paquete completo de IndicXlit queda a la par o por delante en varios idiomas, por lo que la ventaja de Lekhani es de despliegue, no absoluta en calidad.
- Idiomas soportados limitados a los doce listados; no cubre otras lenguas índicas ni variantes dialectales no entrenadas.
- La lista de idiomas de la model card incluye 12 lenguas índicas más inglés, pero el campo de idiomas del repositorio solo declara `hi` y `en`; conviene verificar la disponibilidad real de cada carpeta antes de integrar.
- El formato de pesos es propietario del runner (`model.q4.gz`, `model.json.gz`, `words.bin.gz`, `rerank.json`); no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita su integración en stacks de inferencia convencionales.
- Para urdu es obligatorio configurar `dir="rtl"` en el elemento de salida; de lo contrario la representación será incorrecta.
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo diminuto entrenado sobre corpus de AI4Bharat conviene revisar las condiciones de esos datasets para usos derivados.
- No se documentan sesgos específicos ni tasas de alucinación; al operar a nivel de palabra, el riesgo principal es la elección de una grafía incorrecta entre los candidatos, no la invención de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/Lekhani
- Demo en el navegador (Space): https://huggingface.co/spaces/udgamlabs/Lekhani
- Página del modelo en Udgam Labs: https://udgamlabs.com/models/lekhani
- Informe técnico: https://udgamlabs.com/research/lekhani
- Dataset Aksharantar (AI4Bharat): https://huggingface.co/datasets/ai4bharat/Aksharantar
- Dataset IndicCorpV2 (AI4Bharat): https://huggingface.co/datasets/ai4bharat/IndicCorpV2
- Paper de referencia citado en los tags (arXiv:2205.03018): https://arxiv.org/abs/2205.03018
