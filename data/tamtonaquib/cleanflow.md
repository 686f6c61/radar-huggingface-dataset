# tamtonaquib/cleanflow

## Resumen

cleanflow es un clasificador de trafico QUIC cifrado desarrollado por el usuario tamtonaquib, publicado en Hugging Face bajo licencia MIT. Su rasgo diferencial es que opera exclusivamente con metadatos sin payload: tamano de paquete, direccion del flujo, tiempos inter-paquete, estadisticas agregadas de flujo e histogramas de tamano y temporizacion. No utiliza bytes de carga util, direcciones IP, puertos, SNI, ASN, JA3 ni marcas temporales absolutas, lo que lo hace compatible con escenarios de privacidad estricta.

El modelo es un ensamblado de tres miembros de una CNN multitarea compacta con 1.730.308 parametros totales (6,7 MB en formato ONNX). Cada miembro comparte un codificador PPI y tabular entre una cabeza de clasificacion de 10 aplicaciones objetivo y una cabeza binaria OOD (objetivo frente a otros), y el ensamblado promedia las probabilidades de los miembros. Incorpora un umbral calibrado en validacion para rechazar trafico desconocido, orientado a un 90 % de cobertura de clases conocidas.

Es relevante porque aborda la clasificacion de trafico cifrado en modo open-set con un modelo tiny desplegable en entornos con recursos limitados, y porque reporta evaluacion temporal honesta sobre semanas no vistas (W-2022-45, W-2022-46 y W-2022-47) del dataset CESNET-QUIC22, incluyendo la degradacion del umbral por deriva temporal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado de 3 CNN multitarea con codificador compartido PPI + tabular |
| Parametros totales | 1.730.308 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de secuencia PPI `[4, 30]` y vector tabular de 40 dimensiones |
| Tipos de cuantizacion | No disponible (pesos ONNX de 6,7 MB en precision por defecto) |
| Idiomas soportados | No aplica (clasificacion de trafico de red, no texto) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un ensamblado de tres miembros, cada uno con una CNN multitarea que consume dos entradas. La primera es `ppi`, un tensor float32 de forma `[batch, 4, 30]` con cuatro canales: tamano normalizado como `log1p(size)/log1p(65535)`, tiempo inter-paquete normalizado como `log1p(ipt_ms)/log1p(60000)`, direccion y mascara. La segunda es `tab`, un vector float32 de 40 dimensiones compuesto por 8 estadisticas de flujo en escala log1p seguidas de 32 bins de histograma en log1p para tamano y tiempo inter-paquete en direccion directa e inversa (8 bins cada uno). Cada miembro comparte un codificador entre dos cabezas: `class_logits` de forma `[batch, 10]` para las aplicaciones objetivo y `ood_logits` de forma `[batch, 2]`, donde la clase 1 corresponde a `other`. El ensamblado promedia las probabilidades de los tres miembros. La puntuacion de rechazo open-set se calcula como `(1 - softmax(ood_logits)[:,1]) * max(softmax(class_logits))`, y el archivo `cleanflow.json` almacena la lista de aplicaciones objetivo y el umbral calibrado en validacion para un 90 % de cobertura de clases conocidas.

