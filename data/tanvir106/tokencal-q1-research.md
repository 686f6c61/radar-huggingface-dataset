# Tanvir106/TokenCal-Q1-Research

## Resumen

TokenCal-Q1-Research es un repositorio de investigación publicado por el usuario Tanvir106 en Hugging Face, orientado a la reproducibilidad y extensión del estudio *Tokenization Fragmentation and Predictive Reliability in Low-Resource LLMs: A Bengali-Centric Cross-Lingual Study*. No se trata de un modelo base entrenado desde cero, sino de un conjunto de adaptadores LoRA (librería PEFT) y del código de entrenamiento asociado a una matriz experimental de 54 ejecuciones completas sobre tres backbones distintos: Qwen2.5-1.5B-Instruct, Gemma 3 4B IT y Phi-4-mini-instruct.

El problema que aborda es la relación entre la fragmentación de tokens en bengalí (frente a inglés) y la fiabilidad predictiva (calibración) de modelos de lenguaje en tareas de opción múltiple. Para ello define cuatro variantes de función de pérdida (M0 a M3) que incorporan progresivamente términos de calibración (Brier), divergencia entre distribuciones EN–BN (Jensen–Shannon) y ponderación por fertilidad de fragmentación, además de variantes Focal, RDrop, Const y Shuffle.

