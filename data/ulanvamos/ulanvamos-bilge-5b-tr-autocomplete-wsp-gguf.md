# ulanvamos/ulanvamos-bilge-5b-tr-autocomplete-wsp-gguf

## Resumen

TRFlow-Bilge-5B-WSP (GGUF) es un derivado comunitario de `BILGEM-AI/Bilge-9B-base` (TÜBİTAK BİLGEM), publicado por el usuario `ulanvamos` para el proyecto TRFlow (`tr-autocomplete`). Su proposito es la prediccion de siguiente palabra (autocomplete) en turco mediante un modelo compacto y de baja latencia pensado para ejecutarse en GPUs de consumo de 6 GB o mas junto a un modelo de embeddings de RAG local. No es un lanzamiento oficial de TÜBİTAK ni de TÜBİTAK BİLGEM.

El modelo parte de los 9,03B parametros y 36 capas de Bilge-9B-base y los reduce a 5,21B y 24 capas mediante compresion estructural 2D: poda secuencial de capas causales y absorcion MLP con Woodbury Ridge (de 14.336 a 10.240 dimensiones). Posteriormente se aplica destilacion profesor-alumno (Top-64 Forward-KL + CE durante 3 epocas sobre 12.053 frases en turco de FineWeb-2 TR y OPUS-100), edicion de subespacio SVD-WSP de rango 1 y cuantizacion GGUF calibrada con un `imatrix` de 80 fragmentos en turco.

