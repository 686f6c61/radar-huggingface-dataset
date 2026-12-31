# UMATFanclub/HlinenaGPT

## Resumen

HlinenaGPT es un modelo de lenguaje conversacional publicado en Hugging Face por el usuario UMATFanclub el 14 de diciembre de 2026. Se distribuye en formato GGUF y cuenta con 9.241.705.984 parámetros de pesos completos según los metadatos del Hub, lo que lo sitúa en la categoría de modelos de aproximadamente 9.000 millones de parámetros. El repositorio ocupa 20,9 GB y acumula 428 descargas y 1 me gusta en el momento de la consulta.

La model card lo define explícitamente como una parodia independiente, no oficial y no comercial, sin afiliación con la Universidad Tecnológica de Brno (VUT), sus facultades FIT y FEKT, ni con la docente Dana Hliněná. El autor advierte de que todas las salidas son generadas por IA y no representan declaraciones reales de ninguna persona o institución. Esta naturaleza de proyecto experimental determina sus usos legítimos y sus riesgos.

La relevancia práctica es limitada fuera del ámbito de la experimentación: no se publican detalles de arquitectura, datos de entrenamiento, idiomas soportados ni resultados de benchmarks, y la licencia Apache 2.0 convive con una cláusula de uso que prohíbe suplantación de identidad, difamación y deshonestidad académica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parametros totales | 9.241.705.984 (según metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene archivos GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0, con restricciones adicionales de uso en la model card |
| Formato de pesos | GGUF (tamaño del repo: 20,9 GB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la model card ni en los metadatos disponibles. Los tags del Hub indican únicamente el formato GGUF, la licencia Apache 2.0 y el carácter conversacional. No se especifica si se trata de un transformer denso, un modelo híbrido o cualquier otra variante, ni el número de capas, dimensiones de atención o vocabulario.

Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF, DPO o SFT. Toda la información textual del repositorio se limita a los avisos legales de la model card.

## Capacidades

- Generación de texto conversacional, según el tag conversacional del Hub y la naturaleza de chat del repositorio.
- No se documentan capacidades de razonamiento, matemáticas o generación de código más allá de lo implícito en un modelo de lenguaje general.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades de visión, audio o modo de razonamiento con etiquetas think: no disponibles.
- El tag endpoints_compatible sugiere compatibilidad con la API de inferencia de Hugging Face, pero no se detalla la configuración.

## Casos de uso

- Experimentación académica sobre modelos GGUF: el modelo puede cargarse en llama.cpp u Ollama para estudiar el comportamiento de un modelo de ~9.000 millones de parámetros cuantizado, siempre que el uso respete las advertencias de la model card.
- Evaluación de modelos parodia y de sus límites éticos: útil como caso de estudio sobre cómo un modelo de este tipo puede alucinar datos atribuidos a una persona real y por qué es necesario etiquetar las salidas como sintéticas.
- Pruebas de integración de endpoints compatibles: el tag endpoints_compatible permite testar clientes de la API de Hugging Face contra un modelo GGUF con licencia Apache 2.0.
- Investigación sobre seguridad y verificación de hechos: los avisos del autor sobre salidas fabricadas o matemáticamente incorrectas lo convierten en un banco de pruebas para pipelines de detección de alucinaciones.
- Demostraciones en local de modelos de ~9B: con 20,9 GB de repo y pesos GGUF, puede ejecutarse en GPU de consumo en cuantizaciones reducidas, aunque no se documentan niveles concretos.
- Uso docente para ilustrar advertencias legales en modelos generativos: la model card incluye cláusulas explícitas contra suplantación, difamación y fraude académico que sirven como ejemplo de documentación responsable.
- Experimentos de fine-tuning con licencia Apache 2.0: la permisividad de la licencia permite adaptar los pesos a nuevos dominios, siempre que se sigan respetando las restricciones de uso declaradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para un modelo de ~9.241 millones de parámetros, una estimación habitual en GGUF sería de aproximadamente 18-19 GB en FP16/BF16, 9-10 GB en cuantización Q8 y 5-6 GB en cuantizaciones Q4. Estas cifras son estimaciones genéricas basadas en el tamaño de parámetros y no en datos publicados del modelo.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encajaría en GPUs de 24 GB (RTX 3090, RTX 4090, A10G) en cuantizaciones de 8 bits o menores, y en H100/A100 de 40-80 GB para precisión completa.
- GPU de consumo: probablemente sí en cuantizaciones Q4-Q5 sobre GPUs de 8-12 GB, aunque no está confirmado.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp, Ollama y servidores basados en llama.cpp. El tag endpoints_compatible indica compatibilidad con la API de inferencia de Hugging Face. No se documenta soporte para vLLM o TGI, que normalmente requieren safetensors y no GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas que permitan comparar HlinenaGPT con modelos de la misma categoría (familias de ~9.000 millones de parámetros, como Llama 3.1 8B, Qwen2.5 7B o Mistral 7B). La comparación se limita a parámetros, contexto y licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HlinenaGPT | 9.241.705.984 | No disponible | Apache 2.0 con restricciones de uso | Hugging Face, GGUF |
| Llama 3.1 8B | ~8.000 millones | 128K | Llama Community License | Amplia, múltiples formatos |
| Qwen2.5 7B | ~7.600 millones | 128K | Apache 2.0 | Hugging Face, GGUF y safetensors |
| Mistral 7B | ~7.240 millones | 32K | Apache 2.0 | Hugging Face, GGUF y safetensors |

La comparación de rendimiento no está disponible porque HlinenaGPT no publica benchmarks. Los tres modelos de referencia tienen fichas técnicas completas, contextos de decenas o cientos de miles de tokens y documentación de entrenamiento que aquí no existe.

## Limitaciones y advertencias

- La model card advierte explícitamente de que las salidas pueden ser fabricadas, inexactas o matemáticamente incorrectas; el riesgo de alucinación debe considerarse alto.
- El modelo es una parodia no oficial y su contenido podría atribuir a personas e instituciones reales declaraciones que nunca hicieron. Su uso para suplantación, difamación, acoso, fraude o deshonestidad académica está prohibido por el autor.
- No se documentan sesgos conocidos, pero la ausencia de datos sobre entrenamiento impide evaluar sesgos de idioma, género o cultura.
- No se especifican idiomas soportados; no se puede asumir calidad multilingüe.
- La longitud de contexto es desconocida, lo que complica planificar conversaciones multi-turno o tareas con documentos largos.
- Aunque la licencia Apache 2.0 permite uso comercial, la model card se describe como proyecto no comercial y añade restricciones de uso que conviene revisar antes de cualquier despliegue.
- La ficha no incluye información de seguridad, filtros de contenido ni recomendaciones de prompts de sistema, lo que limita su uso en producción.
- El autor indica que el repositorio se eliminará a petición de los titulares de derechos; la disponibilidad futura no está garantizada.
- No hay evidencia de soporte para vLLM, TGI o inferencia con safetensors, lo que reduce las opciones de despliegue escalable.

## Enlaces

- [UMATFanclub/HlinenaGPT](https://huggingface.co/UMATFanclub/HlinenaGPT)
