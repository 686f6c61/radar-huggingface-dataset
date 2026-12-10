# SevdanurGenc/SiberAI

## Resumen

SiberAI es un artefacto publicado en Hugging Face por el usuario SevdanurGenc que, segun su model card, no contiene pesos de un modelo de lenguaje en sentido estricto, sino un marco de deteccion de anomalias en ciberseguridad con evaluacion de incidentes asistida por LLM. El repositorio se distribuye con el tag `joblib`, lo que sugiere que el contenido principal son detectores clasicos serializados (Isolation Forest, autoencoders, modelos de gradiente) entrenados sobre los conjuntos de datos publicos NSL-KDD, CIC-IDS2017 y BGL, acompanados de una interfaz web y una base de datos SQLite de eventos.

El objetivo declarado es comparar detectores de anomalias no supervisados, supervisados e hibridos bajo tres politicas de umbral, controlando la tasa de falsos positivos mediante calibracion unicamente con trafico normal (sin etiquetas de ataque), y generar resumenes en turco de cada incidente con un LLM externo (Claude, Ollama o cualquier endpoint compatible con OpenAI) o con un generador basado en reglas cuando no hay clave disponible. La propuesta encaja en el ambito de SOC (Security Operations Center) automatizado y triaje de alertas.

Es relevante por su enfoque en la trazabilidad de evidencias: cada afirmacion del resumen se contrasta con los registros reales del evento y las citas inventadas se descartan. No obstante, conviene subrayar que el tamano del repositorio es de 0,0 GB y que no se declara licencia, idiomas ni pipeline, por lo que no debe confundirse con un modelo fundacional descargable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal unico: conjunto de detectores clasicos (Isolation Forest, autoencoder, regresion logistica, random forest, gradient boosting) mas capa de resumen mediante LLM externo o generador basado en reglas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del LLM externo configurado; por defecto Claude Haiku 4.5 o `qwen2.5:7b` en Ollama) |
| Tipos de cuantizacion | no disponible (los detectores se serializan con joblib; el LLM externo admite la cuantizacion que ofrezca su runtime) |
| Idiomas soportados | Turco en la generacion de resumenes; el resto de la interfaz tambien en turco |
| Licencia | no disponible |
| Formato de pesos | joblib (detectores serializados); el LLM no se distribuye con el repositorio |

## Arquitectura y entrenamiento

El sistema se compone de tres capas. La primera es un banco de detectores de anomalias: Isolation Forest en dos variantes (sin etiquetas y con aprendizaje solo de normales), autoencoder, regresion logistica, random forest, gradient boosting y dos combinaciones hibridas (promedio y maximo de puntuaciones). La segunda es un motor de correlacion que agrupa alertas en eventos con IP y marcas de tiempo reales y los persiste en SQLite. La tercera es un modulo de resumen que envia al LLM unicamente el contexto estructurado del evento (estadisticas, las ocho alertas de mayor puntuacion, caracteristicas desviadas, puntuaciones de modelo y mapeo a MITRE ATT&CK), sin la etiqueta del conjunto de datos.

El entrenamiento se realiza sobre tres corpus publicos: NSL-KDD (conjunto final de test de 18.036 registros y 17 tipos de ataque no vistos), CIC-IDS2017 (499.439 flujos, con PortScan y DDoS ausentes del entrenamiento) y BGL (particion temporal, test de 400 lineas con 24 anomalias). Se definen tres politicas de umbral: P1 por defecto, P2 con normales de validacion de la misma distribucion y P3 con solo trafico normal del entorno de despliegue, que es la unica que no requiere etiquetas de ataque. La innovacion destacable es la verificacion de evidencias: cada identificador citado por el LLM se compara con los registros reales y las citas fabricadas se eliminan, mostrando un aviso en la interfaz.

## Capacidades

