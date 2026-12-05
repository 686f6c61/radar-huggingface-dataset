# RedHatAI/Beam-1.0-501B-A23B-FP8

## Resumen

Beam-1.0-501B-A23B-FP8 es la versión cuantizada en FP8 del modelo Beam-1.0-501B-A23B desarrollado por Reflection, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) dispersa con 501.300 millones de parámetros totales y 23.400 millones de parámetros activos por token. Está diseñado específicamente para cargas de trabajo agénticas: uso de herramientas de forma sostenida, ingeniería de software y razonamiento matemático y científico, con un énfasis explícito en la eficiencia de tokens de razonamiento (alrededor de 3 veces menos tokens que modelos abiertos comparables para calidad de solución similar).

El modelo soporta una ventana de contexto de 1 millón de tokens, emplea atención GQA con compuerta (gated GQA) combinada con sliding window attention, y distribuye sus 52 capas en 3 densas más 49 MoE con 256 expertos. El vocabulario es de 152.000 tokens y la plantilla de chat es una variante del formato Harmony. Está entrenado predominantemente en inglés y se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Esta ficha concreta corresponde al checkpoint FP8 publicado por RedHatAI sobre el modelo base de Reflection, distribuido en formato safetensors y compatible con el ecosistema compressed-tensors. La relevancia actual radica en que ofrece capacidades de agente de horizonte largo y razonamiento de nivel posgrado en un paquete cuantizado desplegable, con un conocimiento que se extiende hasta el 30 de junio de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) dispersa; 52 capas (3 densas + 49 MoE); atención gated GQA + sliding window attention |
| Parametros totales | 501.267.612.352 (501,3B) |
| Parametros activos | 23,4B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | FP8 (este checkpoint); el release incluye también BF16 y NVFP4 |
| Idiomas soportados | Inglés (predominante) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |
| Expertos | 256 |
| Tamano de vocabulario | 152.000 tokens |
| Modalidades | Texto |
| Plantilla de chat | Formato Harmony modificado |
| Fecha de corte de conocimiento | 30 de junio de 2026 |
| Tamano del repositorio | 503,3 GB |

## Arquitectura y entrenamiento

Beam emplea una arquitectura transformer con mezcla de expertos dispersa: 52 capas en total, de las cuales 3 son densas y 49 son capas MoE con 256 expertos. Solo se activan 23,4B parámetros por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano total. La atención combina gated GQA con sliding window attention, decisión coherente con la ventana de 1M tokens: la ventana deslizante limita el coste de atención a contextos muy largos mientras el mecanismo con compuerta regula el flujo de información. El vocabulario de 152k tokens y la plantilla Harmony modificada facilitan la integración con harnesses agénticos y tool calling.

La model card no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Sí se indica que el modelo es instruction-tuned y que el checkpoint FP8 deriva del modelo base BF16. La innovación destacada por el autor es la eficiencia de tokens de razonamiento: según Reflection, Beam alcanza calidad de solución comparable a modelos abiertos líderes con aproximadamente 3 veces menos tokens de inferencia en modo razonamiento, lo que se traduce en menor latencia y coste por consulta en despliegues de producción. No se ha publicado el informe técnico (marcado como "coming" en la model card).

## Capacidades

- Razonamiento token-eficiente: alcanza calidad comparable a modelos abiertos líderes con aproximadamente 3 veces menos tokens de razonamiento en inferencia.
- Ingeniería de software: resuelve issues reales de GitHub, opera en entornos CLI y DevOps, y se integra con harnesses de codificación agéntica; generación de código en múltiples lenguajes.
- Uso de herramientas agéntico: finalización de tareas de horizonte largo, integración de herramientas basada en MCP y navegación web.
- Razonamiento matemático y científico: resolución de problemas de nivel posgrado, demostración de teoremas y matemática aplicada.
- Ejecución de flujos de varios pasos a partir de instrucciones en lenguaje natural.
- Transferencia del razonamiento a depuración, planificación y autocorrección durante la ejecución agéntica.
- Capacidades multilingües limitadas: desarrollo predominantemente en inglés.
- No se mencionan capacidades de visión, audio ni otras modalidades distintas del texto.

## Casos de uso

