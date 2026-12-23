# vamskrish/shamverse-native-reasoning

## Resumen

ShamVerse Axiom — Native Reasoning es un repositorio de investigación de Vamshi Krishna Adam (usuario vamskrish) que agrupa una familia de experimentos de decodificadores causales entrenados desde cero ("from-scratch") sobre texto técnico y tareas de razonamiento aritmético. El repositorio no contiene un modelo de producción, sino artefactos y resultados de varios pilotos independientes: Axiom-P (decodificadores de 3,93 M y 11,97 M de parámetros entrenados sobre 9.581.384 exposiciones objetivo en 2.500 actualizaciones de GPU), Axiom v2 (8.773.760 parámetros) y el piloto Axiom original (5.822.976 parámetros con tokenizador BPE entrenado solo en train).

El objetivo declarado es estudiar si un decodificador nativo pequeño puede aprender la forma del razonamiento aritmético y la generación de propuestas de llamadas a herramientas, sin inicialización desde modelos preentrenados. Los resultados publicados son deliberadamente modestos: el mejor experimento (Axiom-P) alcanza una perplejidad de test de 70,35 en el modelo ancho y 91,81 en el compacto, y el autor indica explícitamente "2/3 gates; not a model release", es decir, no supera el umbral preregistrado del 10 % de mejora en NLL (obtiene 5,89 %).

Es relevante ahora como ejemplo metodológico de entrenamiento reproducible de bajo coste (una única Tesla T4, 75,62 segundos de tiempo de ejecución de modelo en el piloto) y por su énfasis en evaluación independiente, verificación de hashes de checkpoints y transparencia sobre limitaciones. No es un modelo utilizable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) nativo, entrenado from-scratch |
| Parametros totales | 2.812.800 (metadatos del Hub); variantes de 2,49 M, 3,93 M, 5,82 M, 8,77 M y 11,97 M en los experimentos documentados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors, PyTorch (librería pytorch) |

## Arquitectura y entrenamiento

Todos los experimentos son decodificadores causales de tipo transformer, inicializados aleatoriamente y entrenados desde cero sin utilizar pesos de modelos preentrenados (el autor indica que ni el checkpoint original de 124 M ni los pesos de la familia Relay inicializan estos modelos). El piloto Axiom incorpora un tokenizador BPE entrenado únicamente con datos de entrenamiento y un corpus compuesto por WikiText-2 (bajo CC BY-SA 3.0/GFDL), GSM8K (MIT), tareas originales de propuesta de herramientas y pruebas aritméticas con combinaciones disjuntas.

El experimento Axiom-P entrenó dos decodificadores (3,93 M y 11,97 M de parámetros) sobre las mismas 9.581.384 exposiciones objetivo durante 2.500 actualizaciones de GPU, con evaluación final independiente sobre 114 documentos técnicos no vistos, 99 grupos de origen y 371.702 objetivos. La evaluación comparó el modelo ancho frente al compacto y frente a una línea base de trigramas (perplejidad 217,24), obteniendo 70,35 y 91,81 respectivamente. El piloto Axiom original realizó 1.400 actualizaciones de preentrenamiento y 1.200 de SFT sobre una Tesla T4, sin actualizaciones descartadas.

## Capacidades

- Generación de texto técnico en dominio estrecho (documentos técnicos del corpus de estudio).
- Generación de propuestas de llamadas a herramientas con validez de esquema: en el piloto Axiom, 128/128 tras SFT frente a 0/128 antes de SFT, aunque la línea base constante ya obtiene 26/128 en argumentos exactos.
- Razonamiento aritmético procedimental muy limitado: 7/128 exactos tras SFT.
- Resolución de problemas GSM8K muy limitada: 4/128 exactos en el subconjunto de test tras SFT.
- Ranking entre candidatos suministrados: 64/64 en la evaluación v1, que el autor aclara que mide ranking, no resolución.
- No soporta tool calling en producción, ni agentes multi-paso, ni capacidades multilingües verificadas, ni modo de razonamiento extendido, ni visión o audio.

## Casos de uso

- Estudio académico de entrenamiento from-scratch: el repositorio sirve para reproducir protocolos de preentrenamiento y SFT de bajo coste en una sola GPU consumer, con notebooks de Kaggle y scripts de verificación de artefactos.
- Evaluación metodológica de perplejidad y NLL: los agregados JSON de entrenamiento y test permiten auditar cómo varía la perplejidad antes y después de SFT (por ejemplo, de 115,26 a 8.311,56 en WikiText validation en el piloto Axiom).
- Investigación sobre validez de esquemas en propuestas de herramientas: el modelo genera llamadas con validez de esquema 128/128 en el dominio entrenado, útil como banco de pruebas para harnesses que validen y autoricen llamadas.
- Análisis de regresión por SFT especializado: documenta cómo el ajuste supervisado estrecho degrada la perplejidad general, un fenómeno relevante para quien diseñe mezclas de datos.
- Verificación de reproducibilidad y trazabilidad: los scripts verify_artifacts.py y los hashes de checkpoint permiten comprobar integridad de artefactos en flujos de investigación.
- Docencia sobre límites de modelos pequeños: los resultados de 0/128 a 7/128 en aritmética procedimental ilustran cuantitativamente qué no aprende un decodificador de menos de 12 M de parámetros.

## Benchmarks y rendimiento

Resultados del piloto Axiom (5.822.976 parámetros), evaluación heldout:

