# TimeLordRaps/cellsim

## Resumen

CellSim es un simulador de red reguladora genica (GRN) "in-weights" para el modelo `google/cellgemma-e4b`, publicado por el usuario TimeLordRaps. En lugar de entrenar un modelo predictivo con gradientes, extrae un operador lineal de 383x383 directamente de los embeddings de tokens congelados de CellGemma y lo compila en un bloque transformer exacto que implementa una actualizacion contractiva (`psi <- u0 + A*psi`). El resultado es un artefacto ligero (pesos en SafeTensors, sin GPU necesaria) que predice el efecto de knockdowns geneticos sobre un panel de 383 genes.

La relevancia radica en que demuestra que parte de la senal biologica de un modelo fundacional de celulas puede destilarse a un operador lineal interpretable, verificado numericamente (error maximo 1.67e-7 frente a la especificacion NumPy) y con controles negativos explicitos. En validacion externa sobre 138 knockdowns CRISPRi en K562 (PIE Replogle) alcanza +0.6084 de correlacion, superando al baseline de CellGemma stock (+0.448 con la receta de 8192 tokens). El repositorio incluye el operador, el bloque compilado, el panel de genes y un paper tecnico companion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque transformer exacto (`ExactTransitionBlock`) derivado de un operador lineal contractivo de 383x383; base: `google/cellgemma-e4b` |
| Parametros totales | no disponible (el artefacto es un bloque de transicion derivado, no un LLM completo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el simulador opera sobre un panel fijo de 383 genes; el baseline CellGemma usa hasta 8192 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | SafeTensors (`cellsim_block.safetensors`), PyTorch state dict (`cellsim_block.pt`), NumPy (`cellsim_operator.npy`, float64) |

## Arquitectura y entrenamiento

CellSim no se entrena con descenso de gradiente. El operador A se construye a partir de los embeddings de tokens congelados de `google/cellgemma-e4b`: se seleccionan los 400 genes mas expresados en K562 (filtrados a 383 que tokenizan de forma atomica en el vocabulario de CellGemma), y para cada gen se toman sus k=8 vecinos mas cercanos por similitud coseno de embeddings. Los pesos son `w = cos(ej, ei) - b`, con `b` la mediana de similitudes por pares y solo pesos positivos. El operador final es `A = (1-d)I + gW` con decaimiento d=0.45 y ganancia g=0.05, reescalado para que el limite espectral 0.8 se cumpla exactamente (norma realizada 0.612).

El bloque compilado implementa una actualizacion contractiva con normalizacion, sesgo de activacion y suma residual algebraicamente cancelados. Se verifica contra su especificacion NumPy con un error absoluto maximo de 1.67e-7 en replays de 5 pasos (especificacion: error relativo < 1e-2). La compilacion es "fail-closed": un bloque no certificado no produce salida biologica. Para predecir un knockdown se aplica un shock `u0` (vector de unos con la coordenada objetivo a 0) y se calcula la diferencia de punto fijo tras 100 pasos compilados.

## Capacidades

- Prediccion de efectos de knockdown genetico sobre un panel de 383 genes (delta de expresion por punto fijo tras 100 pasos).
- Simulacion in-weights de una red reguladora genica derivada de embeddings de CellGemma, sin datos curados de regulones.
- Operador interpretable: la variante con signo PC1 (signo de arista tomado del primer componente principal de la nube de embeddings) generaliza entre lineas celulares (HepG2 +0.122, Jurkat +0.145, RPE1 +0.045 en correlacion Pearson excluyendo el objetivo).
- Recuperacion de familias geneticas conocidas: los vecinos superiores en embeddings recuperan familias al 39% frente a una tasa base del 6%.
- Inferencia en CPU con NumPy o PyTorch; no requiere GPU ni llamadas a API.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues (es un artefacto de simulacion, no un LLM de proposito general).

## Casos de uso

- **Screening virtual de knockdowns CRISPRi**: dado un gen objetivo del panel, aplicar el shock y leer el delta predicho en 100 pasos para priorizar experimentos reales antes de ejecutar la libreria completa, aprovechando que la inferencia corre en CPU en milisegundos.
- **Analisis de transferencia entre lineas celulares**: usar la variante PC1-signed para estimar efectos en HepG2, Jurkat o RPE1 sin reentrenar, con correlaciones positivas en las tres lineas (0.045-0.145 excluyendo el objetivo).
- **Interpretabilidad de modelos fundacionales de celulas**: inspeccionar el operador A y sus vecinos k=8 para estudiar que estructura biologica capturan los embeddings de `cellgemma-e4b` sin entrenar un modelo nuevo.
- **Control de sesgo de seleccion en pipelines de evaluacion**: el autor documenta un chequeo K562-blind que reordena 74 variantes del operador usando solo HepG2+Jurkat+RPE1; puede replicarse como test de robustez en evaluaciones de GRN.
- **Baseline rapido para nuevos predictores de perturbacion**: el operador lineal sirve como referencia ligera (+0.6084 en validacion externa) contra la que comparar modelos mas complejos.
- **Hibrido con decodificadores restringidos**: el paper companion documenta un hibrido CellSim-residual sobre un decodificador restringido que mejora a +0.620 en la mitad de evaluacion held-out (alpha=0.179, IC bootstrap 95% [+0.017, +0.024]).
- **Reproducibilidad de resultados**: el repositorio incluye `config.json` con hiperparametros, norma espectral, error de trace gate y numeros de validacion, permitiendo replicar cada cifra en CPU.

## Benchmarks y rendimiento

| Evaluacion | CellSim | Baseline |
|---|---|---|
| Validacion externa (138 knockdowns, 383 genes) | +0.6084 | no disponible |
| Held-out (hiperparametros ajustados en mitad disjunta, 69 knockdowns) | +0.599 | mean-shift +0.239 |
| Head-to-head mismo split (138 knockdowns, 354 genes) | +0.578 | CellGemma stock +0.352 (512 tokens), +0.448 (8192 tokens), mean-shift +0.254 |
| Decodificador restringido Pillar I a 8192 tokens | +0.600 (DEG50-excl +0.549, signo 0.833, RMSE 0.181) | no disponible |
| Hibrido CellSim-residual sobre Pillar I (held-out) | +0.620 | no disponible |

Controles negativos (excluyendo el gen objetivo, K562, 138 knockdowns):

| Operador | Embeddings reales | Gaussiano aleatorio | Etiquetas barajadas |
|---|---|---|---|
| Unsigned, denso | +0.091 | -0.001 | -0.028 |
| PC1-signed, denso | +0.167 | -0.004 | -0.001 |

Generalizacion (Pearson medio excluyendo objetivo, PC1-signed):

| Panel | K562 | HepG2 | Jurkat | RPE1 | Norman CRISPRa (n) |
|---|---|---|---|---|---|
| atomic383 (enviado) | +0.167 | +0.122 | +0.145 | +0.045 | no evaluado |
| pooled400 | +0.146 | +0.093 | +0.101 | +0.029 | no evaluado |
| union428 | +0.142 | +0.093 | +0.088 | +0.032 | -0.043 (9) |
| pooled2000 | +0.024 | +0.014 | +0.013 | +0.005 | +0.022 (9) |

## Requisitos de hardware

- VRAM estimada: practicamente nula; el operador es una matriz float64 de 383x383 y el bloque compilado corresponde a un unico bloque de transicion. Inferencia en CPU con NumPy o PyTorch.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en cualquier consumer GPU y en CPU sin GPU dedicada.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; se usa via el paquete `cellgemma_plus` (repositorio companion) con `ExactTransitionBlock`, `ReferenceCell` y `replay_block`.
- Latencia y throughput: no disponibles en la informacion proporcionada; la inferencia es de 100 pasos de un bloque de transicion sobre vectores de 383 dimensiones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (K562 externa) | Licencia |
|---|---|---|---|---|---|
| CellSim | Operador lineal compilado (derivado de CellGemma) | Bloque de transicion (no disponible) | Panel fijo de 383 genes | +0.6084 | Apache-2.0 |
| CellGemma stock (e4b) | LLM biologico fundacional | no disponible | 8192 tokens (receta de card) | +0.448 | no disponible en la info |
| Decodificador restringido Pillar I | Decodificador constraint (repo companion) | no disponible | 8192 tokens | +0.600 | no disponible en la info |
| Mean-shift | Baseline trivial | 0 | no aplica | +0.239-0.254 | no aplica |

## Limitaciones y advertencias

- El panel esta restringido a 383 genes expresados en K562; ampliarlo a 2000 genes diluye la senal (Pearson +0.024 en K562).
- La correlacion de perfil completo esta dominada por la coordenada del gen objetivo (un operador solo diagonal sin aristas puntua +0.607); las cifras honestas excluyen el objetivo y son sensiblemente menores (+0.167 PC1-signed en K562).
- La variante unsigned es casi nula o negativa fuera de K562 (-0.051 en HepG2, -0.143 en RPE1); solo la PC1-signed transfiere entre lineas.
- En Norman CRISPRa el operador puntua negativo en union428 (-0.043 con n=9) y apenas positivo en pooled2000 (+0.022); la sobreexpresion no esta bien cubierta.
- Riesgo de sesgo de seleccion mitigado pero no eliminado: el chequeo K562-blind reordena 74 variantes y coloca la configuracion enviada en 1/74, pero el panel y los hiperparametros se derivaron originalmente con datos de K562.
- No es un LLM: no genera texto, no soporta tool calling ni agentes; usarlo fuera de simulacion de perturbaciones carece de sentido.
- La compilacion es fail-closed: si el bloque no se certifica numericamente, no produce salida biologica; esto puede bloquear flujos si se modifica el operador.
- Restricciones de licencia: Apache-2.0 en el artefacto, pero el modelo base `google/cellgemma-e4b` puede tener condiciones propias que deben verificarse antes de uso comercial.
- El repositorio ocupa 0.0 GB y tiene 47 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/TimeLordRaps/cellsim
- Repositorio GitHub companion (motor de inferencia + paper): https://github.com/TimeLordRaps/cellgemma-plus
- Modelo base: https://huggingface.co/google/cellgemma-e4b
