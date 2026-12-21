# sanjana04/ghost-job-detector

## Resumen

Ghost Job Detector es un clasificador multi-etiqueta basado en `google/muril-base-cased` (BERT multilingue para lenguas indias) afinado para detectar cuatro tipos de problemas en ofertas de empleo, descripciones de puesto (JD) y mensajes de reclutadores en el contexto del mercado laboral de India: `scam` (estafa), `ghost` (vacante fantasma), `harvesting` (recoleccion de datos personales) e `inflated` (requisitos inflados o contradictorios). Lo desarrolla la usuaria de Hugging Face `sanjana04` y se publica con licencia Apache 2.0.

El modelo tiene 237,6 millones de parametros y se ha entrenado sobre el dataset propio `sanjana04/ghostjobs-in` junto con publicaciones fraudulentas reales de EMSCAD, en 4 epocas y 7103 ejemplos (589 segundos en una GPU T4 de Kaggle). Su relevancia practica radica en atacar un problema real de los buscadores de empleo en India: distinguir ofertas genuinas de anuncios que hacen perder tiempo, piden dinero o recaban Aadhaar, PAN y datos bancarios.

No obstante, la propia model card advierte de que el transformer por si solo produce una tasa muy alta de falsos positivos en ofertas genuinas (36,2 % en test y 50 % en el conjunto gold), por lo que el sistema que el autor considera "desplegado" combina este transformer con un modelo TF-IDF y reglas transparentes de red flags, alcanzando un Macro F1 de 0,893 en test y 0,902 en gold.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base: `google/muril-base-cased`, 12 capas, hidden size 768, 12 cabezas de atencion) |
| Parametros totales | 237.559.300 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base MURIL admite hasta 512 tokens, pero la model card no lo especifica) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan versiones GGUF, ONNX ni cuantizaciones) |
| Idiomas soportados | Ingles (`en`) e hindi (`hi`); los tags mencionan tambien Hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien se referencia `joblib` para el componente TF-IDF del sistema completo) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `google/muril-base-cased`, un encoder BERT multilingue preentrenado para 17 lenguas indias, adaptado aqui como clasificador multi-etiqueta con activacion sigmoide (la model card indica `function_to_apply="sigmoid"` y `top_k=None`). Se entrena con 4 epocas sobre 7103 ejemplos procedentes del dataset sintetico `sanjana04/ghostjobs-in` y de publicaciones fraudulentas reales de EMSCAD. El entrenamiento completo se realizo en una GPU T4 gratuita de Kaggle en 589 segundos.

La innovacion principal no esta en la arquitectura sino en el diseno de evaluacion y en el sistema compuesto. El split de test sintetico es "template-disjoint": cada frase de red flag, descripcion de empresa y linea de aplicacion del test procede de formulaciones nunca vistas en entrenamiento, lo que evita que el modelo apruebe simplemente memorizando plantillas. Ademas, el autor publica un conjunto gold de 48 ofertas escritas a mano, independiente del generador, para medir el rendimiento sobre texto mas realista. El sistema "shipped" combina la salida del transformer con un modelo TF-IDF + regresion logistica y reglas de red flags, y la demo de Gradio cita las lineas exactas que motivan cada flag.

## Capacidades

- Clasificacion multi-etiqueta de texto de ofertas de empleo en cuatro categorias: `scam`, `ghost`, `harvesting` e `inflated`.
- Deteccion de senales de estafa: peticiones de dinero, sueldos sospechosamente altos, derivacion de la contratacion a WhatsApp o Telegram.
- Deteccion de vacantes fantasma: publicaciones de talent pool, anuncios "evergreen" o republicaciones de meses atras.
- Deteccion de recoleccion de datos: solicitudes de Aadhaar, PAN, datos bancarios o curriculos para alimentar una base de datos.
- Deteccion de requisitos inflados o contradictorios (por ejemplo, "freshers welcome, 5+ years required").
- Procesamiento de texto en ingles, hindi y Hinglish.
- Integracion sencilla via `transformers.pipeline` con `pipeline_tag: text-classification`.
- Compatible con Text Embeddings Inference y endpoints de Hugging Face (tags `text-embeddings-inference`, `endpoints_compatible`).
- No soporta tool calling, agentes, vision ni audio; es exclusivamente un clasificador de texto.

## Casos de uso

- Moderacion de portales de empleo: el modelo puede filtrar automaticamente nuevas ofertas publicadas y marcar aquellas con flags `scam`, `ghost`, `harvesting` o `inflated` para revision humana, reduciendo el volumen de anuncios fraudulentos visibles a los usuarios.
- Aviso al candidato en tiempo real: integrado en una extension de navegador o en el flujo de aplicacion de un portal, el modelo puede mostrar una advertencia al usuario antes de que envie su curriculo o datos personales, citando las lineas concretas que motivan la alerta (como hace la demo de Gradio).
- Deteccion de phishing de datos personales: la etiqueta `harvesting` permite identificar reclutadores que solicitan Aadhaar, PAN o datos bancarios en fases tempranas del proceso, un vector de fraude documentado en India.
- Analisis de mensajes de reclutadores: al soportar Hinglish e hindi, el modelo es adecuado para clasificar mensajes recibidos por WhatsApp o Telegram, donde suelen operar los estafadores.
- Investigacion academica sobre fraude laboral: el dataset `ghostjobs-in` y el split template-disjoint ofrecen un banco de pruebas reproducible para comparar clasificadores de ofertas fraudulentas.
- Sistemas de recomendacion de empleo: incorporar las etiquetas del modelo como senal de calidad en un motor de recomendacion permite degradar o excluir ofertas con flags antes de mostrarlas al candidato.
- Auditoria de bolsas de empleo: analisis retrospectivo de un corpus historico de ofertas para cuantificar la prevalencia de cada tipo de problema en un portal o region concreta.

