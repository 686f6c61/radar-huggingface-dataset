# orqan137/Kanana-OR137-Korean-Name-Masking-3B

## Resumen

Kanana OR137 · Korean Name Masking 3B es un modelo de clasificación de tokens (token classification) especializado en la detección y enmascaramiento de nombres de personas en texto coreano, devolviendo además los desplazamientos de caracteres (offsets) de cada entidad. Lo desarrolla el autor independiente orqan137 dentro de la serie OR137 Privacy, y se construye como una adaptación LoRA sobre el backbone instruct de Kanana 2 3B de Kakao Corp. El problema que resuelve es concreto: localizar nombres propios en coreano antes de indexar o compartir documentos, una tarea donde los modelos encoder compactos suelen quedarse cortos en recall.

Técnicamente no es un modelo nuevo desde cero, sino un adaptador de rango 16 más una cabeza BIO de 13 etiquetas sobre los pesos congelados de Kanana 2 3B, con atención bidireccional explícita para que cada carácter pueda usar contexto a izquierda y derecha. El resultado son 3.207.670.797 parámetros cargados en total, incluyendo adaptador y cabeza. El repositorio ocupa 0,6 GB porque solo distribuye los pesos del adaptador y la cabeza, no el backbone completo.

Su relevancia ahora es práctica: ofrece una alternativa open source y autoalojable a los servicios DLP comerciales para pipelines de privacidad en coreano, con métricas de precisión y recall publicadas y un wrapper de inferencia que no envía texto de documentos a la red. La licencia es la Kanana Open License, que se hereda del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Kanana 2 3B) adaptado a token classification con LoRA rank-16 y cabeza BIO de 13 etiquetas; atención bidireccional explícita |
| Parámetros totales | 3.207.670.797 (incluye adaptador y cabeza) |
| Parámetros activos | no disponible (no es MoE) |
| Parámetros entrenados | 27.034.125 |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (la model card documenta inferencia en FP32 en CPU y BF16) |
| Idiomas soportados | coreano (ko) |
| Licencia | kanana-open-license (hereda la del modelo base; conservar LICENSE y NOTICE) |
| Formato de pesos | safetensors (adaptador y cabeza); requiere el backbone base en safetensors |
| Pipeline | token-classification |
| Modelo base | kakaocorp/kanana-2-3b-instruct (revisión fijada 6a5d7889964c4c590299d16e309eabab1f73f8a9) |
| Dataset de entrenamiento | klue/klue (KLUE NER) |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto de Kanana 2 3B en su variante instruct y lo adapta localmente mediante un LoRA de rango 16 y una cabeza de clasificación BIO con 13 etiquetas. La innovación destacable es el uso de atención bidireccional explícita: a diferencia de un decoder causal estándar, cada carácter puede atender tanto al contexto izquierdo como al derecho, lo que mejora la desambiguación de nombres en coreano. La model card insiste en que se trata de una adaptación local del backbone instruct y no de un sistema nativo de decisión de políticas de privacidad.

El entrenamiento usó 19.001 frases durante 2 épocas, con 1.188 pasos de optimizador y 27.034.125 parámetros actualizados. La selección de checkpoint se hizo únicamente sobre 2.000 frases de desarrollo, eligiéndose la época 2. La evaluación se realizó sobre 4.999 frases de KLUE NER previamente observadas, con coincidencia estricta de spans sobre los caracteres originales. Además del detector de nombres, el wrapper incorpora reglas separadas para correos electrónicos, teléfonos coreanos y cadenas que se parecen a números de registro de residente con fechas válidas; las métricas de nombres excluyen esas reglas.

## Capacidades

- Detección de nombres de personas en texto coreano con devolución de offsets de carácter (start/end) y puntuación por span.
- Enmascaramiento de texto: sustituye las entidades detectadas por marcadores como `<PERSON>` y `<PII>`.
- Detección por reglas de correos electrónicos, teléfonos coreanos y cadenas tipo número de registro de residente con fechas válidas.
- Clasificación BIO con 13 etiquetas sobre caracteres, no sobre tokens del tokenizador.
- Umbral configurable de persona (por defecto 0,64) y marca `review_required` en la salida para revisión humana.
- Inferencia offline: carga safetensors locales sin código remoto y sin peticiones de red con el texto del documento.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de etiquetado, no un generador conversacional.
- No soporta visión ni audio.
- Multilingüe: solo coreano.

## Casos de uso

- Anonimización previa a la indexación de búsqueda: el modelo recorre solicitudes de clientes y sustituye nombres por `<PERSON>` antes de enviarlas a un índice, de modo que el motor de búsqueda nunca almacena identificadores directos.
- Cumplimiento de privacidad en atención al cliente: se integra como paso previo al archivado de tickets y correos, enmascarando nombres y, mediante las reglas asociadas, correos y teléfonos coreanos.
- Preparación de corpus para investigación: permite limpiar conjuntos de documentos coreanos antes de publicarlos o compartirlos con terceros, con offsets que facilitan auditorías posteriores.
- Pipeline DLP autoalojado: al ejecutarse en CPU en FP32 con pesos locales, encaja en entornos con requisitos de soberanía del dato donde no se permite enviar texto a APIs externas.
- Redacción de transcripciones o registros: se puede aplicar por lotes sobre texto generado internamente para eliminar nombres de personas antes de la revisión humana, usando `review_required` como señal de cola de revisión.
- Etiquetado asistido para anotadores: los spans con puntuación permiten preanotar nombres en herramientas de anotación y reducir el trabajo manual, revisando los casos ambiguos que el propio modelo marca.
- Filtro previo en sistemas de moderación o registro: detecta identificadores personales en mensajes de usuario antes de almacenarlos en logs de larga duración.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 4.999 frases de KLUE NER previamente observadas, con coincidencia estricta de spans. No son datos de test intactos ni un envío oficial al leaderboard de KLUE.

