# SharpWoofer/PhishEye-xlmr17tag

## Resumen

PhishEye-xlmr17tag es un clasificador de texto multi-etiqueta derivado de XLM-R base (FacebookAI/xlm-roberta-base) y desarrollado por SharpWoofer para la aplicación Android PhishEye (paquete `com.caihongqi.phisheye`). Su función es analizar mensajes SMS y previsualizaciones de notificaciones de aplicaciones de mensajería directamente en el dispositivo, sin enviar el texto a ningún servidor, y reportar qué señales de estafa o de legitimidad están presentes.

El modelo no emite un veredicto final: produce 17 logits independientes (etiquetas `s2` a `s12`, `c1` a `c3`, `h1`, `h3`, `h4`), cada uno con su propia activación sigmoide a umbral 0,5. La aplicación combina esas etiquetas con su "Rulebook v5" y con comprobaciones de enlaces externas al modelo para decidir entre "posible estafa", "sin señales fuertes" o "evidencia insuficiente". Está exportado a ONNX con pesos almacenados en fp16 y aritmética fp32, con un tamaño de repositorio de 2,2 GB y una ventana de contexto de 512 tokens.

Su relevancia radica en el enfoque: inferencia local en telefonía móvil con ONNX Runtime, licencia MIT y un diseño explícitamente conservador respecto a sus métricas publicadas (macro-F1 de 0,375 en validación cruzada sobre mensajes traducidos), lo que lo convierte en un caso de estudio útil sobre cómo documentar con honestidad un modelo de detección de fraude en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-R base) con 17 cabezas de etiquetado independientes (multi-label) y una cabeza auxiliar por word-piece |
| Parametros totales | No disponible de forma explícita; el fichero de pesos `model-w16.onnx.data` ocupa 554.937.872 bytes en fp16, lo que corresponde aproximadamente a 277 millones de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncamiento por la derecha) |
| Tipos de cuantizacion | Pesos almacenados en fp16 con aritmética fp32; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés, chino, malayo y tamil (etiquetas `en`, `zh`, `ms`, `ta`); el rendimiento en los tres últimos es inferior al del inglés |
| Licencia | MIT (modelo y modelo base) |
| Formato de pesos | ONNX con datos externos (`model-w16.onnx` + `model-w16.onnx.data`), más vocabulario y normalizador propietarios en formato binario de PhishEye |

## Arquitectura y entrenamiento

El modelo parte de XLM-R base (revisión `e73636d4f797dec63c3081bb6ed5c7b0bb3f2089`) con la lista de palabras y el cuarto inferior de las capas congeladas durante el ajuste fino. Sobre el encoder se añaden 17 cabezas de clasificación independientes, una por etiqueta, más una cabeza auxiliar `tok_logits` que produce evidencia a nivel de word-piece y que la aplicación no utiliza. La salida `logits` tiene forma `[batch, 17]` con el orden fijo `s2 s3 s4 s5 s6 s7 s8 s9 s10 s11 s12 c1 c2 c3 h1 h3 h4`; una etiqueta se considera presente cuando `sigmoid(logit) >= 0,5`.

El preprocesado es el estándar de XLM-R: normalización NFKC mediante el charsmap del tokenizador, tokenización sentence-piece, envoltura con los tokens de inicio y fin de secuencia y truncamiento a 512 piezas. No se enmascaran ni reescriben los enlaces: el modelo se entrenó y evaluó con el texto crudo del mensaje y su tabla de embeddings no contiene ninguna fila `[LINK]`. El checkpoint proviene de la "Phase 4 final run, seed 1" del repositorio PhishEye y se exportó con `ml/export/export_onnx.py` y `ml/export/package_model.py`. Los datos de entrenamiento no se han publicado.

## Capacidades

- Clasificación multi-etiqueta de mensajes de texto en 17 señales de estafa o legitimidad, con umbral fijo de 0,5 por etiqueta.
- Detección de señales de fraude en SMS y en previsualizaciones de notificaciones de aplicaciones de mensajería.
- Ejecución totalmente local en dispositivo mediante ONNX Runtime; ningún texto sale del teléfono.
- Soporte multilingüe para inglés, chino, malayo y tamil, con rendimiento desigual entre idiomas.
- Integración con un sistema de reglas externo ("Rulebook v5") que combina las etiquetas del modelo con comprobaciones de enlaces para emitir un veredicto.
- No dispone de generación de texto, razonamiento libre, tool calling, capacidades de agente, visión ni audio.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Filtro de advertencia en aplicaciones de mensajería Android: el modelo se ejecuta en el propio teléfono con ONNX Runtime y devuelve las etiquetas presentes en cada SMS entrante; la aplicación aplica después su Rulebook v5 para mostrar un aviso al usuario sin enviar el contenido a la nube.
- Detección de estafas en previsualizaciones de notificaciones: la aplicación puede analizar el texto visible en la notificación antes de que el usuario abra la aplicación de mensajería, siempre que se acepte que este tipo de entrada no está validado formalmente.
- Escenarios de privacidad regulada: al no requerir conexión de red ni envío de texto a servidores, encaja en despliegues donde el contenido de los mensajes no puede salir del dispositivo del usuario.
- Investigación sobre clasificación multi-etiqueta en textos cortos: el modelo sirve como referencia reproducible de un ajuste fino de XLM-R con cabezas independientes y umbral fijo, útil para comparar estrategias de etiquetado débil o multi-etiqueta.
- Integración en pipelines de análisis offline con ONNX Runtime: los ficheros `model-w16.onnx`, `model-w16.onnx.data`, `xlmr_vocab.bin` y `xlmr_charsmap.bin` permiten reproducir la inferencia fuera de Android si se implementa el tokenizador PhishEye.
- Evaluación de sistemas de aviso al usuario: el modelo y su Rulebook asociado permiten estudiar el equilibrio entre tasa de detección (aproximadamente 122 de 195 estafas capturadas) y falsos positivos (12–23 por semilla) en un contexto realista de SMS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta las siguientes métricas internas:

