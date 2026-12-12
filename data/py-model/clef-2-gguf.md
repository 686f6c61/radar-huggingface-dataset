# py-model/clef-2-GGUF

## Resumen

Clef 2 es un modelo de decisión multimodal desarrollado por Cloudflare que, en lugar de generar texto conversacional, asigna probabilidades a respuestas predefinidas para un conjunto de preguntas sobre una entrada dada. Esta ficha cubre la conversión a GGUF publicada por PyModel bajo el identificador `py-model/clef-2-GGUF`, pensada para ejecutarse localmente en Macs con Apple Silicon mediante la aplicación Verdict. El modelo base es `Cloudflare/clef-2`, con un backbone Qwen4-35B-A3B y un cabezal de decisión conjunto más un proyector de visión independiente.

La conversión cuantiza los pesos de los expertos a Q4_K_M, emplea IQ4_NL para los embeddings de token por capa y mantiene el cabezal de decisión y el proyector de visión en BF16. El resultado son dos ficheros: uno de pesos de 33,08 GB y otro de proyector visual de 0,90 GB. El modelo no genera completaciones de chat: produce probabilidades para preguntas como "¿describe esta reseña un defecto del producto?".

Es relevante porque traslada un modelo de clasificación y decisión multimodal de 55.600 millones de parámetros totales (arquitectura MoE con aproximadamente 3.000 millones de parámetros activos, según la nomenclatura A3B del backbone) a hardware de consumo de gama alta, con licencia Apache 2.0 y soporte de hasta 32 imágenes por petición si el contexto lo permite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con cabezal de decisión conjunto (backbone Qwen4-35B-A3B) y proyector de visión BF16 |
| Parametros totales | 55.627.241.604 |
| Parametros activos | Aproximadamente 3.000 millones (nomenclatura A3B del backbone Qwen4-35B-A3B) |
| Longitud de contexto | No disponible (la model card menciona "long-context" en las pruebas, sin cifra concreta) |
| Tipos de cuantizacion | Q4_K_M para pesos de expertos, IQ4_NL para embeddings de token por capa, BF16 para cabezal de decisión y proyector de visión |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (incluye aviso de copyright de Alibaba Cloud en la licencia upstream) |
| Formato de pesos | GGUF (dos ficheros: `clef-2-Q4_K_M.gguf` y `mmproj-clef-2-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) construido sobre el backbone Qwen4-35B-A3B, al que Cloudflare añade un cabezal de decisión conjunto que puntúa simultáneamente todas las preguntas y respuestas permitidas en una sola pasada. La conversión de PyModel preserva ese cabezal en BF16, junto con un proyector de visión separado también en BF16, mientras que los pesos de los expertos se cuantizan a Q4_K_M y los embeddings de token por capa a IQ4_NL. Esta separación de precisión busca mantener la fidelidad de las probabilidades de salida, que es el producto real del modelo, mientras se reduce el peso de la parte mayoritaria de los parámetros.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La model card de la conversión tampoco detalla innovaciones de decodificación especulativa ni mecanismos de atención lineal. La validación realizada por PyModel consistió en comparar las 21 respuestas top del modelo cuantizado frente a la referencia BF16 en 10 casos de texto, JSON, contexto largo e imagen sobre un M5 Max: coincidieron todas, con una diferencia absoluta máxima de probabilidad de 0,0681, una medida de acuerdo de conversión y no de calidad del modelo.

## Capacidades

- Puntuación de decisiones: asigna probabilidades a respuestas permitidas para un conjunto de preguntas sobre un estado de entrada (texto, JSON o imágenes).
- Procesamiento multimodal: acepta hasta 32 imágenes por petición si caben en el contexto configurado (el selector de la app admite hasta cuatro).
- Evaluación conjunta: puntúa todas las preguntas en una sola pasada, sin modo de evaluación por pregunta individual.
- Entrada estructurada: acepta texto plano y JSON como estado.
- Clasificación probabilística: salida tipo `noul` (probabilidad de "sí") para preguntas binarias y otras tipologías de respuesta permitidas.
- Integración con agentes: compatible con clientes MCP a través de la app Verdict.
- API compatible con endpoints: expone `/v1/decisions` en el servidor local.
- No genera completaciones de chat: no es un modelo conversacional ni de generación libre de texto.

## Casos de uso

- Moderación y triaje de reseñas: enviar una reseña de cliente como `state` y preguntar si describe un defecto, si contiene lenguaje abusivo o si requiere escalado; el modelo devuelve probabilidades que se pueden umbralizar en un pipeline automatizado.
- Inspección visual de calidad: adjuntar imágenes de producto junto con una descripción textual y puntuar preguntas como "¿muestra la imagen un daño visible?", aprovechando el proyector de visión y el límite de hasta 32 imágenes por petición.
- Enrutamiento de tickets de soporte: clasificar un ticket en JSON contra un conjunto de categorías predefinidas con una sola llamada, reduciendo la latencia frente a enfoques que consultan al modelo una vez por etiqueta.
- Verificación de datos estructurados: comprobar si un JSON de pedido cumple condiciones concretas (dirección completa, importe coherente) puntuando varias preguntas de validación de forma conjunta.
- Análisis de documentos largos: usar la ventana de contexto extendida para evaluar preguntas sobre contratos o informes extensos en una única pasada, sin trocear el documento.
- Automatización local en Apple Silicon: desplegar un clasificador multimodal en un Mac de sobremesa con 36-48 GB de memoria unificada para flujos de trabajo que no pueden enviar datos a la nube, como datos médicos o financieros internos.
- Integración en agentes vía MCP: conectar un cliente MCP a Verdict para que un agente consulte decisiones probabilísticas como herramienta dentro de un flujo multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica aportada es la comparación de fidelidad de la conversión: en un M5 Max, el modelo Q4 coincidió en las 21 respuestas top con la referencia BF16 en 10 casos (texto, JSON, contexto largo e imagen), con una diferencia absoluta máxima de probabilidad de 0,0681. Esta cifra mide acuerdo de conversión, no rendimiento de la tarea.

## Requisitos de hardware

- Memoria unificada: mínimo 36 GB en Apple Silicon; 48 GB recomendados.
- Espacio en disco: 34 GB para los dos ficheros GGUF, más espacio para la app y artefactos de compilación.
- Sistema operativo: macOS 14 o posterior sobre Apple Silicon.
- GPU: no se documentan requisitos para GPU discretas; el despliegue descrito está orientado a memoria unificada de Apple Silicon. No hay datos sobre compatibilidad con A100, H100 o RTX 4090.
- Despliegue: app Verdict con parches específicos de Clef 2; las builds estándar de llama.cpp pueden no incluir soporte.
- Compilación: requiere Git, CMake y Xcode 26 o sus herramientas de línea de comandos (Swift 6.2) si la build no incluye ya Clef 2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef 2 (esta conversión, Q4_K_M) | 55,6 B totales, ~3 B activos | No disponible | Probabilidades de decisión | Apache 2.0 | GGUF para Verdict en Apple Silicon |
| Cloudflare/clef-2 (original) | 55,6 B totales, ~3 B activos | No disponible | Probabilidades de decisión | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen4-35B-A3B (backbone) | 35 B totales, ~3 B activos | No disponible | Generación de texto | No disponible en la información | Pesos en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce respuestas en lenguaje natural ni completaciones de chat; solo puntúa respuestas permitidas.
- Dependencia de parches: requiere una build de Verdict con soporte de Clef 2; llama.cpp estándar puede no funcionar.
- Plataforma restringida: el flujo documentado exige macOS 14 o posterior en Apple Silicon con al menos 36 GB de memoria unificada.
- Fidelidad de cuantización: la comparación con BF16 muestra diferencias de hasta 0,0681 en probabilidad; los autores recomiendan validar con datos propios antes de usar las puntuaciones para decisiones.
- Riesgo de calibración: al tratarse de un modelo de probabilidades, una calibración deficiente en el dominio de aplicación puede producir umbrales erróneos; no hay datos publicados de calibración.
- Idiomas: no se especifican los idiomas soportados.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Contexto: no se publica la longitud exacta; el límite práctico de imágenes (32 por petición, cuatro en la app) depende de la configuración del contexto.
- Licencia: Apache 2.0 permite uso comercial, pero la licencia upstream incluye el aviso de copyright de Alibaba Cloud, que debe conservarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/py-model/clef-2-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Revisión del modelo base usada en la conversión: https://huggingface.co/Cloudflare/clef-2/tree/0fe0dd34811ce7402715d7f37ea48ae3147394df
- Backbone Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Verdict: https://github.com/PyModel/verdict
- Pull request con soporte de Clef 2: https://github.com/PyModel/verdict/pull/68
- Ejemplos de uso de Verdict: https://github.com/PyModel/verdict/blob/43ce01b6907b7f6d8c6dcad7d3fc16f1101c8c59/README.md#usage
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