| Modelo / punto de operación | Precisión persona | Recall | F1 | Falsas alarmas en frases sin nombres |
|---|---:|---:|---:|---:|
| KoELECTRA (histórico) | 94,43% | 76,77% | 84,69% | 1,29% |
| Kanana sin filtrar | 91,79% | 93,39% | 92,58% | 1,93% |
| Kanana por defecto | 93,55% | 93,25% | 93,40% | 1,33% |

En el punto de operación por defecto, se encuentran todos los nombres anotados en el 90,68% de las frases que contienen nombres, y el 89,23% contienen todos los nombres gold sin predicciones extra. El F1 estricto sin filtrar para las seis categorías de entidades es del 86,00%; solo los nombres de persona son objetivo de enmascaramiento aprendido en el wrapper público. La comparación de proyecto usa inferencia BF16 para Kanana y predicciones FP32 preexistentes para KoELECTRA; existe además una comparación separada con predecesor público en FP32 emparejado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 3.207.670.797 parámetros, en FP16/BF16 el backbone ronda los 6,4 GB de pesos, y en FP32 unos 12,8 GB, a lo que hay que sumar activaciones y la cabeza.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encaja en A100, H100, L40S o RTX 4090; también en GPUs consumer de 16 GB o más en FP16.
- CPU: la model card documenta inferencia en CPU en FP32 y el ejemplo de salida grabado se generó así, por lo que es viable sin GPU a costa de mayor latencia.
- Despliegue: el autor exige usar el wrapper `kanana_privacy.py` incluido; advierte que un pipeline genérico de token-classification no reproduce la codificación por caracteres ni la adaptación de atención. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito adicional: hay que descargar por separado el backbone `kakaocorp/kanana-2-3b-instruct` en una revisión fijada; el repositorio de 0,6 GB solo contiene adaptador y cabeza.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 persona | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana OR137 Korean Name Masking 3B | 3,21 B (con adaptador) | no disponible | 93,40% | kanana-open-license | Hugging Face, pesos de adaptador |
| KoELECTRA (predecesor histórico del proyecto) | no disponible | no disponible | 84,69% | no disponible | checkpoint público previo |
| Modelo DLP público evaluado por el autor | no disponible | no disponible | no disponible en la información | no disponible | público |

La comparación directa disponible se limita a KoELECTRA dentro del mismo split y etiquetas de caracteres: Kanana gana en recall (93,25% frente a 76,77%) y F1 (93,40% frente a 84,69%), con precisión ligeramente inferior (93,55% frente a 94,43%) y falsas alarmas muy parecidas (1,33% frente a 1,29%). No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre coreano; no está entrenado ni evaluado para otros idiomas.
- Solo los nombres de persona son objetivo de enmascaramiento aprendido; el resto de entidades dependen de reglas y el F1 estricto de seis tipos baja al 86,00%.
- Las métricas se midieron sobre frases de KLUE NER previamente observadas, no sobre test intacto; el autor advierte de posible solapamiento del preentrenamiento con KLUE y de que no es un envío oficial al leaderboard.
- Un objetivo de precisión en desarrollo no garantiza el mismo comportamiento en producción.
- La completitud a nivel de frase (90,68%) no equivale a anonimización completa de documentos: hay que revisar la salida antes de compartirla.
- Riesgo de falsos negativos en nombres ambiguos y de falsas alarmas en frases sin nombres (1,33% en el punto por defecto).
- La licencia kanana-open-license impone condiciones heredadas del modelo base; es necesario conservar LICENSE y NOTICE y revisar los términos antes de uso comercial.
- Requiere el backbone base por separado y el wrapper propio; no funciona correctamente con pipelines genéricos de token-classification.
- No es un sistema de decisión de políticas de privacidad: no sustituye a una revisión humana ni a un marco de cumplimiento.
- No se documentan sesgos específicos más allá de los inherentes al corpus KLUE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B
- README en coreano: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B/blob/main/README_KO.md
- Guía de reproducción: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B/blob/main/REPRODUCTION.md
- Documento de seguridad: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B/blob/main/SECURITY.md
- Benchmarks: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B/blob/main/benchmarks.json
- Ejemplos de salida: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B/blob/main/examples/outputs.json
- Visor offline de ejemplos: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B/blob/main/examples/viewer.html
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Colección OR137: https://huggingface.co/orqan137
- Dataset KLUE: https://huggingface.co/datasets/klue/klue
