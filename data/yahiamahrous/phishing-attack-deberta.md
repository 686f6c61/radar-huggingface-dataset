# YahiaMahrous/phishing-attack-deberta

## Resumen

`YahiaMahrous/phishing-attack-deberta` es un clasificador de texto basado en DeBERTa-v3-xsmall, desarrollado por Yahia Mahrous Mohammed Ahmed y Mohammed Nashaat Safwat Abdelmegeed (Alexandria National University, ANU), que distingue entre peticiones HTTP normales (clase 0) y peticiones maliciosas (clase 1). El modelo parte de un modelo previo de phishing por correo electrónico (`YahiaMahrous/phishing-deberta`, a su vez derivado de `microsoft/deberta-v3-xsmall`) y se ha reentrenado específicamente sobre peticiones web del dataset CSIC 2010, cubriendo ataques como inyección SQL, XSS, path traversal y manipulación de parámetros.

La relevancia práctica es acotada pero clara: ofrece una señal probabilística rápida (menos de 10 minutos de entrenamiento en GPU, inferencia de milisegundos) para sistemas de detección de ataques web en entornos controlados o como componente auxiliar de un pipeline de seguridad. Con 99,55 % de accuracy y 0 falsos positivos en el conjunto de test, el modelo es competitivo frente a alternativas BERT-base y FNet-base entrenadas con la misma configuración.

