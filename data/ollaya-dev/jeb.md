# ollaya-dev/jeb

## Resumen

jeb es un paquete de modelos de decisión publicado por ollaya-dev dentro del ecosistema Ollaya, un runtime que ejecuta modelos de decisión abiertos en local siguiendo el mismo planteamiento que Ollama aplica a los LLM: preguntas tipadas de entrada y respuestas calibradas de salida, expuestas mediante una API compatible con TypeSafe. El repositorio no contiene pesos propios: únicamente incluye los ficheros derivados (`decision.json` y `calibration.json`) que describen el prompt, las etiquetas de opción y los parámetros de llama.cpp para cada variante.

El modelo subyacente es la familia jebadiah de frontier-infra (Jason Brashear, AINode), distribuida en tres tamanos: 4B, 9B y 27B, todos en formato GGUF y ejecutados sobre llama.cpp. La tarea declarada es clasificación de texto orientada a decisión, con la etiqueta "system-one" y "decision-model", lo que sugiere un uso como clasificador de opciones cerradas en lugar de generador abierto.

La relevancia actual radica en su enfoque de inferencia local, verificable y reproducible: el runner de Ollaya declara paridad numérica con llama-server stock (build b11146) sobre CUDA en RTX 4090, con diferencias de logits de opción dentro de 7.7e-6 y de probabilidades dentro de 2.4e-6 en 494 preguntas por modelo. La licencia Apache-2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base jebadiah, sin detalle arquitectónico en la información) |
| Parametros totales | 4B, 9B y 27B según variante |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (4B y 9B), Q4_K_M (27B) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos alojados en repositorios upstream; este repo solo contiene JSON derivados) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base jebadiah: la model card no detalla si se trata de un transformer denso, un MoE o una variante híbrida, ni especifica el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO. Lo único documentado es el pipeline de clasificación de texto y la etiqueta "system-one", que apunta a un diseño orientado a decisiones rápidas de opción cerrada.

La innovación destacable no está en el modelo sino en el empaquetado: Ollaya fija cada GGUF a un commit concreto, verifica su sha256 y ejecuta la inferencia con llama.cpp. Cada tag incluye `decision.json` (prompt, etiquetas de opción y ajustes de llama.cpp) y `calibration.json` (temperaturas), y los prompts son idénticos al renderer `jebadiah_prompt.Renderer` del autor en 1.349 prompts de prueba. El repositorio declara librería ONNX en los metadatos de Hugging Face, aunque el runtime efectivo es llama.cpp.

## Capacidades

- Clasificación de texto con salida sobre un conjunto cerrado de opciones definidas en `decision.json`.
- Decisiones calibradas: el sistema aplica temperaturas de `calibration.json` para ajustar las probabilidades de cada opción.
- Ejecución local sobre llama.cpp con backend CUDA.
- API compatible con TypeSafe para integrar las decisiones en aplicaciones tipadas.
- Paridad numérica verificada frente a llama-server stock (build b11146).
- No se documentan capacidades de generación abierta, razonamiento multi-paso, tool calling, visión, audio ni modo thinking.
- Soporte multilingüe: no disponible.

## Casos de uso

- Enrutamiento de peticiones en backend: dado un texto de entrada, el modelo elige entre opciones predefinidas (por ejemplo, categoría de incidencia o cola de procesamiento) con probabilidades calibradas, lo que permite umbrales de confianza explícitos.
- Moderación de contenido por categorías: clasificación en un conjunto fijo de etiquetas con calibración de temperaturas para ajustar la sensibilidad del sistema.
- Triaje de tickets de soporte: asignación automática de prioridad o equipo a partir del texto del ticket, ejecutándose en local sin enviar datos a terceros.
- Clasificación de documentos en pipelines de ingesta: etiquetado de documentos entrantes antes de su almacenamiento o indexación, con el modelo fijado a un commit para reproducibilidad.
- Decisión binaria en agentes: uso como componente "system-one" que resuelve elecciones rápidas (continuar o parar, aceptar o rechazar) dentro de un flujo mayor gestionado por un LLM generativo.
- Validación de pipelines de clasificación: al declarar paridad con llama-server stock, sirve como referencia para comprobar que un despliegue propio de llama.cpp produce las mismas decisiones.
- Despliegue en entornos con requisitos de soberanía de datos: al ejecutarse en local con pesos verificados por sha256, encaja en escenarios donde no se permite inferencia en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de paridad frente a llama-server stock:

