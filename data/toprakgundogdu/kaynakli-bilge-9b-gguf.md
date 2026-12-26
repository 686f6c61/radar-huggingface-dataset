# ToprakGundogdu/Kaynakli-Bilge-9B-GGUF

## Resumen

Kaynakli-Bilge-9B-GGUF es una cuantización en formato GGUF del modelo Kaynakli-Bilge-9B, un modelo de lenguaje orientado a generación aumentada por recuperación (RAG) en turco. La exportación la mantiene el usuario ToprakGundogdu como iniciativa comunitaria e independiente: la propia model card aclara que no se trata de una publicación oficial de TÜBİTAK ni de TÜBİTAK BİLGEM, aunque el modelo se construyó con la herramienta Bilge de bilge.gov.tr.

El modelo está pensado para responder preguntas sobre pasajes documentales numerados (`[Belge 1]`, `[Belge 2]`, etc.), citar la fuente concreta mediante `[Belge N]` y abstenerse con una frase fija cuando la respuesta no está en los documentos aportados. Esa combinación de citación verificable y abstención explícita es lo que lo hace relevante para pipelines RAG en turco, un idioma con menos oferta de modelos ajustados específicamente a este flujo.

La model card informa de que el export incluye variantes con un pre-tokenizador `bilge` (para versiones recientes de llama.cpp, Ollama y LM Studio) y variantes con el sufijo `compat` para aplicaciones antiguas que rechazan ese pre-tokenizador. No se detallan en la información disponible la arquitectura interna, el número de parámetros activos ni la longitud de contexto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre indica 9B; no se especifica si es denso o MoE) |
| Parametros totales | no disponible (la etiqueta del nombre es "9B", sin datos verificados; el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con variantes Q4_K_M, Q5_K_M y Q8_0, en versiones estándar (pre-tokenizador `bilge`) y `compat` |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (etiqueta `other`, enlace a bilge.gov.tr/license) |
| Formato de pesos | GGUF |

Datos adicionales del repositorio: tamaño del repo 43,2 GB, 0 descargas y 0 likes en el momento de la consulta, pipeline no disponible, creado y actualizado el 26 de diciembre de 2026.

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base (tipo de transformer, atención, posible mezcla de expertos, etc.) ni sobre el proceso de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO). La información disponible solo indica que el modelo se construyó con Bilge, la herramienta referenciada en bilge.gov.tr/license, y que la variante publicada es una exportación GGUF de Kaynakli-Bilge-9B realizada por un tercero.

La innovación destacable que sí aparece documentada es de tipo funcional, no arquitectónico: el modelo está entrenado o ajustado para un formato RAG concreto en el que los pasajes se numeran como `[Belge 1]`, `[Belge 2]`, etc., y se le pide citar `[Belge N]` o responder literalmente `Bu bilgi verilen belgelerde yer almıyor.` cuando la información no está en los documentos. La model card indica además que debe mantenerse `repeat_penalty 1.0` y que el export incorpora un pre-tokenizador propio denominado `bilge`.

## Capacidades

- Generación de texto conversacional en turco (tag `conversational`).
- Respuesta a preguntas anclada a pasajes documentales numerados con el formato `[Belge N]`.
- Citación explícita de la fuente: la model card reporta una tasa de citación del 100 % en su reevaluación WikiRAG y del 98,3 % en turkish-rag-eval.
- Abstención controlada: emite la frase fija `Bu bilgi verilen belgelerde yer almıyor.` cuando la respuesta no está en los documentos; se reporta una tasa de abstención del 96,2 % en WikiRAG.
- Modo conversacional: la reevaluación reporta 0/50 fugas de la etiqueta `[Belge` en chat, es decir, el formato de citación no se filtra fuera del contexto RAG.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Multilingüismo: limitado al turco según la etiqueta `language: tr`; no se documentan otros idiomas.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de preguntas sobre documentación interna en turco: se indexan los documentos, se recuperan los k pasajes más relevantes y se numeran como `[Belge 1]`…`[Belge N]`; el modelo responde citando el pasaje exacto, lo que permite al usuario verificar la fuente antes de actuar. La tasa de citación del 100 % reportada en WikiRAG lo hace adecuado para entornos donde la trazabilidad es obligatoria.
- Atención al cliente sobre base de conocimiento: el modelo puede integrarse en un flujo RAG para responder consultas de usuarios turcos sobre políticas, productos o procedimientos, y abstenerse cuando la respuesta no esté en la base en lugar de improvisar. La métrica de abstención del 96,2 % es el dato clave para este escenario.
- Cumplimiento normativo y consulta de reglamentos: en un caso de uso legal o regulatorio en turco, la capacidad de devolver `[Belge N]` y de rechazar preguntas fuera del corpus reduce el riesgo de respuestas inventadas, siempre que la recuperación previa sea de calidad.
- Integración en aplicaciones de escritorio o locales con Ollama o LM Studio: al estar en GGUF con variantes `compat`, se puede desplegar en un portátil o en un equipo de oficina sin GPU dedicada y sin exponer los documentos a un servicio en la nube, algo relevante para datos internos.
- Evaluación de pipelines RAG en turco: la model card menciona los conjuntos WikiRAG y turkish-rag-eval con métricas de respuesta, citación y abstención, de modo que el modelo puede usarse como línea base o como componente de generación al comparar estrategias de recuperación.
- Prototipado rápido de un buscador documental: con un Modelfile de Ollama y el formato `[Belge N]` se puede montar una demo funcional sobre un corpus pequeño de PDFs o páginas web en turco sin entrenamiento adicional.
- Generación de resúmenes con trazabilidad: si se pide al modelo resumir varios pasajes numerados e incluir las citas, se obtiene un resumen con referencias cruzadas al documento original, útil para informes internos.

