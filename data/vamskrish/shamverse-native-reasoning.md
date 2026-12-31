# vamskrish/shamverse-native-reasoning

## Resumen

ShamVerse Axiom — Native Reasoning es un repositorio de investigación publicado por Vamshi Krishna Adam (vamskrish), investigador independiente, que agrupa una serie de experimentos de decodificadores causales entrenados desde cero (*from-scratch*) para estudiar si modelos diminutos pueden aprender la forma del razonamiento aritmético nativo. El repositorio conserva artefactos de varias iteraciones (v1, v2, v3 y Axiom-P) y no es un modelo listo para producción: la propia model card declara explícitamente que ninguno de los experimentos constituye un *model release*.

Los metadatos del Hub asocian el repositorio con 2.812.800 parámetros de pesos completos, mientras que la model card describe experimentos separados de distinto tamaño: el piloto nativo de 5.822.976 parámetros (22,96 MB de checkpoint), la variante v2 de 8.773.760 parámetros y los estudios Axiom-P de 3,93 M y 11,97 M parámetros, además de una configuración nativa de 124 M mencionada como distinta. La arquitectura es un transformer causal con tokenizador BPE entrenado solo sobre el corpus de entrenamiento.

El interés es metodológico más que aplicado: se publican protocolos pre-registrados, agregados exactos, *hashes* de verificación y resultados de evaluación independiente. La última iteración Axiom-P reporta una perplejidad de 70,35 en su configuración amplia sobre 371.702 objetivos de test, mejorando un 5,89 % frente a la variante compacta, pero sin alcanzar el umbral pre-registrado del 10 %; pasó 2 de 3 *gates*. Los pesos no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) nativo con tokenizador BPE entrenado solo sobre el corpus |
| Parametros totales | 2.812.800 (metadatos del Hub); variantes del repositorio: 2,49 M (v3), 3,93 M y 11,97 M (Axiom-P), 5,82 M (piloto nativo), 8,77 M (v2); configuración nativa de 124 M mencionada aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la card describe el modelo como *research-only*) |
| Formato de pesos | safetensors y PyTorch (librería `pytorch`); checkpoint del piloto descrito como archivo finito de 23.296.464 bytes |
| Descargas | 152 |
| Likes | 0 |
| Tamaño del repo | 0,0 GB |
| Fecha de creación | 2026-12-19 |
| Última actualización | 2026-12-31 |

## Arquitectura y entrenamiento

El repositorio contiene varias arquitecturas de decodificador causal de pequeño tamaño, todas inicializadas aleatoriamente y entrenadas desde cero sin partir de checkpoints preentrenados como el de 124 M de uso doméstico ni de los pesos de la familia Relay. El tokenizador es un BPE entrenado únicamente sobre el corpus de entrenamiento, una decisión coherente con el objetivo de aislar el efecto de la arquitectura en lugar del preentrenamiento previo.

Las cifras de entrenamiento varían por experimento. El piloto nativo acumula 1.400 actualizaciones de optimizador de preentrenamiento y 1.200 de SFT (75,62 segundos de tiempo de cómputo del modelo, una Tesla T4, cero actualizaciones omitidas). La variante v2 añadió 5.000 actualizaciones de preentrenamiento y 2.998 de SFT mixto con *replay*. Axiom-P empleó 9.581.384 exposiciones objetivo y 2.500 actualizaciones de GPU compartidas entre las dos configuraciones. Los datos provienen de WikiText-2 acotado en streaming (CC BY-SA 3.0 / GFDL, con obligaciones de atribución y *share-alike*), GSM8K (MIT), tareas originales de propuesta de herramientas y pruebas aritméticas con desjunto de combinaciones.

Las innovaciones son, sobre todo, de metodología experimental: protocolos pre-registrados con umbrales de aceptación, evaluación independiente sobre documentos no vistos, agregados JSON exactos, *hashes* de verificación de artefactos y líneas base constantes que aíslan el efecto del modo de entrenamiento. No se documenta RLHF, DPO ni decodificación especulativa. El hallazgo central de Axiom-P es que el modelo ancho no superó el umbral previsto, y en el piloto nativo la perplejidad de validación en WikiText empeoró de 115,26 tras preentrenamiento a 8.311,56 tras el SFT especializado.

