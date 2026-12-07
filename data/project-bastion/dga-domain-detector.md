# Project-Bastion/dga-domain-detector

## Resumen

dga-domain-detector es un clasificador binario de nombres de dominio disenado para detectar DGA (Domain Generation Algorithms) en tareas de triaje defensivo de DNS. Lo desarrolla Project-Bastion y se distribuye como un modelo ONNX de tan solo 280 KB, con una arquitectura de red convolucional sobre caracteres (char-CNN) que puntua un dominio entre 0 y 1 segun su probabilidad de haber sido generado algoritmicamente. El modelo resuelve un problema acotado pero relevante en seguridad: filtrar rapidamente candidatos sospechosos en flujos de telemetria DNS antes de un analisis mas profundo.

La relevancia del modelo esta en su extremada ligereza y en su formato ONNX, que permite ejecutarlo en entornos con recursos minimos (resolvers, sensores, contenedores ligeros) sin dependencias de frameworks de deep learning pesados. Sin embargo, su entrenamiento se ha realizado exclusivamente con datos sinteticos: las familias DGA se generan a partir de reimplementaciones simplificadas de estilos publicamente documentados (Conficker, CryptoLocker, Ramnit, Pykspa, hashes hexadecimales y concatenaciones de palabras de diccionario), y los dominios benignos provienen de la lista Majestic Million.