El entrenamiento utiliza el dataset CESNET-QUIC22 en tamano `XS`, accedido mediante `cesnet-datazoo`. La semana `W-2022-44` se usa para entrenamiento (1,2 millones de flujos de entrenamiento y 130.000 de validacion). Las 10 aplicaciones objetivo son `instagram`, `google-play`, `youtube`, `snapchat`, `spotify`, `discord`, `microsoft-outlook`, `google-translate`, `google-calendar` y `google-docs`. Para la exposicion a outliers se mapean 45 aplicaciones no objetivo a la clase generica `other`. La evaluacion open-set usa 40.000 flujos semanales de 50 aplicaciones nunca vistas durante el entrenamiento, y las semanas de test temporal son `W-2022-45`, `W-2022-46` y `W-2022-47`. No se documenta el uso de RLHF, DPO ni tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de flujos QUIC cifrados en 10 aplicaciones objetivo: Instagram, Google Play, YouTube, Snapchat, Spotify, Discord, Microsoft Outlook, Google Translate, Google Calendar y Google Docs.
- Deteccion open-set: cabeza binaria OOD que separa trafico objetivo de trafico de aplicaciones no vistas, con umbral calibrado para 90 % de cobertura de conocidos.
- Extraccion de caracteristicas sin payload: no requiere descifrar TLS ni usa bytes de carga util, IP, puertos, SNI, ASN, JA3 ni timestamps.
- Entrada multimodal de metadatos: secuencia PPI (tamano, tiempo inter-paquete, direccion y mascara) mas vector tabular de estadisticas e histogramas.
- Ejecucion en inferencia ONNX batch, con salida determinista de logits para clasificacion y OOD.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.
- No soporta multilingue en sentido NLP; los identificadores de clase son etiquetas de aplicaciones.

## Casos de uso

- Analisis forense offline de capturas PCAP QUIC saneadas: el modelo procesa flujos sin payload, de modo que se puede analizar trafico sensible donde no se permite inspeccionar contenido, clasificando cada flujo en una de las 10 aplicaciones o en `other`.
- Deteccion de aplicaciones no inventariadas: gracias a la cabeza OOD y al umbral calibrado, un SOC puede marcar flujos de aplicaciones no vistas en entrenamiento para revision manual, con una AUROC de 0,923 a 0,927 en semanas temporales.
- Monitorizacion de red con restricciones de privacidad: al no usar IP, SNI ni SNI, el modelo es adecuado para entornos donde el preprocesado de capturas elimina identificadores personales antes de la inferencia.
- Modelo de referencia en investigacion open-set: el articulo reporta cobertura de conocidos y rechazo de desconocidos por semana, lo que permite comparar nuevos clasificadores de trafico cifrado con una linea base reproducible.
- Clasificacion de trafico en dispositivos de borde: con 1,73 M de parametros y 6,7 MB en ONNX, el ensamblado cabe en gateways con CPU y memoria limitada para inferencia por lotes o periodica.
- Control de uso de aplicaciones en redes corporativas: distinguir entre video (YouTube), mensajeria (Discord, Snapchat) y productividad (Outlook, Google Calendar, Google Docs) sin inspeccion profunda de paquetes.
- Evaluacion de deriva temporal en pipelines de seguridad: las metricas por semana permiten monitorizar cuando el umbral fijo deja de cubrir el 90 % de conocidos y decidir recalibraciones.

## Benchmarks y rendimiento

Metricas reportadas por el autor sobre semanas temporales no vistas:

| Semana | Precision objetivo | Macro F1 | OOD AUROC (conocido vs no visto) | Cobertura de conocidos @90 % val | Precision de conocidos aceptados | Rechazo de desconocidos |
|---|---|---|---|---|---|---|
| W-2022-45 | 97,73 % | 95,94 % | 0,923 | 84,6 % | 99,68 % | 84,6 % |
| W-2022-46 | 96,85 % | 93,38 % | 0,927 | 79,8 % | 99,38 % | 91,5 % |
| W-2022-47 | 96,70 % | 93,22 % | 0,925 | 79,8 % | 99,35 % | 91,6 % |

Comparativa con lineas base en las mismas semanas de test:

| Modelo | Parametros | W-2022-45 | W-2022-46 | W-2022-47 |
|---|---|---|---|---|
| v1 LightGBM | No disponible | 94,24 % | 91,60 % | 90,46 % |
| v1 TinyCNN | 75.818 | 94,76 % | 94,18 % | 93,86 % |
| v2 MultiTask CNN single | 410.732 | 97,57 % | 96,70 % | 96,51 % |
| v2 MultiTask CNN ensemble (este modelo) | 1.730.308 | 97,73 % | 96,85 % | 96,70 % |
| v3 Residual MultiTask ensemble | 4.697.092 | 97,50 % | 96,29 % | 96,09 % |

