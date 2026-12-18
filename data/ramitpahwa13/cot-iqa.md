# ramitpahwa13/COT-IQA

## Resumen

COT-IQA es un checkpoint experimental de evaluacion de calidad de imagen (IQA, por sus siglas en ingles) construido sobre el modelo multimodal Qwen3-VL-8B-Instruct. Lo desarrolla Ramit Pahwa y forma parte del trabajo "COT-IQA: Quality Registers Teach Multimodal LLMs to Reason About Image Distortions". El modelo anade un pequeno modulo de registros ("register module") sobre las caracteristicas de parches del codificador visual del modelo base, de forma que el sistema genera primero una justificacion breve sobre la calidad de la imagen y a continuacion una puntuacion de 1 a 5.

El problema que aborda es el de la evaluacion automatica de calidad de imagen sin referencia (no-reference IQA), un campo donde tradicionalmente se usan redes convolucionales especializadas con poca capacidad de explicacion. COT-IQA propone que un modelo de lenguaje multimodal razone explicitamente sobre las distorsiones antes de emitir la puntuacion, lo que aporta interpretabilidad y permite reutilizar el conocimiento visual del modelo base.

Es relevante porque demuestra que un ajuste relativamente ligero sobre un VLM de 8B parametros puede alcanzar correlaciones de rango (SRCC) competitivas en conjuntos de referencia como KonIQ-10k (0.953) y SPAQ (0.914), manteniendo un rendimiento razonable en cero disparo en otros nueve conjuntos. El repo ocupa 18,0 GB e incluye pesos completos en safetensors, un adaptador LoRA y los cabezales del modulo de registros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3-VL-8B-Instruct (transformer multimodal vision-language) con modulo de registros adicional sobre las caracteristicas de parches del codificador visual |
| Parametros totales | 8B (heredados del modelo base Qwen3-VL-8B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos en safetensors de 16 GB; no se documentan cuantizaciones GGUF o similares) |
| Idiomas soportados | no disponible |
| Licencia | MIT para los pesos y el codigo; el modelo base Qwen3-VL-8B-Instruct se distribuye bajo Apache-2.0 |
| Formato de pesos | safetensors (`base.safetensors`), adaptador LoRA en `adapter/policy/` y `heads.pt` para el modulo de registros y cabezales |

## Arquitectura y entrenamiento

COT-IQA parte de Qwen3-VL-8B-Instruct y le anade un modulo de registros que opera sobre las caracteristicas de parches del codificador visual. Segun la model card, el entrenamiento se realiza en dos fases: primero un ajuste supervisado (SFT) que produce `base.safetensors` con todos los pesos de Qwen3-VL-8B actualizados, y despues 1.500 pasos de GRPO (Group Relative Policy Optimization) que generan un adaptador LoRA en `adapter/policy/`. El modulo de registros, los cabezales y las banderas de entrenamiento se guardan en `heads.pt`.

El entrenamiento se realizo unicamente sobre el split de entrenamiento de KonIQ-10k; el resto de conjuntos se evalua en regimen de cero disparo. La model card indica que el articulo reporta la media de dos semillas (17 y 23), con diferencias de como maximo 0,02 en cualquier conjunto. El checkpoint publicado corresponde a la semilla 23. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas adicionales como DPO o RLHF mas alla del GRPO mencionado.

## Capacidades

- Evaluacion de calidad de imagen sin referencia: genera una justificacion breve sobre las distorsiones percibidas y a continuacion una puntuacion de 1 a 5.
- Razonamiento multimodal explicito: el modelo produce una cadena de razonamiento ("quality rationale") antes de la puntuacion, lo que facilita la interpretabilidad.
- Procesamiento imagen-texto a texto (pipeline `image-text-to-text`).
- Capacidades heredadas del modelo base Qwen3-VL-8B-Instruct (vision-lenguaje), aunque la model card no detalla cuales se preservan tras el ajuste.
- Soporte de tool calling, agentes, modo thinking, audio o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Control de calidad en pipelines de generacion de imagen: el modelo puede puntuar automaticamente las imagenes generadas por modelos de difusion y filtrar las que queden por debajo de un umbral de calidad, usando la justificacion para auditar por que se descartan.
- Moderacion y curacion de contenido en plataformas de fotografia: permite priorizar imagenes de baja calidad o con distorsiones visibles antes de la revision humana, con una puntuacion de 1 a 5 y una explicacion textual.
- Evaluacion de algoritmos de compresion o restauracion: al comparar la imagen original con la procesada, el modelo puede puntuar ambas y cuantificar la perdida de calidad percibida en el pipeline.
- Monitorizacion de calidad en camaras de vigilancia o sistemas de captura industrial: detecta degradaciones (desenfoque, ruido, artefactos) en tiempo casi real y genera informes textuales de las causas.
- Investigacion en IQA: sirve como linea base reproducible para comparar metodos de evaluacion de calidad de imagen, ya que el codigo y las instrucciones de evaluacion estan publicados en el repositorio de GitHub.
- Generacion de datos de entrenamiento para modelos de calidad: las justificaciones generadas pueden usarse como pseudoetiquetas explicativas para entrenar modelos mas pequenos o destilados.
- Seleccion de la mejor imagen en rafagas o variantes: en aplicaciones de fotografia computacional, el modelo puede puntuar varias candidatas y elegir la de mayor calidad con su correspondiente justificacion.