| Benchmark | Antes de SFT | Después de SFT | Línea base constante |
|---|---:|---:|---:|
| Validez de esquema de herramienta | 0/128 | 128/128 | válido por construcción |
| Herramienta y argumentos exactos | 0/128 | 128/128 | 26/128 |
| Aritmética procedimental exacta | 0/128 | 7/128 | 0/128 |
| GSM8K test subset exacto | 0/128 | 4/128 | 0/128 |

Resultados de Axiom-P (evaluación final independiente, 371.702 objetivos):

| Métrica | Valor |
|---|---:|
| Perplejidad de test, modelo ancho (11,97 M) | 70,35 |
| Perplejidad de test, modelo compacto (3,93 M) | 91,81 |
| Perplejidad de test, trigrama | 217,24 |
| Mejora de NLL del ancho frente al compacto | 5,89 % (umbral preregistrado: 10 %) |

Resultados históricos de la familia (v1 y v3):

| Evaluación | Resultado verificado |
|---|---:|
| v1 ranking final con referencia emparejada | 64/64 |
| v1 generación exacta independiente | 0/64 |
| v1 etapa supervisada, exacta independiente | 1/64 |
| v3 test nuevo, exacta independiente | 1/64 |
| v3 línea base constante en modo entrenamiento | 2/64 |
| v3 auditoría original de 64, exacta independiente | 2/64 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño (menos de 12 M de parámetros), el modelo cabe holgadamente en cualquier GPU consumer, aunque no se publican mediciones de VRAM.
- GPU utilizadas en entrenamiento: una Tesla T4 (piloto Axiom), con 75,62 segundos de tiempo de ejecución de modelo y cero actualizaciones descartadas.
- Cabe en GPU consumer: sí, por tamaño; los checkpoints documentados ocupan del orden de decenas de MB (el checkpoint del piloto Axiom tiene 23.296.464 bytes).
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el repositorio usa PyTorch y notebooks de Kaggle.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShamVerse Axiom — Native Reasoning | 2,81 M (metadatos); variantes hasta 11,97 M | No disponible | Perplejidad de test 70,35–91,81; GSM8K 4/128 | No disponible | Pesos del piloto Axiom en Kaggle privado; Axiom-P privado |
| Axiom v2 (mismo repositorio) | 8,77 M | No disponible | WikiText val PPL 51,88; GSM8K 4/128 | No disponible | Sin pesos publicados |
| Axiom piloto (mismo repositorio) | 5,82 M | No disponible | GSM8K 4/128; herramienta exacta 128/128 | No disponible | Checkpoint verificado por hash, en Kaggle privado |

No se dispone de comparativas con modelos externos en la información proporcionada; el autor restringe explícitamente cualquier afirmación de calidad general.

## Limitaciones y advertencias

- El autor declara explícitamente que Axiom-P no es un lanzamiento de modelo ("not a model release") y que no hay afirmaciones de tool calling, post-entrenamiento, seguridad ni inferencia en producción.
- El piloto Axiom se describe como "not a general reasoning LLM" y "not safe as an open-world agent".
- Riesgo de alucinación alto: la perplejidad de test tras SFT especializado se degrada hasta 9.753,34 en el piloto Axiom, lo que indica un modelo muy estrecho y frágil fuera de su dominio.
- Las llamadas a herramientas generadas deben tratarse como propuestas no confiables; el harness externo debe imponer validación de esquema, autorización, aprobación del usuario y seguridad de herramientas.
- Los resultados de ranking (64/64) no equivalen a resolución de problemas, y la validez de formato (64/64) no equivale a corrección de la respuesta.
- Licencia no disponible: no puede asumirse uso comercial permitido.
- Los pesos de Axiom-P y el corpus fuente son privados; los pesos del piloto Axiom permanecen en Kaggle privado a la espera de revisión de redistribución y seguridad.
- El corpus incluye WikiText-2 bajo CC BY-SA 3.0/GFDL, con obligaciones de atribución y share-alike que pueden afectar a redistribuciones derivadas.
- No hay datos de sesgos, idiomas soportados ni longitud de contexto; no debe asumirse multilingüismo ni ventanas largas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vamskrish/shamverse-native-reasoning
- Entrenamiento Axiom-P en Kaggle: https://www.kaggle.com/code/vams2krish/shamverse-axiom-p-native-technical-pretraining?scriptVersionId=386311162
- Evaluación independiente Axiom-P en Kaggle: https://www.kaggle.com/code/vams2krish/shamverse-axiom-p-independent-heldout-evaluation?scriptVersionId=386330231
- Piloto Axiom en Kaggle: https://www.kaggle.com/code/vams2krish/shamverse-axiom-native/output?scriptVersionId=385873986
- Documentos referenciados en la model card (rutas relativas al repositorio): AXIOM-P-RESULTS.md, AXIOM-P-TECHNICAL-REPORT.pdf, AXIOM-P-TECHNICAL-REPORT.tex, AXIOM-P-ARCHITECTURE.svg, AXIOM-P-RESULTS.svg, AXIOM-P-PRETRAINING-AGGREGATE.json, AXIOM-P-FINAL-EVAL.json, AXIOM-V2-EXPANDED-RESULTS.md, AXIOM-V2-EXPANDED-PROTOCOL.md, AXIOM-PILOT-RESULTS.md, AXIOM-PILOT-BENCHMARKS.json, EXPERIMENT-PROTOCOL.md, MANUSCRIPT.pdf, OVERLEAF.zip, axiom.py, axiom_v2_expanded.py, verify_artifacts.py, ShamVerse_Axiom_Native.ipynb, ShamVerse_Axiom_V2_Expanded_Mixed_Replay.ipynb