La cobertura de conocidos cae de 84,6 % a 79,8 % en las semanas posteriores porque el umbral de validacion no se adapta a la deriva temporal; el autor lo declara explicitamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 1,73 M de parametros y 6,7 MB de pesos ONNX, la huella en memoria es muy reducida.
- GPU recomendadas: no se especifican. Por tamano, cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) ejecutaria el modelo sin problemas; tambien es viable en CPU.
- Cabe en GPU consumer: si, por el tamano del modelo (6,7 MB en ONNX).
- Opciones de despliegue: runtime de ONNX (onnxruntime) en CPU o GPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Almacenamiento: alrededor de 6,7 MB para los pesos ONNX y un archivo `cleanflow.json` adicional con la lista de aplicaciones y el umbral.

## Comparativa con modelos similares

Comparativa con los modelos que el propio autor incluye en el informe de lineas base:

| Modelo | Parametros | Tarea | Prestaciones (rango en semanas de test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cleanflow (v2 ensemble) | 1.730.308 | Clasificacion QUIC multitarea + OOD | 96,70-97,73 % de precision objetivo | MIT | Hugging Face ONNX |
| v1 LightGBM | No disponible | Clasificacion QUIC | 90,46-94,24 % | No disponible | No disponible en la informacion |
| v1 TinyCNN | 75.818 | Clasificacion QUIC | 93,86-94,76 % | No disponible | No disponible en la informacion |
| v2 MultiTask CNN single | 410.732 | Clasificacion QUIC multitarea + OOD | 96,51-97,57 % | No disponible | No disponible en la informacion |
| v3 Residual MultiTask ensemble | 4.697.092 | Clasificacion QUIC multitarea + OOD | 96,09-97,50 % | No disponible | No disponible en la informacion |

No se han encontrado en la informacion proporcionada comparativas con modelos externos de terceros.

## Limitaciones y advertencias

- Alcance restringido a CESNET-QUIC22 en tamano `XS`, a 10 aplicaciones objetivo y a trafico QUIC; la generalizacion a otros datasets, protocolos o tasas de trafico no se ha probado.
- La cobertura de conocidos cae del 84,6 % al 79,8 % en semanas posteriores por deriva temporal y un umbral fijo; en produccion conviene recalibrar periodicamente.
- El propio autor advierte de que el 100 % de precision no es realista con metadatos sin payload; aplicaciones con distribuciones de tamano y temporizacion similares son ambiguas por construccion.
- No debe usarse como unico control de seguridad; el autor remite a un modelo de amenazas en el repositorio.
- La evaluacion open-set se hace con 50 aplicaciones no vistas, pero la capacidad de generalizar a trafico malicioso o adversarial distinto al de CESNET no esta validada.
- La licencia MIT cubre el codigo; el dataset CESNET-QUIC22 tiene su propia cita y condiciones en la publicacion original (DOI 10.1016/j.dib.2023.108888), que deben respetarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay informacion de mantenimiento posterior al 2026-12-21.
- No se proporcionan datos de sesgos, ya que el modelo no procesa texto ni contenido linguistico, pero si puede heredar sesgos de muestreo del dataset CESNET-QUIC22.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tamtonaquib/cleanflow
- Dataset CESNET-QUIC22 (cita): Luxemburk, J., Hynek, K., Cejka, T., Lukacovic, A., Siska, P. (2023). CESNET-QUIC22: A large one-month QUIC network traffic dataset from backbone lines. Data in Brief. DOI: 10.1016/j.dib.2023.108888
- No se han encontrado otros enlaces (paper del modelo, repositorio de codigo ni demos) en la informacion proporcionada.
