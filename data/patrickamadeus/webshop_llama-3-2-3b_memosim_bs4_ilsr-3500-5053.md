# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.3500.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.3500.5053 es un ajuste fino completo (full fine-tune) del modelo instructivo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus en el marco de su proyecto de investigacion imagined-experience. El modelo esta especializado en la resolucion de tareas de compra online dentro del entorno WebShop, un benchmark de agentes que simula una tienda electronica con objetivos sinteticos y un catalogo de 1.000 productos. No se trata de un modelo de proposito general, sino de un checkpoint de investigacion orientado a evaluar estrategias de entrenamiento con datos de experiencia (expertos y reflexiones) en tareas de toma de decisiones secuenciales.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.212.749.824 parametros reales y una ventana de contexto de 4.096 tokens segun la configuracion de entrenamiento declarada. El checkpoint publicado corresponde al paso 3.500 de un schedule de 5.053 pasos, es decir, una instantanea intermedia (aproximadamente 0,69 epocas sobre 20.212 filas) de un entrenamiento supervisado que combina 15.678 filas de expertos del dataset Early Experience de WebShop con 4.534 filas de reflexion generadas por un modelo Qwen3.8-27B-FP8 y filtradas con el modelo base.

Su relevancia es acotada pero clara para la comunidad de investigacion en agentes: documenta de forma reproducible (configuracion, hashes de dataset y commit de git en el directorio resume/) un pipeline de SFT con LlamaFactory sobre un entorno de compra, y reporta metricas concretas de exito y puntuacion en WebShop. No esta pensado para uso comercial general ni para despliegue en produccion, sino como artefacto de investigacion reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin evaluacion especifica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion causal estandar, y se somete a un ajuste fino completo (no LoRA) mediante LlamaFactory SFT. La configuracion declarada incluye learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El entrenamiento se ejecuta con un batch efectivo de 4 filas por paso (bs4), lo que implica 5.053 actualizaciones del optimizador para el schedule completo.

Los datos de la primera etapa (ILSR) combinan 15.678 filas de expertos del dataset osunlp/early-experience (webshop/expert_sft.jsonl) con 4.534 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de resultados de la ronda 2 de MemoSim, actuando este ultimo como modelo del mundo. Las filas de reflexion se filtran con el modelo base segun las decisiones D-108 y D-122 del proyecto. El checkpoint publicado corresponde al paso 3.500 de 5.053, es decir, una instantanea intermedia y no el modelo final del schedule. El estado del optimizador no se publica; solo los pesos, junto con la configuracion exacta, los hashes de dataset y el commit de git en el directorio resume/.

La innovacion metodologica del trabajo no reside en la arquitectura (que es la estandar de Llama 3.2), sino en el pipeline de datos: la combinacion de trayectorias de expertos con reflexiones generadas por un modelo mayor y filtradas, orientada a mejorar el comportamiento del agente en WebShop. El nombre del modelo codifica la convencion de nomenclatura del proyecto (benchmark, modelo, brazo experimental, batch, etiqueta y pasos).

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas de compra online (busqueda de productos, seleccion de atributos, finalizacion de pedidos).
- Ejecucion de politicas de agente multi-paso dentro del entorno WebShop, con hasta 15 pasos por episodio segun la evaluacion reportada.
- Ajuste especifico sobre trayectorias de expertos y reflexiones, lo que le confiere comportamiento orientado a objetivos en el catalogo de WebShop.
- Capacidades heredadas del modelo base Llama 3.2 3B Instruct: generacion de texto general, respuesta a instrucciones y soporte basico de codigo, sin evaluacion especifica en esta ficha.
- Soporte de tool calling / function calling: no documentado en la informacion disponible para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: si, en el contexto acotado de WebShop (15 pasos, temperatura 0,4).
- Capacidades multilingues: no evaluadas; se heredan las del modelo base sin garantia.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en agentes de compra: el modelo sirve como politica de referencia para reproducir los resultados de WebShop (28,1 de exito, 38,6 de puntuacion) y comparar variantes de entrenamiento con datos de experiencia.
- Evaluacion de pipelines de datos sinteticos: permite estudiar el efecto de mezclar filas de expertos con reflexiones generadas por un modelo mayor y filtradas, aislando la contribucion de cada componente.
- Reproducibilidad de experimentos: al publicarse configuracion, hashes y commit de git, el checkpoint se usa para replicar el paso 3.500 de un schedule mayor y analizar la curva de aprendizaje.
- Baseline para ajuste fino en entornos simulados: util para comparar estrategias de SFT (LoRA frente a full fine-tune, distintos learning rates, distintos filtrados) sobre el mismo entorno WebShop.
- Estudio de comportamiento de agentes con contexto limitado: con 4.096 tokens de ventana, es adecuado para analizar como afecta la compression del historial de interacciones a la tasa de exito.
- Docencia y demostraciones de agentes LLM: el modelo puede desplegarse en un entorno controlado para mostrar toma de decisiones secuencial en una tienda sintetica, sin riesgos de produccion.
- Analisis de alucinacion en agentes: al ser un modelo pequeno especializado, sirve para medir la frecuencia de acciones invalidas o productos inexistentes en el catalogo.