El modelo no sustituye a un motor de deteccion en produccion ni debe usarse para bloqueo automatico. Su valor es como senal de triaje: un score alto indica que merece la pena investigar, no una conclusion. La model card es explicita al respecto y recomienda tratar las puntuaciones como indicio, no como veredicto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Char-CNN (red convolucional sobre secuencia de caracteres) |
| Parametros totales | no disponible (pesos ONNX de 280 KB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40 caracteres (truncado) |
| Tipos de cuantizacion | no disponible (el artefacto distribuido es ONNX) |
| Idiomas soportados | no disponible (opera sobre cadenas de dominio, no sobre lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (`dga_cnn.onnx`) |

## Arquitectura y entrenamiento

El modelo es una red convolucional de caracteres que recibe una secuencia de enteros de longitud fija 40, donde cada caracter del dominio (en minusculas) se mapea mediante el alfabeto `abcdefghijklmnopqrstuvwxyz0123456789-._` a un indice de 1 a 39, reservando 0 para el padding. La salida es un unico logit al que se aplica una sigmoid para obtener una probabilidad entre 0 y 1. Con 280 KB de pesos, la red es intencionadamente pequena y su coste de inferencia es practicamente despreciable.

El entrenamiento utiliza exclusivamente datos sinteticos. El lado DGA se genera con `gen.py`, que reimplementa de forma simplificada estilos documentados: letras pseudoaleatorias tipo LCG (Conficker), letras derivadas de MD5 (CryptoLocker), base32 de SHA-1 (Ramnit), hashes hexadecimales, alfanumerico aleatorio (Pykspa) y concatenaciones de 2 o 3 palabras de diccionario. El lado benigno se extrae de los dominios mas populares de Majestic Million (CC BY 3.0). No se empleo ninguna feed real de malware ni se aplico RLHF ni ajuste por preferencias, dado que es un clasificador supervisado. La reproducibilidad esta documentada: `python gen.py majestic_million.csv data && python train.py data`.

## Capacidades

- Clasificacion binaria de nombres de dominio con score continuo 0..1 de probabilidad de ser DGA.
- Inferencia ultraligera en formato ONNX, ejecutable con `onnxruntime` sin dependencias de frameworks de deep learning.
- Procesamiento de dominios de hasta 40 caracteres, con truncado del resto.
- Manejo de alfabeto reducido: letras minusculas, digitos, guion, punto y guion bajo.
- Funcionamiento offline y determinista, adecuado para despliegues en entornos aislados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Triaje de telemetria DNS en un resolver: puntuar cada nombre de dominio consultado y elevar a analisis humano o a un motor de deteccion mas costoso aquellos con score superior a un umbral configurable. El modelo cabe en el propio sensor sin anadir latencia apreciable.
- Enriquecimiento en pipelines SIEM/SOAR: usar el score como campo adicional en eventos DNS para priorizar alertas y ordenar la cola de investigacion de analistas.
- Filtrado previo en gateways DNS ligeros: descartar rapidamente consultas claramente benignas (score proximo a 0) y reservar la inspeccion profunda para el resto, reduciendo coste computacional.
- Deteccion de beaconing en entornos IoT o dispositivos con recursos limitados: el modelo ONNX de 280 KB puede ejecutarse en hardware modesto junto al sensor de red.
- Generacion de features para modelos de riesgo: incorporar el score DGA como una senal mas en un clasificador compuesto de amenazas que combine reputacion, WHOIS y trafico.
- Investigacion y docencia en seguridad: servir de base reproducible (scripts `gen.py` y `train.py`) para experimentar con deteccion DGA y comparar contra baselines como TF-IDF + regresion logistica.
- Prototipado rapido de defensas DNS: validar la viabilidad de un enfoque char-CNN antes de invertir en modelos mas grandes o en datos reales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos de test sinteticos (umbral de 1 % FPR fijado sobre el mismo conjunto de test):

| Modelo | Test, familias vistas en entrenamiento (AUC / recall@1%FPR) | Test, 2 familias retenidas (AUC / recall@1%FPR) |
|---|---|---|
| char-CNN (este repo) | 0,999 / 0,983 | 0,978 / 0,857 |
| TF-IDF char 1-4gram + regresion logistica (baseline, no distribuido) | 0,9985 / 0,969 | 0,993 / 0,910 |

Las familias retenidas son Pykspa-like y concatenacion de 3 palabras de diccionario. El conjunto retenido no esta balanceado (40k DGA, ~14k benignos). El baseline simple generaliza mejor a familias no vistas que la CNN; la model card sugiere reentrenarlo con los scripts incluidos si se necesita esa capacidad.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo cabe en CPU y en cualquier GPU, con 280 KB de pesos.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU de consumo y en la mayoria de microcontroladores o entornos embebidos con soporte ONNX.
- Opciones de despliegue: `onnxruntime` (Python, C++, C#, Java), ONNX Runtime Web, o conversion a otros runtimes compatibles con ONNX.
- Latencia y throughput: no disponibles de forma explicita; por el tamano del modelo se espera inferencia en el orden de microsegundos a pocos milisegundos por dominio en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dga-domain-detector (este) | ~280 KB ONNX | 40 caracteres | AUC 0,999 (vistas) / 0,978 (retenidas) | MIT | Hugging Face |
| Baseline TF-IDF char 1-4gram + regresion logistica | no disponible | no disponible | AUC 0,9985 / 0,993 | no disponible (no distribuido) | Solo reproducible con scripts |
| Otros detectores DGA publicos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintetico: no se uso ninguna feed real de malware; las familias reales diferiran de las reimplementaciones simplificadas.
- Generalizacion limitada a familias no vistas, especialmente las basadas en diccionario; el baseline TF-IDF supera a la CNN en el conjunto retenido.
- Sesgo de dominios benignos: la lista Majestic Million contiene dominios populares, no una muestra representativa de todos los dominios legitimos, por lo que se esperan falsos positivos en nombres oscuros, con guiones o similares a marcas.
- No incorpora contexto WHOIS, DNS ni de trafico; el score es solo sobre la cadena del dominio.
- No debe usarse para bloqueo automatico: la model card lo prohibe explicitamente y recomienda tratarlo como senal de triaje.
- Limitacion de longitud: los dominios se truncan a 40 caracteres, lo que puede perder informacion en nombres largos.
- Riesgo de alucinacion no aplica (es un clasificador), pero si de sobreconfianza en scores extremos sobre dominios fuera de distribucion.
- Licencia MIT permite uso comercial, pero sin garantias; el autor no ofrece ningun SLA ni soporte.
- Sin datos de idiomas: opera sobre cadenas de dominio, no sobre lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Project-Bastion/dga-domain-detector
- Majestic Million (origen de dominios benignos): https://majestic.com/reports/majestic-million
- ONNX Runtime: https://onnxruntime.ai/
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios adicionales ni demos.