Es relevante ahora porque documenta de forma explícita un estado de validación parcial: el código pasó comprobaciones de sintaxis y tests matemáticos en CPU, pero el entrenamiento completo en CUDA, las descargas de datasets externos y las subidas a Hugging Face no se ejecutaron en el entorno del autor. El repositorio ocupa 263,6 GB e incluye checkpoints, métricas y predicciones, lo que lo convierte en material de auditoría más que en un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre tres backbones transformer: Qwen2.5-1.5B-Instruct, Gemma 3 4B IT y Phi-4-mini-instruct |
| Parametros totales | No disponible (depende del backbone; los backbones van de 1,5B a 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de cada backbone; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (se menciona QLoRA en las etiquetas, sin detallar bits o esquemas) |
| Idiomas soportados | Bengalí e inglés en el protocolo experimental; evaluación multilingüe adicional en gujarati, malabar y télugu vía MILU |
| Licencia | other |
| Formato de pesos | safetensors (adaptadores PEFT); checkpoints de entrenamiento en formato propio `trainer.pt` |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: entrena adaptadores LoRA sobre tres backbones instruct ya existentes, cada uno con su propio tokenizador y vocabulario. La innovación reside en la función de pérdida y en el protocolo de evaluación. La pérdida M0 es la entropía cruzada media EN/BN sobre el token de respuesta en vocabulario completo. M1 añade un término Brier normalizado de cuatro clases (dividido por 2). M2 incorpora la divergencia Jensen–Shannon EN–BN normalizada (dividida por ln 2). M3 pondera esa divergencia por la diferencia de fertilidad de contenido EN–BN, normalizada por percentiles 5 y 95 calculados solo sobre entrenamiento y recortada al rango 0–1.

Se incluyen variantes adicionales: `Const` (M2 más una pérdida JS de par no ponderada), `Shuffle` (M3 con pesos de entrenamiento barajados), `Focal` (focal loss con gamma=2 sobre el token de respuesta) y `RDrop` (KL bidireccional estocástico de doble pasada sobre las distribuciones de cuatro opciones, más la pérdida de tarea ordinaria). Además, Temperature Scaling se ajusta sobre las predicciones de validación de M0 por backbone y semilla, sin reentrenar el LLM. La matriz completa son 54 ejecuciones: 24 para Qwen2.5-1.5B (8 variantes × 3 semillas), 18 para Gemma 3 4B (6 variantes × 3 semillas) y 12 para Phi-4-mini (4 variantes × 3 semillas), con semillas 42, 123 y 456. Cada ejecución entrena tres épocas y selecciona checkpoint por Brier medio de validación.

El protocolo de datos usa BEnQA (3.553 pares de entrenamiento, 762 de validación, 762 de test retenido), B-REASO como evaluación out-of-distribution en bengalí (1.215 ejemplos etiquetados) y MILU solo como test multilingüe (BN 6.636, GU 4.825, ML 4.321, TE 7.304). Se prohíbe explícitamente ajustar sobre BEnQA test, B-REASO o MILU, y el runner falla si una etiqueta A/B/C/D se tokeniza en más de un token, para evitar reglas de scoring incorrectas. El sistema de reanudación guarda adaptador LoRA, optimizador, scheduler, escalador de gradiente, estados RNG de Python/NumPy/PyTorch/CUDA, época, cursor de batch y huella de configuración, con escrituras atómicas y verificación de integridad al reanudar.

## Capacidades

- Entrenamiento y evaluación de adaptadores LoRA para calibración en tareas de opción múltiple de cuatro clases.
- Comparación controlada de funciones de pérdida (M0–M3, Focal, RDrop, Const, Shuffle) sobre un mismo protocolo.
- Cálculo de métricas de calibración: Brier score de cuatro clases y divergencia Jensen–Shannon entre distribuciones EN y BN.
- Análisis de fragmentación de tokens por tokenizador, con normalización por percentiles de fertilidad de contenido.
- Ajuste post-hoc de temperatura (Temperature Scaling) sobre logits de validación.
- Evaluación cross-lingual con bengalí como idioma central y extensión a gujarati, malabar y télugu.
- Reanudación de entrenamiento tras fallo con checkpoints atómicos y verificación de integridad.
- Modo `preflight` que valida carga de modelo, forward/backward, guardado y recarga de optimizador/scheduler/RNG antes del entrenamiento completo.
- Modo `benchmark` para medir rendimiento de entrenamiento corto y VRAM pico.
- No se documentan capacidades de tool calling, agentes, visión ni audio: el artefacto es de investigación en calibración, no un asistente desplegable.

## Casos de uso

- Reproducción de resultados de calibración cross-lingual: un investigador puede lanzar la matriz de 54 ejecuciones con las semillas documentadas y comparar las ganancias relativas dentro de cada backbone, siguiendo la advertencia de no comparar cifras brutas entre backbones de distinto tamaño y vocabulario.
- Auditoría de fragmentación de tokenizadores: el runner recalcula las diferencias de fertilidad EN–BN específicas de cada tokenizador usando solo datos de entrenamiento, lo que permite estudiar cómo distintos vocabularios afectan a la fiabilidad predictiva en bengalí.
- Estudio de técnicas de calibración sin reentrenamiento: Temperature Scaling se ajusta sobre predicciones de validación de M0, útil para comparar el coste/beneficio de métodos post-hoc frente a pérdidas calibradas durante el entrenamiento.
- Evaluación out-of-distribution en bengalí: el conjunto B-REASO (1.215 ejemplos) permite medir la degradación de calibración fuera de la distribución de BEnQA, un escenario realista para modelos desplegados en dominios no vistos.
- Benchmarking multilingüe controlado: MILU como test exclusivo (BN, GU, ML, TE) sirve para analizar si las ganancias de calibración en bengalí generalizan a otras lenguas de bajos recursos sin contaminar el ajuste.
- Validación de infraestructura antes de coste computacional: el modo `preflight` ejecuta forward/backward, guarda checkpoint y verifica la recarga de estados RNG y optimizador, lo que evita lanzar entrenamientos largos sobre configuraciones de GPU incompatibles.
- Recuperación ante fallos en clústeres: la reanudación con `--resume-hub` y checkpoints atómicos permite retomar ejecuciones interrumpidas sin reiniciar las tres épocas completas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la matriz experimental y las métricas objetivo (Brier de validación, evaluación en BEnQA test, B-REASO y MILU), pero no incluye cifras de resultados; además advierte explícitamente que no deben reportarse resultados planificados como resultados completados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende del backbone elegido (1,5B a 4B parámetros) y del esquema de cuantización, que no se detalla.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que el entrenamiento CUDA completo no se ejecutó en su entorno y que debe verificarse compatibilidad con `preflight` en la GPU del usuario.
- Cabe en GPU de consumo: no confirmado; el repositorio menciona ejecución en Kaggle con runtime GPU, lo que sugiere GPUs de 16 GB o más, pero no se aporta una cifra verificada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el artefacto es un repositorio PEFT con código de entrenamiento propio, no un paquete de inferencia.
- Latencia y throughput: el modo `benchmark` está diseñado para medir rendimiento de entrenamiento corto y VRAM pico, pero no se publican cifras en la información disponible.
- Almacenamiento: el repositorio ocupa 263,6 GB, y la sincronización con Hugging Face de checkpoints, métricas y predicciones puede consumir cuota significativa.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable a un LLM base, sino un conjunto de adaptadores y código de investigación sobre tres backbones. Las alternativas metodológicas serían otras técnicas de calibración (label smoothing, temperature scaling estándar, focal loss) o estudios de fragmentación de tokenizadores, pero la información proporcionada no incluye comparaciones cuantitativas con ellos.

## Limitaciones y advertencias

- Estado de validación parcial: el código pasó comprobaciones de sintaxis y tests matemáticos en CPU, pero el entrenamiento CUDA completo, las descargas de datasets externos y las subidas a Hugging Face no se ejecutaron en el entorno del autor. No deben reportarse resultados planificados como completados.
- Backbones no idénticos: los tres modelos tienen distinto tamaño de parámetros y vocabulario de tokenizador; las comparaciones válidas son las ganancias relativas dentro de cada backbone, no cifras brutas sin ajustar.
- Riesgo de fuga de datos: se prohíbe ajustar sobre BEnQA test, B-REASO o MILU, y el runner exige metadatos de split bloqueados para evitar particiones nuevas silenciosas.
- Política de contexto estricta: ningún prompt se trunca aunque exceda la longitud; si un dataset completo no cabe, debe revisarse la política de contexto antes de entrenar, lo que puede bloquear ejecuciones con backbones de contexto corto.
- Regla de scoring frágil: si una etiqueta A/B/C/D se tokeniza en varios tokens, el runner falla en lugar de aplicar una regla de scoring incorrecta; esto puede impedir el uso con tokenizadores no validados.
- Seguridad de checkpoints: `trainer.pt` se carga con `torch.load(weights_only=False)` e incluye objetos pickle de Python; no deben cargarse checkpoints de fuentes no confiables.
- Licencia `other`: no se especifican términos de uso comercial; debe consultarse al autor antes de cualquier despliegue productivo.
- Idiomas: el soporte está centrado en bengalí e inglés, con evaluación adicional en gujarati, malabar y télugu; no hay garantías para otras lenguas.
- Sesgos y alucinación: no se documentan análisis de sesgos ni tasas de alucinación; al ser un artefacto de investigación en calibración, no debe asumirse fiabilidad factual en generación abierta.
- Acceso restringido: el repositorio se describe como privado y requiere la cuenta propietaria y habilitación separada para checkpoints Gemma y `ai4bharat/MILU`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tanvir106/TokenCal-Q1-Research
- Estudio de referencia: *Tokenization Fragmentation and Predictive Reliability in Low-Resource LLMs: A Bengali-Centric Cross-Lingual Study* (sin URL disponible en la información proporcionada)
- Dataset BEnQA: repositorio oficial en GitHub (URL concreta no disponible en la información proporcionada)
- Dataset MILU: `ai4bharat/MILU` en Hugging Face (acceso restringido)
- Notebook de ejecución: `TokenCal_Q1_Notebook.ipynb` (incluido en el repositorio, sin URL pública independiente)
