# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.2000.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre tareas de agente en el entorno ALFWorld (TextWorld, tareas domesticas). Lo publica el usuario `patrickamadeus` como parte de su proyecto `imagined-experience`, un estudio sobre modelos del mundo (world models) e imitacion en agentes de lenguaje. El modelo esta pensado para actuar como politica de agente que genera acciones a partir de observaciones textuales del entorno.

El entrenamiento consta de dos etapas: una primera de modelado del mundo (world model) sobre 59.495 filas de transiciones `(estado, accion) -> siguiente observacion`, y una segunda de imitacion de experto (IL) sobre 21.335 filas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`). Los pesos publicados son una instantanea del paso 2.000 de un calendario de 5.234 pasos en la segunda etapa, es decir, un checkpoint intermedio y no el modelo final.

Su relevancia es acotada: se trata de un artefacto de investigacion reproducible (incluye hashes de dataset, configuracion y commit en `resume/`) con 33 descargas y 0 likes, orientado a experimentos de agentes sobre ALFWorld, no a uso general. La model card reporta un 78,1 % de exito en 128 episodios del split `seen` de ALFWorld con temperatura 0,4 y 50 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, ajuste fino completo) |
| Parametros totales | 3.606.752.256 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (max length); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (heredados del modelo base, no documentados en la ficha) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (tamano del repo: 7,2 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.606.752.256 parametros. El entrenamiento se realizo con LlamaFactory en modo SFT, con learning rate 1e-5, calendario coseno con un 3 % de warmup por etapa, precision bf16, AdamW de 8 bits con paginacion, longitud maxima de 4.096 tokens y semilla 0.

El pipeline tiene dos etapas secuenciales. La primera (`WM.3719.3719`) entrena un modelo del mundo sobre 59.495 filas que mapean `(estado, accion)` a la siguiente observacion: transiciones de experto con la observacion real siguiente, mas alternativas propuestas por Llama-3.2-3B-Instruct con el resultado devuelto por el entorno real. Se completa una epoca (3.719 pasos de 3.719) partiendo del modelo base. La segunda (`IL.2000.5234`) entrena imitacion de experto sobre 21.335 filas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`), con un calendario de 5.234 pasos (1,50 epocas); los pesos publicados corresponden al paso 2.000, por lo que la etapa no esta terminada. El batch efectivo es de 16 filas por paso en ambas etapas. No se documenta uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en el dominio de tareas domesticas de ALFWorld (TextWorld): interpretar observaciones textuales y emitir la siguiente accion del agente.
- Razonamiento de corto horizonte sobre estado del entorno, inventario y objetivos parciales, dentro de episodios de hasta 50 pasos.
- Modelado del mundo: la primera etapa entrena la prediccion de la siguiente observacion a partir de estado y accion, capacidad que puede usarse para planificacion por simulacion.
- Imitacion de politicas expertas en el dominio ALFWorld.
- Capacidades heredadas del modelo base (generacion de texto general, codigo, matematicas, tool calling) no estan verificadas tras el ajuste fino y no se documentan en la ficha.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible; la ficha no menciona etiquetas think.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Evaluacion de agentes en ALFWorld: el modelo sirve como politica de referencia para reproducir el 78,1 % de exito reportado en 128 episodios del split `seen` con temperatura 0,4 y 50 pasos, y comparar variantes de entrenamiento (world model frente a imitacion pura).
- Investigacion en world models para agentes: la etapa `WM` permite estudiar si entrenar primero la prediccion de la siguiente observacion mejora la politica resultante, comparando con el brazo de imitacion directa del mismo proyecto.
- Planificacion por simulacion en entornos textuales: usar el modelo para predecir la siguiente observacion dada una accion candidata y puntuar trayectorias antes de ejecutarlas en el entorno real.
- Generacion de datos sinteticos de transiciones: el modelo puede proponer acciones alternativas cuyas consecuencias se validan contra el entorno, alimentando iteraciones posteriores del conjunto de entrenamiento.
- Reproducibilidad de experimentos: el repositorio incluye `resume/` con configuracion exacta, hashes de dataset y commit, lo que permite reentrenar o continuar el calendario desde el paso 2.000 hasta 5.234.
- Analisis de checkpoints intermedios: al ser una instantanea a mitad de la segunda etapa, es util para estudiar curvas de aprendizaje y decidir si merece la pena completar el entrenamiento.
- Docencia y prototipado de agentes LLM: con 3,6 GB de parametros en bf16 cabe en una GPU de consumo, lo que facilita experimentos de agentes en entornos TextWorld sin infraestructura grande.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (split `seen`) | Tasa de exito | 78,1 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, checkpoint paso 2.000 de 5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco se ofrecen comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,2-8 GB en bf16/fp16 (3.606.752.256 parametros mas cache KV para 4.096 tokens); en cuantizacion de 8 bits, en torno a 4 GB; en 4 bits, en torno a 2,5-3 GB. Son estimaciones a partir del tamano de parametros, no datos publicados.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para bf16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); A100, H100 o L40S para lotes grandes y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores en bf16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors. La model card no documenta ninguna configuracion de despliegue concreta.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.2000.5234`) | 3,61 B | 4.096 tokens de entrenamiento | 78,1 % exito en `seen` (128 episodios) | llama3.2 | Hugging Face, 33 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3,61 B | no disponible en la informacion | no disponible | llama3.2 | Hugging Face, oficial |
| Otros checkpoints ALFWorld del mismo autor (`imagined-experience`) | 3,61 B | 4.096 tokens de entrenamiento | no disponible | llama3.2 | Hugging Face |
| Agentes ALFWorld basados en modelos mayores (p. ej. Llama-3.1-70B o GPT-4 en la literatura) | 70 B o superior | no disponible | no disponible en la informacion | variable | variable |

La comparativa se limita a lo que la informacion disponible permite: no hay datos de rendimiento de los modelos alternativos en la ficha, por lo que no se puede establecer una comparacion cuantitativa con ellos.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 2.000 de un calendario de 5.234 en la segunda etapa; el modelo no ha completado el entrenamiento y su rendimiento final puede diferir.
- Dominio muy restringido: el ajuste fino se ha hecho exclusivamente sobre ALFWorld (tareas domesticas de TextWorld); el rendimiento fuera de ese dominio no esta documentado y previsiblemente se degrada respecto al modelo base.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar acciones u observaciones inexistentes en el entorno; en tareas de agente esto se traduce en acciones invalidas o bucles.
- Evaluacion limitada: el 78,1 % de exito se mide sobre 128 episodios del split `seen`, con una unica configuracion de temperatura (0,4) y 50 pasos; no hay evaluacion en `unseen` ni intervalos de confianza publicados.
- Idiomas: no se documentan; el conjunto de entrenamiento es en ingles (ALFWorld/TextWorld).
- Licencia: se hereda la Llama 3.2 Community License, con sus restricciones de uso comercial y de redistribucion (incluida la clausula de usuarios mensuales activos y la atribucion "Built with Llama").
- Estado del repositorio: 0 likes y 33 descargas, sin pipeline declarado ni documentacion de cuantizaciones; no hay garantia de mantenimiento.
- Reproducibilidad dependiente del codigo externo: la configuracion exacta vive en `resume/` y en el repositorio `github.com/patrickamadeus/imagined-experience`, no en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.2000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de imitacion de experto citado: `osunlp/early-experience` (`alfworld/expert_sft.jsonl`), referenciado en la model card sin URL directa en la informacion proporcionada.
- Documentos internos citados en la model card: `report/DESIGN.md`, `report/DECISIONS.md` (D-107, D-108) y `HF_UPLOAD.md`, dentro del repositorio del proyecto.
