# thousandml/Qwen3-8B-CQ-4bit

## Resumen

Qwen3-8B-CQ-4bit es una version cuantizada a 4 bits del modelo denso Qwen3-8B de Alibaba Qwen, publicada por thousandml mediante su esquema propietario CQ (una variante de cuantizacion de solo pesos que no requiere datos de calibracion). El modelo base conserva la arquitectura transformer densa de Qwen3 con modos de razonamiento conmutables (thinking y non-thinking), pero las capas lineales se almacenan en 4 bits mientras embeddings, normalizaciones y capa de salida permanecen en 16 bits.

La relevancia de esta ficha esta en el formato de despliegue: reduce el peso del modelo a aproximadamente 6 GB de repositorio, lo que permite servirlo en GPUs de consumo con vLLM mediante un plugin propietario (`--quantization cq`). Ademas, thousandml ofrece GCMP, un sustituto de LoRA que entrena adaptadores sobre la base congelada en 4 bits y permite servir multiples adaptadores desde un unico servidor vLLM.

Es importante senalar que el numero de parametros que muestra el Hub (1.244.967.936) no corresponde al tamano real del modelo, sino al recuento de tensores empaquetados en 4 bits; el modelo subyacente es Qwen3-8B, de aproximadamente 8.200 millones de parametros. La licencia de los pesos es Apache 2.0, pero las herramientas de inferencia y entrenamiento de thousandml tienen su propia licencia y requieren una comprobacion de licencia en los kernels nativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado con CQ de thousandml |
| Parametros totales | ~8.200 millones (modelo base Qwen3-8B); el Hub reporta 1.244.967.936 tensores empaquetados en 4 bits |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B, no confirmada aqui) |
| Tipos de cuantizacion | CQ 4-bit en capas lineales; embeddings, norms y capa de salida en 16-bit; matrices con error superior a -22 dB (NMSE) se mantienen en 16-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); Training Factory y componentes CQ/GCMP bajo licencia propia |
| Formato de pesos | safetensors (libreria transformers; servible con vLLM y plugin CQ) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento de Qwen3-8B, un transformer denso con atencion por cabezas y modos de razonamiento conmutables (thinking y non-thinking) en el modelo original. thousandml no reentrena el modelo: aplica su esquema CQ, que cuantiza a 4 bits las capas lineales sin necesidad de datos de calibracion. Tras la cuantizacion, cada matriz se valida y, si su error normalizado de error cuadratico medio supera el umbral de -22 dB, se conserva en 16 bits y se carga automaticamente, lo que actua como mecanismo de proteccion de calidad por capa.

No se dispone de informacion sobre el dataset de entrenamiento original de Qwen3-8B en la documentacion proporcionada, ni sobre si thousandml realizo ajuste fino adicional. La innovacion tecnica destacable es el ecosistema de despliegue: el plugin CQ para vLLM y los adaptadores GCMP (sustituto de LoRA con menos parametros entrenables) que permiten fine-tuning sobre la base congelada en 4 bits y servir varios adaptadores simultaneamente desde un unico servidor, seleccionandolos por nombre en cada peticion.

## Capacidades

