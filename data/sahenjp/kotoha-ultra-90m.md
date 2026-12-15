# sahenjp/kotoha-ultra-90m

## Resumen

Kotoha Ultra 90M es un modelo de lenguaje compacto de 90,45 millones de parámetros desarrollado por sahenjp, diseñado específicamente para la conversión de kana a kanji (kana-kanji) en japonés dentro de un método de entrada (IME). Su función es seleccionar el candidato de conversión correcto aprovechando el contexto anterior y posterior del texto, ejecutando la inferencia localmente en el dispositivo del usuario.

El modelo se distribuye en formato GGUF con dos cuantizaciones (Q8_0 y Q4_K_M) y está pensado para integrarse en Kotoha, el IME de código abierto del mismo autor. Con apenas 90 millones de parámetros y un tamaño de archivo de entre 58,9 MiB y 94,4 MiB, está optimizado para funcionar en hardware modesto sin depender de servicios en la nube, lo que lo hace relevante para aplicaciones de escritura japonesa con requisitos de privacidad y baja latencia.

La información pública disponible es limitada: no se especifican la arquitectura interna, la longitud de contexto, la licencia ni los datos de entrenamiento. El modelo está etiquetado únicamente para el idioma japonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 90.450.432 |
| Parámetros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | japonés (ja) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo (tipo de transformer, número de capas, dimensión de las capas de atención, mecanismo de atención, etc.) en la información disponible. Tampoco consta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La única información técnica relevante es que el modelo está orientado a la tarea de selección de candidatos en conversión kana-kanji con contexto, y que se ejecuta localmente mediante inferencia sobre pesos GGUF. El tamaño de 90,45 millones de parámetros y las cuantizaciones disponibles (Q8_0 de 94,4 MiB y Q4_K_M de 58,9 MiB) indican un diseño orientado a dispositivos con recursos limitados.

## Capacidades

- Selección de candidatos de conversión kana-kanji en japonés utilizando el contexto anterior y posterior del texto.
- Inferencia local en el dispositivo, sin necesidad de conexión a servicios externos.
- Integración con el IME Kotoha mediante la opción de conversión con IA local.
- Compatibilidad con dos niveles de cuantización para ajustar el uso de memoria.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: únicamente japonés según los metadatos.

## Casos de uso

- Escritura japonesa en el escritorio con Kotoha: el modelo se carga en el IME y selecciona el candidato de kanji más probable para cada segmento de kana introducido, mejorando la precisión frente a diccionarios estáticos al considerar el contexto de la frase.
- Procesamiento de texto en dispositivos con poca memoria: la cuantización Q4_K_M (58,9 MiB) permite ejecutar la conversión en equipos con RAM limitada o en portátiles antiguos sin GPU dedicada.
- Aplicaciones de privacidad estricta: al ejecutarse localmente, el texto del usuario no sale del dispositivo, lo que resulta adecuado para entornos corporativos o personales con requisitos de confidencialidad.
- Integración en pipelines de edición de texto japonés: el modelo puede incorporarse a editores o herramientas de transcripción que necesiten desambiguar homófonos kana-kanji en función del contexto.
- Corrección de conversiones ambiguas en documentos: al disponer de contexto anterior y posterior, puede resolver casos donde un mismo kana admite varios kanji válidos según la frase.
- Prototipado de IME personalizados: desarrolladores que construyan métodos de entrada japoneses pueden usar el modelo como componente de conversión neural sin infraestructura de servidor.
- Evaluación de modelos compactos para tareas lingüísticas japonesas: sirve como referencia de un modelo de 90M parámetros especializado en una tarea concreta de procesamiento de lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 95 MiB con Q8_0 y 59 MiB con Q4_K_M, más el overhead del runtime de inferencia GGUF.
- GPU recomendadas: no se especifican; por el tamaño del modelo, la inferencia en CPU es viable y no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos unos cientos de MiB de memoria libre; también funciona en CPU.
- Opciones de despliegue: el modelo se usa dentro del IME Kotoha con soporte de inferencia GGUF; no se documentan otros runtimes (llama.cpp, Ollama, vLLM, TGI) en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No disponible.

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no se puede confirmar si se permite el uso comercial; conviene contactar con el autor antes de integrarlo en productos.
- El modelo está restringido al idioma japonés; no se documenta soporte para otros idiomas.
- No se conocen la longitud de contexto ni el comportamiento fuera de la tarea de conversión kana-kanji; no debe asumirse como un modelo de propósito general.
- No hay datos publicados sobre sesgos, tasas de alucinación o evaluación de calidad de las conversiones.
- El modelo está diseñado para funcionar dentro de Kotoha; su uso fuera de ese IME no está documentado.
- Al ser un modelo de 90M parámetros, su capacidad de razonamiento y conocimiento general es muy limitada en comparación con modelos de mayor tamaño.
- La información del repositorio es escasa (0 descargas, 0 likes en el momento de la consulta) y no hay pipeline declarado en el Hub.

## Enlaces

- Hugging Face: https://huggingface.co/sahenjp/kotoha-ultra-90m
- Repositorio del IME Kotoha: https://github.com/sahenjp/kotoha
