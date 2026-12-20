# YOKSHITH/zeroleak

## Resumen
ZeroLeak es un modelo de detección de información personal y secretos en texto, desarrollado por el usuario YOKSHITH y publicado en Hugging Face. Se trata de un fine-tune mediante LoRA del modelo Qwen/Qwen3.5-2B (arquitectura transformer, licencia Apache-2.0), entrenado para identificar y tipificar fragmentos sensibles (PII, credenciales, identificadores fiscales, datos médicos, etc.) dentro de una taxonomía de 15 categorías, devolviendo la salida en formato JSON con spans tipificados.

El modelo no funciona de forma aislada: es la etapa 2 de un pipeline determinista en Python que combina regex, validaciones de checksum, filtros de política y enmascarado por offsets. Su propósito es permitir que un usuario enmascare datos sensibles con marcadores reversibles antes de enviar texto a una herramienta de IA en la nube, y restaurar los valores reales en la respuesta. Se distribuye en dos builds GGUF cuantizados (Q4_K_M de 1,32 GB e IQ3_M-imatrix de 938 MB) más el adaptador LoRA original.

Es relevante ahora porque aborda un problema creciente de privacidad en flujos de trabajo con LLM en la nube, ofrece ejecución local en portátiles convencionales y soporta inglés, hindi y telugu, incluyendo texto con code-switching.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA de Qwen/Qwen3.5-2B) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, GGUF IQ3_M (imatrix) |
| Idiomas soportados | en, hi, te |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (llama.cpp) |

## Arquitectura y entrenamiento
ZeroLeak se construye sobre Qwen/Qwen3.5-2B mediante un fine-tune LoRA con rango 16, alfa 32 y módulos all-linear, durante 3 épocas, usando la plataforma Adaption AutoScientist. La tarea es de extracción de spans: dada una porción de texto, el modelo devuelve un JSON con la forma `{"spans":[{"text":..., "type":...}]}`, tipificando cada fragmento contra una taxonomía de 15 tipos.

El conjunto de entrenamiento combina 5.000 filas sintéticas generadas por plantillas y personas ficticias (nombres, empresas y direcciones indias, identificadores con checksums válidos como Aadhaar con dígito Verhoeff y tarjetas con Luhn, pero pertenecientes a nadie) más 1.390 filas del pipeline Adaptive Data de Adaption con traducciones y localizaciones a hindi, telugu e indio-inglés (se descartaron 1.811 filas que no pasaron controles de calidad). Se incluyeron negativos difíciles (valores de relleno como `YOUR_API_KEY_HERE`, figuras públicas, nombres de variables de entorno, direcciones localhost, frases cuasi-identificadoras) etiquetados como no privados para enseñar al modelo qué no enmascarar. No se usó ningún dato personal real. El conjunto de test congelado (300 filas en 4 splits) y un conjunto manual de 198 filas no se emplearon en entrenamiento ni en ajuste de prompts.

## Capacidades
- Detección de entidades personales y secretos en texto con tipificación contra una taxonomía de 15 categorías.
- Salida estructurada en JSON con spans y tipos, apta para consumo programático.
- Integración con pipeline determinista (regex + checksums + filtros de política) para enmascarado reversible con marcadores tipo `«PERSON_1»`.
- Capacidad multilingüe en inglés, hindi y telugu, incluyendo texto con code-switching.
- Manejo de negativos difíciles: distingue valores ficticios o públicos de datos privados reales.
- Soporte de tool calling y agentes: no disponible explícitamente en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Modo thinking: no disponible.

## Casos de uso
- Enmascarado previo a envío a herramientas de IA en la nube: el modelo detecta PII y secretos en correos, chats o notas antes de que el texto salga del dispositivo, permitiendo que el pipeline sustituya los valores por marcadores reversibles y los restaure en la respuesta.
- Saneado de archivos `.env` y logs: al ejecutarse junto a la capa de regex y checksums, identifica claves de API, tokens y credenciales antes de compartir logs con herramientas externas o en tickets de soporte.
- Procesamiento de notas médicas e informes: detecta nombres, identificadores y datos de salud en textos clínicos para permitir su análisis agregado sin exponer información identificable.
- Gestión de facturas y documentos financieros: identifica importes, números de cuenta, identificadores fiscales (PAN, Aadhaar) y datos del titular, útil en flujos de digitalización documental con requisitos de privacidad.
- Atención al cliente con datos de usuarios: enmascara nombres, direcciones y teléfonos en conversaciones multi-turno antes de pasarlas a un LLM en la nube, manteniendo la coherencia mediante marcadores reversibles.
- Cumplimiento normativo en pipelines de datos: como etapa de preprocesado en procesos ETL o de anonimización, con auditoría de spans detectados y política configurable.
- Soporte multilingüe en India: procesamiento de chats y correos en hindi, telugu e indio-inglés con code-switching, donde los detectores basados solo en regex suelen fallar.

