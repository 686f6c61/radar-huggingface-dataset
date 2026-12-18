# Project-Bastion/dga-domain-detector

## Resumen

dga-domain-detector es un clasificador binario de nombres de dominio disenado para detectar DGA (Domain Generation Algorithms, algoritmos de generacion de dominios usados por malware para comunicarse con infraestructura C2). Lo desarrolla Project-Bastion y se distribuye como un unico fichero ONNX de 280 KB, con una red neuronal convolucional sobre caracteres (char-CNN) muy pequena que puntua cada dominio con un valor entre 0 y 1. Su funcion es servir como senal de triaje en sistemas defensivos de DNS, no como veredicto automatico de bloqueo.

El modelo se entrena exclusivamente con datos sinteticos: las clases DGA provienen de reimplementaciones simplificadas de estilos publicamente documentados (LCG aleatorio tipo Conficker, letras derivadas de MD5 tipo CryptoLocker, base32 de SHA-1 tipo Ramnit, hashes hexadecimales, alfanumerico aleatorio tipo Pykspa y concatenaciones de 2 o 3 palabras de diccionario), mientras que la clase benigna usa los dominios principales de la lista Majestic Million. Es relevante por su huella minima (280 KB, inferencia en CPU con onnxruntime) y por su enfoque claramente defensivo y reproducible, con scripts de generacion y entrenamiento incluidos.