| Metrica | Valor | Contexto |
|---|---|---|
| Macro-F1 validado cruzado sobre etiquetas | 0,375 | Mensajes traducidos cuyo original en inglés no estaba en entrenamiento |
| Fidelidad de la exportación ONNX frente al modelo PyTorch | 0 cambios de etiqueta a umbral 0,5; desviación máxima de probabilidad 2,9e-3 | 71 mensajes sintéticos |
| Cobertura del Rulebook v5 sobre el conjunto de investigación | Aproximadamente 122 de 195 estafas detectadas; 12–23 falsos positivos por semilla | 3.754 mensajes etiquetados con partición por pliegues |

El autor advierte explícitamente de que las puntuaciones sobre el conjunto de comprobación de la investigación no son una medida válida de este modelo, porque los 897 originales en inglés que hay detrás de las 900 traducciones están todos en los datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,1 GB para los pesos en fp16 y aritmética fp32, más la memoria de activaciones y del tokenizador; no se publican cifras exactas.
- GPU recomendadas: no se especifican; el destino principal es la CPU de un teléfono Android mediante ONNX Runtime.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM, aunque el caso de uso previsto es móvil.
- Opciones de despliegue: ONNX Runtime (Android y escritorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de clasificación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhishEye-xlmr17tag | Aproximadamente 277 M (fp16) | 512 tokens | Clasificación multi-etiqueta de estafas en SMS | MIT | Hugging Face, ONNX |
| FacebookAI/xlm-roberta-base | Aproximadamente 278 M | 512 tokens | Encoder multilingüe de propósito general | MIT | Hugging Face |
| Modelos de detección de spam tipo BERT-base fine-tuned | Aproximadamente 110 M | 512 tokens | Clasificación binaria de spam | Variable | Hugging Face |

No se dispone de comparativas publicadas con otros clasificadores de estafa SMS en la información proporcionada. Frente a XLM-R base, PhishEye añade 17 cabezas de etiquetado, una cabeza auxiliar por word-piece y el pipeline de exportación ONNX; frente a clasificadores binarios de spam, ofrece etiquetas interpretables que alimentan un sistema de reglas en lugar de un único veredicto.

## Limitaciones y advertencias

- El único dato de generalización publicado es débil: macro-F1 de 0,375 en validación cruzada sobre mensajes traducidos cuyo original en inglés no estaba en entrenamiento.
- Validado únicamente sobre texto SMS de Singapur; las previsualizaciones de aplicaciones de chat y el texto leído por OCR no son entradas validadas.
- Los idiomas chino, malayo y tamil aparecen en el dominio, pero las puntuaciones de etiquetas en ellos son inferiores a las del inglés.
- El modelo no emite veredicto: la decisión final depende del Rulebook v5 y de comprobaciones de enlaces externas; "ninguna regla se activa" no significa que el mensaje sea seguro.
- La mayoría de la recall del Rulebook proviene de la etiqueta `s1` (enlace falso, acortado o disfrazado), que no está en la salida del modelo sino en el comprobador de enlaces de la aplicación; las etiquetas que el modelo más falla en estafas son `c2`, `s7`, `s10`, `s4` y `s5`, y en ocasiones activa la etiqueta de legitimidad `h4`, que veta una regla.
- Riesgo de sesgo hacia el dominio de entrenamiento (SMS de Singapur) y hacia el inglés; no hay evaluación de sesgos demográficos ni de robustez frente a adversarios.
- No debe usarse para decisiones sobre personas (crédito, empleo, aplicación de la ley) ni para moderación de contenido a gran escala.
- Los datos de entrenamiento no se han publicado, lo que dificulta auditar la composición del conjunto y reproducir el ajuste.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base XLM-R también es MIT y conviene conservar los avisos de atribución.
- El paquete se acepta en la aplicación solo si cada fichero coincide exactamente en tamaño y sha256 con los valores fijados en el binario, lo que impide sustituir los pesos sin recompilar la aplicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SharpWoofer/PhishEye-xlmr17tag
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Repositorio de la aplicación PhishEye (paquete `com.caihongqi.phisheye`): no disponible como enlace directo en la información proporcionada
- Paper o blog del autor: no disponible