## Benchmarks y rendimiento
Los resultados publicados corresponden al pipeline completo (modelo + regex + filtros) en modo STRICT y con coincidencia por contención.

Conjunto de test sintético congelado (300 casos + 60 casos limpios):

| Variante | Tamano | macro-F1 | Criticos filtrados | Textos limpios mal enmascarados |
|---|---|---|---|---|
| `zeroleak-run3-Q4_K_M.gguf` | 1,32 GB (1.261,7 MiB) | 0,994 | 0 de 251 | 0 de 120 |
| `zeroleak-run3-IQ3_M-imatrix.gguf` | 938 MB (894,9 MiB) | 0,960 | 0 de 251 | 0 de 120 |

Desglose por split de Q4_K_M: `test_id 1,000 · test_ood 0,982 · test_adversarial 0,971` (actualizado a `0,993 / 1,000 / 0,960` tras el fix de GOV_ID del 17 de diciembre). Para IQ3_M: `test_id 0,973 · test_ood 0,929 · test_adversarial 0,991`. La caída de macro-F1 en IQ3_M proviene de etiquetados cruzados entre EMAIL, FINANCIAL_AMT y FINANCIAL_ID, que no afectan al enmascarado.

Conjunto manual del mundo real (198 casos, escrito por un humano sin ver la salida del modelo):

| Variante | macro-F1 | Criticos filtrados | Textos limpios mal enmascarados |
|---|---|---|---|
| `zeroleak-run3-Q4_K_M.gguf` | 0,726 | 3 de 75 (4,0%) | 0 de 59 |
| `zeroleak-run3-IQ3_M-imatrix.gguf` | 0,692 | 3 de 75 (4,0%) | 0 de 59 |

Los 3 casos críticos marcados como filtrados no son fugas reales según la model card.

## Requisitos de hardware
- VRAM estimada: el build Q4_K_M ocupa 1,32 GB en disco y el IQ3_M 938 MB; la VRAM de inferencia será del orden de esos pesos más el overhead de contexto y KV cache, aunque no se publican cifras exactas.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, cualquier GPU consumer moderna con 4 GB o más debería poder ejecutarlo en cuantización Q4_K_M.
- Cabe en GPU consumer: sí, en tarjetas con al menos 4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050 o superiores), aunque no se confirma explícitamente.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); también es compatible con endpoints de Hugging Face según los tags del repo. vLLM, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han encontrado modelos comparables en la información proporcionada. Como referencia estructural, el modelo base Qwen/Qwen3.5-2B (Apache-2.0, 2B parámetros) comparte licencia y familia, pero no es un detector de PII. Existen alternativas comerciales y open source de detección de PII (por ejemplo, Presidio de Microsoft o modelos tipo Piiranha), pero no se dispone de datos comparativos en la información de esta ficha.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| ZeroLeak (Qwen3.5-2B + LoRA) | no disponible | no disponible | Deteccion de PII y secretos | Apache-2.0 |
| Qwen/Qwen3.5-2B | 2B (base) | no disponible | Generacion de texto | Apache-2.0 |
| Alternativas de deteccion de PII | no disponible | no disponible | Deteccion de PII | no disponible |

## Limitaciones y advertencias
- No está diseñado para usarse como clasificador independiente fuera del pipeline; su salida debe pasar siempre por los filtros y el escáner regex+checksum.
- No sustituye la revisión humana de documentos legales o regulados.
- Riesgo de alucinación: el modelo puede emitir spans con tipos incorrectos o pasar por alto entidades; el pipeline mitiga fugas críticas, pero no las elimina por completo (3 de 75 casos críticos en el conjunto manual, aunque no son fugas reales según el autor).
- Sesgos conocidos: el entrenamiento usó datos sintéticos con sesgo geográfico indio (nombres, identificadores Aadhaar/PAN, direcciones), lo que puede reducir la cobertura en otros países o formatos.
- Limitaciones de idioma: solo inglés, hindi y telugu; otros idiomas no están cubiertos.
- Restricciones de licencia: Apache-2.0, uso comercial permitido con atribución y avisos correspondientes.
- El conjunto de test sintético fue ajustado tras detectar una fuga crítica (PAN con etiqueta espaciada `P A N`), corregida con una regla regex informada en el CHANGELOG; los resultados publicados son posteriores a ese ajuste.
- La cuantización IQ3_M reduce el macro-F1 (0,994 a 0,960 en el set sintético) por confusión de etiquetas entre EMAIL, FINANCIAL_AMT y FINANCIAL_ID, aunque el enmascarado resultante es equivalente en la mayoría de casos.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/YOKSHITH/zeroleak
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
