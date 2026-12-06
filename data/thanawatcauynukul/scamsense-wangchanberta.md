# thanawatcauynukul/scamsense-wangchanberta

## Resumen

ScamSense TH es un clasificador binario de texto en tailandés desarrollado por el usuario thanawatcauynukul, orientado a la detección temprana de llamadas fraudulentas de tipo call-center scam. Se construye mediante fine-tuning del modelo WangchanBERTa base (`airesearch/wangchanberta-base-att-spm-uncased`), un transformer encoder de tipo RoBERTa adaptado al tailandés, sobre el que se aplica una cabeza de clasificación de secuencias (`CamembertForSequenceClassification`) con dos etiquetas: conversación normal (0) y llamada fraudulenta (1).

El modelo está pensado para operar sobre transcripciones de los primeros 5 a 15 segundos de una llamada, lo que lo convierte en una pieza de un pipeline de detección precoz junto con un modelo ASR emparejado (Whisper convertido a CTranslate2 INT8) publicado por el mismo autor. El objetivo es identificar patrones lingüísticos típicos de estafa telefónica —suplantación de entidades bancarias, solicitud de códigos OTP, amenazas de bloqueo de cuenta— antes de que la víctima aporte información sensible.

Con 105.245.954 parámetros y un tamaño de repositorio de 0,4 GB, es un modelo compacto que puede ejecutarse en CPU o GPU de consumo. Se distribuye bajo licencia MIT, lo que facilita su integración en productos comerciales. La relevancia actual radica en que aborda un problema muy específico del ecosistema tailandés con un coste computacional bajo y métricas reportadas por el autor muy altas en su conjunto de test principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa/Camembert) con cabeza de clasificación de secuencias |
| Parametros totales | 105.245.954 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; el ejemplo de uso trunca a `max_length=416` tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantización publicada) |
| Idiomas soportados | tailandés (th) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de WangchanBERTa base, un encoder basado en la arquitectura RoBERTa entrenado por AIResearch (VISTEC) sobre corpus tailandeses con un tokenizador SentencePiece específico para tailandés (`att-spm-uncased`). Sobre esa base se añade una cabeza de clasificación binaria implementada como `CamembertForSequenceClassification`, lo que da lugar a un total de 105.245.954 parámetros.

El fine-tuning se realizó con los siguientes hiperparámetros según la model card: learning rate 2e-5 con scheduler lineal, optimizador AdamW con weight decay 0,01, batch size 16, 3 épocas y semilla 42. El checkpoint final se seleccionó por menor pérdida de validación. El autor indica que el entrenamiento se hizo sobre guiones de llamadas fraudulentas y normales en tailandés, y que la evaluación se llevó a cabo sobre un conjunto de test dedicado de 60 clips de voz humana real (`real_test`) en condiciones de silencio, ruido y altavoz de teléfono. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset.

No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o mecanismos híbridos; se trata de un fine-tuning estándar de clasificación sobre un encoder preentrenado.

## Capacidades

- Clasificación binaria de texto en tailandés: normal (0) frente a estafa (1).
- Detección temprana de patrones de call-center scam a partir de transcripciones cortas (5 a 15 segundos).
- Funcionamiento sobre texto transcrito, no sobre audio directamente; requiere un ASR previo.
- Salida de probabilidades por clase mediante softmax, apta para umbrales ajustables en producción.
- Integración con el modelo ASR emparejado `thanawatcauynukul/scamsense-whisper-ct2` para pipelines de audio a clasificación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de forma nativa.
- Capacidad multilingüe limitada al tailandés; no se reporta rendimiento en otros idiomas.

## Casos de uso