- Generacion de texto y conversacion multi-turno (heredadas de Qwen3-8B).
- Razonamiento con modo thinking conmutable y modo non-thinking, segun la model card del base.
- Generacion de codigo y matematicas (capacidades del base Qwen3-8B; no verificadas en esta cuantizacion).
- Soporte de tool calling y function calling a traves de la API compatible con OpenAI de vLLM.
- Fine-tuning con adaptadores GCMP sobre la base cuantizada en 4 bits.
- Servicio multi-adaptador: multiples adaptadores GCMP servidos desde un mismo proceso vLLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: con unos 6 GB de pesos, el modelo cabe en tarjetas de 8-12 GB de VRAM y permite servir un LLM de 8B en estaciones de trabajo o portatiles con GPU, usando vLLM y el plugin CQ.
- Fine-tuning especializado de bajo coste: entrenar adaptadores GCMP sobre la base congelada en 4 bits para dominios concretos (soporte, legal, documentacion interna) sin necesidad de reentrenar el modelo completo ni disponer de GPUs de gran memoria.
- Servicio multi-tenant con adaptadores: un unico servidor vLLM con varios adaptadores GCMP permite atender a distintos clientes o tareas seleccionando el adaptador por peticion, reduciendo el coste de infraestructura frente a un despliegue por cliente.
- Prototipado rapido de asistentes conversacionales: la API compatible con OpenAI permite integrar el modelo en aplicaciones existentes sin cambios de codigo, con modo thinking para tareas de razonamiento y modo non-thinking para respuestas rapidas.
- Generacion de codigo en pipelines internos: el soporte de tool calling via vLLM permite integrar el modelo en flujos de CI/CD o asistentes de desarrollo con contexto gestionado por la aplicacion.
- Investigacion en cuantizacion: el esquema CQ con validacion por matriz (-22 dB) y el ecosistema GCMP son utiles para estudiar el impacto de la cuantizacion 4-bit en calidad y para comparar con otros esquemas (GPTQ, AWQ, bitsandbytes).
- Educacion y experimentacion: el bajo peso del repositorio (6 GB) facilita descargar y ejecutar el modelo en entornos academicos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB para los pesos en 4 bits, mas overhead de KV cache y activaciones; se recomienda un minimo de 8-12 GB de VRAM para contexto moderado.
- GPU recomendadas: NVIDIA con soporte de vLLM (A100, H100, L40S, RTX 4090, RTX 3090, RTX 4080, etc.).
- GPU de consumo: si, el modelo cabe en tarjetas de 8 GB o mas (RTX 3060 Ti/4060 Ti en adelante), aunque el contexto util dependera de la VRAM restante para KV cache.
- Despliegue: vLLM con el plugin CQ (imagen Docker `thousandml/cq:4bit-main` o instalacion via Training Factory). En Windows con WSL2 se requiere `VLLM_WSL2_ENABLE_PIN_MEMORY=1`.
- Fine-tuning: Training Factory con adaptadores GCMP sobre la base congelada en 4 bits; los kernels nativos requieren comprobacion de licencia de ThousandML (gratuita en acceso anticipado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-CQ-4bit | ~8,2B (4-bit) | no disponible | CQ 4-bit (plugin propietario) | Apache 2.0 (pesos) | Hugging Face + vLLM con plugin |
| Qwen/Qwen3-8B (base) | ~8,2B | no disponible | BF16/FP16 | Apache 2.0 | Hugging Face, vLLM, transformers |
| Qwen3-8B en GPTQ/AWQ (terceros) | ~8,2B | no disponible | GPTQ/AWQ 4-bit | Apache 2.0 | Hugging Face, vLLM nativo |
| Qwen3-8B en GGUF (llama.cpp) | ~8,2B | no disponible | Q4_K_M y similares | Apache 2.0 | Hugging Face, llama.cpp/Ollama |

La diferencia principal frente a alternativas de cuantizacion es el ecosistema: CQ requiere un plugin especifico de thousandml y una comprobacion de licencia en los kernels, mientras que GPTQ, AWQ y GGUF funcionan con vLLM y llama.cpp estandar. No hay datos de calidad comparativa publicados para evaluar si CQ preserva mejor la precision que esos esquemas.

## Limitaciones y advertencias

- No hay benchmarks publicados: se desconoce la degradacion de calidad frente al Qwen3-8B original.
- Dependencia de un plugin propietario: la inferencia requiere el plugin CQ de thousandml y los kernels nativos hacen comprobacion de licencia; esto limita la portabilidad y crea dependencia de un proveedor.
- El recuento de parametros del Hub es enganoso (1,24B frente a ~8,2B reales) por el empaquetado 4-bit; no debe usarse para estimar requisitos de hardware.
- Idiomas soportados no documentados en esta ficha; hereda los del base, pero no se confirma.
- Longitud de contexto no documentada en la informacion proporcionada.
- Riesgo de alucinacion inherente a los LLM de 8B, agravado por la cuantizacion 4-bit en tareas de razonamiento largo.
- Sesgos conocidos del modelo base Qwen3-8B no documentados aqui.
- Licencia: los pesos son Apache 2.0, pero Training Factory y los componentes CQ/GCMP tienen licencia propia; revisar antes de uso comercial.
- Comunidad muy pequena (74 descargas, 1 like) y fecha de creacion futura en los metadatos (2026), lo que sugiere poca validacion externa.
- El despliegue en Windows requiere WSL2 y ajustes adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thousandml/Qwen3-8B-CQ-4bit
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio Training Factory: https://github.com/thousandml/training-factory
- Licencia de Training Factory: https://github.com/thousandml/training-factory/blob/main/LICENSE.md
- Issues de soporte: https://github.com/thousandml/training-factory/issues
- Contacto: contact@thousandml.com