La relevancia practica reside en dos puntos: conserva el vocabulario turco-first de 144K tokens del modelo base, de modo que palabras turcas completas y sufijos con apostrofo (`Ankara'da`, `Docker'ı`) se predicen en un unico token, y se distribuye en tres cuantizaciones GGUF de entre 2,38 GB y 3,01 GB, lo que lo hace desplegable con `llama.cpp`/`llama-server` en equipos modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (etiqueta `qwen3` en el modelo); 24 capas tras poda de las 36 originales |
| Parametros totales | 5.206.386.688 (5,21B; reduccion del 42,3 % desde 9,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 512`) |
| Tipos de cuantizacion | GGUF: `Q4_K_M`, `IQ4_XS`, `IQ3_M` (todas calibradas con `imatrix`) |
| Idiomas soportados | turco (tr) e ingles (en) |
| Licencia | TÜBİTAK Bilge Community License (`bilge-community-1.0`), licencia `other` en el Hub |
| Formato de pesos | GGUF (repo de 8,7 GB con las tres variantes) |

## Arquitectura y entrenamiento

Se trata de un transformer causal derivado de la arquitectura de Bilge-9B-base (etiquetado como `qwen3`). La compresion "2D estructural" combina dos operaciones: poda secuencial de capas causales, de 36 a 24 capas, y absorcion de las matrices MLP mediante Woodbury Ridge en forma cerrada, reduciendo la dimension oculta de 14.336 a 10.240. El resultado son 5,21B de parametros, un 42,3 % menos que el profesor.

Tras la compresion se aplica destilacion profesor-alumno durante 3 epocas con objetivo Top-64 Forward-KL mas entropia cruzada, usando como conjunto de recuperacion 12.053 frases en turco procedentes de FineWeb-2 TR y OPUS-100. Despues se aplica "Deep SVD-WSP", una edicion de subespacio de deriva contrastivo de rango 1 orientada a favorecer continuaciones turcas concisas frente a derivas verbosas, que segun el autor reduce la perplejidad de 244,69 a 229,19. El tokenizador mantiene el pre-tokenizador nativo `bilge` de `llama.cpp` (`tokenizer.ggml.pre = "bilge"`) con vocabulario de 144K, y las cuantizaciones se calibraron con un `imatrix` de 80 fragmentos en turco.

## Capacidades

- Generacion de texto autoregresiva orientada a autocompletado de siguiente palabra en turco.
- Prediccion de palabras turcas completas y sufijos con apostrofo en un unico token gracias al vocabulario de 144K tokens.
- Capacidad multilingue limitada a turco e ingles; el foco declarado es el turco.
- Razonamiento y codigo: no documentados especificamente para este derivado (el modelo base es de proposito general, pero la model card no lo detalla).
- Soporte de tool calling / function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta especializado en autocomplete de baja latencia.
- Capacidades especiales: modo `thinking`, vision o audio no disponibles.
- Compatible con `endpoints_compatible` segun las etiquetas del Hub.

## Casos de uso

- Autocompletado de escritorio en turco con `llama-server`: se despliega el GGUF `IQ4_XS` con `-ngl 99 -c 512 --port 8080` y se integra en el cliente TRFlow (`TRFlow.exe`, pestana "Modeller" o "Sistemimi Tara" para descarga y activacion en un clic). Es el caso de uso principal y esta soportado directamente por el proyecto.
- Asistente de redaccion local integrado en un editor: al predecir palabras turcas completas en un token, la latencia por sugerencia se mantiene baja en GPUs de 6 GB.
- Autocompletado con recuperacion aumentada (Auto-RAG) en equipos de consumo: el autor indica que el modelo cabe en 6 GB de VRAM junto al modelo de embeddings emparejado `ulanvamos/TRFlow-Bilge-Mini-13L-RAG-GGUF`, por lo que puede usarse un pipeline de recuperacion local mas generacion de continuacion.
- Generacion asistida de formularios y plantillas administrativas en turco: la preservacion de sufijos con apostrofo ayuda en toponimos y nombres propios (`Ankara'da`, `Docker'ı`).
- Procesamiento de texto turco en entornos sin conexion o con requisitos de soberania de datos, dado que los pesos se ejecutan localmente con `llama.cpp`.
- Prototipado rapido de texto en servidores modestos: las variantes `IQ3_M` (2,38 GB) e `IQ4_XS` (2,76 GB) permiten montar un endpoint HTTP con `llama-server` en GPU de 4-6 GB.
- Evaluacion comparativa de compressao/distilacion: util como referencia academica de poda de capas y absorcion MLP frente al modelo profesor de 9,03B.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 400 prompts reales no vistos en turco:

| Modelo | Capas / parametros | Top-1 | Top-3 | Top-1 palabra completa 1 token | MRR |
|---|---:|---:|---:|---:|---:|
| `vngrs/Kumru-2B-Base` (50K) | 18L / 2,38B | 21,25 % | 35,50 % | 12,00 % | 0,2996 |
| `BILGEM-AI/Bilge-9B-base` (profesor, 144K) | 36L / 9,03B | 28,75 % | 42,00 % | 26,50 % | 0,3713 |
| **`TRFlow-Bilge-5B WSP` (144K)** | **24L / 5,21B** | **23,75 %** | **37,25 %** | **21,75 % (1,81x)** | **0,3220** |

Datos adicionales reportados en la model card: perplejidad tras SVD-WSP de 229,19 frente a 244,69 antes de esa edicion, y reduccion de parametros del 42,3 % respecto al modelo base. No hay resultados publicados de MMLU, HumanEval, GSM8K ni de otras baterias estandar.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB para `Q4_K_M` (archivo de 3,01 GB), unos 2,8 GB para `IQ4_XS` (2,76 GB) y unos 2,4 GB para `IQ3_M` (2,38 GB), a lo que hay que sumar la cache KV (el ejemplo usa contexto de 512 tokens) y el modelo de embeddings si se usa Auto-RAG.
- El autor recomienda `IQ4_XS` para un entorno de GPU de 6 GB junto a un modelo de embeddings de RAG local.
- GPU recomendadas por el autor: cualquier GPU de consumo con 6 GB o mas; `IQ3_M` para configuraciones de 4-6 GB de VRAM. No se han publicado recomendaciones para A100, H100 ni RTX 4090 especificas.
- Cabe en GPU de consumo con 4-6 GB en cuantizaciones `IQ3_M`/`IQ4_XS`.
- Opciones de despliegue: `llama.cpp` / `llama-server` (validado por el autor con `-ngl 99 -c 512 --port 8080`), integracion en la aplicacion de escritorio TRFlow y, por las etiquetas del Hub, endpoints compatibles. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible (el autor afirma "baja latencia" sin cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Contexto | Top-1 (benchmark propio) | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| **TRFlow-Bilge-5B-WSP (GGUF)** | 5,21B | 24 | no disponible | 23,75 % | `bilge-community-1.0` | Hugging Face, GGUF en tres cuantizaciones |
| `BILGEM-AI/Bilge-9B-base` | 9,03B | 36 | no disponible | 28,75 % | Bilge community (base oficial) | Hugging Face |
| `vngrs/Kumru-2B-Base` | 2,38B | 18 | no disponible | 21,25 % | no disponible | Hugging Face |
| `ulanvamos/TRFlow-Bilge-Mini-13L-RAG-GGUF` | no disponible | 13 | no disponible | no aplica (embeddings RAG) | `bilge-community-1.0` | Hugging Face |
| `ulanvamos/TRFlow-Kumru-Mini-WSP-GGUF` | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un lanzamiento oficial de TÜBİTAK ni de TÜBİTAK BİLGEM: es un derivado comunitario, con calidad y soporte no garantizados por los autores del modelo base.
- La licencia `bilge-community-1.0` es `other` (no abierta estandar): cualquier uso comercial exige revisar los terminos en https://www.bilge.gov.tr/license/ y la atribucion "Built with Bilge".
- El modelo ha sido podado y destilado: pierde capacidad respecto al profesor de 9,03B (Top-1 de 23,75 % frente a 28,75 % en el benchmark del autor).
- La evaluacion es propia del autor, sobre 400 prompts turcos y sin revisar por terceros; no hay datos de MMLU, HumanEval ni GSM8K.
- El soporte multilingue real es turco e ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- El modelo esta orientado a autocomplete de siguiente palabra: no hay documentacion de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado asumir esas capacidades.
- La longitud de contexto no esta documentada; el ejemplo de despliegue usa solo 512 tokens, por lo que no conviene asumir ventanas largas.
- Riesgo de alucinacion inherente a un modelo de lenguaje: al estar optimizado para continuaciones concisas en turco, puede generar completados plausibles pero incorrectos en dominios tecnicos o nombres propios raros.
- Los sufijos con apostrofo y las palabras compuestas dependen del pre-tokenizador `bilge`: cargar el GGUF en herramientas que no respeten `tokenizer.ggml.pre = "bilge"` puede degradar la calidad.
- Las cuantizaciones `IQ3_M`/`IQ4_XS` introducen perdida adicional frente a `Q4_K_M`; medir en el dominio objetivo antes de produccion.
- Sesgos especificos no documentados; al estar entrenado con FineWeb-2 TR y OPUS-100, hereda los sesgos de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ulanvamos/ulanvamos-bilge-5b-tr-autocomplete-wsp-gguf
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://www.bilge.gov.tr/license/
- Aplicacion de escritorio TRFlow: https://github.com/ulanvamos/tr-autocomplete
- Embeddings Auto-RAG emparejados: https://huggingface.co/ulanvamos/TRFlow-Bilge-Mini-13L-RAG-GGUF
- LLM ligero del ecosistema: https://huggingface.co/ulanvamos/TRFlow-Kumru-Mini-WSP-GGUF
- Pagina del proyecto Bilge: https://bilge.gov.tr/license