## Capacidades

- Generación de texto autodegresiva a muy pequeña escala, evaluada sobre documentos técnicos no vistos y WikiText-2.
- Propuesta de llamadas a herramientas con validación de esquema: 128/128 de validez de esquema y 128/128 de argumentos exactos en familia, medidos antes y después del SFT del piloto nativo.
- Aritmética procedural de dominio restringido: 7/128 de acierto exacto tras SFT en el piloto v1; 3/128 en la variante v2.
- Aprendizaje de la "forma" del razonamiento aritmético, no su resolución general: GSM8K queda en 4/128 en v1 y en v2.
- Razonamiento multi-paso: no documentado.
- Multilingüismo: no disponible.
- Modo think con etiquetas *think*: no disponible.
- Tool calling restringido a combinaciones de tareas controladas por familia de plantilla; la propia card aclara que no es uso abierto de herramientas (*open-world tool use*).
- No se declara soporte de post-entrenamiento, seguridad, visión, audio ni despliegue en producción.

## Casos de uso

- Estudio de escalado en modelos diminutos: el repositorio permite reproducir la comparación entre configuraciones Axiom-P de 3,93 M y 11,97 M con un protocolo pre-registrado y umbral del 10 % de mejora en NLL, útil para investigadores que quieran verificar el efecto de tamaño con métricas independientes.
- Validación de protocolos de evaluación: los agregados JSON y el script `verify_artifacts.py` permiten auditar la integridad de checkpoints y resultados, casos habituales en replicaciones de artículos de NeurIPS.
- Análisis de olvido catastrófico: la caída de perplejidad WikiText tras SFT especializado (115,26 a 8.311,56) sirve como ejemplo cuantificado de *catastrophic forgetting* y para diseñar políticas de *replay* mixto como las probadas en v2.
- Estudio de desalineación entre métricas de ranking y resolución real: la evaluación v1 (64/64 en ranking entre candidatos frente a 0/64 exactas generadas de forma independiente) es un caso de uso docente para explicar por qué las métricas de selección no equivalen a capacidad de razonamiento.
- Investigación sobre aritmética composicional: las pruebas con desjunto de combinaciones permiten medir generalización composicional en dominios aritméticos acotados, algo relevante para diseñar currículos de datos sintéticos.
- Propuestas de *tool calls* controladas como generador de candidatos en un cinco de pruebas: el *harness* externo ShamVerse debe validar esquema, autorización y aprobación del usuario; el modelo nunca se propone como agente autónomo.
- Referencia para evaluar tokenizadores entrenados desde cero: el BPE específico del corpus permite aislar el impacto del vocabulario propio frente al de modelos preentrenados.

## Benchmarks y rendimiento

Axiom-P, evaluación final independiente (114 documentos técnicos no vistos, 99 grupos de origen, 371.702 objetivos):

| Metrica | Valor |
|---|---:|
| Perplejidad de test, configuración ancha | 70,35 |
| Perplejidad de test, configuración compacta | 91,81 |
| Perplejidad de test, base trigram | 217,24 |
| Mejora de NLL, ancha frente a compacta | 5,89 % (umbral pre-registrado 10 %) |
| Gates superados | 2/3 |

Piloto nativo v1 (5.822.976 parámetros):

| Benchmark retenido | Antes de SFT | Después de SFT | Línea base constante |
|---|---:|---:|---:|
| Validez de esquema de herramienta | 0/128 | 128/128 | válida por construcción |
| Herramienta y argumentos exactos | 0/128 | 128/128 | 26/128 |
| Aritmética procedural exacta | 0/128 | 7/128 | 0/128 |
| Subconjunto de test de GSM8K exacto | 0/128 | 4/128 | 0/128 |
| Perplejidad de validación WikiText | 4.317,54 (inicialización aleatoria) | 115,26 (preentrenamiento); 8.311,56 (tras SFT) | — |
| Perplejidad de test WikiText tras SFT | — | 9.753,34 | — |

Variante v2 (8.773.760 parámetros, run v385881298):

