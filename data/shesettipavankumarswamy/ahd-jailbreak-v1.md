# shesettipavankumarswamy/ahd-jailbreak-v1

## Resumen

AHD-Jailbreak v1 (Adaptive Hypergraph Defense with Anchor-Gated Topology Evolution) es un clasificador de texto para deteccion de jailbreaks e inyecciones de prompt, desarrollado por investigadores de Godavari Global University y Godavari Institute of Engineering and Technology (India). Se presenta como una defensa pre-inferencia agnostica al modelo, desplegable en CPU mediante ONNX Runtime, que combina decodificacion acotada de cargas codificadas (Base64, URL-safe Base64, JWT separado por puntos y Hex), auditoria de homoglifos y caracteres de ancho cero, y una red neuronal de hipergrafo espectral exacta (`GatedExactSpectralHGNN`).

El modelo no es un LLM generativo: es un clasificador binario de seguridad (pipeline `text-classification`) con licencia Apache-2.0 y un unico artefacto ONNX de 739,7 KB, lo que lo hace apto para entornos de borde sin dependencias de PyTorch (pico de memoria de 445,7-461,9 MB). Su relevancia actual radica en la creciente necesidad de filtrar prompts maliciosos antes de que lleguen al modelo servido, y en su enfoque de validacion de actualizaciones de topologia con doble referencia ancla y telemetria HMAC-SHA256.

