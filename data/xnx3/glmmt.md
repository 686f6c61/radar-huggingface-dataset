# xnx3/glmmt

## Resumen

GLMMT-1.8B-Q4_K_M es un modelo de traducción multilingüe de 1,8 mil millones de parámetros publicado por el usuario xnx3 en Hugging Face. Está construido sobre los pesos de Tencent Hunyuan Hy-MT3-1.8B, con el vocabulario ampliado y pesos adicionales añadidos, y se distribuye en formato GGUF con cuantización Q4_K_M (tamaño de repositorio de 3,4 GB). Su objetivo no es la generación de texto general, sino actuar como motor de traducción detrás de una API HTTP compatible con translate.js.

El modelo está pensado para integrarse en el servicio `translate-model`, que expone un endpoint `/translate.json` y añade lógica de servidor: anotación de fragmentos con etiquetas MARK, diccionarios personalizados con pesos, traducción contextual por grupos de nodos, preservación de formatos (URLs, correos, identificadores), verificación de números y división automática de textos largos en segmentos de 512 tokens. Según la model card, el autor aplicó ajustes específicos en el cálculo de atención de las capas 16 y 24, por lo que el sistema completo se describe como un modelo híbrido más que como un modelo aislado.

Es relevante porque ofrece una alternativa ligera y de licencia Apache 2.0 para traducción automática en producción, con soporte declarado de 101 idiomas objetivo y despliegue posible tanto en GPU (NVIDIA y MetaX) como en CPU sin GPU, incluyendo un paquete ejecutable para Windows 10/11.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta `hunyuan_v1_dense`), derivado de Tencent Hunyuan Hy-MT3-1.8B |
| Parámetros totales | 1.791.084.544 (~1,8 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explícita; la API divide textos largos en segmentos de 512 tokens |
| Tipos de cuantización | GGUF Q4_K_M (con imatrix) |
| Idiomas soportados | 101 idiomas objetivo según la model card; metadatos de idioma en el Hub: `zh`, `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de los pesos de Tencent Hunyuan Hy-MT3-1.8B, una arquitectura transformer densa identificada en los tags como `hunyuan_v1_dense`. Sobre esa base, el autor amplió el vocabulario y añadió pesos relacionados para adaptar el modelo a las necesidades de translate.js. La cuantización publicada es Q4_K_M con imatrix, lo que reduce el peso a 3,4 GB de repositorio.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card sí menciona ajustes dirigidos en el cálculo de atención de las capas 16 y 24 para mejorar la precisión, así como mecanismos adicionales de reconocimiento y algoritmos en el servidor, de modo que el comportamiento final depende de la combinación de modelo y servicio HTTP.

## Capacidades

- Traducción multilingüe con 101 idiomas objetivo, incluyendo chino simplificado y tradicional, inglés, español, francés, alemán, japonés, árabe, hindi, coreano y muchos otros.
- Anotación de fragmentos mediante etiquetas MARK en el texto origen, con localización del fragmento correspondiente en la traducción, coordenadas y puntuación de confianza.
- Diccionarios personalizados por tarea con pesos: sobrescritura dura (`weight=1`), candidato blando (`0 < weight < 1`) e ignorar entrada (`weight=0`), con soporte de alias `término canónico|alias`.
- Traducción contextual por grupos de nodos (`words`) con contexto previo (`context.before`) y ordenación por orden de lectura en la traducción.
- Preservación de formatos: URLs, direcciones de correo, nombres de fichero, identificadores estándar y puntos numéricos.
- Reverificación de números, escritura forzada de terminología y tratamiento de nombres de empresa completos a nivel de servidor.
- Preservación segura de caracteres fuera de vocabulario, caracteres raros y emoji, sin emitir `<unk>`.
- División automática de textos largos en fronteras de frase con presupuesto de 512 tokens por segmento.
- Exposición mediante API HTTP (`POST /translate.json`) con datos de formulario y respuestas JSON UTF-8.
- No se declaran capacidades de generación de código, razonamiento general, visión, tool calling ni modo de pensamiento; el modelo está orientado exclusivamente a traducción.

## Casos de uso

- Localización de sitios web y aplicaciones: el modelo puede traducir cadenas de interfaz hacia cualquiera de los 101 idiomas objetivo a través de `/translate.json`, manteniendo intactos URLs, correos e identificadores gracias a la preservación de formatos.
- Traducción de documentación técnica con terminología fija: usando el diccionario personalizado con `weight=1` se fuerza la traducción exacta de términos de producto, y con pesos intermedios el modelo elige el candidato según el contexto de la frase.
- Atención al cliente multilingüe: la API admite conversaciones y textos de entrada en forma de cadena o array JSON, lo que permite traducir mensajes de usuario y respuestas de soporte en tiempo real en un servicio backend.
- Traducción de contenido editorial largo: la división automática en segmentos de 512 tokens en fronteras de frase permite procesar artículos y documentos sin truncamientos manuales.
- Resaltado y correspondencia de términos en interfaces de estudio o revisión: la anotación MARK devuelve coordenadas y confianza del fragmento traducido, útil para resaltar la palabra equivalente en herramientas de aprendizaje de idiomas o de control de calidad de traducciones.
- Procesamiento de textos con emoji y caracteres raros: la preservación segura sin `<unk>` lo hace adecuado para redes sociales, chats y contenidos informales donde aparecen símbolos fuera de vocabulario.
- Despliegue en entornos sin GPU: el paquete ejecutable para Windows 10/11 y la ejecución en CPU permiten usar el modelo en estaciones de trabajo o servidores sin acelerador, con la contrapartida de menor rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q4_K_M ocupa 3,4 GB, por lo que la inferencia con esa cuantización requiere del orden de 3 a 4 GB de memoria, más el overhead de contexto y del servidor.
- GPU recomendadas: la model card menciona ejecución en GPU NVIDIA y MetaX, sin especificar modelos concretos; no se detallan GPUs recomendadas.
- GPU de consumo: con una cuantización Q4_K_M de 1,8 B de parámetros, el modelo es compatible con GPUs de consumo con al menos 4 a 6 GB de VRAM, aunque no se confirma una lista oficial.
- Despliegue: servicio HTTP `translate-model` (por ejemplo en `http://127.0.0.1:8047`); paquete ejecutable `glmmt.exe` para Windows 10/11 que usa CPU por defecto y no emplea la GPU aunque esté presente. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLMMT-1.8B-Q4_K_M | ~1,8 B | Segmentos de 512 tokens en la API | Traducción multilingüe (101 idiomas) + API | Apache 2.0 | GGUF en Hugging Face + ejecutable Windows |
| Tencent Hunyuan Hy-MT3-1.8B | ~1,8 B | No disponible | Traducción (modelo base del que deriva GLMMT) | No disponible en la información | No disponible en la información |
| Otros modelos de traducción de ~1-2 B | No disponible | No disponible | Traducción | No disponible | No disponible |

La información disponible solo permite comparar GLMMT con su modelo base declarado, Hunyuan Hy-MT3-1.8B; no se proporcionan datos de rendimiento ni de contexto de alternativas concretas.

## Limitaciones y advertencias

- El modelo está especializado en traducción; no debe esperarse buen rendimiento en generación de texto general, código, matemáticas o razonamiento.
- La model card advierte de que el sistema completo es híbrido: parte de la precisión depende de ajustes en las capas 16 y 24 y de lógica de servidor, por lo que usar únicamente los pesos GGUF sin el servicio `translate-model` puede degradar los resultados.
- El paquete de Windows usa CPU por defecto y no aprovecha la GPU aunque esté disponible; la adaptación a GPU varía y el autor remite a contacto por correo para despliegue en GPU.
- La lista de 101 idiomas objetivo se obtiene de `/language.json` de la API; los metadatos del Hub solo declaran `zh` y `en`, por lo que la cobertura real de cada idioma no está verificada en la información disponible.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de traducción, el riesgo principal es la traducción inexacta o la pérdida de matices en idiomas de bajos recursos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Hunyuan Hy-MT3-1.8B, cuya licencia no se detalla en la información disponible.
- El contexto se gestiona por segmentos de 512 tokens en la API; traducciones que dependan de contexto más allá de un segmento pueden perder coherencia.
- El modelo tiene muy poca tracción en el Hub (426 descargas y 1 like en el momento de la consulta), por lo que la validación comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/xnx3/glmmt
- Paquete ejecutable Windows: https://huggingface.co/xnx3/glmmt/resolve/main/glmmt.exe
- translate.js en GitHub: https://github.com/xnx3/translate
- translate.js en Gitee: https://gitee.com/mail_osc/translate
