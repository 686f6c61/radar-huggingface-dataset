# visresearch/Llama-3.1-8B-Instruct-FPRT

## Resumen

Llama-3.1-8B-Instruct-FPRT es un ajuste fino del modelo meta-llama/Llama-3.1-8B-Instruct desarrollado por el grupo de investigacion visresearch (Yijun Zhu, Jianxin Wang y Chengchao Shen, de la School of Computer Science and Engineering de la Central South University). El modelo aplica la metodologia FPRT (Failure Profiling and Reachable Trajectory Selection), una tecnica de destilacion de razonamiento que selecciona trayectorias de solucion alcanzables por el estudiante a partir de las respuestas de un modelo profesor, en lugar de destilar directamente todas las salidas del profesor. El objetivo es mejorar el razonamiento matematico de un modelo de 8B parametros mediante SFT de parametros completos sobre datos filtrados.

El modelo se publica como pesos safetensors (16,1 GB en el repositorio) y va acompanado del dataset visresearch/FPRT_ll y del codigo en GitHub. La model card reporta resultados en cinco benchmarks de razonamiento matematico (GSM8K, MATH, SVAMP, ASDiv y MAWPS) frente a una variante equivalente sobre DeepSeek-Math-7B-Instruct. Es relevante para quienes investigan destilacion de razonamiento y quieren reproducir el pipeline o partir de un checkpoint de Llama 3.1 8B con matematicas reforzadas.

La arquitectura subyacente es la de Llama 3.1 8B Instruct (transformer decoder-only denso, licencia Llama 3.1 de Meta), con contexto nativo de 128K tokens. El autor no documenta en la model card la licencia propia del checkpoint ni los idiomas soportados de forma explicita, por lo que se heredan las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1 8B Instruct) |
| Parametros totales | 8B (aproximado; el campo safetensors del repo indica 266.240, valor no fiable) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | no disponible en la model card (formato nativo safetensors en bf16/fp16; compatible con cuantizacion posterior) |
| Idiomas soportados | no disponible (heredado de Llama 3.1: principalmente ingles y multilingue) |
| Licencia | no disponible en el repo; el modelo base es Llama 3.1 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.1-8B-Instruct, un transformer decoder-only denso con atencion por grupos (GQA) y contexto de 128K tokens. Sobre ese checkpoint se aplica un ajuste fino supervisado (SFT) de parametros completos con perdida solo sobre los tokens de respuesta (target-only loss), segun describe la model card. El pipeline FPRT consta de tres fases: muestreo del estudiante con vLLM, generacion del profesor via API, y seleccion de trayectorias alcanzables mediante un procedimiento de perfilado de fallos y BPR (probablemente Bradley-Terry / preference ranking, segun la nomenclatura de las variables de entorno). Los datos resultantes se formatean como pares instruction/response y se usan para el SFT.

La innovacion principal es la seleccion de trayectorias: en lugar de destilar todas las cadenas de razonamiento del profesor, FPRT perfila los fallos del estudiante y retiene solo aquellas trayectorias que el estudiante puede alcanzar, lo que reduce el ruido de destilacion. El conjunto de datos reportado es de 88,90K instancias ("88.90K setting"). No se detalla en la model card el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO posteriores. El entrenamiento se realizo con LLaMA-Factory y el muestreo con vLLM.

## Capacidades

- Generacion de texto y razonamiento general, heredados de Llama 3.1 8B Instruct.
- Razonamiento matematico reforzado: resolucion de problemas aritmeticos y algebraicos (GSM8K, MATH, SVAMP, ASDiv, MAWPS).
- Generacion de cadenas de razonamiento paso a paso (el entrenamiento se basa en trayectorias de solucion).
- Soporte de tool calling / function calling: heredado de Llama 3.1 Instruct (no verificado especificamente tras el ajuste).
- Capacidades de agente y razonamiento multi-paso: heredadas del modelo base, aunque el ajuste se centra en matematicas.
- Capacidades multilingues: las del modelo base; no documentadas de forma especifica para este checkpoint.
- Capacidad especial: no se documenta modo thinking explicito ni vision ni audio.

## Casos de uso