No obstante, el propio autor advierte de una limitación crítica: el modelo ha aprendido la distribución de un único escenario ficticio (una tienda online del CSIC 2010), por lo que su generalización a peticiones de sitios web reales es muy pobre. Debe considerarse una señal más entre varias y no un detector autónomo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-xsmall (transformer encoder con atención desacoplada) |
| Parámetros totales | no disponible (DeBERTa-v3-xsmall tiene del orden de 22 M, dato no confirmado en la model card) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (truncado con `truncation="longest_first"`) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors / PyTorch (compatible con `transformers`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder DeBERTa-v3-xsmall adaptado a clasificación de secuencias con dos etiquetas (Normal / Attack). La entrada se construye como un par de secuencias: primero el método HTTP y la ruta (`GET /tienda1/publico/anadir.jsp`), después los parámetros de la petición (`id=2&nombre=Jam%F3n&precio=85`), truncados o rellenados a 128 tokens. La cabeza de clasificación devuelve dos logits que, tras softmax, se interpretan como probabilidades de cada clase.

El entrenamiento parte del checkpoint `YahiaMahrous/phishing-deberta` y se realiza sobre el dataset CSIC 2010 (vía el espejo `b1nch3f/csic-dataset`), tras eliminar 62.339 peticiones duplicadas y aplicar una partición estratificada 70/15/15: 24.030 filas de entrenamiento, 5.149 de validación y 5.150 de test. La configuración es AdamW con learning rate 2e-5, weight decay 0,01, decaimiento lineal con 10 % de warm-up, batch 16, 3 épocas, gradient clipping 1,0, precisión mixta fp16 y semilla 42. El mejor checkpoint se selecciona por F1 de validación (0,9957). El entrenamiento se ejecutó en una AMD Radeon RX 9060 XT (16 GB) con PyTorch 2.11 (ROCm) y Transformers 5.27.

## Capacidades

- Clasificación binaria de peticiones HTTP en dos clases: Normal (0) y Attack (1).
- Detección de inyección SQL, XSS, path traversal y manipulación de parámetros dentro del dominio del dataset CSIC 2010.
- Procesamiento de pares de secuencias (método + ruta, parámetros) con truncado a 128 tokens.
- Salida probabilística (softmax de dos logits) apta para umbralización configurable.
- Inferencia en inglés únicamente.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso: es un clasificador de texto puro.

## Casos de uso

- Filtrado auxiliar en un WAF experimental: el modelo puede puntuar cada petición HTTP entrante y combinarse con reglas de patrón (como hace la demo del autor, que usa 13 reglas para el veredicto final y muestra este modelo solo como información) para añadir una señal estadística a la decisión.
- Detección de inyección SQL y XSS en entornos de laboratorio: útil para validar pipelines de extracción de características y comparar arquitecturas (DeBERTa vs BERT vs FNet) sobre el mismo corpus CSIC 2010.
- Investigación académica en seguridad web: sirve como baseline reproducible con métricas publicadas (accuracy, precision, recall, F1, ROC-AUC) y configuración de entrenamiento documentada.
- Prototipado de clasificadores de tráfico malicioso: al ser un modelo pequeño (DeBERTa-v3-xsmall) y entrenar en 7 minutos en una GPU consumer, es adecuado para iterar rápidamente sobre nuevos datasets antes de escalar a modelos mayores.
- Educación y demostraciones: la demo pública en Streamlit (`phishing-bert-vs-fnet.streamlit.app`, pestaña "Check a URL") permite ilustrar cómo se comporta un clasificador transformer sobre peticiones HTTP concretas.
- Componente de ensemble en sistemas de detección: combinado con BERT-base y FNet-base (los modelos compañeros del autor), permite construir un voto mayoritario o un meta-clasificador con mejor robustez que cualquiera de los tres por separado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test retenido (5.150 peticiones):

| Métrica | DeBERTa-v3-xsmall (este modelo) | BERT-base | FNet-base |
|---|---|---|---|
| Accuracy | 99,55 % | 98,99 % | 97,61 % |
| Precision | 1,0000 | 0,9965 | 0,9916 |
| Recall | 0,9902 | 0,9813 | 0,9558 |
| F1 | 0,9951 | 0,9889 | 0,9734 |
| ROC-AUC | 0,9985 | 0,9971 | 0,9953 |
| Falsos negativos | 23 | 44 | 104 |
| Falsas alarmas | 0 | 8 | 19 |
| Tiempo de entrenamiento (3 épocas, GPU) | 7 min | 9 min | 9 min |
| Accuracy en el test de correo electrónico tras este entrenamiento | 86,95 % | 89,27 % | 83,47 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un modelo del tamaño de DeBERTa-v3-xsmall (del orden de 22 M de parámetros); en fp16, por debajo de 500 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entrenó en una AMD Radeon RX 9060 XT (16 GB) con ROCm. Para inferencia, CPU es viable con latencias de decenas de milisegundos por petición.
- Cabe en GPU consumer: sí, en cualquier RTX o Radeon con más de 1 GB de VRAM; también en CPU.
- Opciones de despliegue: `transformers` (PyTorch), exportación a ONNX, integración en FastAPI o similar. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos generativos, no a clasificadores encoder).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el tiempo de entrenamiento (7 minutos para 3 épocas sobre 24.030 filas) sugiere inferencia en el orden de milisegundos por muestra en GPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Accuracy (CSIC 2010 test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `YahiaMahrous/phishing-attack-deberta` | DeBERTa-v3-xsmall | no disponible (~22 M) | 128 tokens | 99,55 % | Apache 2.0 | Hugging Face |
| `YahiaMahrous/phishing-attack-bert` | BERT-base | no disponible (~110 M) | 128 tokens | 98,99 % | no disponible en la información | Hugging Face |
| `YahiaMahrous/phishing-attack-fnet` | FNet-base | no disponible (~110 M) | 128 tokens | 97,61 % | no disponible en la información | Hugging Face |

Los tres modelos compañeros se entrenaron con la misma configuración y sobre el mismo dataset, lo que permite una comparación directa. DeBERTa-v3-xsmall obtiene la mejor accuracy, F1 y ROC-AUC, con cero falsas alarmas, a costa de un modelo más pequeño y un entrenamiento más rápido.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo aprendió de peticiones a una única tienda ficticia del CSIC 2010. Sobre parámetros de sitios web reales (una consulta de búsqueda, un identificador de vídeo) marca casi todo como ataque. Solo debe usarse con peticiones similares a las del CSIC 2010.
- Muchos ataques del CSIC son "parameter tampering" específicos de esa tienda (campo renombrado, identificador imposible), lo que infla las métricas y reduce la transferencia a otros escenarios.
- Regresión en la tarea original: tras este fine-tuning, la accuracy en el test de correo electrónico baja al 86,95 % (frente a valores superiores del modelo de phishing original). Para correos debe usarse `YahiaMahrous/phishing-deberta`.
- Solo inglés: no hay soporte multilingüe.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea: el modelo es una señal más entre varias y no una garantía; no debe confiarse en él de forma aislada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia del modelo base `microsoft/deberta-v3-xsmall` (MIT) y del dataset CSIC 2010 antes de desplegar en producción.
- Sin datos publicados de cuantización, latencia ni throughput; cualquier estimación de producción debe medirse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YahiaMahrous/phishing-attack-deberta
- Modelo base (phishing por correo): https://huggingface.co/YahiaMahrous/phishing-deberta
- Modelo base original: https://huggingface.co/microsoft/deberta-v3-xsmall
- Modelo compañero BERT: https://huggingface.co/YahiaMahrous/phishing-attack-bert
- Modelo compañero FNet: https://huggingface.co/YahiaMahrous/phishing-attack-fnet
- Dataset CSIC 2010 (espejo): https://huggingface.co/datasets/b1nch3f/csic-dataset
- Demo en vivo: https://phishing-bert-vs-fnet.streamlit.app/
- Código, notebooks y memoria: https://github.com/yahia-dev237/phishing-email-detection
