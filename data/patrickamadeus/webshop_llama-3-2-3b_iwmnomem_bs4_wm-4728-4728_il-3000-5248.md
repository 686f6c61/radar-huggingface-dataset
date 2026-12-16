# patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.3000.5248

## Resumen

`webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.3000.5248` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus` en Hugging Face. Se trata de un modelo experimental orientado a la tarea WebShop (compra online simulada), entrenado en dos fases sobre el conjunto de datos Early Experience publicado por `osunlp`: una primera fase de modelado del mundo (world model) sobre 18.911 filas de transiciones (estado, accion) -> siguiente observacion, y una segunda fase de imitacion de experto (IL) sobre 15.678 filas expertas de `expert_sft.jsonl`.

El checkpoint subido corresponde al paso 3.000 de una planificacion de 5.248 pasos en la segunda fase, es decir, un 0,77 de epoca sobre los datos expertos, con una epoca completa ya completada en la fase de world model. El modelo esta pensado como pieza de investigacion reproducible dentro del proyecto `github.com/patrickamadeus/imagined-experience`, no como un modelo generalista de proposito comercial. Su relevancia es acotada: sirve para estudiar como el preentrenamiento con transiciones imaginadas afecta al rendimiento en tareas de agente con memoria desactivada (`MEMOSIM_MEMORY=none`).

Al estar construido sobre Llama-3.2-3B-Instruct, hereda la arquitectura transformer decoder-only de Meta, con 3.606.752.256 parametros totales y una ventana de contexto de 4.096 tokens usada durante el entrenamiento. La licencia es la Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | no disponible (heredados de Llama-3.2-3B-Instruct, no documentados en la ficha) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y aplica un ajuste fino completo (full fine-tune) mediante LlamaFactory SFT. La primera fase, etiquetada `WM.4728.4728`, entrena al modelo como world model sobre 18.911 filas de transiciones (estado, accion) -> siguiente observacion, combinando transiciones expertas con observaciones reales y alternativas generadas por el propio Llama-3.2-3B-Instruct sin memoria (`MEMOSIM_MEMORY=none`). Esta fase completa exactamente una epoca (4.728 pasos de 4.728). La segunda fase, `IL.3000.5248`, entrena sobre 15.678 filas expertas de `osunlp/early-experience` (`webshop/expert_sft.jsonl`) y se detiene en el paso 3.000 de 5.248, lo que equivale a 0,77 epocas.

Los hiperparametros documentados son: learning rate 1e-5, planificador coseno con un 3 % de warmup por fase, precision bf16, optimizador paged AdamW 8-bit, longitud maxima de 4.096 tokens y semilla 0. El lote efectivo es de 4 filas por paso (un paso = una actualizacion del optimizador). El autor indica que solo se publican los pesos; el estado del optimizador permanece en la maquina de entrenamiento, y la carpeta `resume/` del repositorio contiene la configuracion exacta, los hashes del dataset y el commit de git. La ejecucion se identifica como `NR_RUN=srrwsabnomem`, brazo `IWM`, rama `repro/srreal`.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados del modelo base Llama-3.2-3B-Instruct.
- Modelado de transiciones de entorno: dado un estado y una accion, predecir la siguiente observacion (fase world model).
- Ejecucion de politicas de agente para la tarea WebShop: seleccion de acciones de compra en un simulador de comercio electronico.
- Razonamiento multi-paso dentro de episodios de hasta 15 pasos, segun la evaluacion reportada por el autor.
- Soporte de tool calling y function calling: no documentado en la ficha del modelo (heredado potencialmente del base, sin verificar).
- Capacidades multilingues: no documentadas en la ficha del modelo.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre world models en agentes: el checkpoint permite reproducir la ablacion del brazo `IWMnomem` del proyecto `imagined-experience` y comparar el efecto de las transiciones imaginadas frente a transiciones expertas reales en el rendimiento de WebShop.
- Evaluacion de politicas de compra simulada: sirve para medir tasas de exito y puntuacion en episodios WebShop con 1.000 productos y objetivos sinteticos, tal como reporta el autor (256 episodios, semillas 1000+, 15 pasos, temperatura 0,4).
- Estudio de ajuste fino en dos fases (world model + imitation learning): el modelo documenta una receta concreta con hiperparametros, planificador y configuracion reproducible, util para replicar el pipeline en otros entornos.
- Analisis de degradacion por snapshot intermedio: al ser un checkpoint al 57 % de la segunda fase (3.000 de 5.248 pasos), permite estudiar la curva de aprendizaje y el efecto de detener el entrenamiento antes de completar la planificacion.
- Base para experimentos de memoria en agentes: el autor entrena con `MEMOSIM_MEMORY=none`, por lo que el checkpoint es un punto de partida para comparar variantes con memoria activada en el mismo simulador.
- Referencia para pipelines de SFT con LlamaFactory: la configuracion (lr 1e-5, coseno con 3 % warmup, bf16, paged AdamW 8-bit, contexto 4.096) puede reutilizarse como plantilla en tareas de agentes con datos de transiciones.

## Benchmarks y rendimiento

El autor reporta una unica evaluacion en WebShop, con 256 episodios extraidos de la validacion de `verl-agent` (semillas 1000+, 1.000 productos, objetivos sinteticos), 15 pasos y temperatura 0,4, usando los pesos del paso 3.000 de 5.248:

| Benchmark | Metrica | Valor |
|---|---|---|
| WebShop (256 episodios, 15 pasos, temp. 0,4) | Success rate | 28,5 |
| WebShop (256 episodios, 15 pasos, temp. 0,4) | Score | 44,4 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB de pesos mas overhead de activaciones y cache KV; el tamano del repositorio es de 7,2 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (estimaciones a partir del numero de parametros, no documentadas por el autor).
- GPU recomendadas para bf16: A100 40 GB, H100 80 GB o L40S para servir en produccion; en consumer, una RTX 4090 (24 GB) o RTX 3090 (24 GB) permiten inferencia holgada en bf16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion de 8 bits o 4 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors; el autor no documenta ninguna configuracion de despliegue concreta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMnomem (este) | 3,6 B | 4.096 | Success 28,5 / Score 44,4 (256 episodios) | Llama 3.2 | Hugging Face, 25 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,6 B | 128.000 (segun ficha de Meta) | no disponible en la informacion proporcionada | Llama 3.2 | Hugging Face, ampliamente descargado |
| Otros checkpoints del proyecto `imagined-experience` (brazos alternativos) | 3,6 B | 4.096 | no disponible | Llama 3.2 | Repositorio del autor, no verificados en esta busqueda |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Llama-3.2-3B-Instruct, hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinacion: no evaluado; el modelo esta especializado en WebShop y su comportamiento fuera de ese dominio no esta caracterizado.
- Limitaciones de contexto: el entrenamiento uso 4.096 tokens como longitud maxima, por debajo de la ventana nativa de Llama-3.2-3B-Instruct; el rendimiento con contextos mas largos no esta verificado.
- Limitaciones de idioma: la ficha no documenta idiomas soportados; los datos de entrenamiento (WebShop, `expert_sft.jsonl`) son en ingles, por lo que el uso en castellano no esta garantizado.
- Restricciones de licencia: Llama 3.2 Community License; el uso comercial esta sujeto a los terminos de Meta, incluida la politica de uso aceptable y los requisitos de atribucion.
- Checkpoint intermedio: los pesos corresponden al paso 3.000 de 5.248 en la segunda fase (0,77 epocas), no a un modelo convergido; el autor no publica resultados del checkpoint final.
- Reproducibilidad: el estado del optimizador no se publica; la configuracion y los hashes del dataset estan en la carpeta `resume/` del repositorio, pero no se verifica su contenido en esta ficha.
- Uso previsto: modelo de investigacion con 25 descargas y 0 likes; no hay evidencia de validacion en produccion ni de soporte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.3000.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset Early Experience (osunlp): no se proporciona URL directa en la informacion disponible; el autor referencia `osunlp/early-experience` y el fichero `webshop/expert_sft.jsonl`.
- Simulador de evaluacion: `verl-agent` (validacion con semillas 1000+, 1.000 productos, objetivos sinteticos); no se proporciona URL directa.
