# Thox-ai/thox-cluster-deep

## Resumen

thox-cluster-deep es una distribucion empaquetada por Thox-ai del modelo meta-llama/Llama-3.1-405B-Instruct de Meta. No se trata de un modelo entrenado por Thox-ai: la model card indica explicitamente que los pesos son byte-identicos a la distribucion upstream de Ollama (verificado por SHA-256 en la revision de octubre de 2026) y que el trabajo de Thox se limita a la configuracion, la capa de clustering MeshStack y la documentacion. El repositorio de Hugging Face actua unicamente como pagina de model card; la build ejecutable se sirve desde Ollama.

El modelo base es un transformer denso de 405.000 millones de parametros con una ventana de contexto de 128.000 tokens, orientado a generacion de texto, razonamiento y sintesis a gran escala. La distribucion de Thox se ofrece en cuantizacion Q4_K_M en formato GGUF, con un tamano de 243 GB segun el listado de Ollama, pensada para inferencia local de escala investigadora y despliegues sobre la tecnologia de clustering MeshStack/MagStack de la compania.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas distribuciones empaquetadas del Llama 3.1 405B en GGUF Q4_K_M accesibles via Ollama; por otro, sirve como caso de estudio de un patron creciente en el ecosistema open weight, en el que terceros redistribuyen pesos ajenos anadiendo capas de orquestacion sin aportar entrenamiento ni resultados medidos. La propia model card incluye un aviso de correccion en el que retira cifras de rendimiento, ahorro y concurrencia heredadas de material de catalogo sin evidencia detras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1, decoder-only) |
| Parametros totales | 405B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (segun metadatos; el modelo base de Meta es multilingue, pero la card solo declara en) |
| Licencia | Llama 3.1 Community License Agreement |
| Formato de pesos | GGUF (distribucion Ollama); el repositorio HF no contiene pesos |
| Tamano de la distribucion | 243 GB (listado de Ollama) |
| Modelo base | meta-llama/Llama-3.1-405B-Instruct |
| Pipeline | text-generation |
| Acceso | Publico |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 405B Instruct de Meta: un transformer decoder-only denso con atencion por grupos (GQA), activaciones SwiGLU, normalizacion RMSNorm y codificacion posicional RoPE, con soporte nativo de 128.000 tokens de contexto. Al tratarse de una redistribucion, no hay entrenamiento adicional por parte de Thox-ai: no se aplicaron fases de RLHF, DPO ni fine-tuning propios, y los pesos conservan el alineamiento original del modelo Instruct de Meta.

La aportacion tecnica de Thox-ai se situa fuera de los pesos. Consiste en una capa de configuracion para Ollama y en el diseno de clustering MeshStack, que distribuye modelo y computo entre dispositivos. En el caso de MagStack, esa distribucion se apoya en hardware ThoxNova con pines magneticos pogo para conectar fisicamente varios dispositivos; la variante MeshStack por aire realiza la misma funcion sin conexion fisica. Segun la card, hay solicitudes de patente en preparacion. No se documentan detalles sobre el particionado de capas, el protocolo de comunicacion entre nodos ni el rendimiento del pipeline distribuido.

## Capacidades

- Generacion de texto y sintesis de documentos largos, con ventana de 128K tokens.
- Razonamiento multi-paso y analisis de tipo investigador (revision de literatura, meta-analisis, formulacion de hipotesis), segun el uso previsto declarado.
- Generacion de codigo y matematicas: capacidades heredadas del modelo Instruct de Meta; la card no las detalla.
- Soporte multilingue heredado del modelo base, aunque los metadatos de esta distribucion solo declaran ingles.
- Tool calling y function calling: disponibles en el modelo base de Meta; la card de Thox no documenta plantillas ni formato especifico.
- Uso en agentes: no documentado en la card de esta distribucion.
- Despliegue local-first y orquestacion multi-dispositivo mediante MeshStack (capa separada de la descarga).

## Casos de uso

- Revision de literatura y meta-analisis en entornos academicos: el contexto de 128K tokens permite procesar conjuntos amplios de articulos o informes en una sola pasada, y la ejecucion local mantiene los datos de investigacion dentro de la institucion.
- Analisis estrategico de largo alcance sobre datos privados: en consultoria, finanzas o asuntos legales, el modelo puede resumir y contrastar documentacion extensa sin enviarla a APIs de terceros, lo que encaja con el uso previsto declarado en la card.
- Analisis de politicas publicas y documentacion regulatoria: la ventana larga y la cuantizacion Q4_K_M permiten desplegar el modelo en infraestructura propia de una organizacion con presupuesto de GPU limitado.
- Procesamiento de expedientes y contratos: sintesis de corpus juridicos o financieros extensos con control total sobre el almacenamiento y la retencion de datos.
- Investigacion sobre inferencia distribuida: el paquete sirve como banco de pruebas para estudiar el particionado de un modelo de 405B en Q4_K_M entre varios dispositivos mediante MeshStack.
- Despliegue en laboratorios con hardware heterogeneo: al estar empaquetado como GGUF y servirse via Ollama, se integra en estaciones de trabajo y servidores sin necesidad de convertir pesos ni montar un stack de serving propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card retira explicitamente cualquier cifra de benchmark, throughput, latencia, concurrencia, uptime, ahorro de costes o cumplimiento para esta release, y senala que las cifras anteriores eran material de catalogo heredado sin evidencia de despliegue detras.