- Resolución automática de issues en repositorios: el modelo puede recibir un issue de GitHub junto con el contexto del repositorio (hasta 1M tokens) y proponer un parche, ejecutar pruebas y autocorregirse, integrándose en un harness de codificación agéntica.
- Agente de DevOps en CLI: ejecuta tareas de varios pasos en terminales y pipelines, como diagnosticar fallos de despliegue, inspeccionar logs y aplicar correcciones, aprovechando su soporte de tool calling y su razonamiento de planificación.
- Automatización de flujos con MCP: conecta herramientas externas mediante el protocolo MCP y encadena llamadas en tareas de horizonte largo, útil para orquestar procesos de negocio con múltiples sistemas.
- Asistencia en investigación científica: resuelve problemas de matemática aplicada y ciencia de nivel posgrado, y demuestra teoremas, con un modo de razonamiento que reduce el consumo de tokens frente a alternativas.
- Agente de navegación web: realiza búsquedas, extrae información y sintetiza resultados en flujos multi-paso, adecuado para tareas de recopilación y verificación de datos.
- Análisis de bases de código extensas: la ventana de 1M tokens permite cargar repositorios medianos o documentación técnica completa en una sola pasada para revisiones, refactorizaciones o auditorías.
- Depuración y autocorrección en producción: el modelo transfiere su razonamiento a la identificación de causas raíz y a la corrección iterativa de errores en pipelines de CI/CD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la etiqueta `eval-results` pero no incluye tablas numéricas de MMLU, HumanEval, GSM8K ni métricas comparables en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa aproximadamente 503 GB en disco; en memoria, los pesos FP8 requieren del orden de 500 GB, a los que se suman la caché KV y el overhead del runtime. Con cuantización NVFP4 (incluida en el release) el requisito baja sustancialmente, aunque el valor exacto no está disponible.
- GPU recomendadas: despliegue multi-GPU obligatorio; se necesitan varios aceleradores de 80 GB (A100, H100) o superiores. Un solo H100 de 80 GB no es suficiente para los pesos FP8.
- GPU de consumo: no cabe en GPUs consumer (RTX 4090 de 24 GB, etc.) en FP8; sería necesaria una cuantización más agresiva no publicada en esta información.
- Opciones de despliegue: el formato compressed-tensors y el ecosistema RedHatAI sugieren compatibilidad con vLLM y TGI; no se confirman otros runtimes en la información disponible.
- Latencia y throughput: no disponibles. La eficiencia de tokens de razonamiento (aproximadamente 3 veces menos) reduce el coste por consulta en modo razonamiento, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada para establecer una comparación cuantitativa fiable. A continuación se indica únicamente lo conocido de este modelo frente a la categoría general de MoE abiertos de gran escala:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia |
|---|---|---|---|---|
| Beam-1.0-501B-A23B-FP8 | 501,3B | 23,4B | 1M | Apache 2.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: entrenado predominantemente en inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea inferior.
- Alucinación: como todo modelo generativo, puede producir información incorrecta, especialmente en razonamiento de varios pasos y uso de herramientas; requiere verificación en producción.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; deben realizarse auditorías propias antes de desplegar en dominios sensibles.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base y de los componentes de terceros incluidos en el checkpoint cuantizado.
- Requisitos de infraestructura: el tamano FP8 (aproximadamente 500 GB) exige despliegue multi-GPU, lo que limita su uso a entornos con capacidad de cómputo elevada.
- Contexto largo: aunque soporta 1M tokens, el rendimiento efectivo en contextos extremos no está validado con benchmarks publicados; la sliding window attention puede degradar la recuperación de información muy distante.
- Informe técnico pendiente: sin el technical report no es posible verificar la composición del dataset, las fases de alineación ni las evaluaciones internas.
- Fecha de corte: el conocimiento se limita al 30 de junio de 2026; hechos posteriores no están cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Beam-1.0-501B-A23B-FP8
- Modelo base: https://huggingface.co/reflection/Beam-1.0-501B-A23B
- Organización Reflection en Hugging Face: https://huggingface.co/reflection
- GitHub de Reflection: https://github.com/reflection-oss
- Blog de lanzamiento: https://reflection.ai/blog
- Documentación para desarrolladores: https://developers.reflection.ai/introduction
- Licencia: https://huggingface.co/reflection/Beam-1.0-501B-A23B/blob/main/LICENSE