- Deteccion de anomalias en trafico de red y logs de sistema mediante multiples detectores clasicos comparables entre si.
- Calibracion de umbrales sin etiquetas de ataque (politica P3), orientada a reducir falsos positivos en produccion.
- Correlacion de alertas en eventos con IP de origen y destino, marcas de tiempo y estado gestionable por el analista.
- Generacion de resumenes de incidente en turco con tres secciones fijas: que ha ocurrido, que registro lo demuestra y que accion tomar.
- Verificacion automatica de evidencias citadas por el LLM y descarte de referencias inventadas.
- Mapeo de eventos a tacticas y tecnicas de MITRE ATT&CK.
- Soporte de multiples proveedores de LLM: Claude API, Ollama local, cualquier endpoint compatible con OpenAI (LM Studio, vLLM, Groq) y un modo basado en reglas que funciona sin conexion.
- Interfaz web con vistas de vision general, eventos, rendimiento de modelos y pista de auditoria.
- Gestion de casos: asignacion a analistas, cambios de estado, notas y acciones masivas.

## Casos de uso

- Triaje automatizado en un SOC: el sistema agrupa alertas en eventos y genera un resumen en turco con las tres preguntas clave, lo que permite al analista de nivel 1 decidir en segundos si escala el incidente.
- Deteccion de intrusiones en redes corporativas: los detectores entrenados con NSL-KDD y CIC-IDS2017 permiten puntuar flujos y marcar desviaciones respecto al trafico normal calibrado con la politica P3.
- Monitorizacion de logs de supercomputacion: el modelo entrenado sobre BGL con particion temporal sirve para detectar anomalias en registros de nodos HPC sin necesidad de etiquetas historicas de fallo.
- Validacion de umbrales antes de desplegar: la comparacion de las politicas P1, P2 y P3 sobre los tres corpus permite elegir el punto de operacion que cumple un objetivo de tasa de falsos positivos (por ejemplo, el 2 % declarado).
- Analisis forense asistido: la pista de auditoria registra la creacion de eventos, los cambios de estado, las notas y la generacion de resumenes, lo que facilita la reconstruccion posterior de la investigacion.
- Despliegue en entornos con restricciones de confidencialidad: al poder usar Ollama en local con `qwen2.5:7b`, los datos de red no salen de la organizacion, algo critico en banca, sanidad o administracion publica.
- Evaluacion comparativa de detectores: investigadores pueden reproducir los experimentos con `python -m src.train`, `python -m src.cic` y `python -m src.ek_analiz` y contrastar las cifras del articulo con las suyas propias.

## Benchmarks y rendimiento

Resultados declarados en la model card para NSL-KDD (18.036 registros de test, 17 tipos de ataque no vistos, politica P3):

| Modelo | ROC-AUC | Sensibilidad | F1 | FPR (P2) | FPR (P3) | Tipos no vistos |
|---|---|---|---|---|---|---|
| IsolationForest (sin etiquetas) | 0,892 | 0,246 | 0,391 | 0,5 % | 1,52 % | 0,393 |
| IsolationForest (normales) | 0,945 | 0,571 | 0,722 | 1,8 % | 1,52 % | 0,443 |
| Autoencoder | 0,955 | 0,204 | 0,335 | 1,5 % | 1,79 % | 0,298 |
| Regresion logistica | 0,797 | 0,320 | 0,480 | 7,9 % | 1,62 % | 0,024 |
| Random forest | 0,967 | 0,486 | 0,649 | 10,8 % | 1,56 % | 0,079 |
| Gradient boosting | 0,960 | 0,496 | 0,658 | 4,7 % | 1,56 % | 0,048 |
| Hibrido (promedio) | 0,967 | 0,440 | 0,606 | 3,8 % | 1,70 % | 0,058 |
| Hibrido (maximo) | 0,970 | 0,496 | 0,658 | 4,4 % | 1,56 % | 0,048 |

Resultados declarados para CIC-IDS2017 (entrenamiento el jueves, test el viernes por la tarde, 499.439 flujos, PortScan y DDoS no vistos en entrenamiento, politica P3):

| Modelo | ROC-AUC | Sensibilidad | F1 | PortScan | DDoS | FPR total | FPR sin flujos de respuesta |
|---|---|---|---|---|---|---|---|
| IF (normales) | 0,666 | 0,138 | 0,226 | 0,002 | 0,308 | 12,0 % | 2,56 % |
| Autoencoder | 0,871 | 0,939 | 0,909 | 0,999 | 0,864 | 17,1 % | 2,54 % |
| Regresion logistica | 0,575 | 0,002 | 0,004 | 0,003 | 0,000 | 1,9 % | 2,24 % |
| Random forest | 0,745 | 0,392 | 0,541 | 0,123 | 0,727 | 7,8 % | 2,48 % |
| Gradient boosting | 0,694 | 0,217 | 0,350 | 0,004 | 0,481 | 3,3 % | 2,20 % |
| Hibrido (promedio) | 0,855 | 0,375 | 0,501 | 0,006 | 0,833 | 16,6 % | 2,29 % |
| Hibrido (maximo) | 0,861 | 0,920 | 0,904 | 0,999 | 0,821 | 15,7 % | 2,28 % |