La limitacion principal es que no se ha entrenado con trafico real de malware, por lo que las familias DGA reales pueden diferir de las sinteticas y la generalizacion a familias no vistas es debil, especialmente en las basadas en diccionario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Char-CNN (red convolucional sobre secuencia de caracteres) |
| Parametros totales | no disponible (fichero ONNX de 280 KB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40 caracteres de dominio (truncado a 40) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (entrada basada en caracteres ASCII: a-z, 0-9, -, ., _) |
| Licencia | MIT |
| Formato de pesos | ONNX (fichero `dga_cnn.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es una char-CNN compacta que recibe una secuencia de enteros de longitud fija 40 (`ids` int64, shape [batch, 40]) y produce un unico logit al que se aplica una sigmoide para obtener la probabilidad de que el dominio sea DGA. El vocabulario de entrada mapea los caracteres `abcdefghijklmnopqrstuvwxyz0123456789-._` a los indices 1..39, con 0 reservado para padding. El dominio se pasa en minusculas y se trunca a 40 caracteres.

El entrenamiento se realiza con datos sinteticos generados por `gen.py`: la clase DGA combina estilos LCG (Conficker-like), MD5 (CryptoLocker-like), base32 de SHA-1 (Ramnit-like), hashes hexadecimales, alfanumerico aleatorio (Pykspa-like) y concatenacion de 2 o 3 palabras de diccionario; la clase benigna usa los dominios principales de Majestic Million (CC BY 3.0, atribucion a Majestic). No se documenta el uso de RLHF, DPO ni ajuste por preferencias, ni el numero de tokens o ejemplos de entrenamiento. El proceso completo es reproducible con `python gen.py majestic_million.csv data && python train.py data`.

## Capacidades

- Clasificacion binaria de dominios: devuelve una puntuacion 0..1 de "parece generado algorithmicamente".
- Deteccion de estilos DGA sinteticos: LCG aleatorio, MD5, base32 de SHA-1, hashes hex, alfanumerico aleatorio y concatenaciones de palabras de diccionario.
- Inferencia en CPU con onnxruntime, sin GPU ni dependencias pesadas.
- Entrada de longitud fija (40 caracteres) con truncado automatico.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No es un modelo generativo: no produce texto, solo una puntuacion de clasificacion.
- Capacidades multilingues: no aplica; el modelo opera sobre caracteres ASCII de nombres de dominio.

## Casos de uso

- Triaje en resolvers DNS defensivos: puntuar cada consulta entrante y usar el score como senal adicional (junto a reputacion, WHOIS y trafico) para priorizar alertas o inspeccion manual, sin bloquear automaticamente.
- Filtrado en pipelines de telemetria: procesar grandes volumenes de nombres de dominio en logs de red y marcar los de mayor score para revision, aprovechando que el modelo es un ONNX de 280 KB ejecutable en CPU.
- Enriquecimiento de alertas SIEM/SOAR: incorporar el score como campo extra en alertas de DNS para ayudar a los analistas a distinguir dominios sospechosos de dominios legitimos.
- Deteccion de beaconing en entornos corporativos: aplicar el clasificador a dominios resueltos periodicamente para identificar candidatos a comunicacion C2 y cruzarlos con patrones temporales.
- Analisis forense de capturas de trafico: puntuar los dominios presentes en un PCAP para generar una lista priorizada de indicadores a investigar.
- Investigacion y docencia en seguridad: el repositorio incluye scripts de generacion y entrenamiento, lo que permite reproducir el experimento y adaptar el modelo a nuevas familias DGA.
- Prototipado rapido en entornos con recursos limitados: al ser un unico fichero ONNX de 280 KB, se integra en contenedores pequenos o dispositivos edge sin GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos de test sinteticos, con umbral de 1% FPR fijado sobre el mismo conjunto de test:

| Modelo | Test, familias vistas en entrenamiento (AUC / recall@1%FPR) | Test, 2 familias no vistas (AUC / recall@1%FPR) |
|---|---|---|
| char-CNN (este repo) | 0.999 / 0.983 | 0.978 / 0.857 |
| TF-IDF char 1-4gram + regresion logistica (baseline, no incluido) | 0.9985 / 0.969 | 0.993 / 0.910 |

Las familias no vistas son Pykspa-like y diccionario de 3 palabras. El conjunto no visto no esta balanceado por clases (40k DGA, ~14k benignos). El baseline simple generaliza mejor a familias no vistas que la CNN; si se necesita esa capacidad, la model card recomienda reentrenar con los scripts incluidos.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (modelo ONNX de 280 KB, ejecutable en CPU).
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU con onnxruntime.
- Cabe en cualquier consumer GPU y en dispositivos sin GPU (edge, contenedores pequenos).
- Opciones de despliegue: onnxruntime (Python u otros bindings), integracion en servicios HTTP propios; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador ONNX).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (AUC / recall@1%FPR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| char-CNN (este repo) | no disponible (ONNX 280 KB) | 40 caracteres | 0.999 / 0.983 (vistas); 0.978 / 0.857 (no vistas) | MIT | Hugging Face, ONNX |
| TF-IDF char 1-4gram + regresion logistica (baseline del autor) | no disponible | no aplica | 0.9985 / 0.969 (vistas); 0.993 / 0.910 (no vistas) | no disponible (no se distribuye) | no disponible (no incluido) |

No se dispone de comparativas con otros detectores DGA publicos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo con datos sinteticos: no se uso ningun feed real de malware; las familias DGA reales pueden diferir de las reimplementaciones sinteticas.
- Generalizacion debil a familias no vistas, especialmente las basadas en diccionario (recall@1%FPR de 0.857 frente a 0.983 en familias vistas).
- La clase benigna procede de los dominios principales de Majestic Million, que no representan todos los dominios legitimos: se esperan falsos positivos en nombres oscuros, con guiones o similares a marcas.
- No incorpora contexto WHOIS, DNS ni de trafico; el score es una senal de triaje, no un veredicto.
- No se debe bloquear automaticamente en funcion de este score.
- Licencia MIT: permite uso comercial y modificacion con atribucion; el dataset Majestic Million tiene licencia CC BY 3.0 con atribucion a Majestic.
- Entrada limitada a 40 caracteres y a un vocabulario ASCII concreto; caracteres fuera de ese conjunto se mapean a 0 (padding).
- No hay informacion sobre sesgos, alucinacion (no aplica, es un clasificador) ni rendimiento en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Project-Bastion/dga-domain-detector
- Demo en navegador (Space): https://huggingface.co/spaces/Project-Bastion/dga-domain-detector-demo
- Majestic Million (dataset benigno, CC BY 3.0, atribucion a Majestic): https://majestic.com/reports/majestic-million
