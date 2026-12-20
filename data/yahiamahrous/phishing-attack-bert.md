# YahiaMahrous/phishing-attack-bert

## Resumen

YahiaMahrous/phishing-attack-bert es un clasificador binario de peticiones HTTP desarrollado por Yahia Mahrous Mohammed Ahmed y Mohammed Nashaat Safwat Abdelmegeed (Alexandria National University), bajo la supervisión de la Dra. Fatma Hossam. El modelo distingue entre tráfico normal (clase 0) y tráfico de ataque (clase 1), cubriendo payloads como inyección SQL, XSS, path traversal y manipulación de parámetros. Se construye sobre `bert-base-uncased` pasando primero por un ajuste fino intermedio en detección de phishing por correo (`YahiaMahrous/phishing-bert`) y después por un ajuste fino específico sobre el dataset CSIC 2010 de peticiones HTTP.

La entrada es un par de frases: el método y la ruta de la petición (`GET /tienda1/publico/anadir.jsp`) y, por separado, la cadena de parámetros (`id=2&nombre=Jam%F3n&precio=85`), truncada o rellenada a 128 tokens. Con 110 millones de parámetros en arquitectura BERT-base, el modelo alcanza un 98,99 % de accuracy y un F1 de 0,9889 sobre el conjunto de test retenido de 5.150 peticiones, con 44 falsos negativos y 8 falsos positivos.

Su relevancia práctica es acotada pero clara: sirve como ejemplo reproducible de detección de ataques web mediante transformers, con código, notebooks y comparativa frente a FNet-base y DeBERTa-v3-xsmall publicados por los autores. No obstante, el propio autor advierte que el modelo aprendió de un único escenario ficticio (una tienda online del CSIC 2010) y que sobre parámetros de sitios reales marca casi todo como ataque, por lo que debe usarse solo como señal auxiliar y nunca como único mecanismo de defensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (bert-base-uncased) |
| Parametros totales | ~110 millones (BERT-base, valor estándar de la arquitectura; no indicado explícitamente en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (truncado/rellenado a max_length=128) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de transformers (safetensors/PyTorch, no especificado en la model card) |

## Arquitectura y entrenamiento

El modelo es un BERT-base estándar con cabeza de clasificación de secuencias para dos clases, inicializado desde `bert-base-uncased` y ajustado en dos fases: primero en detección de phishing por correo (`YahiaMahrous/phishing-bert`) y después en detección de ataques en peticiones HTTP. La entrada se formula como sentence pair, separando método/ruta y parámetros, con truncado `longest_first` a 128 tokens.

El entrenamiento usa el dataset CSIC 2010 HTTP (CSIC, Consejo Superior de Investigaciones Científicas) a través del espejo de Hugging Face `b1nch3f/csic-dataset`. Tras eliminar 62.339 peticiones duplicadas, se aplicó un split estratificado 70/15/15: 24.030 ejemplos de entrenamiento, 5.149 de validación y 5.150 de test. Hiperparámetros idénticos para todos los modelos comparados: AdamW, learning rate 2e-5, weight decay 0,01, decaimiento lineal con 10 % de warm-up, batch 16, 3 épocas, gradient clipping 1.0, precisión mixta fp16, semilla 42 y selección del mejor checkpoint por F1 de validación (mejor F1 en validación: 0,9897). El entrenamiento se ejecutó en una AMD Radeon RX 9060 XT de 16 GB con PyTorch 2.11 (ROCm) y Transformers 5.27, con una duración de 9 minutos para las 3 épocas. No se menciona uso de RLHF, DPO ni datos sintéticos adicionales.

## Capacidades

- Clasificación binaria de peticiones HTTP en Normal (0) o Attack (1).
- Detección de payloads de inyección SQL, XSS, path traversal, manipulación de parámetros y otros ataques presentes en CSIC 2010.
- Salida de probabilidades por clase (softmax sobre logits de dos clases), apta para umbralización ajustable.
- Compatible con la librería `transformers` (`AutoTokenizer` + `AutoModelForSequenceClassification`) y con `endpoints_compatible`.
- Procesamiento de sentence pairs (método/ruta + parámetros) con truncado a 128 tokens.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés.
- No tiene capacidad de generación de texto; es exclusivamente un clasificador.

## Casos de uso

- Detección de inyección SQL en parámetros de consulta: el modelo recibe la ruta y la cadena de parámetros y devuelve la probabilidad de ataque; puede integrarse como filtro previo en un WAF para marcar peticiones sospechosas antes de que lleguen al backend.
- Identificación de payloads XSS en formularios y query strings: al separar método/ruta de parámetros, el modelo captura patrones como `
