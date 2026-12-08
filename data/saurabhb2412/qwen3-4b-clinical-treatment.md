# saurabhb2412/qwen3-4b-clinical-treatment

## Resumen

qwen3-4b-clinical-treatment es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-4B, desarrollado por el usuario saurabhb2412. Su funcion es actuar como componente de soporte a la decision clinica dentro de una cadena de dos etapas: recibe un caso de paciente junto con un diagnostico diferencial ya priorizado (salida del modelo saurabhb2412/qwen2.5-1.5b-ddx-ranker) y devuelve un plan de tratamiento junto con la especialidad medica correspondiente, ambos en formato JSON.

El adaptador se entrena mediante SFT (supervised fine-tuning) sobre un conjunto de 891 pares anclados en guias clinicas de la ICMR, complementado con 18.000 ejemplos auxiliares de razonamiento medico bajo licencia apache-2.0, siguiendo la estrategia de datos auxiliares descrita en el paper ReasonMed (arXiv:2506.09513). El resultado es un artefacto de investigacion de 0,3 GB que no constituye un dispositivo medico.

Es relevante porque ilustra un patron de composicion modular de modelos especializados: un modelo pequeno de ranking diagnostico alimenta a un adaptador de tratamiento sobre un LLM de 4.000 millones de parametros, con validacion estricta de formato de salida. La evaluacion held-out reporta un 100 % de validez JSON y de coincidencia top-1 de diagnostico, aunque la coincidencia de especialidad cae al 64,2 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre el modelo base |
| Parametros totales | 4.000 millones (modelo base Qwen/Qwen3-4B); adaptador LoRA de tamano no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos safetensors del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros. El entrenamiento es un SFT con LoRA (PEFT), por lo que solo se ajustan las matrices de bajo rango y no los pesos completos del modelo base. El repositorio ocupa 0,3 GB, coherente con un adaptador de bajo rango mas los ficheros de configuracion.

Los datos de entrenamiento combinan 891 pares anclados en guias clinicas de la ICMR con 18.000 ejemplos auxiliares de razonamiento medico con licencia apache-2.0. La estrategia de datos auxiliares sigue el paper ReasonMed (arXiv:2506.09513). La tarea se formula como una transformacion estructurada: entrada de caso de paciente mas diagnostico diferencial priorizado, salida de plan de tratamiento mas especialidad en JSON. No se documentan fases de RLHF ni DPO, ni detalles sobre el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de planes de tratamiento en formato JSON estructurado a partir de un caso clinico y un diagnostico diferencial priorizado.
- Asignacion de especialidad medica a partir del caso y el diagnostico.
- Razonamiento clinico guiado por guias (ICMR) y por ejemplos auxiliares de razonamiento medico.
- Salida con validez JSON del 100 % en el conjunto held-out evaluado.
- Integracion en pipeline de dos etapas con el modelo de ranking diagnostico saurabhb2412/qwen2.5-1.5b-ddx-ranker.
- Capacidades generales heredadas de Qwen3-4B (generacion de texto, razonamiento, codigo, matematicas, tool calling, multilingueismo): no verificadas especificamente para este adaptador en la informacion disponible.
- No se documenta modo thinking, vision ni audio para este adaptador.

## Casos de uso

