# Rihaab/chatbot-bancaire-distilcamembert

## Resumen

BankBot es un clasificador de intenciones bancarias en francés construido sobre DistilCamemBERT (`cmarkea/distilcamembert-base`), un transformer destilado de tipo encoder con 68.122.404 parámetros. Lo desarrolla el usuario Rihaab como proyecto académico de la asignatura de Inteligencia Artificial Avanzada (IDD S3) y lo publica en Hugging Face bajo licencia Apache 2.0.

El modelo no genera texto libre: recibe una pregunta en francés y predice una etiqueta de intención bancaria (consultas de cuentas, tarjetas, transferencias, PIN, solicitudes de asistencia), que la aplicación asociada traduce a una respuesta predefinida desde un fichero `responses_fr.json`. Está ajustado durante 4 épocas con batch size 32, learning rate 5e-05, optimizador AdamW y una longitud máxima de 48 tokens.

Su relevancia es acotada y práctica: es un ejemplo reproducible y ligero de pipeline de clasificación de intenciones para dominios regulados, con resultados declarados del 99,61 % de exactitud en test y 97,50 % en un conjunto manual independiente de 160 frases. El repositorio ocupa 0,5 GB y acumula 191 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder destilado (DistilCamemBERT, base `cmarkea/distilcamembert-base`) |
| Parametros totales | 68.122.404 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 48 tokens (longitud maxima configurada en el ajuste fino) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin variantes cuantizadas) |
| Idiomas soportados | Frances (`fr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de DistilCamemBERT, una versión destilada de CamemBERT (familia RoBERTa adaptada al francés) con 68,1 millones de parámetros. Sobre esa base se añade una cabeza de clasificación de secuencias para la tarea `text-classification`, con etiquetas de intención bancaria. El ajuste fino se realizó en PyTorch con la librería Hugging Face Transformers durante 4 épocas, batch size 32, learning rate 5e-05, optimizador AdamW y truncado a 48 tokens, suficiente para frases cortas de atención al cliente.

Los datos provienen del dataset sintético en inglés Bitext Retail Banking (`bitext/Bitext-retail-banking-llm-chatbot-training-dataset`, licencia CDLA-Sharing 1.0). El autor lo adaptó al francés mediante traducción automática con `Helsinki-NLP/opus-mt-en-fr`, corrección manual de errores de traducción, ajuste del vocabulario bancario, selección y organización de frases por intención, y adición de frases propias y fórmulas de cortesía. El conjunto se dividió en entrenamiento, validación y test, y se reservó una prueba manual independiente de 160 frases. No se documenta el uso de RLHF, DPO ni decodificación especulativa; son técnicas ajenas a un clasificador de este tipo.

## Capacidades

- Clasificación de intenciones bancarias en francés a partir de una única frase de entrada.
- Cobertura de intenciones declaradas: información sobre cuentas, preguntas sobre tarjetas bancarias, transferencias y operaciones, problemas con el código PIN, y solicitudes de asistencia y consultas generales.
- Integración con reglas de respuesta: la aplicación mapea la etiqueta predicha a respuestas predefinidas en `responses_fr.json`.
- Funcionamiento en modo de inferencia de una sola pasada, sin generación de texto libre.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No mantiene estado conversacional: cada frase se clasifica de forma independiente.
- Capacidades multimodales (visión, audio): no disponibles.
- Capacidad multilingüe: limitada al francés según la model card y las etiquetas del Hub.

## Casos de uso

- **Enrutamiento de consultas en un chatbot de banca minorista**: clasificar cada mensaje del usuario en una intención concreta (tarjeta bloqueada, estado de transferencia, cambio de PIN) y despachar a un flujo de respuesta o a un agente humano. La ventana de 48 tokens encaja con mensajes cortos típicos de atención al cliente.
- **Preclasificación en centros de contacto**: etiquetar automáticamente tickets o correos entrantes para asignarlos a la cola adecuada, reduciendo el tiempo de triaje manual antes de que un operador los revise.
- **Prototipado académico de asistentes conversacionales**: el modelo sirve como base reproducible para asignaturas y proyectos de IA, dado su tamaño reducido (68 M de parámetros), entrenamiento documentado e integración directa con Streamlit.
- **Filtro de intenciones en formularios web**: detectar en tiempo real si la consulta escrita por el usuario corresponde a una operación soportada y mostrar la ayuda contextual correspondiente antes de enviar el formulario.
- **Análisis de motivos de contacto**: agregar las intenciones predichas sobre un lote de mensajes para obtener la distribución de temas más frecuentes en un periodo y priorizar mejoras en la documentación de ayuda.
- **Componente de un pipeline de automatización de RR. AA.**: usar la etiqueta de intención como señal para disparar respuestas automatizadas o escalar a un humano cuando la confianza de la predicción es baja.
- **Evaluación comparativa de clasificadores franceses**: referencia ligera para comparar con modelos de mayor tamaño en tareas de clasificación de intenciones en francés.

## Benchmarks y rendimiento

Exactitud declarada por el autor en la model card:

| Conjunto de evaluacion | Frases | Exactitud |
|---|---:|---:|
| Validacion | 769 | 99,35 % |
| Test | 770 | 99,61 % |
| Test manual independiente | 160 | 97,50 % |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, GLUE, XNLI) ni comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el modelo tiene 68,1 M de parámetros; en FP32 ocupa aproximadamente 0,27 GB de pesos y en FP16 unos 0,14 GB, a lo que se suma el overhead de activaciones y el framework. Cabe con holgura en cualquier GPU consumer con 2 GB o más de VRAM.
- **GPU recomendadas**: no requiere GPU dedicada; funciona en CPU con latencias bajas por frase. Si se usa GPU, cualquier RTX 3060 o superior es más que suficiente. No tiene sentido desplegarlo en A100 o H100 salvo por lotes masivos.
- **Compatibilidad con GPU consumer**: sí, cabe en tarjetas integradas modestas e incluso en CPU. El repo pesa 0,5 GB en disco.
- **Opciones de despliegue**: Hugging Face Transformers (PyTorch) de forma nativa, y exportación a ONNX o TorchScript para servir con `optimum` o FastAPI. vLLM, llama.cpp y Ollama no aplican a un clasificador encoder de este tamaño; la aplicación de referencia usa Streamlit.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada. Por el tamaño y la longitud máxima de 48 tokens, se espera inferencia en milisegundos por frase en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Rihaab/chatbot-bancaire-distilcamembert | 68,1 M | 48 tokens (config. de ajuste) | Clasificacion de intenciones bancarias (fr) | Apache 2.0 | Hugging Face |
| cmarkea/distilcamembert-base | aprox. 68 M | 512 tokens | Modelo base frances (encoder) | No consta en la informacion | Hugging Face |
| camembert-base | aprox. 110 M | 512 tokens | Encoder frances preentrenado | MIT (segun el proyecto original) | Hugging Face |
| Modelos generativos tipo Mistral o Llama | miles de millones | miles de tokens | Generacion de texto y clasificacion zero-shot | Diversas | Hugging Face |

La comparativa se limita a base y alternativas de la misma familia; no se dispone de datos de benchmarks de este modelo frente a los anteriores.

## Limitaciones y advertencias

- Los datos de entrenamiento son mayoritariamente sintéticos y traducidos automáticamente del inglés; pueden no reflejar variaciones reales del francés hablado o de jerga bancaria.
- Riesgo de confusión entre intenciones bancarias cercanas, especialmente con formulaciones ambiguas o fuera de las categorías vistas.
- Sin memoria conversacional: el modelo clasifica frases aisladas y no conserva el contexto de turnos anteriores.
- Las respuestas al usuario son predefinidas; el modelo no genera contenido libre, por lo que no debe evaluarse como un LLM.
- La exactitud del 99,61 % en test proviene del mismo dataset sintético; la prueba manual (97,50 %) fue redactada con ayuda de un asistente de IA, lo que el propio autor reconoce como posible fuente de sesgo optimista.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el dataset original tiene licencia CDLA-Sharing 1.0, cuyas condiciones deben revisarse antes de redistribuir datos derivados.
- El proyecto es una simulación pedagógica: no da acceso a cuentas reales ni realiza transacciones, y el autor advierte explícitamente de que no debe usarse para operaciones financieras reales.
- Longitud máxima de 48 tokens: cualquier consulta más larga se trunca y puede perder información relevante para la clasificación.
- Solo francés: no es apto para consultas en castellano ni en otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/Rihaab/chatbot-bancaire-distilcamembert
- Modelo base: `cmarkea/distilcamembert-base`
- Dataset original: https://huggingface.co/datasets/bitext/Bitext-retail-banking-llm-chatbot-training-dataset
- Modelo de traducción usado: `Helsinki-NLP/opus-mt-en-fr`
- Demo online: https://chatbot-bancaire-rihab.streamlit.app
- Repositorio GitHub: https://github.com/rihabbakkour/chatbot-bancaire