Los "flujos de respuesta" corresponden a 32.299 flujos etiquetados como BENIGN en el conjunto y que van del host victima (192.168.10.50) al atacante (172.16.0.1), un problema de etiquetado documentado de CIC-IDS2017. La model card incluye ademas resultados parciales de BGL (particion temporal, 400 lineas de test con 24 anomalias, politica P3) que quedan truncados en el texto disponible; no se reproducen cifras no confirmadas.

## Requisitos de hardware

- VRAM para los detectores: minima; los modelos clasicos serializados con joblib y el motor SQLite funcionan en CPU. No se publica un consumo de memoria concreto.
- VRAM para el resumen con LLM: depende del backend. `qwen2.5:7b` en Ollama requiere aproximadamente 5-6 GB en cuantizacion Q4 y cabe en GPUs de consumo como RTX 3060 de 12 GB, RTX 4070 o superiores. Claude Haiku 4.5 no requiere hardware local.
- GPU recomendadas: ninguna especifica para el nucleo del sistema; para el LLM local se sugiere al menos 8 GB de VRAM, y para mayor throughput en produccion, A100 o H100 con vLLM.
- Opciones de despliegue: script `calistir.bat` (Windows) o `calistir.sh` (Linux/macOS), servidor Python propio con `python baslat.py`, y backend LLM mediante Ollama, LM Studio, vLLM, Groq o la API de Anthropic.
- Latencia y throughput: no disponibles. La model card menciona que el experimento sobre CIC-IDS2017 tarda unos 4 minutos y el analisis adicional unos 15 minutos, pero no ofrece metricas de inferencia en produccion.

## Comparativa con modelos similares

No disponible. SiberAI no es un modelo de lenguaje comparable con LLM fundacionales; es un marco de deteccion de anomalias con capa de resumen. Como referencias del mismo dominio podrian citarse herramientas como ELK con reglas Sigma, Wazuh o Suricata, pero la informacion proporcionada no incluye comparaciones directas y no se dispone de datos de rendimiento de esas alternativas en este contexto.

## Limitaciones y advertencias

- El repositorio tiene 0,0 GB y no declara licencia: no esta claro que se pueda reutilizar comercialmente ni que el contenido sea el que describe la model card.
- No se publican pesos de ningun LLM; el resumen depende de un proveedor externo (Claude, Ollama, OpenAI compatible) o del generador basado en reglas, cuya calidad es inferior.
- Los resumenes se generan en turco; no hay soporte declarado para castellano ni para otros idiomas.
- Los benchmarks proceden de la propia model card y no han sido verificados de forma independiente; los resultados de BGL aparecen truncados.
- CIC-IDS2017 tiene un problema de etiquetado conocido (32.299 flujos de respuesta mal etiquetados como BENIGN) que afecta a las cifras de falsos positivos; la model card lo reconoce y ofrece la columna corregida.
- La deteccion se ha evaluado sobre conjuntos academicos; el rendimiento en trafico real de una organizacion puede degradarse por deriva de distribucion.
- El LLM puede alucinar evidencias; el sistema las descarta, pero el resumen resultante puede quedar incompleto o perder matices.
- El modelo no es un LLM: no debe evaluarse con MMLU, HumanEval ni GSM8K, y no admite prompts arbitrarios.
- Riesgo de dependencia de la API de Anthropic o de la disponibilidad de Ollama; el modo de reglas es el unico que garantiza funcionamiento offline.
- No hay informacion sobre sesgos, auditoria de seguridad del propio codigo ni practicas de actualizacion.

## Enlaces

- Hugging Face: https://huggingface.co/SevdanurGenc/SiberAI
- Repositorio de codigo, paper o demos: no disponibles en la informacion proporcionada.
