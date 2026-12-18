# ulanvamos/ulanvamos-bilge-5b-tr-autocomplete-wsp-gguf

## Resumen

Ulanvamos-Bilge-5B-TR-Autocomplete-WSP es un modelo derivado de forma independiente por el usuario `ulanvamos` a partir de `BILGEM-AI/Bilge-9B-base` (TÜBİTAK BİLGEM), comprimido estructuralmente de 9,03B a 5,21B parámetros (-42,3%) y especializado en autocompletado de siguiente palabra en turco. Se distribuye exclusivamente en formato GGUF cuantizado con `imatrix` para su uso con `llama.cpp` y el ecosistema TR Flow (`tr-autocomplete`), un proyecto de escritorio de autocompletado local.

El modelo conserva el vocabulario turco-first de 144K tokens del modelo base, de modo que palabras turcas completas y sufijos con apóstrofo (`Ankara'da`, `Docker'ı`) se predicen en un único token, algo crítico para la calidad percibida en autocompletado. Su objetivo es ofrecer baja latencia en GPU de consumo de 6 GB o más, dejando espacio para un modelo de embeddings RAG local en paralelo.

La relevancia actual radica en que demuestra una técnica de compresión agresiva (poda secuencial de capas + absorción Woodbury Ridge en MLP + destilación teacher-student + edición de subespacio SVD-WSP) aplicada a un modelo soberano turco, con benchmarks publicados sobre 400 prompts reales no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (derivado de Qwen3, según tag `qwen3`), 24 capas tras poda desde 36 |
| Parametros totales | 5.206.386.688 (5,21B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `-c 512`) |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS, IQ3_M (todas con `imatrix` calibrada en turco) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | `bilge-community-1.0` (TÜBİTAK Bilge Community License) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `Bilge-9B-base` (36 capas, 9,03B parámetros, vocabulario de 144K tokens) y aplica una compresión estructural 2D: poda secuencial de capas causales de 36L a 24L y absorción cerrada Woodbury Ridge en las MLP, reduciendo la dimensión intermedia de 14.336 a 10.240. El resultado son 5,21B parámetros con el 42,3% menos de tamaño.

Sobre el modelo podado se realizó destilación teacher-student durante 3 épocas con Top-64 Forward-KL más CE healing desde el Bilge-9B-base completo, usando 12.053 frases en turco procedentes de FineWeb-2 TR y OPUS-100. Posteriormente se aplicó una edición de subespacio de deriva contrastiva SVD-WSP (rango 1) para favorecer continuaciones turcas concisas frente a la deriva verbosa, reduciendo la perplejidad de 244,69 a 229,19. La exportación a GGUF usa el pre-tokenizador nativo `bilge` de `llama.cpp` (`tokenizer.ggml.pre = "bilge"`) y cuantización calibrada con una `imatrix` de 80 fragmentos en turco.

## Capacidades

- Autocompletado de siguiente palabra y continuación de texto en turco, con predicción de palabras completas y sufijos con apóstrofo en un solo token.
- Generación de texto bilingüe turco-inglés (el turco es el idioma principal y el inglés está soportado).
- Inferencia local de baja latencia orientada a escritura interactiva.
- Compatibilidad con `llama.cpp` / `llama-server` y con la aplicación de escritorio TR Flow.
- Integración con el modelo de embeddings Auto-RAG emparejado (`ulanvamos-bilge-mini-13l-rag-gguf`) para autocompletado aumentado con recuperación.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado de escritorio en turco: integrado en TR Flow (`TRFlow.exe`), el modelo sugiere la siguiente palabra o continuación en editores y campos de texto localmente, sin enviar datos a la nube, gracias a su tamaño de 2,76 GB en IQ4_XS.
- Asistentes de escritura para redacción administrativa en turco: al conservar el vocabulario de 144K tokens, predice correctamente sufijos gramaticales y apóstrofos (`Ankara'da`, `Docker'ı`), reduciendo la fragmentación típica de tokenizadores multilingües.
- Autocompletado aumentado con RAG local: emparejado con `ulanvamos-bilge-mini-13l-rag-gguf`, permite sugerir continuaciones basadas en documentos del usuario en GPUs de 6 GB, con el modelo de embeddings y el LLM conviviendo en memoria.
- IDE y editores de código con soporte turco en comentarios y documentación: el modelo puede completar texto turco en comentarios y cadenas dentro de proyectos de software sin salir de la máquina.
- Sistemas de dictado o teclado predictivo en dispositivos con GPU de consumo: los 24 capas y la cuantización IQ3_M (2,38 GB) permiten despliegue en equipos con 4-6 GB de VRAM.
- Evaluación de técnicas de compresión de modelos: sirve como caso de referencia reproducible para investigar poda de capas, absorción Woodbury Ridge y edición de subespacio SVD-WSP sobre modelos base turcos.
- Prototipado de asistentes de chat en turco de baja latencia: aunque no está entrenado específicamente para diálogo, puede usarse con `llama-server` en contextos cortos (`-c 512`) para completar turnos breves.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 400 prompts reales en turco no vistos:

| Modelo | Capas / Parámetros | Top-1 | Top-3 | Whole-Word 1-Tok Top-1 | MRR |
|---|---|---|---|---|---|
| `vngrs/Kumru-2B-Base` (50K) | 18L / 2,38B | 21,25% | 35,50% | 12,00% | 0,2996 |
| `BILGEM-AI/Bilge-9B-base` (Teacher, 144K) | 36L / 9,03B | 28,75% | 42,00% | 26,50% | 0,3713 |
| **`Ulanvamos-Bilge-5B WSP` (144K)** | **24L / 5,21B** | **23,75%** | **37,25%** | **21,75% (1,81×)** | **0,3220** |

El modelo comprimido pierde 5 puntos de Top-1 respecto al teacher (28,75% → 23,75%) pero supera al baseline Kumru-2B en todas las métricas y multiplica por 1,81 el acierto de palabra completa en un token frente al baseline de 50K vocabulario.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB (IQ3_M), 2,8 GB (IQ4_XS) y 3,0 GB (Q4_K_M) solo para pesos; añadir overhead de contexto KV (con `-c 512` es reducido).
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM para IQ4_XS junto a un modelo RAG local; 4-6 GB para IQ3_M.
- Cabe en GPU de consumo: sí, en RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070 y superiores; también en GPUs integradas con suficiente memoria compartida, aunque con menor throughput.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`), TR Flow (aplicación de escritorio), y cualquier runtime compatible con GGUF (Ollama, LM Studio, Jan) siempre que soporte el pre-tokenizador `bilge`.
- Latencia y throughput: no disponibles de forma explícita; el autor enfatiza "low-latency" y el uso con `-ngl 99 -c 512 --port 8080` como configuración de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Top-1 en autocompletado TR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Ulanvamos-Bilge-5B WSP` | 5,21B (24L) | No disponible | 23,75% | `bilge-community-1.0` | GGUF en HF |
| `BILGEM-AI/Bilge-9B-base` | 9,03B (36L) | No disponible | 28,75% | Bilge (TÜBİTAK) | HF |
| `vngrs/Kumru-2B-Base` | 2,38B (18L) | No disponible | 21,25% | No disponible | HF |

El modelo se posiciona como una alternativa intermedia entre el Bilge-9B-base (más preciso pero más pesado) y el Kumru-2B-Base (más pequeño pero con vocabulario de 50K y peor acierto de palabra completa). La licencia `bilge-community-1.0` es más restrictiva que una licencia permisiva tipo Apache 2.0 o MIT.

## Limitaciones y advertencias

- Licencia `bilge-community-1.0` de TÜBİTAK: es necesario revisar sus términos antes de cualquier uso comercial; exige atribución ("Built with Bilge — https://bilge.gov.tr/license").
- No es una versión oficial de TÜBİTAK ni de TÜBİTAK BİLGEM; es un derivado comunitario independiente.
- Especializado en autocompletado de siguiente palabra: no está optimizado para diálogo multi-turno, razonamiento complejo ni generación larga; su uso fuera de ese dominio puede degradar la calidad.
- Riesgo de alucinación inherente a un modelo de lenguaje de 5B parámetros; no debe usarse para generación factual sin verificación.
- Soporte limitado a turco e inglés; otros idiomas no están garantizados.
- La poda de capas y la absorción MLP introducen una pérdida medible de calidad frente al teacher (5 puntos de Top-1 y 4,75 puntos de Top-3).
- La cuantización IQ3_M puede degradar aún más la precisión en comparación con Q4_K_M; para máxima fidelidad se recomienda Q4_K_M.
- El contexto de uso documentado es corto (`-c 512`); no se especifica la longitud máxima de contexto soportada.
- El pre-tokenizador `bilge` requiere una versión de `llama.cpp` que lo soporte; runtimes más antiguos pueden no cargar el GGUF correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/ulanvamos/ulanvamos-bilge-5b-tr-autocomplete-wsp-gguf
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://www.bilge.gov.tr/license/
- Aplicación TR Flow: https://github.com/ulanvamos/tr-autocomplete
- Modelo RAG emparejado: https://huggingface.co/ulanvamos/ulanvamos-bilge-mini-13l-rag-gguf
- LLM ligero emparejado: https://huggingface.co/ulanvamos/kumru-mini-tr-autocomplete-gguf
- Baseline comparado: https://huggingface.co/vngrs/Kumru-2B-Base
