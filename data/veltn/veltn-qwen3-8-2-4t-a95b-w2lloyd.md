# Veltn/VELTN-Qwen3.8-2.4T-A95B-W2Lloyd

## Resumen

VELTN-Qwen3.8-2.4T-A95B-W2Lloyd es una cuantizacion derivada del modelo Qwen/Qwen3.8-2.4T-A95B-FP8, publicada por el usuario Veltn. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) de escala masiva: 2,4 billones de parametros totales con 95.000 millones activos por token. El objetivo declarado es reducir drasticamente el espacio de almacenamiento del modelo original, pasando de unos 2,4 TB en FP8 a 149,90 GB medidos, mediante un motor de cuantizacion propietario denominado VELTN W2-Lloyd ULTRA.

La relevancia de esta ficha radica en que ejemplifica una tendencia creciente en el ecosistema open source: la publicacion de derivados cuantizados agresivamente de modelos frontera, con el fin de hacer viable su despliegue en infraestructuras mas modestas. No obstante, el modelo presenta particularidades importantes: el motor de cuantizacion y el runtime de inferencia (VELTN-BioMind) son propietarios y no estan publicados, el repositorio distribuye pesos en formato `.npz` con un cargador minimo (`veltn_loader.py`), y la licencia heredada del modelo base (Qwen3.8-Max License) impone restricciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso de ultra-escala (Ultra-Scale Sparse MoE), familia Qwen3.5 MoE text |
| Parametros totales | 2,4 billones (2.4T) |
| Parametros activos | 95.000 millones (95B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | VELTN W2-Lloyd ULTRA (precision mixta adaptativa propietaria, sin calibracion) |
| Idiomas soportados | Ingles (en), chino (zh), persa (fa) |
| Licencia | Other — Qwen3.8-Max License (heredada del modelo base) |
| Formato de pesos | `.npz` (41 shards) con manifiesto `veltn_manifest.json`; exportacion a `.safetensors` mediante el cargador incluido |
| Tamano del repositorio | 149,90 GB (139,61 GiB) medidos |
| Fidelidad de pesos declarada | 95,50 % (coseno 0,9550) |
| Modelo base | Qwen/Qwen3.8-2.4T-A95B-FP8 |
| Libreria | veltn |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base Qwen/Qwen3.8-2.4T-A95B-FP8, descrita en la model card como "Ultra-Scale Sparse MoE" con 2,4 billones de parametros totales y 95.000 millones activos. No se proporcionan detalles sobre el numero de expertos, la estrategia de enrutamiento, la longitud de contexto nativa ni la composicion del dataset de entrenamiento del modelo base. Tampoco se documenta si hubo fases de RLHF, DPO u otros metodos de alineacion.

La innovacion tecnica principal de esta publicacion es el motor de cuantizacion VELTN W2-Lloyd ULTRA, que el autor describe como una cuantizacion adaptativa de precision mixta sin dependencia de datasets de calibracion ("data-free"). Segun la model card, el motor aplica proteccion adaptativa de valores atipicos y sensibilidad por capa, recuperacion de error residual integrada y guardrails automaticos de calidad por tensor. El autor afirma una reduccion del 96,9 % frente a BF16 (4,8 TB), del 93,8 % frente a FP8 (2,4 TB) y del 88,1 % frente a cuantizacion estandar de 4 bits (1,26 TB). Estos datos provienen exclusivamente del autor y no han sido verificados de forma independiente en la informacion disponible.

## Capacidades

- Generacion de texto en ingles, chino y persa (los tres idiomas declarados en la model card).
- Razonamiento y capacidades de codigo y matematicas heredadas del modelo base Qwen3.8, aunque no se documentan evaluaciones especificas tras la cuantizacion.
- Capacidades de enrutamiento de expertos propias de la arquitectura MoE, con 95B de parametros activos por token.
- No se documenta soporte explicito de tool calling, function calling, modo agente, vision ni audio en la informacion disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think en la model card proporcionada.
- El cargador `veltn_loader.py` permite listar shards, reconstruir tensores a PyTorch FP16 y exportar a `.safetensors`.

## Casos de uso

- Investigacion academica sobre cuantizacion extrema de modelos MoE: el repositorio permite estudiar el impacto de una cuantizacion agresiva (reduccion del 96,9 % frente a BF16) sobre un modelo de 2,4T, siempre que se disponga de infraestructura para cargar los 149,90 GB de pesos.
- Evaluacion comparativa de fidelidad de pesos: el autor reporta una retencion de fidelidad coseno del 95,50 %, lo que permite a investigadores reproducir o contrastar metodologias de cuantizacion adaptativa frente a esquemas como AWQ, GPTQ o Q2_K.
- Experimentacion en entornos con memoria limitada: frente a los 2,4 TB del modelo FP8 original, los 149,90 GB permiten cargar el modelo en nodos con menos memoria agregada, aunque sigue requiriendo infraestructura de servidor.
- Generacion de texto multilingue en ingles, chino y persa: el modelo puede emplearse en tareas de generacion y resumen en estos tres idiomas, con la cautela de que no se han publicado evaluaciones especificas tras la cuantizacion.
- Base para destilacion o investigacion sobre modelos frontera: los shards exportables a `.safetensors` permiten integrar el modelo en pipelines de investigacion que necesiten pesos en formato estandar.
- Evaluacion de riesgos de cuantizacion en produccion: el modelo sirve como caso de estudio para medir degradacion de calidad en tareas de razonamiento cuando se reduce drasticamente la precision de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente metricas de compresion y fidelidad de pesos (coseno 0,9550, retencion del 95,50 %), pero no resultados de evaluaciones como MMLU, HumanEval, GSM8K u otras.

| Metrica | Valor | Fuente |
|---|---|---|
| Reduccion vs. BF16 | -96,9 % | Model card del autor |
| Reduccion vs. FP8 | -93,8 % | Model card del autor |
| Reduccion vs. INT4/MXFP4 | -88,1 % | Model card del autor |
| Factor de compresion vs. BF16 | 32,02x | Model card del autor |
| Fidelidad coseno de pesos | 0,9550 (95,50 %) | Model card del autor |
| Tamano medido | 149,90 GB (139,61 GiB) | Model card del autor |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los pesos ocupan 149,90 GB, por lo que la carga completa requiere al menos esa cantidad de memoria agregada, mas overhead de activaciones y estado del runtime.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano de los pesos, se necesitarian configuraciones multi-GPU de gama alta (por ejemplo, varios nodos con A100 o H100), aunque el autor no especifica requisitos.
- Compatibilidad con GPU de consumo: no viable para carga completa; los 149,90 GB de pesos exceden la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue: el runtime propietario VELTN-BioMind esta en "Private Preview / Coming Soon". El repositorio incluye un cargador minimo `veltn_loader.py` que reconstruye shards a PyTorch FP16 y exporta a `.safetensors`, lo que permitiria en teoria usar frameworks estandar una vez exportado, aunque no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VELTN-Qwen3.8-2.4T-A95B-W2Lloyd | 2,4T total / 95B activos | No disponible | Qwen3.8-Max License | Publico (149,90 GB) |
| Qwen/Qwen3.8-2.4T-A95B-FP8 (base) | 2,4T total / 95B activos | No disponible | Qwen3.8-Max License | Publico (~2,4 TB en FP8) |
| VELTN-K3-2.8T-W2Lloyd | 2,8T total / 104B activos | No disponible | No disponible | Publico (~754 GB) |
| VELTN-GLM-5.3-753B-W2Lloyd | 753B total / 40B activos | No disponible | No disponible | Publico (~215 GB) |
| VELTN-Qwen3.5-397B-A17B-W2Lloyd | 397B total / 17B activos | No disponible | No disponible | Publico (~122 GB) |

La comparativa se limita a los modelos de la propia familia VELTN y al modelo base, ya que no se dispone de datos de rendimiento ni de contexto para establecer comparaciones con alternativas de otros autores.

## Limitaciones y advertencias

- El motor de cuantizacion VELTN W2-Lloyd ULTRA y el runtime VELTN-BioMind son propietarios y no estan publicados; el repositorio solo incluye pesos `.npz`, un manifiesto y un cargador minimo.
- La licencia Qwen3.8-Max License (heredada del modelo base) debe revisarse en el archivo `LICENSE` antes de cualquier uso comercial; la model card no detalla las restricciones concretas.
- No se han publicado benchmarks de calidad tras la cuantizacion; la unica metrica de fidelidad es la similitud coseno de pesos (0,9550), que no garantiza el rendimiento en tareas reales.
- La cuantizacion agresiva (reduccion del 96,9 % frente a BF16) puede degradar capacidades de razonamiento, codigo y matematicas de forma no cuantificada.
- El modelo solo declara soporte para ingles, chino y persa; no se documenta comportamiento en castellano ni en otros idiomas.
- No se documenta la longitud de contexto nativa, lo que impide planificar casos de uso que dependan de ventanas largas.
- El repositorio tiene 59 descargas y 0 likes en el momento de la consulta, lo que sugiere una validacion comunitaria muy limitada.
- No se documenta soporte de tool calling, agentes, vision ni audio.
- Riesgo de alucinacion: no evaluado en la informacion disponible; debe asumirse el riesgo propio de un modelo de lenguaje de gran escala sin evaluaciones publicadas.
- La integridad de los shards se verifica contra `veltn_manifest.json`, pero no se documenta un proceso de auditoria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Veltn/VELTN-Qwen3.8-2.4T-A95B-W2Lloyd
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B-FP8
- VELTN-K3-2.8T-W2Lloyd: https://huggingface.co/Veltn/VELTN-K3-2.8T-W2Lloyd
- VELTN-GLM-5.3-753B-W2Lloyd: https://huggingface.co/Veltn/VELTN-GLM-5.3-753B-W2Lloyd
- VELTN-Qwen4-35B-A3B-W2Lloyd: https://huggingface.co/Veltn/VELTN-Qwen4-35B-A3B-W2Lloyd
- VELTN-Qwen3.5-397B-A17B-W2Lloyd: https://huggingface.co/Veltn/VELTN-Qwen3.5-397B-A17B-W2Lloyd
- VELTN-K3.1-Pro-2.8T-W2Lloyd: https://huggingface.co/Veltn/VELTN-K3.1-Pro-2.8T-W2Lloyd