## Benchmarks y rendimiento

Resultados de SRCC (correlacion de rango de Spearman) con decodificacion greedy, segun la model card. Entrenado solo con el split de entrenamiento de KonIQ-10k; el resto de conjuntos son cero disparo.

| Conjunto | SRCC |
|---|---|
| KonIQ-10k | 0.953 |
| KADID-10k | 0.792 |
| PIPAL | 0.547 |
| CLIVE | 0.885 |
| LIVE | 0.856 |
| CSIQ | 0.843 |
| AGIQA-3K | 0.744 |
| SPAQ | 0.914 |
| ESPL-LIVE HDR | 0.804 |
| HRIQ 4K | 0.866 |

La model card indica que el articulo reporta la media de dos semillas (17 y 23) y que ambas difieren como maximo en 0,02 en cualquier conjunto. No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos de IQA ni metricas adicionales como PLCC o MAE.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en safetensors ocupan 16 GB, por lo que se necesita al menos ~18-20 GB de VRAM en precision completa (bf16/fp16) para cargar el modelo base mas el modulo de registros. No se documentan cuantizaciones que reduzcan este requisito.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o cualquier GPU con 24 GB o mas para inferencia en bf16. Una RTX 4090 (24 GB) deberia poder cargar el modelo, aunque no esta verificado en la informacion disponible.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3090/4090 (24 GB) en bf16; en GPUs de 16 GB no cabria sin cuantizacion, que no esta documentada.
- Opciones de despliegue: el repositorio de GitHub proporciona scripts (`recipes/3_eval.sh`) basados en el entorno `uv` del proyecto; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de evaluacion de calidad de imagen. Como referencia estructural, el modelo se apoya en Qwen3-VL-8B-Instruct (8B parametros, licencia Apache-2.0), pero no se dispone de datos de rendimiento de ese modelo base en tareas de IQA para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | SRCC KonIQ-10k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| COT-IQA (este modelo) | 8B | no disponible | 0.953 | MIT (pesos) / Apache-2.0 (base) | Hugging Face + GitHub |
| Alternativas de IQA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo se entrena unicamente con el split de entrenamiento de KonIQ-10k, por lo que su generalizacion a dominios muy distintos depende del cero disparo; el rendimiento cae notablemente en PIPAL (0.547) frente a KonIQ-10k (0.953).
- Riesgo de alucinacion en las justificaciones: al ser un modelo de lenguaje multimodal, la rationale generada puede no reflejar fielmente las distorsiones reales de la imagen.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto en la informacion disponible.
- La licencia MIT aplica a los pesos y al codigo de COT-IQA, pero el modelo base Qwen3-VL-8B-Instruct esta bajo Apache-2.0; es necesario cumplir ambas licencias en uso comercial.
- El checkpoint publicado corresponde a una unica semilla (23); aunque el articulo reporta variabilidad maxima de 0,02 entre semillas, no se distribuyen los pesos de la semilla 17.
- El repositorio ocupa 18,0 GB y requiere descargar por separado el modelo base Qwen3-VL-8B-Instruct, lo que incrementa el espacio en disco y la complejidad del despliegue.
- No se documentan cuantizaciones, por lo que el despliegue en hardware limitado no esta soportado de forma oficial.
- La fecha de creacion del repositorio (2026-12-03) y el bajo numero de descargas y likes indican que es un checkpoint reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ramitpahwa13/COT-IQA
- Repositorio de codigo: https://github.com/RamitPahwa/COT-IQA
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