## Requisitos de hardware

- VRAM estimada para inferencia: la distribucion Q4_K_M ocupa 243 GB, por lo que se necesita un pool de memoria de al menos esa magnitud mas margen para el contexto KV. Con 128K tokens de contexto, la cache KV anade una demanda considerable adicional.
- GPU recomendadas: no es viable en una sola GPU consumer. Requiere multiples aceleradores de datacenter (A100 80 GB, H100 80 GB, H200) o un clúster de varias maquinas; el numero exacto de unidades no esta documentado.
- GPU consumer: no cabe en una RTX 4090 (24 GB) ni en configuraciones de una sola tarjeta de gama alta. Solo es planteable mediante el esquema de reparto entre dispositivos de MeshStack, cuyas especificaciones de memoria agregada no se detallan.
- Opciones de despliegue: Ollama es la via oficial (`ollama run Thox-ai/thox-cluster-deep`). Al ser GGUF, tecnicamente es compatible con llama.cpp, pero la card no lo documenta. vLLM y TGI no se mencionan y requeririan pesos en safetensors, que no estan en este repositorio.
- Latencia y throughput: no disponibles. La card no aporta ninguna medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Distribucion |
|---|---|---|---|---|---|
| thox-cluster-deep | 405B | 128K | Q4_K_M GGUF | Llama 3.1 Community | Ollama (card en HF) |
| meta-llama/Llama-3.1-405B-Instruct | 405B | 128K | BF16 original | Llama 3.1 Community | Pesos en HF |
| Distribucion Ollama upstream de Llama 3.1 405B | 405B | 128K | Q4_K_M GGUF | Llama 3.1 Community | Ollama |
| Llama 3.1 70B Instruct | 70B | 128K | Multiples | Llama 3.1 Community | HF y Ollama |

La comparativa relevante es con la distribucion upstream de Ollama: segun la propia card, los pesos son byte-identicos, de modo que las diferencias se limitan al empaquetado, la documentacion y la capa MeshStack. Frente al Llama 3.1 70B, el 405B ofrece mayor capacidad pero exige un orden de magnitud mas de memoria. No se dispone de datos de rendimiento comparado para esta distribucion.

## Limitaciones y advertencias

- No es un modelo entrenado por Thox-ai: no hay fine-tuning, RLHF ni evaluacion propia. Cualquier capacidad atribuible al modelo procede del Llama 3.1 405B Instruct de Meta.
- Ausencia total de benchmarks, latencias y metricas de throughput verificadas; la card retira las cifras que circulaban en versiones anteriores por falta de evidencia.
- Riesgo de alucinacion inherente al modelo base, especialmente en tareas de sintesis de documentos largos y analisis factual.
- Sesgos heredados de los datos de entrenamiento de Meta, no auditados en esta distribucion.
- Idiomas: los metadatos solo declaran ingles; el soporte multilingue del modelo base no esta validado en esta configuracion.
- Licencia: se rige por la Llama 3.1 Community License Agreement, no por MIT (la card corrige explicitamente un error anterior). El uso comercial esta sujeto a los terminos de Meta, incluida la clausula de licencia adicional para despliegues a gran escala.
- La capa MeshStack y el hardware ThoxNova se distribuyen por separado de esta descarga; sus condiciones, soporte y madurez no estan documentados aqui.
- El repositorio de Hugging Face no contiene pesos (tamano 0.0 GB); descargar desde el es imprescindible para ejecutar el modelo.
- El hardware requerido (243 GB en Q4_K_M mas cache KV para 128K de contexto) excluye practicamente cualquier entorno de un solo dispositivo de consumo.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/Thox-ai/thox-cluster-deep
- Build ejecutable en Ollama: https://ollama.com/Thox-ai/thox-cluster-deep
- Modelo base en Hugging Face: https://huggingface.co/meta-llama/Llama-3.1-405B-Instruct
- Sitio de Thox: https://thox.ai
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-405B-Instruct/blob/main/LICENSE
