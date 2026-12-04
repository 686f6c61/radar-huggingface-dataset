# sazid63/Nids-Mini-5M-Intrusion-Detector

## Resumen

Nids-Mini Intrusion Detector es un clasificador tabular de intrusiones de red desarrollado por Sajid Hossain (usuario sazid63 en Hugging Face). El modelo recibe 78 caracteristicas de flujo de red derivadas de CICFlowMeter y clasifica cada flujo como trafico benigno o como uno de 14 tipos de ataque (DDoS, DoS Hulk, PortScan, Patator, Bot, ataques web, Infiltration y Heartbleed, entre otros). Esta pensado como material didactico y linea base de investigacion, no como defensa de produccion.

Tecnicamente es un perceptron multicapa residual (MLP) de 3.193.871 parametros (12,8 MB en FP32), muy alejado de los transformers habituales en este blog: no procesa secuencias de tokens, sino vectores de 78 caracteristicas numericas. Su interes practico esta en el coste de inferencia: aproximadamente 0,4 ms por flujo en CPU con ONNX Runtime a batch size 1, lo que permite inspeccionar trafico a alta tasa sin GPU.

El modelo se entreno sobre la tabla de flujos CIC-IDS2017, con un split aleatorio estratificado 80/10/10, y reporta 99,69 % de accuracy y 0,8965 de macro F1 en test. El propio autor advierte que esas cifras son optimistas por el tipo de particion y por la escasez de algunas clases, por lo que la ficha debe leerse con esa cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual: Linear 78→256 (+LayerNorm, GELU), 6 bloques residuales (LayerNorm, Linear 256→1024, GELU, Dropout 0.1, LayerNorm, Linear 1024→256, Dropout 0.1), LayerNorm final, Linear 256→15 |
| Parametros totales | 3.193.871 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion tabular, una fila de 78 caracteristicas por inferencia) |
| Tipos de cuantizacion | no disponible (exportado a ONNX FP32; no se documentan variantes INT8/FP16) |
| Idiomas soportados | en (etiquetas y documentacion en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (.pth), ONNX (opset 17), joblib (scaler y label encoder) |

## Arquitectura y entrenamiento

La red es un MLP residual sin atencion ni recurrencia. La entrada de 78 dimensiones se proyecta a 256, se normaliza con LayerNorm y pasa por GELU; a continuacion seis bloques residuales expanden a 1024, aplican GELU y dropout 0.1, vuelven a 256 y suman la conexion residual. Una LayerNorm y una capa lineal final de 256→15 producen los logits de las 15 clases (benigno mas 14 ataques). La exportacion a ONNX (opset 17) coincide con PyTorch con un error maximo de aproximadamente 5e-6 y predicciones identicas en 256 entradas aleatorias.

El entrenamiento uso la tabla de flujos CIC-IDS2017 del dataset rdpahalavan/CIC-IDS2017 (Apache-2.0), fichero `Network-Flows/CICIDS_Flow.parquet`. Tras eliminar valores infinitos, nulos y filas duplicadas quedaron 2.810.958 flujos; se limito cada clase a 100.000 flujos, resultando 439.576 flujos repartidos 80/10/10 con split aleatorio estratificado (semilla 42). Las caracteristicas son `source_port`, `destination_port` y 76 estadisticas de CICFlowMeter desde `Flow Duration` hasta `Idle Min`; se aplica escala logaritmica con signo (`sign(x)·log1p|x|`), estandarizacion con un scaler ajustado solo en train y recorte a ±10. La perdida es Focal Loss (gamma 2) con pesos de clase suavizados e inversos a la frecuencia; el optimizador es AdamW (weight decay 1e-4) con schedule one-cycle, pico de learning rate 2e-3, batch 512 y 25 epocas, conservando el checkpoint con mejor macro F1 de validacion.

## Capacidades

- Clasificacion de flujos de red en 15 clases: BENIGN, DDoS, DoS Hulk, DoS GoldenEye, DoS slowloris, DoS Slowhttptest, PortScan, FTP-Patator, SSH-Patator, Bot, Web Attack Brute Force, Web Attack XSS, Web Attack Sql Injection, Infiltration y Heartbleed.
- Entrada estrictamente tabular: 78 caracteristicas numericas por flujo; no procesa texto, imagenes ni secuencias.
- Inferencia en CPU con latencia muy baja (aproximadamente 0,4 ms por flujo con ONNX Runtime a batch 1).
- Exportacion a ONNX para despliegue en entornos sin PyTorch.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene modo thinking, vision ni audio.
- Multilingue: no; las etiquetas y la documentacion estan en ingles y el modelo no maneja lenguaje natural.

## Casos de uso

- Deteccion de fuerza bruta en servicios expuestos: el modelo distingue FTP-Patator y SSH-Patator con F1 de 1.000 y 0.994 respectivamente, por lo que puede alimentar alertas sobre intentos repetidos de autenticacion en servidores SSH y FTP a partir de las estadisticas de flujo.
- Monitorizacion de volumetrias anomales: las clases DDoS (F1 1.000) y DoS Hulk (0.998) permiten construir un filtro de primera linea que marque flujos con duraciones, tasas y tamanos de paquete anomalos antes de un analisis mas profundo.
- Deteccion de escaneos de puertos: con F1 0.999 en PortScan, el modelo es util como componente de un IDS ligero que agregue alertas por origen y ventana temporal.
- Prototipado y docencia en ciberseguridad: el repositorio incluye `train_real.py`, `model.py` y `predict.py`, lo que permite reproducir el pipeline completo (preprocesado, entrenamiento, evaluacion) en un portatil sin GPU.
- Clasificacion por lotes de capturas historicas: procesar ficheros Parquet de flujos CICFlowMeter y etiquetar sesiones para analisis forense o generacion de datasets etiquetados propios.
- Filtro previo en pipelines de seguridad: dado su coste de 0,4 ms por flujo en CPU, puede actuar como etapa de triaje que descarte trafico benigno y derive solo los flujos sospechosos a modelos o analistas mas costosos.
- Investigacion sobre desbalanceo de clases: sirve como linea base para comparar tecnicas de Focal Loss, pesos de clase y aumentado de datos en problemas tabulares de deteccion de intrusiones.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test retenido (43.958 flujos, 10 % estratificado del conjunto limitado):

| Metrica | Valor |
|---|---|
| Accuracy | 99,69 % |
| Macro F1 | 0,8965 |
| Weighted F1 | 0,9970 |

Desglose por clase (F1 y flujos de test):

| Clase | F1 | Flujos de test |
|---|---:|---:|
| BENIGN | 0,997 | 10.000 |
| DDoS | 1,000 | 10.000 |
| DoS Hulk | 0,998 | 10.000 |
| PortScan | 0,999 | 10.000 |
| DoS GoldenEye | 0,991 | 1.029 |
| DoS slowloris | 0,995 | 577 |
| DoS Slowhttptest | 0,995 | 550 |
| FTP-Patator | 1,000 | 794 |
| SSH-Patator | 0,994 | 590 |
| Bot | 0,990 | 196 |
| Web Attack Brute Force | 0,791 | 151 |
| Web Attack XSS | 0,667 | 65 |
| Web Attack Sql Injection | 0,667 | 2 |
| Infiltration | 0,364 | 3 |
| Heartbleed | 1,000 | 1 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ocupa 12,8 MB en FP32 y cabe holgadamente en memoria de sistema.
- GPU recomendadas: ninguna necesaria; cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero no aporta ventaja practica frente a CPU para batch 1.
- GPU de consumo: si, irrelevante; funciona en CPU de escritorio, portatil o incluso en un contenedor con recursos minimos.
- Despliegue: ONNX Runtime (via `nids_mini.onnx`), PyTorch nativo (`best_nids_model.pth`) o cualquier runtime compatible con ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: aproximadamente 0,4 ms por flujo en CPU de escritorio con ONNX Runtime a batch 1, segun el autor; el throughput agregado depende del numero de nucleos y del preprocesado de caracteristicas.

## Comparativa con modelos similares

No se dispone de datos publicados de otros modelos comparables en la informacion proporcionada. Como referencia cualitativa, la literatura de deteccion de intrusiones sobre CIC-IDS2017 suele emplear Random Forest, XGBoost, SVM y redes densas de tamano similar; no obstante, no se incluyen cifras verificables para comparar parametros, contexto ni rendimiento con este modelo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nids-Mini Intrusion Detector | 3,19 M | no aplica | Macro F1 0,8965 en test propio | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El split es aleatorio y no temporal: flujos de la misma sesion pueden aparecer en train y en test, por lo que el rendimiento sobre trafico genuinamente nuevo sera inferior al reportado.
- Tres clases tienen casi sin datos de test (Heartbleed con 1 flujo, Sql Injection con 2, Infiltration con 3); sus F1 no son estadisticamente significativos y alteran el macro F1 por azar.
- Los ataques web son el punto debil real: Brute Force, XSS y Sql Injection comparten estadisticas de flujo muy parecidas y el modelo los confunde (F1 0,791, 0,667 y 0,667).
- El conjunto de entrenamiento es CIC-IDS2017, una captura de laboratorio de 2017; las herramientas y el trafico de ataque han cambiado desde entonces, lo que reduce la validez en redes actuales.
- El propio autor lo declara no apto como unica defensa en una red real; debe validarse sobre trafico propio antes de cualquier uso operativo.
- Requiere el preprocesado exacto del entrenamiento (`scaler.joblib` y el orden de las 78 caracteristicas); alimentar caracteristicas sin escalar produce predicciones incorrectas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en clases poco representadas o con solapamiento de caracteristicas.
- Sesgos: el limite de 100.000 flujos por clase y el muestreo aleatorio favorecen a las clases mayoritarias y pueden infrarepresentar variantes de ataque poco frecuentes.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; el dataset de origen tambien es Apache-2.0.
- Uso etico: el autor prohibe expresamente emplear el modelo para atacar o danar redes o personas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sazid63/Nids-Mini-5M-Intrusion-Detector
- Dataset CIC-IDS2017 en Hugging Face: https://huggingface.co/datasets/rdpahalavan/CIC-IDS2017
- Guia de construccion paso a paso: https://github.com/sazid63/NIDS-Mini-Create-Your-Own-AI
- Paper del dataset (Sharafaldin, Lashkari y Ghorbani, ICISSP 2018): "Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization"