## Benchmarks y rendimiento

La única información disponible son los resultados de la reevaluación en T4 sobre la cuantización Q4_K_M que publica el autor en la model card:

| Metrica | Resultado |
|---|---|
| WikiRAG, respuestas correctas | 87,2 % |
| WikiRAG, citación correcta | 100 % |
| WikiRAG, abstención correcta | 96,2 % |
| turkish-rag-eval, respuestas correctas | 65,5 % |
| turkish-rag-eval, citación correcta | 98,3 % |
| Chat, fugas de la etiqueta `[Belge` | 0 de 50 |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible. La información indica explícitamente que el recuento de parámetros no está verificado y no deben inferirse el tamaño de los pesos ni la VRAM a partir de la etiqueta "9B" del nombre.
- Tamaño del repositorio: 43,2 GB, que corresponde al conjunto completo de cuantizaciones publicadas, no a un único fichero.
- GPU recomendadas: no disponible. La única referencia de hardware es que la reevaluación Q4_K_M se realizó en una NVIDIA T4.
- Viabilidad en GPU de consumo: no confirmable con los datos disponibles, ya que no se publica el tamaño de los ficheros ni la VRAM necesaria.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio con el pre-tokenizador `bilge` para versiones recientes; usar los ficheros `compat` en aplicaciones antiguas que rechacen `unknown pre-tokenizer type: 'bilge'`. Ejemplo documentado: `ollama run hf.co/ToprakGundogdu/Kaynakli-Bilge-9B-GGUF:Kaynakli-Bilge-9B-compat-Q4_K_M.gguf`.
- Latencia y throughput: no disponibles.
- Ajuste de muestreo recomendado: mantener `repeat_penalty` en 1.0.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (ni métricas ni tamaños verificados del propio modelo), por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kaynakli-Bilge-9B-GGUF | no disponible (etiqueta "9B") | no disponible | bilge-community-1.0 | GGUF en Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es una publicación oficial: la model card indica expresamente que se trata de un export comunitario independiente y no de una versión de TÜBİTAK o TÜBİTAK BİLGEM.
- Licencia poco habitual: `bilge-community-1.0` con etiqueta `other` y enlace externo (bilge.gov.tr/license). Las condiciones de uso comercial, redistribución y atribución no están detalladas en la información disponible y deben revisarse en ese enlace antes de usarlo en producción.
- Monolingüe: solo se documenta turco; no hay datos de rendimiento en castellano ni en otros idiomas.
- Dependencia de compatibilidad: las aplicaciones antiguas pueden rechazar el pre-tokenizador `bilge`, en cuyo caso hay que usar las variantes `compat`, que no tienen métricas publicadas específicas en la información disponible.
- Rendimiento desigual entre conjuntos: 87,2 % en WikiRAG frente a 65,5 % en turkish-rag-eval en la cuantización Q4_K_M, lo que indica que la calidad de respuesta depende notablemente del dominio y del formato de los documentos recuperados.
- Riesgo de alucinación: aunque se reporta una tasa de abstención del 96,2 %, existe un 3,8 % de casos de abstención incorrecta en WikiRAG; en producción conviene mantener validaciones posteriores de las citas.
- Sensible a la configuración de muestreo: la model card exige `repeat_penalty 1.0`; otros valores pueden degradar el formato de citación o provocar fugas de etiquetas.
- Sin información de contexto máximo: no se pueda planificar cuántos pasajes admite el modelo de una vez.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin señales externas de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ToprakGundogdu/Kaynakli-Bilge-9B-GGUF
- Modelo base: https://huggingface.co/ToprakGundogdu/Kaynakli-Bilge-9B
- Licencia y proyecto Bilge: https://bilge.gov.tr/license
