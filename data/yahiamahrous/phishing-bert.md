# YahiaMahrous/phishing-bert

## Resumen

`YahiaMahrous/phishing-bert` es un modelo de clasificacion de texto basado en `google-bert/bert-base-uncased` afinado para detectar correos de phishing. Lo desarrollan Yahia Mahrous Mohammed Ahmed y Mohammed Nashaat Safwat Abdelmegeed (Alexandria National University), y recibe como entrada el asunto y el cuerpo de un correo para devolver una probabilidad de dos clases: legitimo (0) o phishing (1).

Se trata de un BERT base con 109,5 millones de parametros, 12 capas y 12 cabezas de atencion, entrenado sobre 202.332 correos procedentes de nueve corpus publicos (TREC-05/06/07, CEAS-08, Enron, Ling-Spam, Nazario, Nigerian Fraud y SpamAssassin). El modelo reporta un 99,45% de accuracy y un F1 de 0,9942 sobre un conjunto de test de 30.350 correos, con 102 phishing no detectados y 66 falsos positivos. Su relevancia practica radica en que es un clasificador pequeno (0,4 GB en el repositorio), desplegable en GPU de consumo y compatible con `text-embeddings-inference`, lo que permite integrarlo como una senal mas en una pasarela de correo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, 12 capas, 12 cabezas de atencion, self-attention multi-cabeza) |
| Parametros totales | 109.483.778 (109,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado a 256 en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y mantiene su arquitectura de encoder transformer con atencion multi-cabeza en 12 capas y 12 cabezas, a la que se anade una cabeza de clasificacion de secuencias para dos clases. El autor senala que BERT mezcla las palabras del correo mediante self-attention aprendida, lo que le permitio superar ligeramente a FNet en el conjunto de test (test exacto de McNemar, p = 0,003); frente a DeBERTa-v3-xsmall la diferencia no es significativa (p = 0,45).

El entrenamiento se realizo sobre el dataset "Phishing Email Curated Datasets" de Champa (Zenodo, CC-BY-4.0), compuesto por nueve corpus publicos. De 208.704 filas se limpiaron hasta 202.332 correos (HTML eliminado, duplicados y etiquetas contradictorias descartados) y se dividieron 70/15/15 de forma estratificada: 141.632 de entrenamiento, 30.350 de validacion y 30.350 de test. La configuracion fue identica para los tres modelos comparados: AdamW, learning rate 2e-5, weight decay 0,01, decaimiento lineal con 10% de warm-up, batch 16, 3 epocas, gradient clipping 1,0, precision mixta fp16, semilla 42 y seleccion del mejor checkpoint por F1 de validacion. El hardware empleado fue una AMD Radeon RX 9060 XT de 16 GB con PyTorch 2.11 (ROCm) y Transformers 5.27.

## Capacidades

- Clasificacion binaria de correos en legitimo (0) o phishing (1) a partir de un par de secuencias (asunto y cuerpo).
- Devuelve probabilidades por clase mediante softmax sobre los logits, lo que permite fijar umbrales de decision ajustables.
- Entrada en formato sentence-pair con truncado a 256 tokens y padding a longitud fija.
- Inferencia en ingles unicamente.
- No es un modelo generativo: no soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No procesa imagenes, audio ni datos estructurados; solo texto plano de asunto y cuerpo.
- Compatible con `text-embeddings-inference` y con endpoints compatibles del Hub de Hugging Face.

## Casos de uso

- Filtrado en pasarela de correo entrante: el modelo se ejecuta por cada correo recibido (4,27 ms por correo en GPU segun el autor) y la probabilidad de phishing se usa como una senal mas junto a SPF/DKIM/DMARC y listas de reputacion. Su coste por inferencia lo hace viable en linea.
- Clasificacion por lotes de buzones historicos: procesar miles de correos archivados para etiquetar posibles phishing y priorizar revisiones forenses o auditorias de seguridad.
- Enriquecimiento de alertas SOC: al recibir un correo reportado por un usuario, el modelo aporta una puntuacion objetiva que ayuda a triar entre incidentes reales y falsos positivos.
- Formacion y simulacros de phishing: etiquetar automaticamente plantillas de campana para comprobar que el conjunto de correos de prueba se clasifica como phishing antes de enviarlo.
- Investigacion academica y reproduccion: el repositorio incluye notebooks, informe y paper, y dispone de dos modelos comparables (FNet y DeBERTa-v3-xsmall) entrenados con los mismos datos y ajustes, lo que facilita experimentos controlados sobre clasificacion de correo.
- Prototipado rapido con demo publica: la demo de Streamlit permite evaluar el comportamiento con correos propios sin desplegar infraestructura, util para validar el enfoque antes de integrarlo.
- Deteccion de spam generico: aunque la etiqueta 1 agrupa phishing y otro spam, el modelo puede servir como filtro de spam de primera linea en sistemas con volumen moderado.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test reservado (30.350 correos), segun la model card:

| Metrica | BERT (este modelo) | FNet | DeBERTa-v3-xsmall |
|---|---|---|---|
| Accuracy | 99,45% | 99,31% | 99,41% |
| Precision | 0,9955 | 0,9935 | 0,9970 |
| Recall | 0,9930 | 0,9922 | 0,9907 |
| F1 (phishing) | 0,9942 | 0,9928 | 0,9938 |
| ROC-AUC | 0,9998 | 0,9996 | 0,9997 |
| Phishing no detectados | 102 | 114 | 136 |
| Falsos positivos | 66 | 95 | 43 |
| Parametros | 109,5 M | 82,9 M | 70,8 M |
| Tiempo de entrenamiento (3 epocas, GPU) | 99 min | 102 min | 87 min |
| Tiempo de prediccion por correo (GPU) | 4,27 ms | 4,18 ms | 2,35 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 (109,5 M de parametros), alrededor de 0,3 GB en fp16 y menos de 0,2 GB en cuantizacion int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno con una AMD Radeon RX 9060 XT de 16 GB bajo ROCm, y el modelo cabe holgadamente en tarjetas de consumo como RTX 3060, RTX 4060 o RTX 4090.
- Cabe en GPU de consumo y tambien en CPU para volumenes moderados, dado el tamano reducido del modelo.
- Opciones de despliegue: `transformers` (PyTorch), `text-embeddings-inference` (soportado segun las etiquetas del Hub), endpoints compatibles del Hub, y exportacion a ONNX o cuantizacion con herramientas estandar.
- Latencia y throughput: 4,27 ms por correo en GPU segun la model card; no se publican cifras de throughput agregado ni de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (test) | F1 (phishing) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `YahiaMahrous/phishing-bert` | 109,5 M | 256 tokens | 99,45% | 0,9942 | Apache-2.0 | Hugging Face |
| `YahiaMahrous/phishing-fnet` | 82,9 M | 256 tokens | 99,31% | 0,9928 | no disponible en la informacion | Hugging Face |
| `YahiaMahrous/phishing-deberta` | 70,8 M | 256 tokens | 99,41% | 0,9938 | no disponible en la informacion | Hugging Face |

Los tres modelos se entrenaron con exactamente los mismos datos, division y ajustes, por lo que la comparativa es directa. FNet es mas pequeno y ligeramente menos preciso (diferencia significativa, p = 0,003); DeBERTa-v3-xsmall es el mas pequeno y el mas rapido en inferencia (2,35 ms por correo), con precision estadisticamente equivalente a BERT (p = 0,45) pero con mas phishing no detectados (136 frente a 102) y menos falsos positivos (43 frente a 66).

## Limitaciones y advertencias

- La etiqueta 1 agrupa phishing y otro spam, siguiendo el dataset de origen; el modelo no distingue entre ambas categorias.
- La mayoria de los correos de entrenamiento proceden de aproximadamente 1998-2008. Sobre un conjunto mas reciente y parcialmente generado por maquina de 2.000 correos (Miltchev et al., 2024), la accuracy cae al 77,4% (F1 0,766), lo que indica una degradacion importante ante correos modernos.
- Solo ingles; las entradas de mas de 256 tokens se truncan, por lo que el contenido relevante al final de correos largos puede perderse.
- No utiliza remitente, cabeceras, adjuntos ni reputacion de URL, que son senales criticas en la deteccion real de phishing.
- El propio autor advierte de que un clasificador como este es una senal entre varias y no una garantia; no debe usarse como unico criterio de bloqueo.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea (falsos positivos y negativos) que debe gestionarse con umbrales y revision humana.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones del dataset de origen (Champa, CC-BY-4.0) si se redistribuyen datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YahiaMahrous/phishing-bert
- Demo en Streamlit: https://phishing-bert-vs-fnet.streamlit.app/
- Codigo, notebooks, informe y paper: https://github.com/yahia-dev237/phishing-email-detection
- Modelo companion FNet: https://huggingface.co/YahiaMahrous/phishing-fnet
- Modelo companion DeBERTa: https://huggingface.co/YahiaMahrous/phishing-deberta
- Modelo base: https://huggingface.co/bert-base-uncased
- Dataset de origen: https://zenodo.org/records/8339691