- Detección de fraude telefónica en centralitas: el modelo puede clasificar en tiempo casi real las transcripciones de los primeros segundos de una llamada entrante y marcar alertas cuando la probabilidad de estafa supera un umbral configurable.
- Filtrado previo en aplicaciones de bloqueo de llamadas: integrado en una app móvil o pasarela VoIP, permite avisar al usuario antes de que interactúe con el supuesto estafador.
- Moderación en plataformas de atención al cliente: clasificación de conversaciones grabadas para auditoría posterior y detección de suplantaciones de identidad bancaria.
- Análisis forense de grabaciones: procesamiento por lotes de conjuntos de llamadas sospechosas para priorizar la revisión humana en investigaciones.
- Sistemas de alerta para usuarios vulnerables: combinado con el ASR emparejado, permite generar avisos automáticos a personas mayores o perfiles de riesgo durante la llamada.
- Investigación académica en PLN tailandés aplicado a seguridad: el modelo sirve como baseline reproducible para experimentos de detección de fraude con WangchanBERTa.
- Enriquecimiento de datasets de fraude: etiquetado automático de grandes volúmenes de transcripciones para construir corpus de entrenamiento o evaluación.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Conjunto | Metrica | Valor |
|---|---|---|
| Test principal (n=2.129, 15 s) | Accuracy | 99,34 % |
| Test principal (n=2.129, 15 s) | Precision | 99,31 % |
| Test principal (n=2.129, 15 s) | Recall | 99,31 % |
| Test principal (n=2.129, 15 s) | F1 | 0,9931 |
| Test principal (n=2.129, 15 s) | ROC-AUC | 0,9998 |
| Voz humana real (n=60, 5 s) | F1 | 0,889 (Acc 90,0 %, Precision 100 %, Recall 80,0 %) |
| Voz humana real (n=60, 10 s) | F1 | 0,947 (Acc 95,0 %, Precision 100 %, Recall 90,0 %) |
| Voz humana real (n=60, 15 s) | F1 | 0,929 |

El autor indica que el modelo quedó en primera posición entre 7 modelos comparados en el test principal. No se detallan los modelos competidores ni sus cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,4 a 0,5 GB para los pesos, más overhead de activaciones; en la práctica, menos de 1 GB.
- VRAM estimada en FP16: alrededor de 0,2 a 0,3 GB para pesos.
- Cabe holgadamente en cualquier GPU de consumo (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para volúmenes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesamiento por lotes a gran escala; para uso individual, cualquier GPU moderna es suficiente.
- Opciones de despliegue: `transformers` con PyTorch, ONNX Runtime, TorchScript, vLLM (soporte de modelos encoder limitado), TGI o servicios de inferencia ligeros. Para CPU, ONNX o cuantización dinámica INT8 reducen latencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU para entradas cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScamSense TH (este modelo) | 105,2 M | no disponible (uso a 416 tokens) | Clasificación binaria de estafa en tailandés | MIT | Hugging Face |
| WangchanBERTa base (`airesearch/wangchanberta-base-att-spm-uncased`) | ~110 M | 416 tokens | Modelo base de lenguaje tailandés | MIT/Apache (según model card original) | Hugging Face |
| XLM-RoBERTa base | ~278 M | 512 tokens | Clasificación multilingüe | MIT | Hugging Face |
| PhayaThaiBERT u otros BERT tailandeses | variable | variable | NLP tailandés general | variable | Hugging Face |

No se dispone de comparativas publicadas con otros clasificadores específicos de estafa telefónica en tailandés en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluación de voz humana real es muy pequeño (n=60), por lo que las métricas de F1 en ese escenario tienen alta varianza y deben interpretarse con cautela.
- El rendimiento reportado del 99,34 % en el test principal puede reflejar solapamiento entre entrenamiento y test o un dataset sintético; no se documenta la separación exacta.
- El modelo depende de la calidad de la transcripción ASR; errores del reconocedor degradan la clasificación.
- Solo cubre tailandés; no se ha validado en otros idiomas ni en code-switching.
- Riesgo de falsos positivos en llamadas legítimas con vocabulario similar (por ejemplo, comunicaciones reales de bancos que solicitan verificación).
- No se documentan sesgos demográficos, dialectales ni de género; el tailandés tiene variación regional que puede no estar representada.
- No apto para decisiones automatizadas sin supervisión humana en contextos de alto impacto (bloqueo de líneas, denuncias).
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base WangchanBERTa.
- No se especifican requisitos de atribución ni restricciones adicionales más allá de la licencia MIT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thanawatcauynukul/scamsense-wangchanberta
- Modelo base: https://huggingface.co/airesearch/wangchanberta-base-att-spm-uncased
- Modelo ASR emparejado: https://huggingface.co/thanawatcauynukul/scamsense-whisper-ct2
- Repositorio GitHub del proyecto: https://github.com/thanawat-c/scamsense-web