## Benchmarks y rendimiento

Evaluacion reportada por el autor en WebShop: 256 episodios muestreados como validacion de verl-agent (semillas 1000+, 1.000 productos, objetivos sinteticos), 15 pasos, temperatura 0,4. Pesos en la actualizacion 3.500 de 5.053.

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop | Tasa de exito (success) | 28,1 |
| WebShop | Puntuacion (score) | 38,6 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de proposito general para este checkpoint, ni comparaciones directas con modelos alternativos en el mismo entorno.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,2 GB de pesos; en 4 bits, alrededor de 1,6 GB, mas overhead.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para evaluacion a gran escala (256 episodios con multiples semillas); RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 6 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: vLLM o TGI para servir el modelo en bf16; llama.cpp u Ollama si se generan pesos GGUF a partir de los safetensors (no publicados por el autor); transformers con LlamaFactory para evaluacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.3500.5053 | 3,21 B | 4.096 | Agente WebShop (SFT con expertos y reflexiones) | llama3.2 | Hugging Face (24 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 (modelo base) | Proposito general instruct | llama3.2 | Hugging Face (amplia) |
| Modelos de agente WebShop de referencia (p. ej. variantes de osunlp/early-experience) | variable | variable | Agente WebShop | variable | Hugging Face / GitHub |

La comparacion con el modelo base es la mas directa: comparten arquitectura y numero de parametros, pero el checkpoint ajustado reduce el contexto efectivo a 4.096 tokens por la configuracion de entrenamiento y esta especializado en WebShop. No se dispone de resultados de benchmarks de proposito general para este checkpoint que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 3.500 de 5.053, por lo que no representa el modelo final del schedule de entrenamiento.
- Especializacion estrecha: el ajuste esta orientado a WebShop; su rendimiento fuera de ese entorno no esta evaluado y probablemente degrade respecto al modelo base.
- Ventana de contexto limitada a 4.096 tokens por la configuracion de entrenamiento, inferior a la del modelo base Llama 3.2 3B Instruct.
- Riesgo de alucinacion: como agente de compra, puede generar acciones invalidas, productos inexistentes o atributos erroneos dentro del catalogo; no se reportan metricas de este tipo de error.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de expertos y reflexiones, sin analisis especifico.
- Idiomas: no se documenta evaluacion multilingue; el entrenamiento se realiza sobre datos en ingles de WebShop.
- Licencia llama3.2: el uso comercial esta sujeto a la Llama 3.2 Community License, con obligaciones de atribucion ("Built with Llama") y restricciones de la politica de uso aceptable de Meta.
- Estado del optimizador no publicado: solo se distribuyen los pesos, lo que limita reanudar el entrenamiento exactamente desde este punto sin la configuracion adicional.
- Baja adopcion: 24 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente de los resultados reportados.
- No apto para produccion: es un artefacto de investigacion, sin garantias de robustez, seguridad ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.3500.5053
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de expertos: https://huggingface.co/datasets/osunlp/early-experience
- Framework de entrenamiento: https://github.com/hiyouga/LLaMA-Factory
- Entorno de evaluacion: https://github.com/verl-project/verl-agent
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