| Benchmark | Valor |
|---|---:|
| Perplejidad WikiText validación | 52,77 a 51,88 (ratio de retención 0,983) |
| Perplejidad WikiText test final | 45,58 |
| Tool calling en familia, exactas | 128/128 |
| Paráfrasis fuera de distribución | 19/128 (línea base constante: 26/128) |
| Esquema nuevo | 0/128 |
| Matemáticas procedurales | 3/128 |
| GSM8K | 4/128 |
| SVAMP | 18/300 |

Resultados históricos registrados:

| Evaluación | Resultado verificado |
|---|---:|
| v1 ranking final entre referencias coincidentes | 64/64 |
| v1 generación exacta independiente final | 0/64 |
| v1 generación exacta independiente en fase supervisada | 1/64 |
| v3 test nuevo, generación exacta independiente | 1/64 |
| v3 test nuevo, línea base constante en modo entrenamiento | 2/64 |
| v3 auditoría original de 64, generación exacta independiente | 2/64 |

No hay resultados publicados de MMLU, HumanEval ni otros benchmarks de propósito general. El propio autor advierte que v1 se mide en ranking, v3 solo en validez de formato (64/64), y que de estos números no se deduce capacidad de razonamiento ni de contexto largo.

## Requisitos de hardware

- El piloto nativo v1 se entrenó íntegramente en una Tesla T4 con un tiempo de ejecución de modelo de 75,62 segundos y cero actualizaciones omitidas (1.400 de pretrain y 1.200 de SFT).
- Con 2,8 M a 12 M parámetros, la inferencia cabe holgadamente en cualquier GPU de consumo actual; ni siquiera requiere una RTX 4090, una GTX 16xx o una RTX 3060 son suficientes con margen amplio.
- El checkpoint verificado del piloto ocupa 23.296.464 bytes (unos 23 MB), por lo que también cabe en CPU.
- VRAM estimada: no publicada; por las dimensiones del checkpoint, el orden de decenas de MB en fp32, pero la card no reporta este dato.
- Opciones de despliegue: no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; la inferencia se expone vía scripts PyTorch (`axiom.py`) y notebooks de Kaggle.
- Latencia y *throughput*: no disponibles. El tiempo de cómputo del modelo reportado (75,62 s) corresponde al entrenamiento completo, no a inferencia.
- No hay *endpoint* desplegado: los pesos residen en Kaggle en privado a la espera de revisión de redistribución y seguridad.

## Comparativa con modelos similares

No hay comparativas publicadas frente a modelos de terceros en el repositorio. Los únicos controles internos son la línea base trigram y la línea base constante dentro de los experimentos. Para orientar el posicionamiento, la tabla siguiente contrasta las configuraciones del propio repositorio.

| Modelo | Parámetros | Contexto | Perplejidad de test (WikiText, según experimento) | Licencia | Disponibilidad de pesos |
|---|---:|---|---|---|---|
| v3 | 2,49 M | no disponible | no disponible | no disponible | no disponible |
| Axiom-P ancha | 3,93 M | no disponible | 70,35 (documentos técnicos) | no disponible | no, privados |
| Piloto nativo v1 | 5,82 M | no disponible | 9.753,34 | no disponible | no, en Kaggle privado |
| v2 | 8,77 M | no disponible | 45,58 | no disponible | no, no publicados |
| Axiom-P compacta | 11,97 M | no disponible | 91,81 (documentos técnicos) | no disponible | no, privados |
| Configuración nativa | 124 M | no disponible | no disponible | no disponible | no disponible |

Cualquier comparación con modelos open source de distinto tamaño (GPT-2, Pythia, etc.) queda fuera del alcance de la información disponible.

## Limitaciones y advertencias

