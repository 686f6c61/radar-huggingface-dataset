# the-matter-lab/nahual

## Resumen

Nahual es un modelo generativo de secuencias que combina lenguaje natural y estructuras 3D de moleculas y cristales en una unica arquitectura autoregresiva. Lo desarrolla the-matter-lab y se inicializa a partir de Qwen3-0.6B, ampliandolo hasta 1.58B parametros efectivos para manejar tanto tokens de texto como atomos con coordenadas tridimensionales. Resuelve el problema de tener que encadenar herramientas externas (generadores conformacionales, predictores de estructura cristalina, oraculos de propiedades) para tareas de quimica computacional: un solo modelo realiza doce tareas distintas de forma end-to-end.

La innovacion central es la "difusion de siguiente token" (next-token diffusion): un transformer causal predice el siguiente token discreto (palabra o numero atomico) y, cuando el token es un atomo, un segundo transformer causal genera su posicion 3D mediante difusion condicionada a la secuencia limpia previa, sin incrementar el tamano de contexto. Segun la model card, supera a modelos especialistas del estado del arte en prediccion de estructura cristalina (MP-20) y generacion de moleculas condicionada por propiedades (QM9).

El modelo se publica junto al paper de NeurIPS 2026 y libera checkpoints, datos de entrenamiento, muestras de evaluacion y codigo bajo licencia Apache 2.0. Es relevante ahora porque demuestra que un modelo de secuencia unico puede sustituir pipelines multimodales especializados en ciencia de materiales, manteniendo un tamano modesto (1.58B parametros) y entrenamiento sobre 90.1B tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con difusion de siguiente token (segundo transformer causal para posiciones atomicas) |
| Parametros totales | 1.58B (Nahual); 1.31B (variante DiffMLP) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en punto flotante, formato .pt) |
| Idiomas soportados | No disponible (el modelo maneja texto y numeros atomicos; la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, checkpoint con pesos, EMA, optimizador y scheduler); requiere tokenizer e inicializacion de Qwen3-0.6B |

## Arquitectura y entrenamiento

Nahual es un transformer decoder-only causal inicializado desde Qwen3-0.6B. Cada token empareja un word piece o un numero atomico con una posicion 3D. El transformer principal predice el siguiente token discreto; para tokens atomicos, un segundo transformer causal genera la coordenada mediante difusion condicionada a los tokens limpios anteriores (next-token diffusion). La variante DiffMLP sustituye ese segundo transformer por un MLP de difusion por token, manteniendo el resto del entrenamiento. El modelo se entreno end-to-end en doce tareas de quimica 3D: busqueda de estados de transicion, microsolvatacion, busqueda conformacional, adsorcion en superficies metalicas, prediccion de estructura cristalina, complejos metalicos, entre otras.

El entrenamiento consistio en 115.000 pasos sobre 32 GPUs con 24.480 tokens empaquetados por GPU y paso, totalizando 90.1B tokens. Se uso AdamW con tasa 4e-4, 5.000 pasos de warmup, tasa constante hasta el paso 110.000 y 5.000 pasos de decaimiento lineal, perdida solo sobre tokens de respuesta y EMA con decaimiento 0.999. La mezcla de datos esta definida en `configs/datamix.json` del repositorio de codigo. La inferencia y evaluacion usan los pesos EMA.

## Capacidades

- Generacion autoregresiva de texto y de estructuras 3D (moleculas y cristales) en una sola secuencia.
- Difusion de posiciones atomicas condicionada a la secuencia limpia previa, sin aumentar el contexto.
- Busqueda de estados de transicion (T1x).
- Prediccion de interacciones no covalentes (NCI Atlas).
- Manejo de complejos metalicos (LnQM).
- Microsolvatacion (QCG-10).
- Prediccion de estructura cristalina (MP-20).
- Busqueda conformacional (GEOM-DRUGS).
- Adsorcion en superficies metalicas y aleaciones (Alloy, FG, OCD, ODAC25).
- Prediccion de propiedades de MOFs (CoRE MOF: volumen de poro, area superficial) y bandgaps (QMOF).
- Generacion de moleculas condicionada por propiedades (QM9).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales: modo de difusion para atomos, prompts compuestos por segmentos de texto y XYZ.

## Casos de uso

- Prediccion de estructura cristalina: dado un prompt con la composicion quimica, el modelo difunde las posiciones atomicas y genera candidatos de estructura; adecuado porque supera el estado del arte en MatchRate@20 sobre MP-20 (79.9).
- Generacion de moleculas condicionada por propiedades: se especifican propiedades objetivo (alpha, gap HOMO-LUMO, momento dipolar) y el modelo genera moleculas con posiciones 3D; util para diseno de farmacos y materiales.
- Busqueda conformacional: generar conformeros de farmacos con cobertura alta (COV-R@0.75 A de 95.4 en GEOM-DRUGS), reduciendo la necesidad de muestreo exhaustivo.
- Busqueda de estados de transicion: predecir geometrias de estado de transicion con RMSD@1 mediano de 0.197, util en estudios de mecanismos de reaccion.
- Adsorcion en superficies metalicas: predecir geometrias de adsorcion sobre aleaciones y superficies, con adsRMSD@1 de 0.438 en aleaciones, para catalisis heterogenea.
- Caracterizacion de MOFs: estimar volumen de poro y area superficial a partir de la estructura, con MAE de 0.115 cm3/g y 470 m2/g respectivamente.
- Microsolvatacion: modelar el entorno de solvatacion de moleculas en disolucion con relajacion xTB cruda (EwT@10 de 50.6).
- Analisis de interacciones no covalentes: predecir complejos no covalentes con RMSD@10 mediano de 0.335.