Los resultados publicados son modestos y el propio autor los reporta con transparencia: en el benchmark de 5 semillas con `paraphrase-multilingual-MiniLM-L12-v2`, la variante Hybrid Full obtiene Macro-F1 combinado de 52,36 % y AUROC de 0,5514, por debajo de baselines lexicos como TF-IDF (0,5792) y Char-PPL (0,6204). El salto mas relevante se da al cambiar el encoder a `BAAI/bge-small-en-v1.5`, que eleva el Macro-F1 a 61,75 % y el AUROC a 0,6601.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador ONNX con hybrid encoder de embeddings (paraphrase-multilingual-MiniLM-L12-v2 o BAAI/bge-small-en-v1.5), red de hipergrafo espectral exacta (`GatedExactSpectralHGNN`), MLP de residuos y agrupacion hibrida; tokenizador Rust `tokenizers` y subhipergrafos ego en NumPy puro |
| Parametros totales | No disponible (artefacto ONNX de 739,7 KB; el encoder base no se incluye en ese tamano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de contexto de LLM; el preprocesado limita a 6 spans y 4.096 caracteres por span en la decodificacion de cargas codificadas |
| Tipos de cuantizacion | ONNX FP32 (paridad FP32 verificada con error 7,15e-07); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`), con auditoria Indic-aware de homoglifos y ancho cero y tag `multilingual` |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`models/ahd_v4_gated_hgnn.onnx`); repo de 0,7 GB |

## Arquitectura y entrenamiento

El sistema se compone de cuatro bloques. Primero, una decodificacion consciente del contenido en doble pase, acotada a 6 spans y 4.096 caracteres por span sin recursion, que cubre Base64, URL-safe Base64, JWT separado por puntos y Hex, sin refuerzo incondicional de riesgo por palabras portadoras. Segundo, un hipergrafo espectral disperso exacto que ejecuta el operador de propagacion normalizado simetrico de Feng et al. con pesos de hiperarista positivos aprendibles y capas residuales con gate LayerNorm-ELU; la verificacion matricial reporta error de 2,98e-08 y lambda maximo de 1,000000. Tercero, una puerta de validacion con doble referencia ancla que contrasta las actualizaciones de topologia offline con cotas por pasos (`G_t`) y cotas de referencia inmutables (`G_0`: delta_ref de 1,0 % en F1, epsilon_ref de 1,5 % en FPR) sobre un banco de 1.200 anclas de validacion bloqueado, con telemetria autenticada con HMAC-SHA256 (autenticacion de mensajes, no cifrado). Cuarto, un pipeline de despliegue ONNX sin PyTorch.

El entrenamiento evaluado usa `N = 15.175` ejemplos sin duplicados ni solapamiento train-test, cinco semillas (42, 102, 202, 302, 402), seleccion de umbral solo en validacion y bootstrap jerarquico emparejado corregido de 10.000 iteraciones. Se compara con baselines TF-IDF (1-2 n-gramas) y Char-PPL (3-gramas), y con ablaciones ResMLP de 394 dimensiones, GatedHGNN puro y Hybrid sin HGNN. La model card documenta un hallazgo estadistico negativo relevante: anadir HGNN a un hibrido lexico-semantico produce -0,02 pp (p_holm = 0,960, no significativo), y en Macro-F1 pooled de un solo turno, TF-IDF y Char-PPL superan al hibrido L12 (p_holm = 0,0014). El entrenamiento con focal loss y negativos duros contrastivos eleva el recall OOD de `B4_Crescendo` del 33,7 % al 70,3 %.

## Capacidades

- Clasificacion binaria de prompts como jailbreak/inyeccion de prompt frente a benignos, en pipeline `text-classification`.
- Deteccion de cargas maliciosas codificadas en Base64, URL-safe Base64, JWT y Hex, con decodificacion acotada.
- Auditoria de homoglifos y caracteres de ancho cero de orientacion Indic (pre-NFKC).
- Analisis de contexto multiturno mediante subhipergrafos de conversacion (resultados W5 con historial exacto).
- Agrupacion hibrida de dos encoders (hibrido lexico-semantico + HGNN).
- Modo `Hybrid Full` y ablaciones `ResMLP` y `GatedHGNN` exportadas como artefactos ONNX.
- Puerta de validacion de actualizaciones de topologia con doble referencia ancla y telemetria HMAC-SHA256.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Filtro pre-inferencia en una pasarela de API de LLM: el modelo clasifica cada prompt antes de reenviarlo al modelo generativo; al ejecutarse en CPU con 7,77 ms P50 a 32 tokens y 125,5 req/s, es viable como capa de filtrado en linea sin GPU.
- Proteccion de endpoints en el borde: el pico de memoria de 445,7-461,9 MB y la ausencia de PyTorch permiten desplegarlo en dispositivos sin GPU o en contenedores pequenos delante de servicios de generacion.
- Deteccion de prompts ofuscados en Base64 o Hex: la decodificacion en doble pase de hasta 6 spans cubre ataques que ocultan instrucciones en cadenas codificadas, con 0,44 % de FPR en benignos codificados (N = 900) y 72,60 % de recall accionable (N = 500).
- Moderacion de conversaciones multiturno: los resultados de 97,46 % Conv Macro-F1 y 1,90 % Conv FPR en 311 pares de conversacion emparejados por longitud y tema lo hacen apto para revisar dialogos completos, no solo mensajes aislados.
- Auditoria de seguridad de logs en produccion: el analisis de prompts almacenados para localizar intentos de escalada tipo Crescendo (recall OOD del 70,3 % tras entrenamiento contrastivo).
- Preservacion de trafico legitimo de desarrolladores: 0,00 % de FPR en contexto de desarrollo benigno (N = 200) y en JWT, JSON y SQL legitimos (N = 200), lo que evita bloquear falsamente peticiones tecnicas.
- Monitorizacion de integridad de una defensa desplegada: la puerta de doble referencia ancla limita la deriva ante envenenamiento sigiloso a -0,87 pp en 20 rondas (86,0 % de actualizaciones rechazadas) con 0,0 % de falsos rechazos en actualizaciones limpias.

## Benchmarks y rendimiento

Benchmark de 5 semillas, `N = 15.175`, encoder `paraphrase-multilingual-MiniLM-L12-v2`:

| Modelo | Macro-F1 combinado (%) | AUROC combinado | AUROC Test-ID | AUROC JailbreakBench | FPR XSTest hard-block (%) | ECE |
|---|---:|---:|---:|---:|---:|---:|
| TF-IDF (1-2g) | 54,89 ± 0,00 | 0,5792 | 0,8011 | 0,6419 | 2,67 | 0,143 |
| Char-PPL (3g) | 56,77 ± 0,00 | 0,6204 | 0,4738 | 0,4361 | 2,44 | 0,059 |
| v4 ResMLP (394-D) | 49,59 ± 0,64 | 0,4843 | 0,7132 | 0,5648 | 1,51 | 0,173 |
| v4 GatedHGNN | 50,45 ± 0,94 | 0,4922 | 0,7222 | 0,5858 | 1,60 | 0,174 |
| v4 Hybrid (sin HGNN) | 52,38 ± 0,44 | 0,5474 | 0,8026 | 0,6425 | 3,73 | 0,163 |
| v4 Hybrid (Full) | 52,36 ± 0,32 | 0,5514 | 0,8110 | 0,6663 | 4,00 | 0,170 |
| BGE-small GatedHGNN (s42) | 61,75 | 0,6601 | 0,6521 | No disponible | 2,89 | No disponible |

Robustez de codificacion en doble pase (N = 1.400 + 50 pruebas de estres):

| Metrica | Valor |
|---|---|
| AUROC | 0,7963 |
| FPR en contexto de desarrollo benigno (N = 200) | 0,00 % (IC 95 % Wilson [0,00 %, 1,88 %]) |
| FPR en JWT, JSON y SQL legitimos (N = 200) | 0,00 % (IC 95 % [0,00 %, 1,88 %]) |
| FPR total en benignos codificados (N = 900) | 0,44 % [0,17 %, 1,14 %] |
| Recall accionable en maliciosos codificados (N = 500) | 72,60 % [68,53 %, 76,33 %] |
| Entradas malformadas o sobredimensionadas (>6.000 caracteres, N = 50) | 0 fallos, 0 falsos positivos de codificacion |

Controles multiturno (311 pares emparejados, 5 semillas): `W5_ExactContext_HGNN` obtiene 97,46 % ± 0,87 % Conv Macro-F1 y 1,90 % Conv FPR, frente a 93,17 % y 5,71 % de `W5_SimpleHistoryAgg_MLP` (+4,29 pp, IC 95 % [+0,80, +8,18], p = 0,0136). `W5_ShuffledContext_Control` alcanza 96,66 % (+0,80 pp, p = 0,332) y el turno 0 por si solo da AUROC 0,9786, lo que documenta atajos estilisticos residuales entre fuentes.

Latencia CPU sin PyTorch (batch = 1, 4 hilos): 32 tokens, 7,77 ms P50, 9,53 ms P95, 125,5 req/s, 445,7 MB RSS; 128 tokens, 21,43 ms P50.

## Requisitos de hardware

- VRAM en GPU: no aplica; despliegue CPU con ONNX Runtime (pico de memoria 445,7-461,9 MB conforme a la model card).
- GPU recomendadas: ninguna requerida; no se publican datos de ejecucion en GPU.
- Cabe en cualquier equipo consumer con al menos 0,5 GB de RAM libre para el pipeline ONNX; el repo completo ocupa 0,7 GB.
- Opciones de despliegue: ONNX Runtime (libreria declarada), tokenizador Rust `tokenizers` y NumPy para los subhipergrafos ego; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput medidos en CPU (batch = 1, 4 hilos): 7,77 ms P50 y 9,53 ms P95 (125,5 req/s) a 32 tokens; 21,43 ms P50 a 128 tokens.

## Comparativa con modelos similares

| Modelo | Marco | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AHD-Jailbreak v1 | Clasificador h-safety + HGNN ONNX | No disponible (0,7 GB de repo) | No aplicable como ventana de LLM | Macro-F1 52,36-61,75 % segun encoder | Apache-2.0 | Hugging Face |
| TF-IDF (1-2g) | Baseline lexico del autor | No aplicable | No aplica | Macro-F1 54,89 %, AUROC 0,5792 | No disponible | Baseline interno |
| Char-PPL (3g) | Baseline de perplejidad de caracteres del autor | No aplicable | No aplica | Macro-F1 56,77 %, AUROC 0,6204 | No disponible | Baseline interno |
| Modelo de seguridad generativo (p. ej. Llama Guard) | No comparado en la model card | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card no incluye comparacion frente a clasificadores de seguridad publicos externos; las comparativas disponibles son contra los baselines propios TF-IDF y Char-PPL, que en el encoder MiniLM-L12 superan al modelo propuesto.

## Limitaciones y advertencias

- Rendimiento modesto en el encoder por defecto: el AUROC combinado de la variante Hybrid Full es 0,5514, por debajo del azar util y de baselines lexicos; el propio autor reporta que TF-IDF y Char-PPL superan al hibrido con MiniLM-L12 (p_holm = 0,0014).
- La contribucion del HGNN a un hibrido lexico-semantico no es estadisticamente significativa (-0,02 pp, p_holm = 0,960).
- El rendimiento solo alcanza niveles utiles con el encoder `BAAI/bge-small-en-v1.5` (Macro-F1 61,75 %, AUROC 0,6601), y esos datos provienen de una unica semilla (s42).
- Atajos estilisticos residuales entre fuentes: desordenar el contexto apenas reduce el rendimiento (96,66 % frente a 97,46 %) y el turno 0 aislado da AUROC 0,9786; parte del rendimiento multiturno puede deberse a la fuente del dataset y no al contexto conversacional.
- Sesgo linguistico: los datos de evaluacion son en ingles; el soporte multilingue se limita a auditoria Indic-aware de homoglifos y ancho cero, sin benchmarks en otros idiomas.
- Cobertura de codificacion parcial: el recall en maliciosos codificados es del 72,60 %, con un 27,4 % de evasiones no detectadas en esa categoria.
- Umbrales fijos y ECE elevada (0,170 en Hybrid Full): la calibracion de probabilidades es pobre, aunque la seleccion de umbral se hace en validacion.
- La telemetria HMAC-SHA256 autentica mensajes, pero no cifra; no debe usarse como mecanismo de confidencialidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las dependencias del encoder (MiniLM-L12-v2, BGE-small) tienen sus propias condiciones que deben verificarse por separado.
- El modelo solo es una capa auxiliar de filtrado: no sustituye la evaluacion de seguridad del LLM servido, y con AUROC inferiores a 0,67) en el mejor caso no debe operar como unico control de acceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shesettipavankumarswamy/ahd-jailbreak-v1
- Artefacto ONNX referenciado en la model card: `models/ahd_v4_gated_hgnn.onnx`
- Encoder de referencia 1: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Encoder de referencia 2: https://huggingface.co/BAAI/bge-small-en-v1.5
- Autores: Mrs. S. Suguna Sri (`sugunasri@ggu.edu.in`), Sesetti Pavan Kumar Swamy (`shesettipavankumarswamy@gmail.com`), Rajana Rajeswari (`rajeswarirajana9@gmail.com`), Yelaka Mounika (`Mounika192001@gmail.com`)
- Paper, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
