# patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.7000.9976

## Resumen

`patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.7000.9976` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` orientado a la resolucion de tareas del entorno WebShop, un benchmark de compra online simulada donde el modelo debe navegar un catalogo de productos, interpretar instrucciones en lenguaje natural y ejecutar acciones (buscar, seleccionar, comprar) hasta completar un objetivo sintetico. Lo publica el usuario de Hugging Face `patrickamadeus` como parte de su repositorio de investigacion `imagined-experience`.

El checkpoint corresponde al paso 7.000 de un calendario de entrenamiento de 9.976 pasos, es decir, una instantanea intermedia y no el modelo final de la ejecucion. El entrenamiento se realizo con LlamaFactory en modalidad SFT sobre las 15.678 filas expertas publicadas del conjunto Early Experience de WebShop (`osunlp/early-experience`), lo que equivale a 1,79 epocas con un tamano de lote efectivo de 4 filas por actualizacion. El modelo base tiene 3.606.752.256 parametros y una ventana de contexto de 4.096 tokens segun la configuracion de entrenamiento.

Es relevante porque documenta un caso concreto de ajuste de un modelo pequeno (3B) para agentes de decision secuencial en entornos interactivos, con resultados medidos (exito del 40,2 % y puntuacion de 66,9 en 256 episodios de validacion) y trazabilidad completa de la ejecucion (hash de dataset, commit de git y configuracion en la carpeta `resume/`). No obstante, su uso practico esta muy acotado: es un artefacto de investigacion con 26 descargas y sin model card de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles en la informacion proporcionada (heredados de Llama 3.2-3B-Instruct: ingles y otros idiomas oficiales de Llama 3.2) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (tamano del repo: 7,2 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.606.752.256 parametros con atencion causal estandar. No se introducen cambios arquitectonicos respecto al modelo base: no hay mezcla de expertos, ni atencion lineal, ni capas hibridas SSM. La innovacion, si se puede llamar asi, esta en el procedimiento de entrenamiento y en la trazabilidad del experimento, no en la arquitectura.

El entrenamiento se realizo con LlamaFactory en modo SFT, con ajuste completo de pesos, tasa de aprendizaje 1e-5, calendario coseno con un 3 % de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0. Los datos son las 15.678 filas expertas del split `webshop/expert_sft.jsonl` del conjunto `osunlp/early-experience`. El checkpoint publicado corresponde al paso 7.000 de 9.976 del calendario, con lote efectivo de 4 filas por paso, lo que supone 1,79 epocas sobre el conjunto. El estado del optimizador no se sube al Hub; la carpeta `resume/` del repo contiene la configuracion exacta, los hashes del dataset y el commit de git de la ejecucion (`NR_RUN=srrwsillong`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`).

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Llama 3.2-3B-Instruct.
- Ejecucion de tareas de agente en el entorno WebShop: interpretar una instruccion de compra en lenguaje natural, decidir acciones de busqueda y seleccion sobre un catalogo de productos y completar el objetivo en un maximo de 15 pasos por episodio.
- Seguimiento de instrucciones y formato de salida orientado a acciones, adquirido mediante SFT sobre trayectorias expertas del benchmark.
- Capacidad de conversacion multi-turno dentro de la ventana de 4.096 tokens, aunque el entrenamiento especifico se ha realizado sobre episodios de 15 pasos.
- Soporte de tool calling y function calling: no disponible de forma especifica en la informacion proporcionada; el modelo base Llama 3.2-3B-Instruct lo soporta, pero el ajuste no documenta si se ha preservado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think), vision o audio: no disponibles; el modelo base no incluye vision.

## Casos de uso

- Investigacion en agentes de decision secuencial: el modelo sirve como linea base reproducible para comparar estrategias de ajuste (SFT frente a RL, distintas longitudes de episodio o tamanos de lote) en el entorno WebShop, gracias a la trazabilidad completa de configuracion, hashes de dataset y commit de git.
- Evaluacion de ajuste fino de modelos pequenos para entornos interactivos: con 3,6B parametros y una ventana de 4.096 tokens, permite medir cuanto rendimiento de agente se obtiene sin recurrir a modelos de decenas de miles de millones de parametros, y a que coste de GPU.
- Reproduccion de experimentos academicos: al publicar la configuracion exacta en `resume/` y la convencion de nombres en `HF_UPLOAD.md`, el checkpoint permite reproducir el paso 7.000 de la ejecucion `srrwsillong` y verificar los resultados declarados (exito 40,2, puntuacion 66,9 en 256 episodios).
- Analisis de checkpoints intermedios: al tratarse de una instantanea en el paso 7.000 de 9.976, es util para estudiar la curva de aprendizaje del ajuste SFT y detectar si el modelo ya ha saturado o aun mejora con mas pasos.
- Prototipado de asistentes de compra sobre catalogos sinteticos: el modelo puede integrarse en un simulador propio con un catalogo de productos y objetivos generados, siempre que el entorno respete el formato de acciones de WebShop.
- Estudio de datos de entrenamiento expertos: permite analizar como afecta el uso de trayectorias expertas (15.678 filas) a un modelo instruct de 3B, por ejemplo comparando con ajustes sobre datos generados por el propio modelo.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del benchmark WebShop, evaluados sobre 256 episodios extraidos como validacion de `verl-agent` (semillas 1000+, 1.000 productos, objetivos sinteticos), con 15 pasos por episodio y temperatura 0,4:

| Benchmark | Metrica | Valor | Configuracion |
|---|---|---|---|
| WebShop | Tasa de exito | 40,2 | 256 episodios, 15 pasos, temperatura 0,4, checkpoint paso 7.000 de 9.976 |
| WebShop | Puntuacion | 66,9 | 256 episodios, 15 pasos, temperatura 0,4, checkpoint paso 7.000 de 9.976 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks en la informacion disponible. Tampoco se proporcionan resultados de modelos comparables en la misma evaluacion, por lo que no es posible establecer una comparativa numerica directa.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas la memoria de activaciones y la cache KV; en la practica se recomienda reservar entre 10 y 12 GB para secuencias de hasta 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB. No obstante, el autor no publica variantes cuantizadas, por lo que habria que generarlas a partir de los safetensors.
- GPU recomendadas para servicio: A100 40 GB, H100 80 GB o L40S para despliegues con lotes grandes; para uso individual, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) y en tarjetas de 8 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF, y transformers con `AutoModelForCausalLM` para scripts de evaluacion. El repo no incluye configuracion de despliegue especifica.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.7000.9976` | 3,6B | 4.096 tokens | Ajuste SFT para agente WebShop | llama3.2 | Hugging Face, 26 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,2B | 128.000 tokens (modelo base) | Modelo instructivo generalista | llama3.2 | Hugging Face, ampliamente usado |
| `osunlp/early-experience` (datos) | no aplica | no aplica | Conjunto de trayectorias expertas para WebShop | no disponible | Hugging Face |
| `verl-agent` (entorno de evaluacion) | no aplica | no aplica | Framework de evaluacion de agentes | no disponible | Repositorio de investigacion |

No se dispone de datos de rendimiento de estos modelos comparables en WebShop dentro de la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, enfoque y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 7.000 de 9.976), no el modelo final de la ejecucion; su rendimiento puede ser inferior al del checkpoint de cierre del calendario.
- El ajuste esta especializado en WebShop: fuera de ese entorno o de tareas de agente similares, su comportamiento no esta documentado y puede degradarse respecto al modelo base.
- La ventana de contexto utilizada en entrenamiento es de 4.096 tokens, muy inferior a los 128.000 tokens del Llama 3.2-3B-Instruct original; no se recomienda su uso en tareas que requieran contexto largo.
- Riesgo de alucinacion en la seleccion de productos o acciones: el modelo puede inventar identificadores de producto o acciones no validas si el entorno no restringe la salida.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; hereda los del modelo base y los del dataset de trayectorias expertas de WebShop.
- Licencia `llama3.2`: el uso comercial esta sujeto a los terminos de la Llama 3.2 Community License, que incluyen restricciones de atribucion, umbrales de usuarios mensuales y politicas de uso aceptable. Es necesario revisar la licencia antes de cualquier despliegue en produccion.
- El repositorio tiene 26 descargas y 0 likes, sin pipeline declarado ni model card de uso general; es un artefacto de investigacion sin garantias de mantenimiento.
- Los resultados publicados (40,2 de exito y 66,9 de puntuacion) proceden de una evaluacion con 256 episodios, temperatura 0,4 y 15 pasos; no se reportan intervalos de confianza ni evaluaciones con otras temperaturas o longitudes de episodio.
- El estado del optimizador no esta en el Hub: reanudar el entrenamiento desde este checkpoint requiere reconstruir el estado a partir de la configuracion en `resume/`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.7000.9976
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Repositorio de la ejecucion: https://github.com/patrickamadeus/imagined-experience
- Framework de evaluacion de agentes: https://github.com/volcengine/verl (verl-agent)
- Framework de entrenamiento: https://github.com/hiyouga/LLaMA-Factory
