# YahiaMahrous/phishing-deberta

## Resumen

`YahiaMahrous/phishing-deberta` es un modelo de clasificacion de texto en ingles obtenido al afinar `microsoft/deberta-v3-xsmall` para detectar correos de phishing. Recibe como entrada un par de secuencias (asunto y cuerpo del correo, truncados o rellenados a 256 tokens) y devuelve una probabilidad binaria: 0 para legitimo y 1 para phishing. Lo desarrollan Yahia Mahrous Mohammed Ahmed y Mohammed Nashaat Safwat Abdelmegeed (Alexandria National University), con supervision de la Dra. Fatma Hossam.

El modelo tiene 70,8 millones de parametros (22 M en las capas del transformer y 49 M en el vocabulario de 128.000 tokens) y se apoya en la arquitectura DeBERTa-v3 con atencion desacoplada (contenido de palabra y posicion se atienden por separado) y preentrenamiento de estilo ELECTRA. Se entreno sobre 202.332 correos procedentes de nueve corpus publicos (TREC-05/06/07, CEAS-08, Enron, Ling-Spam, Nazario, Nigerian Fraud y SpamAssassin), con una particion estratificada 70/15/15.

Su relevancia practica es que ofrece un coste de inferencia bajo (2,35 ms por correo en GPU) con una precision del 99,41% en el conjunto de test, y se publica junto a dos modelos companeros (BERT y FNet) entrenados con los mismos datos y ajustes, lo que permite una comparativa controlada. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DeBERTa-v3 (12 capas, anchura 384, atencion desacoplada, preentrenamiento estilo ELECTRA) |
| Parametros totales | 70.830.722 (22 M en capas + 49 M en vocabulario de 128k tokens) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncado o rellenado a `max_length=256`) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-xsmall` (He et al., ICLR 2023), un transformer de 12 capas y anchura 384 que sustituye la atencion estandar por atencion desacoplada: el contenido de cada token y su posicion se atienden por separado, lo que mejora la modelizacion de dependencias relativas con menos parametros. El preentrenamiento sigue el esquema ELECTRA, con un discriminador que detecta tokens reemplazados en lugar de un generador autoregresivo clasico.

El ajuste fino se realizo sobre el dataset *Phishing Email Curated Datasets* de Champa (Zenodo, CC-BY-4.0). De 208.704 filas originales se limpiaron HTML, duplicados y etiquetas contradictorias, quedando 202.332 correos repartidos en 141.632 de entrenamiento, 30.350 de validacion y 30.350 de test. La entrada es un par de secuencias (asunto y cuerpo) con truncado solo en la segunda. Hiperparametros: AdamW, learning rate 2e-5, weight decay 0.01, decaimiento lineal con 10% de warm-up, batch 16, 3 epocas, gradient clipping 1.0, precision mixta fp16, semilla 42 y seleccion del mejor checkpoint por F1 de validacion. El entrenamiento se ejecuto en una AMD Radeon RX 9060 XT (16 GB) con PyTorch 2.11 (ROCm) y Transformers 5.27, y duro 87 minutos.

## Capacidades

- Clasificacion binaria de correos en legitimo (0) o phishing (1) a partir de asunto y cuerpo.
- Salida calibrada como probabilidad mediante softmax sobre los logits.
- Procesamiento de asunto ausente (se sustituye por `(no subject)`).
- Manejo de entradas de hasta 256 tokens; las mas largas se truncan por la segunda secuencia.
- Inferencia rapida: 2,35 ms por correo en GPU segun el autor.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Filtrado de correo entrante en pasarelas de correo: el modelo actua como una senal adicional en el pipeline de spam/phishing, evaluando asunto y cuerpo en 256 tokens antes de entregar el mensaje al buzon.
- Moderacion de formularios y bandejas de soporte: clasificar mensajes de clientes que llegan a traves de formularios web para separar intentos de ingenieria social de consultas legitimas, con la probabilidad como umbral configurable.
- Analisis de corpus historicos de spam: al estar entrenado sobre TREC, Enron, SpamAssassin y CEAS-08, es adecuado para etiquetar automaticamente conjuntos de correos de esas fuentes en tareas de investigacion.
- Sistemas de alerta temprana en SOC: integrar el modelo como primer filtro para priorizar revision humana de correos sospechosos, aprovechando su baja tasa de falsos positivos (43 en el conjunto de test) para no saturar a los analistas.
- Clasificacion por lotes en pipelines de datos: con 2,35 ms por correo en GPU, procesar decenas de miles de mensajes en minutos para construir conjuntos de entrenamiento o auditorias de seguridad.
- Comparativa academica de arquitecturas: al compartir datos y ajustes con `YahiaMahrous/phishing-bert` y `YahiaMahrous/phishing-fnet`, sirve como referencia controlada para estudiar el compromiso entre precision, memoria y latencia en clasificacion de correo.
- Demo interactiva: el autor publica una demo en Streamlit para probar el clasificador con correos de ejemplo.

## Benchmarks y rendimiento

Resultados en el conjunto de test retenido (30.350 correos), comparados con los modelos companeros entrenados con los mismos datos y ajustes:

| Metrica | DeBERTa-v3-xsmall (este modelo) | BERT | FNet |
|---|---|---|---|
| Accuracy | 99,41% | 99,45% | 99,31% |
| Precision | 0,9970 | 0,9955 | 0,9935 |
| Recall | 0,9907 | 0,9930 | 0,9922 |
| F1 (phishing) | 0,9938 | 0,9942 | 0,9928 |
| ROC-AUC | 0,9997 | 0,9998 | 0,9996 |
| Phishing no detectados | 136 | 102 | 114 |
| Falsas alarmas | 43 | 66 | 95 |
| Parametros | 70,8 M | 109,5 M | 82,9 M |
| Tiempo de entrenamiento (3 epocas, GPU) | 87 min | 99 min | 102 min |
| Tiempo de prediccion por correo (GPU) | 2,35 ms | 4,27 ms | 4,18 ms |

Segun el autor, la diferencia de accuracy frente a BERT no es estadisticamente significativa (test exacto de McNemar, p = 0,45). En un conjunto mas nuevo y parcialmente generado por maquina de 2.000 correos (Miltchev et al., 2024), la accuracy cae al 70,5% (F1 0,582) y, con umbral del 50%, el modelo no marca ningun correo legitimo pero deja pasar el 59% del phishing (ROC-AUC 0,94).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: alrededor de 0,3 GB de pesos mas el overhead de activaciones y tokenizador; cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, RX 9060 XT) o aceleradores de datacenter (A100, H100) si se necesita throughput masivo; el entrenamiento del autor se hizo en una RX 9060 XT de 16 GB.
- Tambien es viable en CPU para volumenes moderados, aunque el autor solo reporta tiempos en GPU (2,35 ms por correo).
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, Text Embeddings Inference (el repo incluye el tag `text-embeddings-inference`), endpoints compatibles, y conversion a ONNX o cuantizacion dinamica si se requiere menor latencia en CPU.
- Latencia y throughput: 2,35 ms por correo en GPU segun el autor; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (test) | F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `YahiaMahrous/phishing-deberta` (este) | 70,8 M | 256 tokens | 99,41% | 0,9938 | Apache 2.0 | Hugging Face |
| `YahiaMahrous/phishing-bert` | 109,5 M | 256 tokens | 99,45% | 0,9942 | No disponible en la informacion | Hugging Face |
| `YahiaMahrous/phishing-fnet` | 82,9 M | 256 tokens | 99,31% | 0,9928 | No disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos companeros del mismo autor, entrenados con datos, particion y ajustes identicos; no se dispone de datos de otros clasificadores de phishing publicados para comparar en condiciones equivalentes.

## Limitaciones y advertencias

- La etiqueta 1 agrupa phishing y otro spam, siguiendo el etiquetado del dataset original; no distingue entre ambas categorias.
- La mayoria de los correos de entrenamiento son de 1998-2008. En un conjunto mas nuevo y parcialmente generado por maquina (Miltchev et al., 2024) la accuracy baja al 70,5% (F1 0,582) y el modelo es demasiado conservador con el umbral del 50%: no marca ningun legitimo pero deja pasar el 59% del phishing (ROC-AUC 0,94). Se recomienda umbral mas bajo en correos de nueva generacion.
- Solo ingles; las entradas de mas de 256 tokens se truncan.
- No utiliza remitente, cabeceras, adjuntos ni reputacion de URL, que son senales clave en la deteccion real de phishing.
- Un clasificador de este tipo es una senal adicional, no una garantia; no debe usarse como unico mecanismo de decision.
- No se documentan sesgos especificos aparte del sesgo de dominio temporal y de idioma descrito.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si el riesgo de falsos negativos y falsos positivos derivado de la distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YahiaMahrous/phishing-deberta
- Modelo base: https://huggingface.co/microsoft/deberta-v3-xsmall
- Modelo companero BERT: https://huggingface.co/YahiaMahrous/phishing-bert
- Modelo companero FNet: https://huggingface.co/YahiaMahrous/phishing-fnet
- Demo en Streamlit: https://phishing-bert-vs-fnet.streamlit.app/
- Codigo, notebooks, informe y articulo: https://github.com/yahia-dev237/phishing-email-detection
- Dataset: https://zenodo.org/records/8339691
