# Three34562020/ira-ncm-x-v2

## Resumen

IRA-NCM X v2 es un modelo experimental de investigación publicado por el usuario Three34562020 en Hugging Face, con un tamaño de repositorio de 0,7 GB. Se presenta como un modelo combinado ("one combined model") formado por cuatro componentes: un códec de conceptos congelado (procedente de ira-ncm-4b-v8 codec v2) que transforma 512 tokens en códigos de concepto, un escritor ("writer") con memoria de conceptos, MoU y RSI que genera el siguiente token, una atención de conceptos sobre la ventana previa y un planificador de conceptos siguientes que actúa como objetivo de predicción auxiliar.

El proyecto se centra en un proceso de entrenamiento con barreras de publicación estrictas ("release gate") y un bucle de auto-mejora, más que en un modelo listo para producción. La model card declara explícitamente que se trata de código de investigación experimental y que las pruebas pequeñas en CPU no acreditan calidad de entrenamiento a escala, reconstrucción real del códec ni preparación para producción.

Su relevancia actual es limitada: no hay pipeline declarado, ni licencia, ni idiomas confirmados, ni resultados de benchmarks publicados. El interés está en su enfoque metodológico (códec de conceptos congelado, certificación multilingüe obligatoria y verificación de ingeniería del NCM recurrente).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No convencional: códec de conceptos congelado + "writer" con memoria de conceptos, MoU y RSI + atención de conceptos de ventana previa + planificador de conceptos siguientes |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el códec opera sobre ventanas de 512 tokens; la atención de conceptos permite recordar la ventana anterior) |
| Tipos de cuantizacion | no disponible (el benchmark de certificación reporta resultados por prefijo de cuantización, sin especificar formatos) |
| Idiomas soportados | no disponible en metadatos; la certificación del códec exige inglés (`en`) e hindi (`hi`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (códec: `codec_v2_finetuned.safetensors`) y `.pt` (checkpoints del writer: `best.pt`) |

## Arquitectura y entrenamiento

La arquitectura no es un transformer estándar. El códec de conceptos, congelado y heredado de ira-ncm-4b-v8 codec v2, convierte ventanas de 512 tokens en códigos de concepto. El writer genera el siguiente token apoyándose en memoria de conceptos, MoU y RSI, y se añade una atención de conceptos sobre la ventana anterior para conservar información entre ventanas adyacentes. Un planificador de conceptos siguientes predice los conceptos de la ventana siguiente, pero la model card aclara que su borrador es por ahora solo un objetivo de predicción auxiliar y que el writer todavía no lo consume.

El entrenamiento se organiza mediante un "release gate" v2 de tipo fail-closed: un checkpoint solo es publicable si supera umbrales mínimos (al menos 100.000 tokens objetivo de validación, perplejidad ≤ 35,0, exactitud de token ≥ 35 %, pérdida de concepto ≤ 6,0, coherencia entre pérdida y perplejidad con discrepancia log-PPL ≤ 0,05, ausencia de regresión frente al mejor checkpoint registrado, huellas SHA256 de datos de validación, configuración y checkpoint exacto, y versión de política `ira-ncm-x-release-v2`). No se especifica información sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. El proyecto incluye un módulo de auto-mejora (`ira_ncm_x.self_improve`) con examen de al menos 20 tareas no duplicadas en las prácticas y requisito de Docker.

## Capacidades

- Generación de texto autorregresiva mediante el "writer" que predice el siguiente token a partir de códigos de concepto.
- Representación de contexto mediante atención de conceptos sobre la ventana anterior (retención entre ventanas adyacentes).
- Reconstrucción de texto a partir de códigos de concepto mediante el códec congelado, evaluable con benchmarks dedicados.
- Certificación multilingüe del códec para inglés e hindi (`en`, `hi`), con umbrales por idioma.
- Planificación de conceptos de la ventana siguiente (auxiliar; no consumida aún por el writer).
- Auto-mejora guiada con pruebas de tareas (examen) en entorno Docker.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Visión, audio, matemáticas o código: no disponible.

## Casos de uso

- Investigación sobre representaciones de conceptos: el códec transforma ventanas de 512 tokens en códigos de concepto, lo que permite estudiar cuánta información semántica se comprime por ventana y auditar la tasa de utilización del libro de códigos en experimentos controlados.
- Evaluación de arquitecturas de memoria de contexto: la atención de conceptos sobre la ventana previa permite comparar estado reiniciado frente a estado arrastrado entre ventanas adyacentes sobre documentos largos reservados, registrando retención de contexto largo.
- Certificación de codecs multilingües: el módulo `ira_ncm_x.codec_document_benchmark` exige documentos separados por idioma (mínimo 20 por idioma) y umbrales del 95 % de exactitud de token y carácter y 80 % de secuencia exacta por idioma; sirve como banco de pruebas reproducible con huellas SHA256.
- Análisis de compresión influida por prefijos de cuantización: el benchmark reporta reconstrucción por prefijo de cuantización y tasa de error de caracteres del texto decodificado, útil para decidir si un códec concreto admite despliegue con cuantización reducida.
- Integración en pipelines de entrenamiento con verificación previa: el punto de entrada de entrenamiento del writer exige un certificado de códec aprobado y compara el SHA256 del estado del códec con el cargado, lo que evita entrenar sobre codecs no certificados en flujos automatizados.
- Experimentación en auto-mejora con validación por examen: `ira_ncm_x.self_improve` ejecuta prácticas y un examen de al menos 20 tareas no duplicadas en Docker, adecuado para estudiar bucles de mejora en entornos aislados y reproducibles.
- Cumplimiento de barreras de publicación en investigación: el "release gate" v2 fail-closed impide publicar checkpoints sin métricas, hashes o informes de procedencia, lo que resulta apropiado para equipos que necesitan trazabilidad de artefactos antes de declarar un resultado como "campeón".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio define umbrales de puerta de publicación (perplejidad ≤ 35,0, exactitud de token ≥ 35 %, pérdida de concepto ≤ 6,0) y umbrales de certificación del códec (95 % de exactitud de token, 95 % de exactitud de carácter, 80 % de secuencia exacta por idioma), pero la model card aclara que son criterios iniciales de política y no afirmaciones de calidad ni resultados medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,7 GB, por lo que los artefactos publicados (códec en safetensors y checkpoints `.pt`) son manejables en memoria moderada, pero no se especifica el tamaño efectivo del writer.
- GPU recomendadas: no disponible. Los comandos de la model card usan `--device cuda` para los benchmarks y la certificación.
- Compatibilidad con GPU de consumo: no disponible; los tests descritos como "tiny CPU tests" no acreditan calidad ni requisitos reales.
- Opciones de despliegue: paquete Python instalado con `pip install -e .[dev]` y módulos `ira_ncm_x.prepare`, `ira_ncm_x.train`, `ira_ncm_x.self_improve`, `ira_ncm_x.codec_benchmark` y `ira_ncm_x.codec_document_benchmark`. Requiere Docker para la auto-mejora. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card pide medir tokens/segundo, memoria GPU máxima y latencia del NCM recurrente por longitudes de secuencia y tamaños de lote antes de un entrenamiento completo, así como comparar estado reiniciado frente a estado arrastrado y verificar equivalencia entre chunked y secuencia completa.
- Requisito de datos: el entrenamiento del writer exige datos de validación con al menos 100.000 tokens objetivo únicos y certificado de códec aprobado.

## Comparativa con modelos similares

No se dispone de modelos comparables en la información proporcionada. El propio autor lo describe como modelo combinado experimental con un codec de conceptos congelado procedente de una versión anterior (ira-ncm-4b-v8), pero no se aportan parámetros, contexto ni resultados de esa versión que permitan tabular una comparación fiable.

## Limitaciones y advertencias

- Modelo experimental de investigación: la model card indica explícitamente que no está listo para producción y que las pruebas pequeñas en CPU no establecen calidad de entrenamiento a escala ni reconstrucción real del códec.
- Licencia no disponible: no puede determinarse si el uso comercial está permitido; trátese como no autorizado hasta confirmación.
- Idiomas no declarados en metadatos: solo se exige certificación para `en` e `hi`, por lo que el comportamiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación: no cuantificado; no existen benchmarks ni evaluaciones de fidelidad publicadas.
- Puerta de publicación fail-closed: si faltan métricas, hashes, informe de procedencia o la política coincide, el checkpoint no se publica; los checkpoints experimentales que no pasan la puerta no son "campeones".
- Certificación del códec estricta: si el códec actual no cumple el 95 % de exactitud de token y carácter y el 80 % de secuencia exacta por idioma, no debe entrenarse un writer con él; ningún flag de CLI permite relajar umbrales.
- Planificador no conectado: el borrador del planificador de conceptos siguientes no es consumido todavía por el writer, por lo que su efecto sobre la generación final es nulo.
- Riesgo de regresión de rendimiento del NCM recurrente: la model card exige medir antes de lanzar entrenamientos grandes cualquier regresión de velocidad o memoria frente a la implementación anterior.
- Certificado de examen no equivale a capacidad general: superar los tests del examen no prueba capacidad general.
- Uso de `--max-windows 8` solo como prueba de humo, nunca como evidencia de publicación.
- Sin descargas ni "likes": el repositorio no muestra adopción, por lo que no hay validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Three34562020/ira-ncm-x-v2
- Códec de referencia (mencionado en la model card, sin URL): ira-ncm-4b-v8 codec v2
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
