# nvidia/Amazon-FMR-Ergo-NVFP4

## Resumen

Amazon-FMR-Ergo-NVFP4 es la version cuantizada en NVFP4 del modelo Ergo de Amazon, un transformer autorregresivo de tipo Mixture-of-Experts (MoE) con 1,1 billones de parametros totales y 55.000 millones activos por token. La cuantizacion la ha realizado NVIDIA mediante su herramienta Model Optimizer (nvidia-modelopt v0.48.0), convirtiendo pesos y activaciones de los operadores lineales de los bloques transformer del MoE a precision FP4 de 4 bits.

El modelo esta pensado para despliegue en produccion sobre GPU NVIDIA Blackwell con vLLM o SGLang, y esta orientado a casos de uso de agentes de IA, chatbots, sistemas RAG y asistentes de codigo. Su principal atractivo es la reduccion de huella de memoria y el aumento de throughput que ofrece FP4 frente a BF16, manteniendo practicamente las mismas puntuaciones en los benchmarks publicados (GPQA Diamond, AA-LCR, IFBench, SciCode y Terminal-Bench 2.1).

Con una ventana de contexto de hasta 1.048.576 tokens y salida maxima de 131.072 tokens, el modelo compite en la categoria de modelos frontera de razonamiento y agentes de gran escala, con la particularidad de ser un checkpoint pre-cuantizado listo para inferencia y bajo licencia de pesos abiertos de Amazon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo MoE (ErgoForCausalLM) |
| Parametros totales | 1,1 T (1.100.000 millones) segun model card; 632.030.853.888 segun metadatos del Hub |
| Parametros activos | 55 B |
| Longitud de contexto | Hasta 1.048.576 tokens de entrada; salida maxima de 131.072 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits), cuantizacion mixta (tag modelopt_mixed); pesos y activaciones de operadores lineales del MoE |
| Idiomas soportados | No disponible |
| Licencia | Amazon Ergo Open-Weights License (license_name: amazon-ergo-open-weights) |
| Formato de pesos | safetensors (repo de 659,8 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer autorregresiva con capas de tipo Mixture-of-Experts, identificada en la model card como ErgoForCausalLM. El checkpoint deriva de Amazon-FMR/Ergo-bf16 y se ha obtenido aplicando cuantizacion post-entrenamiento NVFP4 con NVIDIA Model Optimizer v0.48.0: solo se cuantizan pesos y activaciones de los operadores lineales dentro de los bloques transformer del MoE, lo que preserva el resto de la red en mayor precision. El dataset de calibracion empleado es Nemotron-Post-Training-Dataset-v2, un conjunto de conversaciones multiturno curado por NVIDIA con recoleccion y etiquetado automatizados.

No se dispone de informacion sobre el dataset de entrenamiento original del modelo base (modalidad, metodo de recoleccion y etiquetado figuran como "Undisclosed" en la model card), ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones tecnicas especificas mas alla de la propia cuantizacion NVFP4 y el soporte de decodificacion con backend flashinfer_trtllm en vLLM.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de hasta 1.048.576 tokens y hasta 131.072 tokens de salida.
- Razonamiento cientifico y de proposito general, evaluado en GPQA Diamond.
- Recuerdo en contexto largo, evaluado en AA-LCR.
- Generacion de codigo cientifico, evaluado en SciCode.
- Seguimiento de instrucciones complejas, evaluado en IFBench.
- Tareas de agente en terminal, evaluado en Terminal-Bench 2.1.
- Soporte de modo razonamiento mediante reasoning-parser especifico (`--reasoning-parser ergo`) en vLLM, lo que implica uso de etiquetas think en la plantilla de chat.
- Compatibilidad con despliegue en vLLM y SGLang con paralelismo tensorial y paralelismo de expertos (`--enable-expert-parallel`, `--tensor-parallel-size`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Agentes de IA multi-paso: el modelo puede orquestar tareas de varios pasos con llamadas a herramientas y razonamiento intermedio gracias a su ventana de 1.048.576 tokens y su modo de razonamiento con parser dedicado, adecuado para pipelines agenticos en produccion.
- Asistentes de codigo en IDE o CI/CD: con soporte para tareas de codigo cientifico (SciCode) y seguimiento de instrucciones (IFBench), puede integrarse como backend de autocompletado, generacion de tests o revision de cambios en pipelines automatizados.
- Automatizacion de terminal y operaciones: Terminal-Bench 2.1 evalua tareas de agente en terminal, por lo que el modelo es adecuado para agentes que ejecutan comandos, diagnostican fallos y automatizan tareas de sistemas.
- Sistemas RAG de contexto muy largo: la ventana de 1.048.576 tokens permite ingerir documentacion extensa, bases de codigo o historiales completos sin troceado agresivo, reduciendo la perdida de informacion en recuperacion.
- Chatbots de atencion al cliente con conversaciones multiturno: el modelo base se calibro con un dataset de conversaciones multiturno, y su contexto amplio permite mantener historicos largos de interaccion.
- Analisis cientifico y tecnico asistido: GPQA Diamond mide razonamiento cientifico de nivel avanzado, lo que lo hace util para asistentes de investigacion, revision de literatura tecnica y resolucion de problemas de dominio.
- Despliegue de alto rendimiento en infraestructura Blackwell: al estar pre-cuantizado en NVFP4, permite servir el modelo con menor huella de memoria y mayor throughput que la version BF16, reduciendo el coste por token en clusters con GPU Blackwell.

## Benchmarks y rendimiento

| Precision | GPQA Diamond | AA-LCR | IFBench | SciCode | TB2.1 |
|---|---|---|---|---|---|
| BF16 | 91,00 | 79,50 | 68,57 | 52,14 | 70,00 |
| NVFP4 | 90,94 | 79,56 | 68,80 | 52,00 | No disponible en la informacion proporcionada |

La cuantizacion NVFP4 mantiene practicamente identicas las puntuaciones respecto a BF16 en las cuatro metricas con dato disponible: la diferencia es de -0,06 puntos en GPQA Diamond, +0,06 en AA-LCR, +0,23 en IFBench y -0,14 en SciCode. No se han publicado resultados de Terminal-Bench 2.1 para la version NVFP4 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo de pesos ocupa 659,8 GB en safetensors, por lo que la inferencia requiere al menos ese espacio en memoria de GPU, mas overhead de KV cache y activaciones. Con contexto de 1.048.576 tokens el KV cache puede ser muy elevado y no es viable en configuraciones consumer.
- GPU recomendadas: NVIDIA Blackwell, unica microarquitectura soportada segun la model card. El ejemplo oficial usa `--tensor-parallel-size 4` con paralelismo de expertos, lo que implica un minimo de 4 GPU Blackwell de gran memoria (por ejemplo B200) para el despliegue de referencia.
- GPU consumer: no cabe en GPU consumer (RTX 4090, 5090, etc.) por el tamano del checkpoint y por el requisito de soporte NVFP4 nativo en Blackwell.
- Opciones de despliegue: vLLM (con el patch `ergo-nvfp4-native` del repositorio de chadvoegele) y SGLang. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Sistema operativo: Linux.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo de despliegue fija `--max-model-len 4096 --max-num-seqs 4 --gpu-memory-utilization 0.9`, lo que sugiere configuraciones conservadoras de memoria en el entorno de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Amazon-FMR-Ergo-NVFP4 | 1,1 T totales / 55 B activos (MoE) | 1.048.576 tokens | Amazon Ergo Open-Weights | Hugging Face (nvidia) |
| Amazon-FMR/Ergo-bf16 | 1,1 T totales / 55 B activos (MoE) | 1.048.576 tokens | Amazon Ergo Open-Weights | Hugging Face (Amazon-FMR) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

La comparativa natural es con el checkpoint BF16 original de Amazon: misma arquitectura y licencia, pero sin cuantizar. La version NVFP4 reduce el tamano de pesos a 659,8 GB y requiere hardware Blackwell, mientras que la BF16 es portable a otras arquitecturas NVIDIA con suficiente memoria. No se dispone en la informacion proporcionada de datos sobre otros modelos MoE de tamano comparable para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Restriccion de hardware: solo funciona en NVIDIA Blackwell; no es desplegable en Ampere, Hopper ni GPU consumer.
- Requiere un patch especifico de vLLM (`ergo-nvfp4-native`) y la variable `VLLM_USE_RUST_FRONTEND=0`; el soporte upstream puede no estar consolidado.
- La cuantizacion solo cubre operadores lineales del MoE; el resto de capas permanece en mayor precision, lo que limita la reduccion de memoria total respecto a una cuantizacion completa.
- El checkpoint ocupa 659,8 GB, lo que exige infraestructura multi-GPU de gama alta y costes de despliegue elevados.
- Riesgo de alucinacion: no se documenta en la model card; como modelo de lenguaje generativo, persiste el riesgo habitual, especialmente en contexto largo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Licencia: Amazon Ergo Open-Weights License, con terminos distintos a una licencia permisiva estandar; es necesario revisar el texto completo antes de uso comercial.
- El modelo no es propiedad de NVIDIA; NVIDIA solo ha realizado la cuantizacion, y las condiciones de uso las fija Amazon.
- La model card indica que la integracion en sistemas de IA requiere pruebas adicionales especificas del caso de uso (metodologia V-model) antes de produccion.
- Los datos de entrenamiento, testing y evaluacion del modelo base figuran como no divulgados, lo que dificulta auditar sesgos y procedencia de datos.
- No se han publicado resultados de Terminal-Bench 2.1 para la version NVFP4, por lo que el rendimiento agentico en terminal tras la cuantizacion no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Amazon-FMR-Ergo-NVFP4
- Modelo base (Ergo BF16): https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia Amazon Ergo Open-Weights: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Patch de vLLM para Ergo NVFP4: https://github.com/chadvoegele/vllm/tree/ergo-nvfp4-native
- Dataset de calibracion (Nemotron-Post-Training-Dataset-v2): https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