- Tutorizacion matematica automatizada: el modelo puede resolver problemas de aritmetica y algebra paso a paso, adecuado para sistemas de aprendizaje que necesitan explicaciones intermedias gracias al entrenamiento sobre trayectorias de razonamiento.
- Generacion de problemas resueltos para bancos de ejercicios: util para crear pares pregunta-solucion con razonamiento verificado en dominios de matematica de primaria y secundaria (GSM8K, SVAMP, ASDiv).
- Evaluacion de pipelines de destilacion: sirve como checkpoint de referencia para comparar tecnicas de seleccion de datos frente a SFT estandar sobre Llama 3.1 8B.
- Asistente de codigo con soporte matematico: combinando las capacidades de codigo de Llama 3.1 Instruct con el refuerzo matematico, util en entornos de analisis de datos y scripting.
- Procesamiento por lotes de problemas matematicos: al ser un modelo de 8B, puede desplegarse con vLLM para generar soluciones a gran escala en pipelines offline.
- Base para ajustes posteriores: punto de partida para fine-tuning especifico de dominio en educacion o evaluacion automatica, dado que ya incorpora razonamiento matematico destilado.
- Investigacion en destilacion de razonamiento: reproduccion del pipeline FPRT con el codigo publicado y el dataset FPRT_ll.

## Benchmarks y rendimiento

Resultados reportados en la model card (precision en %, media y desviacion estandar sobre tres semillas de SFT, configuracion 88,90K):

| Modelo | GSM8K | MATH | SVAMP | ASDiv | MAWPS | Media |
|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (FPRT) | 86,2 ± 0,4 | 46,2 ± 0,5 | 86,8 ± 0,2 | 86,1 ± 0,3 | 93,3 ± 0,4 | 79,7 ± 0,4 |
| DeepSeek-Math-7B-Instruct (FPRT) | 84,0 ± 0,2 | 48,9 ± 0,3 | 85,4 ± 0,2 | 89,8 ± 0,4 | 94,7 ± 0,3 | 80,6 ± 0,3 |

No se han publicado en la informacion disponible resultados de benchmarks de proposito general (MMLU, HumanEval, etc.) ni comparaciones con el checkpoint base sin FPRT.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en bf16/fp16 para los pesos (8B parametros); en cuantizacion de 8 bits unos 8-9 GB; en 4 bits unos 5-6 GB, mas el espacio para KV cache segun la longitud de contexto.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para servicio a alta concurrencia y contexto largo; L40S o A6000 para despliegue de una sola GPU.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contexto moderado, o en RTX 3090/4080 con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM (usado en el pipeline del autor), LLaMA-Factory para entrenamiento, ademas de llama.cpp, Ollama y TGI como opciones estandar para modelos Llama (no verificadas especificamente por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media en benchmarks matematicos (FPRT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-FPRT | 8B | 128K | 79,7 | no disponible (base: Llama 3.1) | Hugging Face |
| DeepSeek-Math-7B-Instruct-FPRT | 7B | no disponible | 80,6 | no disponible | Hugging Face |
| Llama-3.1-8B-Instruct (base) | 8B | 128K | no disponible en la model card | Llama 3.1 Community License | Hugging Face |

No se dispone de datos comparativos con otros modelos de razonamiento matematico (por ejemplo, Qwen2.5-Math o series Math de Meta) en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta centrado en razonamiento matematico; capacidades generales como codigo o agentes no se han reevaluado tras el FPRT y pueden degradarse respecto al modelo base.
- Riesgo de alucinacion en problemas fuera de la distribucion de entrenamiento (aritmetica y algebra escolar); las respuestas pueden parecer razonadas pero ser incorrectas.
- Licencia del checkpoint no declarada en el repositorio; el uso comercial queda sujeto a la Llama 3.1 Community License del modelo base, que impone restricciones (por ejemplo, umbral de 700 millones de usuarios mensuales y clausulas de uso aceptable).
- Idiomas no documentados para este checkpoint; el entrenamiento parece centrado en ingles, por lo que el rendimiento en castellano puede ser inferior.
- Sesgos conocidos: los del modelo base Llama 3.1, no evaluados especificamente tras el ajuste.
- El campo de parametros totales del repo safetensors (266.240) es inconsistente con un modelo de 8B; conviene verificar el checkpoint antes de desplegarlo.
- El modelo tiene muy pocas descargas (14) y ningun like en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- No se detalla la composicion del dataset de entrenamiento ni el numero de tokens, lo que dificulta evaluar la cobertura y posibles sesgos de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/visresearch/Llama-3.1-8B-Instruct-FPRT
- Dataset de entrenamiento: https://huggingface.co/datasets/visresearch/FPRT_ll
- Modelo hermano (DeepSeek-Math-7B-Instruct-FPRT): https://huggingface.co/visresearch/deepseek-math-7b-instruct-FPRT
- Dataset del modelo hermano: https://huggingface.co/datasets/visresearch/FPRT_dp
- Codigo en GitHub: https://github.com/visresearch/FPRT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper (referencia arXiv indicada en los tags): arXiv:2611.09042