- Soporte a la decision clinica en entornos de investigacion: el adaptador recibe un caso y un diferencial ya priorizado y devuelve un plan de tratamiento estructurado, lo que permite prototipar asistentes clinicos con salida parseable por maquina.
- Generacion de borradores de planes de tratamiento para revision medica: la salida JSON con plan y especialidad facilita la integracion en formularios o sistemas de historia clinica electronica para que un profesional valide el contenido.
- Enrutamiento a especialidad: la prediccion de especialidad medica (64,2 % de coincidencia en evaluacion) puede usarse como señal auxiliar en sistemas de triaje o derivacion, siempre con supervision humana.
- Pipeline modular de razonamiento clinico: combinado con el modelo de ranking diagnostico, permite construir una cadena diagnostico-tratamiento reproducible y evaluable por etapas.
- Investigacion en fine-tuning medico: sirve como referencia de adaptador LoRA sobre Qwen3-4B con datos anclados en guias, util para estudiar estrategias de datos auxiliares tipo ReasonMed.
- Evaluacion de robustez de formatos estructurados: su 100 % de validez JSON en held-out lo hace util como baseline para medir la fiabilidad de salidas estructuradas en modelos medicos pequenos.
- Prototipado de bajo coste: al ser un adaptador sobre un modelo de 4.000 millones de parametros, puede desplegarse en hardware modesto para experimentacion, aunque no se documentan requisitos concretos.

## Benchmarks y rendimiento

Evaluacion held-out sobre 120 pares anclados en guias, decodificacion greedy, segun la model card:

| Metrica | Resultado |
|---|---|
| Validez JSON | 100,0 % |
| Coincidencia top-1 de diagnostico | 100,0 % |
| Coincidencia de especialidad | 64,2 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MedQA, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo base de 4.000 millones de parametros en precisión completa requiere del orden de 8 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 4 bits el peso se reduce aproximadamente a 2-3 GB, pero estos valores no estan confirmados para este adaptador.
- GPU recomendadas: no disponible. Por tamano del modelo base, cabria esperar viabilidad en GPUs consumer con suficiente VRAM, pero no se documenta.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: el repositorio es un adaptador PEFT; el despliegue requiere cargar Qwen/Qwen3-4B y aplicar el adaptador mediante la libreria peft. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-clinical-treatment | 4.000 M (base) + LoRA | no disponible | Adaptador LoRA de soporte a tratamiento clinico | apache-2.0 | Hugging Face (43 descargas) |
| saurabhb2412/qwen2.5-1.5b-ddx-ranker | 1.500 M (base) | no disponible | Ranking de diagnostico diferencial | no disponible | Hugging Face (etapa previa del pipeline) |
| Qwen/Qwen3-4B | 4.000 M | no disponible | LLM generalista | apache-2.0 | Hugging Face (modelo base) |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada. La comparativa se limita a tamano, enfoque y licencia.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica explicitamente que no es un dispositivo medico; no debe usarse para decision clinica real sin validacion profesional.
- Coincidencia de especialidad del 64,2 %: aproximadamente un tercio de las predicciones de especialidad no coinciden con la referencia en el conjunto held-out.
- Evaluacion limitada: solo 120 pares held-out, todos anclados en guias ICMR; no hay evidencia de generalizacion a otras poblaciones, guias o sistemas sanitarios.
- Dependencia del pipeline: el adaptador espera como entrada la salida del modelo ddx-ranker; un diferencial erroneo en la etapa previa condiciona la salida de tratamiento.
- Riesgo de alucinacion: no se documentan medidas especificas de mitigacion ni tasas de error en contenido clinico fuera del formato JSON.
- Idiomas soportados no documentados; el entrenamiento parece centrado en guias ICMR (India), lo que puede limitar su aplicabilidad en otros contextos.
- Sesgos conocidos: no documentados.
- Licencia apache-2.0 permite uso comercial del adaptador, pero debe verificarse la licencia del modelo base Qwen3-4B y de los datos de entrenamiento (guias ICMR y ejemplos auxiliares) antes de un uso en produccion.
- Sin datos de benchmarks estandar ni de rendimiento en hardware, lo que dificulta la comparacion objetiva con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saurabhb2412/qwen3-4b-clinical-treatment
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Modelo de ranking diagnostico previo: https://huggingface.co/saurabhb2412/qwen2.5-1.5b-ddx-ranker
- Dataset de SFT: https://huggingface.co/datasets/saurabhb2412/clinical-treatment-sft
- Paper ReasonMed: https://arxiv.org/abs/2506.09513
