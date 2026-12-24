# x6nux/laya-ad

## Resumen

`laya-ad` es un clasificador de texto en chino (zh) especializado en la detección de spam y publicidad, desarrollado por el usuario `x6nux` sobre el modelo base `convaiinnovations/laya-multilingual`. Su función es actuar como filtro de primera línea ("初筛", cribado inicial) en plataformas de conversación: clasifica mensajes como publicidad o contacto comercial no deseado frente a conversación normal, y además puede responder preguntas estructuradas de opción múltiple y de puntuación de gravedad mediante instrucciones y criterios definidos en la petición.

La versión actual es la v3.3, una revisión correctiva respecto a la v3.2 centrada en reducir los falsos positivos en discusiones técnicas, stickers y datos de contacto. Se apoya en la arquitectura "Scan Wide" destilada de un profesor v3.0 sobre el vocabulario de Laya multilingual, combinando rasgos de forma del carácter (glifos), lectura fonética (pinyin) y semántica del texto completo, sin necesidad de un modelo docente ni de un LLM externo en inferencia.

Es relevante porque ofrece un clasificador pequeño (316,46 MB en FP32) que se ejecuta en CPU, con API HTTP y contenedor Docker propios, y con métricas de validación explícitas sobre umbrales de decisión. La documentación advierte de que solo debe usarse para cribado inicial y que requiere revisión secundaria antes de aplicar cualquier sanción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Scan Wide (destilación del profesor v3.0 sobre el vocabulario de Laya multilingual), con interacción de glifos, pinyin y semántica de texto completo; requiere el código de inferencia `laya-scan-6` v3.3 |
| Parámetros totales | No disponible (el tamaño de pesos FP32 es de 316,46 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens para `state`; presupuesto adicional de 8.192 tokens para preguntas y plantillas; sin truncado (error si se supera). Las ramas de corrección de stickers y datos de contacto exigen ≤ 1.024 tokens tras eliminar ejemplos de referencia |
| Tipos de cuantización | Solo FP32 (316,46 MB), FP16 y BF16 (158,76 MB cada uno). No se soportan FP8, INT8 ni INT4 |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, organizados en directorios por precisión (`v3.3/fp32`, `v3.3/fp16`, `v3.3/bf16`) |

## Arquitectura y entrenamiento

La arquitectura Scan Wide combina tres tipos de señal: características de forma de carácter (glifos, con rasgos derivados de Noto Sans SC), características fonéticas (pinyin, mediante `pypinyin` y `pinyin-data`) y representación semántica del texto completo. El modelo se entrenó por destilación desde un profesor v3.0 y usa el vocabulario de `convaiinnovations/laya-multilingual`. No se detallan el número de tokens de entrenamiento ni la composición del conjunto de datos.

El modelo responde a un esquema estructurado de preguntas y criterios pasado en la petición (`is_ad`, `severity`, etc.) con tipos de respuesta `choice`, `noul` y `score`. Esto permite alinear el clasificador con las definiciones de política del operador sin reentrenar. En la v3.3 se añadieron rutas específicas para distinguir contenido de referencia de contenido del remitente, corregir stickers y datos de contacto, y aplicar corrección de atribución en conversaciones multiusuario cuando se pasa un JSON estructurado con hablantes explícitos. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Clasificación binaria de spam/publicidad frente a conversación normal en chino, con probabilidades por clase (`answers.is_ad.probabilities.ad`).
- Respuesta a preguntas de opción múltiple (`choice`), de múltiples opciones `noul` y de puntuación (`score`) definidas en tiempo de inferencia mediante `instructions` y `criteria`.
- Puntuación de gravedad con cuatro niveles de referencia: inofensivo, promoción leve, captación evidente, y fraude, pornografía o flood malicioso.
- Detección de publicidad y de datos de contacto en mensajes de hasta 1.024 tokens (rama especializada).
- Distinción entre discusión sobre publicidad o citas de terceros y solicitud propia del remitente.
- Corrección de atribución en hilos multiusuario a partir de JSON estructurado con hablantes.
- Entrada de `state` como texto completo, cadena XML, objeto o array JSON, con límite de 8.192 tokens sin truncado.
- API HTTP propia con autenticación por clave y consola de administración; despliegue en Docker sobre CPU (linux/amd64).
- No realiza reconocimiento de imágenes ni de stickers: opera sobre descripciones textuales.

## Casos de uso

- Moderación de chats y grupos en chino: el modelo clasifica mensajes de hasta 8.192 tokens y devuelve una probabilidad de publicidad que permite aplicar umbrales (0,85 para casos de alto riesgo, 0,95 para casos normales) antes de una revisión humana obligatoria.
- Cribado previo de solicitudes de registro o mensajes de primer contacto en plataformas de comunidad: la rama de datos de contacto detecta números de teléfono o identificadores de contacto promocionados, con la advertencia documentada de que los contactos legítimos aún pueden ser marcados y que esos falsos positivos tienen puntuación de gravedad inferior a 2.
- Detección de fraude en mensajes de "trabajo a tiempo parcial" con reclamo de comisiones por tarea, escenario presente en el ejemplo de la API y encuadrado en el nivel de gravedad más alto.
- Filtrado de captación en discusiones técnicas: la v3.3 reduce los falsos positivos cuando los usuarios discuten sobre publicidad o citan anuncios de terceros, lo que permite moderar foros donde el tema de conversación es precisamente el marketing espacial.
- Procesamiento por lotes con análisis de conversaciones multiusuario: pasando un JSON estructurado con hablantes explícitos se aplica la corrección de atribución, adecuada para hilos extensos donde solo uno de los participantes está promocionando.
- Clasificación con definiciones de política personalizadas: usando `instructions` y `criteria` por petición se pueden redefinir los criterios de publicidad sin reentrenar el modelo, útil para equipos con reglas de comunidad propias.
- Servicio local sin GPU: el contenedor CPU con 2 núcleos físicos soporta peticiones de 8.192 tokens de estado más 3.797 tokens de pregunta y plantilla con P50 de 204,47 ms y P95 de 219,79 ms en validación local, apropiado para despliegues en infraestructura sin acelerador.

## Benchmarks y rendimiento

Los datos publicados son una evaluación de rejilla sobre 4.175 registros de publicidad y 3.786 registros normales, con umbral alto ≥ 0,85 y umbral normal ≥ 0,95, cuatro preguntas, sin segunda revisión. La tasa de falsos positivos usa los registros normales como denominador.

| Versión y peso | ≥ 0,85: recall / falsos positivos | ≥ 0,85: no detectados / falsos positivos (n.º) | ≥ 0,95: recall / falsos positivos | ≥ 0,95: no detectados / falsos positivos (n.º) |
|---|---|---|---|---|
| v3.2 FP32 (control) | 99,21 % / 6,92 % | 33 / 262 | 99,16 % / 6,26 % | 35 / 237 |
| v3.3 FP32, FP16, BF16 (cada uno) | 99,19 % / 4,04 % | 34 / 153 | 99,16 % / 3,80 % | 35 / 144 |

Validaciones adicionales de la v3.3 en FP32:

- Prueba ciega sintética de discusión técnica y datos de contacto: 80 pares de núcleo con dos juegos de instrucciones (160 pares). Con umbral 0,85: 22 falsos positivos y 4 no detectados; con umbral 0,95: 18 falsos positivos y 8 no detectados. Las puntuaciones de gravedad de esos falsos positivos fueron inferiores a 2.
- 48 pares sintéticos de hasta casi 8K tokens (diálogos, JSON, XML y varias turns de historial): 35/48 y 34/48 anuncios detectados, con 2/48 falsos positivos en ambos casos.
- 24 pares de núcleo con dos tipos de contexto multiusuario largo (uno con anuncios de terceros mezclados): 46/48 y 44/48 anuncios detectados, con 2/48 falsos positivos en ambos casos.
- Latencia: Windows, Ryzen 7 9700X con dos núcleos físicos y 16 GB de memoria de proceso, HTTP autenticado local en serie con caché desactivada, 120 peticiones sintéticas de 8.192 tokens de estado más 3.797 de pregunta y plantilla. P50 204,47 ms, P95 219,79 ms, máximo 225,12 ms.
- Conjunto adicional de 1.518 retos sintéticos evaluados por precisión, no incluido en la tabla.
- En el histórico, el corte más largo es de 751 tokens: no constituye una prueba ciega en producción.

## Requisitos de hardware

- Inferencia en CPU: el despliegue oficial es un contenedor Docker linux/amd64 que ejecuta en CPU; la validación de latencia se hizo con dos núcleos físicos y 16 GB de memoria de proceso.
- Memoria: los pesos ocupan 316,46 MB en FP32 y 158,76 MB en FP16 o BF16; no se publica un requisito mínimo de RAM ni de VRAM.
- GPU: no se documentan GPU recomendadas ni requisitos de VRAM para aceleración.
- Cabe en GPU de consumo por el tamaño de pesos, pero la información disponible no incluye pruebas en GPU.
- Opciones de despliegue: imagen `ghcr.io/x6nux-oss/laya-ad:v3.3` con volumen `/data`, variables `LAYA_MODEL_VERSION`, `LAYA_MODEL_PRECISION`, `LAYA_AUTO_DOWNLOAD`, `LAYA_ADMIN_USERNAME`, `LAYA_ADMIN_PASSWORD` y `LAYA_API_KEY`. En modo offline, montar el directorio de precisión en `/data/models/ad-clf/v3.3/<precision>/`.
- No es compatible con el pipeline genérico de Transformers ni con llama.cpp, Ollama o vLLM: requiere el código de inferencia propio `laya-scan-6` v3.3.
- Latencia observada: P50 204,47 ms y P95 219,79 ms en serie sobre CPU local con peticiones de entorno 12K tokens combinados; no es una garantía para contenedor, concurrencia o arranque en frío.
- Los directorios `code/` del repositorio son una instantánea antigua; la versión vigente del servicio está en GitHub.

## Comparativa con modelos similares

No se han publicado comparativas frente a modelos de detección de spam comparables en la información disponible. La única referencia interna es la evolución propia del modelo:

| Aspecto | v3.2 (control FP32) | v3.3 (FP32, FP16, BF16) |
|---|---|---|
| Recall a umbral 0,85 | 99,21 % | 99,19 % |
| Falsos positivos a umbral 0,85 | 6,92 % | 4,04 % |
| Recall a umbral 0,95 | 99,16 % | 99,16 % |
| Falsos positivos a umbral 0,95 | 6,26 % | 3,80 % |
| Estado | archivada | vigente |

Otras versiones del repositorio, v3.0 y v3.2, se conservan como archivo histórico; la v3.1 fue retirada. No hay datos disponibles de terceros para comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo debe usarse para cribado inicial: la documentación indica explícitamente que hay que revisar antes de aplicar sanciones.
- Se certifica únicamente para chino (zh); el comportamiento en otros idiomas no está evaluado.
- No reconoce imágenes ni stickers por sí mismo: necesita el texto o una descripción textual.
- Las mejoras de corrección de stickers y datos de contacto requieren texto y sticker o dato de contacto presentes, ≤ 1.024 tokens tras quitar ejemplos de referencia, y que la petición no haya tomado la rama de historial multiusuario largo.
- La corrección de atribución en conversaciones multiusuario depende de un JSON estructurado con hablantes explícitos.
- El modelo no está calibrado para distribuciones reales distintas del conjunto de rejilla: la evaluación más larga usó 751 tokens y no es una prueba ciega en producción.
- Se publican falsos positivos en contactos legítimos y no detectados en captación sutil, incluso con las rutas especializadas.
- Los falsos positivos pueden variar entre FP32, FP16 y BF16 aunque los recuentos de cribado coincidan; el servicio no cambia de precisión automáticamente.
- No se admiten cuantizaciones FP8, INT8 ni INT4: cualquier configuración anterior con esos valores debe migrarse a `fp32` antes de actualizar.
- El repositorio no funciona con el pipeline estándar de Transformers; sin el código `laya-scan-6` v3.3 los pesos no son utilizables directamente.
- La latencia publicada corresponde a un equipo concreto con dos núcleos y peticiones sintéticas; no cubre contenedor, concurrencia ni arranque en frío.
- La entrada supera el límite de 8.192 tokens de `state` o el de 8.192 tokens adicionales de preguntas y plantillas produce error en lugar de truncado: los mensajes largos deben trocearse por parte del sistema llamante.
- La licencia Apache-2.0 permite uso comercial; se recomienda conservar las menciones de dependencia de Noto Sans SC (SIL OFL 1.1), `pypinyin` y `pinyin-data` (MIT).
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de adopción en producción más allá de la documentada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/x6nux/laya-ad
- Repositorio del proyecto (v3.3): https://github.com/x6nux-oss/laya-ad/tree/v3.3
- Guía de despliegue: https://github.com/x6nux-oss/laya-ad/blob/v3.3/laya-server/README.zh-CN.md
- Resumen de evaluación (`performance.json`): https://huggingface.co/x6nux/laya-ad/blob/main/performance.json
- Manifiesto de ficheros y cubsumas (`release_manifest.json`): https://huggingface.co/x6nux/laya-ad/blob/main/release_manifest.json
- Pesos FP32 v3.3: https://huggingface.co/x6nux/laya-ad/tree/v3.3/fp32
- Pesos FP16 v3.3: https://huggingface.co/x6nux/laya-ad/tree/v3.3/fp16
- Pesos BF16 v3.3: https://huggingface.co/x6nux/laya-ad/tree/v3.3/bf16
- Versión v3.2 archivada: https://huggingface.co/x6nux/laya-ad/tree/v3.2
- Versión v3.0 archivada: https://huggingface.co/x6nux/laya-ad/tree/v3.0-variants
- Licencia: https://huggingface.co/x6nux/laya-ad/blob/main/LICENSE
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Noto Sans SC (glifos): https://github.com/notofonts/noto-cjk
- pypinyin: https://github.com/mozillazg/python-pinyin
- pinyin-data: https://github.com/mozillazg/pinyin-data