| Metrica | Resultado |
|---|---|
| Preguntas evaluadas por modelo | 494 |
| Coincidencia de decisiones | 100% |
| Diferencia maxima en logits de opcion | 7.7e-6 |
| Diferencia maxima en probabilidades | 2.4e-6 |
| Prompts identicos al renderer del autor | 1.349 |
| Hardware de la prueba | CUDA, RTX 4090 |
| Build de llama.cpp de referencia | b11146 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa por tamano y cuantizacion, un 4B en Q8_0 ronda los 4-5 GB, un 9B en Q8_0 los 9-10 GB y un 27B en Q4_K_M los 15-17 GB, sin contar overhead de contexto.
- GPU recomendadas: RTX 4090 (validada en la prueba de paridad); para el 27B en Q4_K_M conviene una GPU con al menos 24 GB de VRAM o reparto entre varias.
- Cabe en GPU de consumo: el 4B y el 9B en Q8_0 caben en tarjetas de 8-12 GB; el 27B en Q4_K_M requiere 24 GB o más.
- Opciones de despliegue: llama.cpp mediante el runtime Ollaya (`ollaya run jeb`), o llama-server stock con los mismos ajustes de `decision.json`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificadores de decisión locales empaquetados con runtime propio), por lo que no es posible establecer una comparación con datos verificables.

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin acceso a los repositorios upstream de frontier-infra, el paquete no es funcional.
- Solo se documentan tres variantes y cuantizaciones concretas (Q8_0 para 4B y 9B, Q4_K_M para 27B); no hay información sobre otras cuantizaciones.
- No se detallan sesgos conocidos, composición del dataset ni evaluación de alucinación; al ser un clasificador de opciones cerradas, el riesgo de alucinación se traslada a la calibración de probabilidades, no a texto libre.
- Idiomas soportados no disponibles: no se puede asumir buen rendimiento fuera del idioma de entrenamiento.
- Longitud de contexto no disponible: limita la planificación de casos con entradas largas.
- La licencia Apache-2.0 del paquete y del modelo upstream permite uso comercial, pero conviene verificar la licencia de los pesos originales en cada repositorio de frontier-infra antes de producción.
- La paridad está verificada contra un build concreto de llama.cpp (b11146); cambios de versión pueden alterar los resultados numéricos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria observable.

## Enlaces

- Repositorio del paquete: https://huggingface.co/ollaya-dev/jeb
- Modelo base 4B: https://huggingface.co/frontier-infra/jebadiah-4b-v2-GGUF
- Modelo base 9B: https://huggingface.co/frontier-infra/jebadiah-9b-v2-GGUF
- Modelo base 27B: https://huggingface.co/frontier-infra/jebadiah-27b-GGUF
- Commit fijado 4B: https://huggingface.co/frontier-infra/jebadiah-4b-v2-GGUF/tree/7f671f9a31827257c26401000484e154b39417e6
- Commit fijado 9B: https://huggingface.co/frontier-infra/jebadiah-9b-v2-GGUF/tree/adaec6b3d1f0421706deb49fa275ab49093982ff
- Commit fijado 27B: https://huggingface.co/frontier-infra/jebadiah-27b-GGUF/tree/7451e611a20ce3f56dd7d87f78c8a25b736c08f5
- Repositorio de Ollaya: https://github.com/ollaya-dev/ollaya
