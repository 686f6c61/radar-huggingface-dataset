# speediedan/looped-lens-20261211-klanc

## Resumen

`speediedan/looped-lens-20261211-klanc` es un artefacto de investigación publicado en Hugging Face que no es un modelo de lenguaje generativo al uso, sino una "lente" de interpretabilidad ajustada (block-path lens) para el reto Looped Lens de interpretune. Concretamente implementa una ruta FiLM sobre los mapas congelados `ident_U` de un modelo con bloques repetidos (looped transformer), de modo que permite proyectar el estado oculto de cada visita al bloque hacia el espacio de vocabulario mediante `lm_head(norm(A_v h + b_v + U (g_v * (D x_v + d) + c_v)))`, donde `x_v` concatena las representaciones RMS-normalizadas del estado y de los bloques ya completados en esa visita.

El objetivo es analizar la dinámica interna de modelos con bucles de cómputo (visitas repetidas a los mismos bloques) y evaluar hasta qué punto la lectura del estado en cada visita reproduce la distribución de salida del modelo base. Se entrenó sobre 88.552 filas de preguntas de texto (84.122 de entrenamiento y 4.430 de validación) procedentes de 31 familias de tareas, con 4 épocas y semilla 139, minimizando NLL frente a la etiqueta oro más 4 veces la KL respecto a la lectura de `ident_U`.

Su relevancia es acotada pero específica: sirve como herramienta de diagnóstico para investigadores que estudian mecanismos internos de transformers con pesos compartidos entre capas, no como un modelo para desplegar en producción. El repositorio ocupa 0,6 GB y contiene tensores `A`/`b` en bf16 y tensores FiLM en fp32 para las 48 visitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de interpretabilidad (block-path lens) sobre un transformer con bloques repetidos; ruta FiLM sobre mapas `ident_U` congelados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 para `A`/`b` y fp32 para los tensores FiLM) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | tensores PyTorch (`resid_k4_e4.pt` como estado de origen); bf16 y fp32 en el paquete |

## Arquitectura y entrenamiento

La lente combina dos componentes. Por un lado, `A_v` y `b_v` son los mapas `ident_U` congelados procedentes del trabajo looped-lens-dynamics#137, que actúan como transformación lineal afín por visita sobre el estado oculto `h`. Por otro, una ruta FiLM condicionada por la visita `v` calcula `U (g_v * (D x_v + d) + c_v)`, donde `x_v = [rmsn(h); rmsn(s_1); ...; rmsn(s_4)]` concatena la representación normalizada del estado actual con las de los cuatro bloques completados en esa visita. La salida se normaliza y se pasa por `lm_head` para obtener una distribución sobre el vocabulario completo en cada par (fila, visita).

El entrenamiento parte del estado de la época 4 del ajuste #162 (`resid_k4_e4.pt`) y optimiza NLL frente a la etiqueta oro más 4 veces la divergencia KL entre la lectura de `ident_U` del mismo estado y la lectura de la lente, sobre el vocabulario completo en cada (fila, visita). Los datos son las 88.552 filas de #137 (84.122 de entrenamiento, 4.430 de hold-out) extraídas del almacén de estados de #125/#137, con semilla 139 y 4 épocas. La decisión registrada es CANDIDATE bajo P2-R3 con `pair_v2` en #162 (proxy fresco 0,2932 en la lista de visitas [47]). El paquete se generó el 2026-12-11 para perfilado por visita en NDIF (#171, P2-Q66e), incluyendo las 48 visitas.

Las fuentes de las filas de texto (31 familias) incluyen generadores propios (38.206 filas, CC0 1.0, con 3.769 filas de "palabra en mente" basadas en GSM8K), TwoHopFact (9.388, CC BY 4.0), relaciones LRE (8.648, MIT), Calc-MathQA sobre MathQA (4.063, Apache 2.0), GSM8K (3.831, MIT), listas de errores ortográficos de Wikipedia en frases de WikiText-103 (4.074, CC BY-SA), NorthEuraLex (3.588, CC BY 4.0), Concepticon (3.303, CC BY 4.0), MuSiQue (2.224, CC BY 4.0), MQuAKE (1.892, MIT), Hopping Too Late (1.465, MIT), TriviaQA (2.121, Apache 2.0), Natural Questions open (2.027, CC BY-SA 3.0), ProPara (1.574, Apache 2.0) y etiquetas de Wikidata (622, CC0 1.0). No se usó ninguna pregunta del reto para entrenar.

## Capacidades

