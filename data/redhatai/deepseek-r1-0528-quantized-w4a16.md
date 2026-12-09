# RedHatAI/DeepSeek-R1-0528-quantized.w4a16

## Resumen

DeepSeek-R1-0528-quantized.w4a16 es la version cuantizada a INT4 (solo pesos, activaciones en FP16) del modelo de razonamiento DeepSeek-R1-0528, publicada por Red Hat (equipo Neural Magic) mediante su herramienta llmcompressor. El modelo base es el checkpoint 0528 de DeepSeek-R1, un transformer denso de la familia DeepSeek-V3 orientado a razonamiento explicito con cadenas de pensamiento largas. La cuantizacion reduce el peso de los pesos de 8 a 4 bits, lo que disminuye aproximadamente un 50% los requisitos de VRAM y el tamano en disco respecto al modelo original.

El objetivo de esta publicacion es facilitar el despliegue en produccion sobre infraestructura Red Hat (OpenShift AI, RHAIIS) y vLLM, manteniendo el comportamiento conversacional y de razonamiento del modelo original. Esta validado en RHOAI 2.24, RHAIIS 3.2.1 y vLLM 0.10.0, y se distribuye tambien como ModelCar OCI para su uso en entornos Kubernetes.

Es relevante porque permite ejecutar un modelo de razonamiento de gran tamano con un coste de memoria notablemente menor, a costa de cierta perdida de precision por la cuantizacion. La licencia es MIT, lo que facilita el uso comercial, aunque la model card solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepseekV3ForCausalLM (transformer denso) |
| Parametros totales | 13.464.128.568 (segun safetensors del repo) |
| Parametros activos | no disponible (no es MoE declarado en esta ficha) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantizacion | INT4 en pesos (w4a16), activaciones sin cuantizar |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, GPTQ) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint DeepSeek-R1-0528, que emplea la arquitectura DeepseekV3ForCausalLM. La model card de esta publicacion no detalla la composicion del dataset de entrenamiento original ni el proceso de RLHF/DPO; esa informacion corresponde a la model card del modelo base, no incluida en los datos proporcionados. Lo que si se documenta es el proceso de optimizacion: cuantizacion de pesos a INT4 con GPTQ mediante llmcompressor, sin cuantizar activaciones, lo que reduce a la mitad el espacio de pesos y el tamano del repositorio (386,9 GB).

La innovacion principal de esta version es la propia cuantizacion w4a16 validada para vLLM y para el stack de inferencia de Red Hat. El modelo conserva el codigo personalizado (custom_code) necesario para cargar la arquitectura DeepSeek-V3, y esta pensado para servirse con tensor parallelism en 8 GPUs segun los ejemplos oficiales.

## Capacidades

- Generacion de texto conversacional y de razonamiento multi-paso, heredado de DeepSeek-R1-0528.
- Razonamiento explicito con cadenas de pensamiento largas (etiquetas think en el modelo base).
- Generacion de codigo y resolucion de problemas matematicos, segun las capacidades del modelo base.
- Soporte de tool calling y function calling a traves del servidor OpenAI-compatible de vLLM.
- Capacidades de agente y razonamiento multi-paso, derivadas del modelo base.
- Multilingue limitado: la model card solo declara ingles.
- Capacidad especial: modo de razonamiento del modelo R1; no se documentan vision ni audio en esta ficha.

## Casos de uso

- Razonamiento asistido en entornos empresariales: el modelo puede resolver problemas de analisis y planificacion multi-paso con cadenas de pensamiento, desplegado sobre OpenShift AI con el ServingRuntime de vLLM incluido en la model card.
- Generacion y revision de codigo en pipelines: al servirse con API compatible OpenAI, puede integrarse en herramientas de CI/CD y asistentes de codigo que requieran razonamiento sobre fragmentos largos.
- Atencion al cliente con contexto extendido: con 32.768 tokens configurados en el ejemplo de despliegue, admite conversaciones multi-turno y documentos largos.
- Despliegue en cluster con requisitos de memoria reducidos: la cuantizacion INT4 permite servir el modelo con aproximadamente la mitad de VRAM que la version de 8 bits, lo que facilita su inclusion en nodos con 8 GPUs.
- Distribucion como ModelCar OCI: el URI oci://registry.redhat.io/rhelai1/modelcar-deepseek-r1-0528-quantized-w4a16:1.5 permite desplegar el modelo como artefacto versionado en Kubernetes sin descargar pesos manualmente.
- Evaluacion de razonamiento en investigacion: util para comparar el impacto de la cuantizacion INT4 frente al modelo base en tareas de matematicas y logica.
- Prototipado de agentes con tool calling: el backend vLLM expone endpoints compatibles con OpenAI, lo que simplifica la integracion con frameworks de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la cuantizacion INT4 reduce el requisito de memoria aproximadamente un 50% respecto a los pesos de 8 bits; el repo ocupa 386,9 GB, por lo que se necesita un nodo multi-GPU para servirlo.
- GPU recomendadas: los ejemplos oficiales usan tensor parallelism con 8 GPUs; no se especifica el modelo concreto de GPU, aunque el stack validado es CUDA (tambien existe variante ROCm para AMD en el ServingRuntime).
- Consumer GPU: no cabe en una GPU de consumo individual; requiere despliegue multi-GPU.
- Opciones de despliegue: vLLM (validado en 0.10.0), Red Hat AI Inference Server, Red Hat OpenShift AI con KServe. No se documenta soporte de llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/DeepSeek-R1-0528-quantized.w4a16 | 13.464.128.568 (safetensors) | 32.768 (ejemplo) | INT4 w4a16 | MIT | Hugging Face, ModelCar OCI |
| deepseek-ai/DeepSeek-R1-0528 (base) | no disponible en la informacion | no disponible | sin cuantizar | MIT | Hugging Face |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion INT4 puede introducir perdida de precision frente al modelo base; no se aportan metricas de degradacion en la informacion disponible.
- La model card solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de razonamiento generativos; las cadenas de pensamiento no equivalen a verificacion factual.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Requiere codigo personalizado (custom_code) para cargar la arquitectura DeepSeek-V3; no es un modelo transformers estandar.
- El despliegue exige infraestructura multi-GPU y el stack validado (vLLM 0.10.0, RHOAI 2.24, RHAIIS 3.2.1); otras combinaciones no estan validadas.
- Aunque la licencia es MIT, conviene revisar las condiciones del modelo base y de los componentes de terceros antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/DeepSeek-R1-0528-quantized.w4a16
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528
- Licencia MIT: https://choosealicense.com/licenses/mit/
- Documentacion de vLLM: https://docs.vllm.ai/en/latest/
- Red Hat AI validated models: https://www.redhat.com/en/products/ai/validated-models
- ModelCar OCI: oci://registry.redhat.io/rhelai1/modelcar-deepseek-r1-0528-quantized-w4a16:1.5