## Benchmarks y rendimiento

Los resultados publicados en la model card se presentan en tres conjuntos de evaluacion. "Shipped" se refiere al sistema completo (transformer + TF-IDF + reglas).

**Test sintetico (template-disjoint)**

| Sistema | Macro F1 | Any-flag F1 | Falsas alarmas en ofertas genuinas |
|---|---|---|---|
| keyword_rules | 0,850 | 0,895 | 0,4 % |
| tfidf_logreg | 0,396 | 0,538 | 0,0 % |
| transformer | 0,831 | 0,901 | 36,2 % |
| transformer+tfidf+rules (shipped) | 0,893 | 0,944 | 9,6 % |

**Gold (48 ofertas escritas a mano)**

| Sistema | Macro F1 | Any-flag F1 | Falsas alarmas en ofertas genuinas |
|---|---|---|---|
| keyword_rules | 0,946 | 0,954 | 0,0 % |
| tfidf_logreg | 0,833 | 0,903 | 0,0 % |
| transformer | 0,832 | 0,907 | 50,0 % |
| transformer+tfidf+rules (shipped) | 0,902 | 0,931 | 35,7 % |

**EMSCAD (ofertas reales, solo etiqueta scam)**

| Sistema | Scam F1 | Precision | Recall |
|---|---|---|---|
| keyword_rules | 0,218 | 0,677 | 0,130 |
| tfidf_logreg | 0,916 | 0,966 | 0,870 |
| transformer | 0,894 | 0,900 | 0,889 |
| transformer+tfidf+rules (shipped) | 0,897 | 0,881 | 0,914 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un BERT-base de 237,6 millones de parametros, cabe en GPUs consumer de 8 GB en fp16 (pesos ~0,45 GB mas activaciones y overhead) y en CPU para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; una T4 (16 GB) se uso para el entrenamiento y es un objetivo realista de despliegue. No se requiere A100 ni H100.
- Cabe en consumer GPU: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso iGPU modernas para inferencia puntual.
- Opciones de despliegue: `transformers.pipeline`, Text Embeddings Inference (tag `text-embeddings-inference`), endpoints de Hugging Face (tag `endpoints_compatible`), y despliegue en CPU con PyTorch o ONNX si se exporta. La model card no documenta soporte de llama.cpp ni Ollama (no hay pesos GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento completo (4 epocas, 7103 ejemplos) tardo 589 segundos en una T4, lo que da una idea del orden de magnitud, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

No hay una comparativa directa publicada en la model card con otros modelos de deteccion de ofertas fraudulentas. Como referencia interna, la propia evaluacion compara el transformer con los otros componentes del sistema del autor (TF-IDF y reglas) en lugar de con modelos externos.

| Modelo | Parametros | Contexto | Macro F1 (gold) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ghost Job Detector (transformer solo) | 237,6 M | No disponible | 0,832 | Apache 2.0 | Hugging Face |
| Ghost Job Detector (shipped: +TF-IDF+reglas) | 237,6 M + TF-IDF | No disponible | 0,902 | Apache 2.0 | Hugging Face + GitHub |
| Modelos comparables externos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los datos sinteticos se generan a partir de plantillas y las ofertas reales son mas desordenadas; el conjunto gold escrito a mano es pequeno (48 ofertas), por lo que las metricas tienen alta varianza.
- El transformer por si solo genera muchas falsas alarmas en ofertas genuinas (36,2 % en test y 50 % en gold); usarlo sin el sistema compuesto puede degradar la experiencia de usuario.
- Las reglas de red flags fueron escritas por el mismo autor que el conjunto gold, por lo que las puntuaciones de las reglas sobre gold son optimistas.
- Un flag es una razon para verificar, no una prueba de fraude; el autor recomienda comprobar siempre al empleador de forma independiente.
- El modelo esta orientado al mercado laboral de India y a sus senales especificas (Aadhaar, PAN, Hinglish, WhatsApp/Telegram); su transferencia a otros mercados no esta validada.
- El soporte de idiomas se limita a ingles, hindi y Hinglish; no hay evidencia de rendimiento en castellano u otras lenguas.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero no se documentan garantias ni soporte del autor.
- No se documentan sesgos especificos, pero al entrenarse con datos sinteticos y de un unico pais, puede heredar sesgos de las plantillas generadas.

## Enlaces

- Hugging Face: https://huggingface.co/sanjana04/ghost-job-detector
- Modelo base: https://huggingface.co/google/muril-base-cased
- Dataset: https://huggingface.co/datasets/sanjana04/ghostjobs-in
- Demo Gradio: https://huggingface.co/spaces/sanjana04/ghost-job-detector
- Repositorio GitHub: https://github.com/sanjana-singamsetty/ghost-job-detector
- Notebook de Kaggle: no disponible como enlace directo en la informacion proporcionada (se menciona en la model card)
- Paper / articulo: no disponible