## Benchmarks y rendimiento

Resultados sobre conjuntos de test completos (microsolvatacion: primeros 500 de 1.135 prompts), media ± error estandar sobre dos semillas.

| Tarea / metrica | Nahual | DiffMLP | Prompts de test |
|---|---|---|---|
| Estado de transicion (T1x) RMSD@1 mediano ↓ | 0.197 ± 0.013 | 0.247 ± 0.004 | 1073 |
| No covalente (NCI Atlas) RMSD@10 mediano ↓ | 0.335 ± 0.039 | 0.442 ± 0.009 | 149 |
| Complejos metalicos (LnQM) ConnectivityMatch@1 ↑ | 73.3 ± 1.1 | 73.5 ± 0.3 | 488 |
| Microsolvatacion (QCG-10) EwT@10 ↑ | 50.6 ± 0.2 | 43.0 ± 1.4 | 500 |
| Estructura cristalina (MP-20) MatchRate@20 ↑ | 79.9 ± 0.1 | 76.5 ± 0.3 | 9046 |
| Conformeros (GEOM-DRUGS) COV-R@0.75 A mediano ↑ | 95.4 ± 0.1 | 93.0 ± 0.3 | 932 |
| Aleaciones adsRMSD@1 mediano ↓ | 0.438 ± 0.055 | 0.810 ± 0.111 | 1126 |
| FG adsRMSD@1 mediano ↓ | 0.230 ± <0.001 | 0.255 ± 0.001 | 305 |
| OCD adsRMSD@1 mediano ↓ | 4.384 ± 0.114 | 4.308 ± 0.092 | 98 |
| ODAC25 adsRMSD@1 mediano ↓ | 4.15 ± 0.48 | 4.39 ± 0.01 | 270 |
| CoRE MOF volumen de poro MAE (cm3/g) ↓ | 0.115 ± 0.002 | 0.114 ± 0.003 | 1014 |
| CoRE MOF area superficial MAE (m2/g) ↓ | 470 ± 7 | 451 ± 6 | 1014 |
| QMOF bandgap MAE (eV) ↓ | 0.465 ± 0.003 | 0.668 ± 0.210 | 2037 |
| QM9 alpha MAE (Bohr3) ↓ | 0.523 ± 0.016 | 0.524 ± 0.013 | 13083 |
| QM9 delta-epsilon MAE (meV) ↓ | 165 ± 1 | 160 ± 4 | 13083 |
| QM9 epsilon HOMO MAE (meV) ↓ | 126 ± <1 | 123 ± 4 | 13083 |
| QM9 epsilon LUMO MAE (meV) ↓ | 136 ± 1 | 130 ± 1 | 13083 |
| QM9 mu MAE (D) ↓ | 0.459 ± 0.001 | 0.330 ± 0.111 | 13083 |
| QM9 C_v MAE (cal/mol·K) ↓ | 0.245 ± 0.014 | 0.216 ± 0.00 (truncado en la model card) | 13083 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1.58B parametros en punto flotante (25 GB por checkpoint), la inferencia requiere al menos ~3.2 GB en FP16 para los pesos puros, mas estado del optimizador si se reanuda entrenamiento; el checkpoint completo de 25 GB incluye pesos, EMA, optimizador y scheduler.
- GPUs recomendadas: no disponible en la informacion.
- Cabe en GPU consumer: probablemente si, dado el tamano de 1.58B parametros, pero la model card no lo confirma ni detalla cuantizaciones.
- Opciones de despliegue: el repositorio proporciona scripts propios de inferencia (`python -m nahual.infer`) y evaluacion (`python -m evals run`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La inferencia usa 50 pasos de difusion por defecto (`--steps 50`) y multiples muestras (`--samples 8`), lo que condiciona el coste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nahual | 1.58B | No disponible | Secuencia unica texto + 3D con difusion de siguiente token | Apache 2.0 | Hugging Face, pesos .pt |
| DiffMLP (ablacion del paper) | 1.31B | No disponible | Igual pero con MLP de difusion por token | Apache 2.0 | Incluido en el mismo repo |
| Qwen3-0.6B (modelo base) | 0.6B | No disponible | LLM decoder-only sin capacidades 3D | Apache 2.0 | Hugging Face |
| Modelos especialistas SOTA (MP-20, QM9) | No disponible | No disponible | Pipelines especificos por tarea | No disponible | No disponible |

No se dispone de datos comparativos con modelos especialistas concretos en la informacion proporcionada, salvo la afirmacion de la model card de que Nahual supera al estado del arte en MP-20 y QM9.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion.
- Riesgo de alucinacion: al ser un modelo generativo de estructuras, puede producir geometrias fisicamente implausibles; se recomienda validacion con metodos de quimica computacional (DFT, xTB) antes de uso en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte de idiomas no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B debe verificarse por separado.
- Caveats para produccion: el checkpoint completo pesa 25 GB e incluye estado del optimizador; para inferencia conviene extraer solo los pesos EMA. La inferencia con 50 pasos de difusion y multiples muestras puede ser costosa. El modelo se entreno para tareas de quimica 3D; su uso como LLM general no esta validado. La model card no documenta cuantizaciones ni integraciones con frameworks de despliegue estandar.

## Enlaces

- Hugging Face: https://huggingface.co/the-matter-lab/nahual
- Paper (arXiv): https://arxiv.org/abs/2611.19072
- Codigo: https://github.com/the-matter-lab/nahual
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