- La model card excluye expresamente cualquier afirmación de *tool-calling*, post-entrenamiento, seguridad o inferencia en producción: "no es un *model release*" y "no es seguro como agente abierto".
- Sesgos: no documentados. El corpus está formado por WikiText-2 (CC BY-SA 3.0 / GFDL, con obligaciones de atribución y *share-alike*), GSM8K (MIT) y datos sintéticos; no hay análisis de sesgos.
- Riesgo de alucinación: alto en cualquier uso fuera de las combinaciones de tareas controladas. Los propios resultados lo muestran: 19/128 en paráfrasis fuera de distribución y 0/128 en esquema nuevo en v2.
- Olvido catastrófico severo: la perplejidad WikiText empeora en dos órdenes de magnitud tras SFT (115,26 a 8.311,56) en el piloto v1.
- Capacidad aritmética y de GSM8K prácticamente nula (7/128 y 4/128); las líneas base constantes obtienen 0/128, por lo que la mejora existe pero no es utilizable.
- Desalineación entre métricas: 64/64 en ranking no es resolución; 64/64 en validez de formato no es corrección.
- Los pesos no están publicados de forma abierta: Axiom-P y el corpus fuente son privados, y el piloto v1 está en Kaggle privado pendiente de revisión de redistribución y seguridad. El repositorio en Hugging Face contiene principalmente artefactos de experimentos históricos.
- Licencia no disponible para el modelo, lo que impide cualquier uso comercial o redistribución. No hay idiomas declarados ni longitud de contexto documentada, de modo que no puede planificarse un despliegue con estas variables.
- Las llamadas a herramientas generadas son propuestas no confiables: requieren un *harness* externo (ShamVerse) que imponga esquema, autorización, aprobación del usuario y seguridad de la herramienta.
- Los datos de perplejidad no son directamente comparables entre experimentos si difieren el tokenizador, el corpus, el número de tokens vistos o el modo de evaluación; el propio autor distingue cada piloto como experimento independiente.
- Axiom-P no superó su umbral pre-registrado del 10 % de mejora en NLL (obtuvo 5,89 %), así que la hipótesis central no se confirma.
- Contexto largo, atribución o citación, seguimiento de instrucciones y multilingüismo no están documentados ni evaluados.
- Fechas y resultados corresponden a diciembre de 2026; futuras actualizaciones del repositorio podrían invalidar estas cifras.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vamskrish/shamverse-native-reasoning
- Resultados Axiom-P: AXIOM-P-RESULTS.md
- Informe técnico PDF: AXIOM-P-TECHNICAL-REPORT.pdf
- Fuente LaTeX del preprint para NeurIPS: AXIOM-P-TECHNICAL-REPORT.tex
- Esquema de arquitectura: AXIOM-P-ARCHITECTURE.svg
- Gráfica de resultados: AXIOM-P-RESULTS.svg
- Entrenamiento en Kaggle: https://www.kaggle.com/code/vams2krish/shamverse-axiom-p-native-technical-pretraining?scriptVersionId=386311162
- Evaluación independiente en Kaggle: https://www.kaggle.com/code/vams2krish/shamverse-axiom-p-independent-heldout-evaluation?scriptVersionId=386330231
- Agregado JSON de entrenamiento: AXIOM-P-PRETRAINING-AGGREGATE.json
- Agregado JSON de test: AXIOM-P-FINAL-EVAL.json
- Notebooks de entrenamiento: AXIOM-P-PRETRAINING-DISABLED.ipynb
- Notebooks de evaluación: AXIOM-P-EVALUATION-DISABLED.ipynb
- Resultados v2 ampliado: AXIOM-V2-EXPANDED-RESULTS.md
- Código v2: axiom_v2_expanded.py
- Notebook v2: ShamVerse_Axiom_V2_Expanded_Mixed_Replay.ipynb
- Protocolo v2: AXIOM-V2-EXPANDED-PROTOCOL.md
- Código del piloto nativo: axiom.py
- Notebook del piloto nativo: ShamVerse_Axiom_Native.ipynb
- Protocolo del experimento: EXPERIMENT-PROTOCOL.md
- Verificación de artefactos: verify_artifacts.py
- Resultados del piloto: AXIOM-PILOT-RESULTS.md
- JSON de benchmarks del piloto: AXIOM-PILOT-BENCHMARKS.json
- Kaggle v385873986: https://www.kaggle.com/code/vams2krish/shamverse-axiom-native/output?scriptVersionId=385873986
- Manuscrito: MANUSCRIPT.pdf
- Proyecto Overleaf: OVERLEAF.zip