- Proyección del estado oculto de un transformer con bloques repetidos al espacio de vocabulario en cada visita al bloque, mediante `lm_head` sobre la representación transformada.
- Lectura condicionada por visita: la ruta FiLM permite que la lente se adapte a cada una de las 48 visitas del modelo base.
- Evaluación de fidelidad de la lectura: la pérdida incluye un término KL frente a la lectura de `ident_U`, de modo que la lente aproxima la distribución de referencia del modelo.
- Perfilado por visita en infraestructura NDIF (según la model card, empaquetado para P2-Q66e).
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni agentes, y no tiene capacidades multilingües declaradas.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Análisis de mecanismos en transformers con pesos compartidos: la lente permite inspeccionar cómo evoluciona la distribución de salida a lo largo de las 48 visitas a los bloques, lo que ayuda a identificar en qué visita se forma la respuesta correcta.
- Diagnóstico de fidelidad de interpretaciones: al comparar la lectura de la lente con la de `ident_U` mediante la KL incluida en el entrenamiento, se puede medir cuánto se desvía la lectura FiLM de la referencia en cada visita.
- Investigación sobre cómputo iterado: útil para estudiar si el modelo base "reutiliza" información entre visitas o si cada visita aporta señal nueva, gracias a que `x_v` incluye las representaciones de los cuatro bloques previos.
- Evaluación de familias de tareas: las 31 familias del conjunto (aritmética, comparaciones, pasos de calendario, seguimiento, listas, relaciones LRE, TwoHopFact, GSM8K, MuSiQue, etc.) permiten analizar en qué tipos de pregunta la lente lee mejor la respuesta.
- Perfilado remoto en NDIF: el paquete está preparado para ejecutarse en la infraestructura NDIF y obtener perfiles por visita sin cargar el modelo base localmente.
- Reproducción de experimentos de interpretabilidad: con semilla 139 y los ficheros de estado de #125/#137, otros grupos pueden replicar el ajuste y comparar el proxy `pair_v2` (0,2932 en la visita [47]).
- Estudio de la ruta FiLM: los tensores `D`, `d`, `g_v`, `c_v` y `U` permiten analizar qué dimensiones del estado y de los bloques previos pesan más en la lectura de cada visita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una métrica interna del reto: un proxy fresco `pair_v2` de 0,2932 en la lista de visitas [47], bajo la decisión CANDIDATE de P2-R3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,6 GB, por lo que el artefacto de la lente cabe holgadamente en cualquier GPU consumer, pero la inferencia requiere además cargar el modelo base con bloques repetidos (no incluido en este repositorio).
- GPU recomendadas: no disponible; para el perfilado en NDIF se ejecuta en la infraestructura del servicio.
- Cabe en GPU consumer: sí para los tensores de la lente (0,6 GB); el modelo base asociado no se especifica.
- Opciones de despliegue: no disponible; el paquete está pensado para el runner del reto y para perfilado en NDIF, no para servidores de inferencia estándar como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (lentes de interpretabilidad para transformers con bloques repetidos) con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje desplegable: es una lente de interpretabilidad ligada a un modelo base concreto y a un almacén de estados específico (#125/#137), por lo que no funciona de forma autónoma.
- La licencia no está declarada en el repositorio, lo que impide determinar si el uso comercial es posible; las fuentes de datos tienen licencias diversas (CC0, MIT, Apache 2.0, CC BY 4.0, CC BY-SA 3.0/4.0) que deben respetarse por separado.
- El rendimiento se ha medido con un proxy interno del reto (`pair_v2` = 0,2932), no con benchmarks públicos; no hay evidencia de generalización fuera de las 31 familias de tareas del conjunto.
- Las etiquetas de las filas de trivia de dominio abierto son la primera palabra de respuesta del propio modelo, lo que introduce un sesgo de autoetiquetado en esa porción del conjunto.
- La lente depende de las 48 visitas y de la arquitectura exacta del modelo base; cambiar el número de visitas o la configuración de bloques invalida el ajuste.
- No hay información sobre sesgos, alucinación o cobertura lingüística del modelo base, ya que la model card no los documenta.
- El artefacto se empaquetó en diciembre de 2026 para un experimento concreto (P2-Q66e); su vigencia y compatibilidad con versiones posteriores del runner del reto no están garantizadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/speediedan/looped-lens-20261211-klanc
- Reto Looped Lens (referencia en la model card): interpretune/looped-lens-dynamics, issues #125, #137, #162, #171
- TwoHopFact (Yang, Gribovskaya, Kassner, Geva y Riedel, ACL 2024): arXiv:2402.16837
- GSM8K (Cobbe et al.): arXiv:2110.14168
- Hopping Too Late (Biran et al., EMNLP 2024): arXiv:2406.12775
