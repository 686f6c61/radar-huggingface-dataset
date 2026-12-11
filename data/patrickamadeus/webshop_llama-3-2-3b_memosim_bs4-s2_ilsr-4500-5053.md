# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.4500.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.4500.5053 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio indica que se trata de un checkpoint intermedio de un entrenamiento orientado a la tarea WebShop (un entorno de compra simulada para agentes), dentro de una ejecución experimental denominada MemoSim, con batch size 4, paso (step) 2 y un esquema de 5.053 pasos totales. El checkpoint publicado corresponde al paso 4.500.

El modelo conserva la arquitectura y el tamano del Llama-3.2-3B-Instruct original (3.606.752.256 parametros segun los safetensors), por lo que hereda las capacidades base de generacion de texto, razonamiento e instrucciones del modelo de Meta. La relevancia de esta publicacion es acotada: se trata de un artefacto de investigacion reproducible (el autor indica que la carpeta `resume/` contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git), no de un modelo listo para produccion ni con una model card descriptiva de capacidades.

No se dispone de informacion sobre el dataset de ajuste, el objetivo exacto del entrenamiento, los hiperparametros mas alla de los inferidos del nombre, ni resultados de evaluacion. La ficha se completa con los datos disponibles y se marcan explicitamente como "no disponible" aquellos que no constan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128K tokens, pero no se confirma que este fine-tune lo preserve) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se incluyen GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Checkpoint | Paso 4.500 de 5.053 (run `srrwsmemoq_s2`, rama `MemoSim`, branch `repro/srreal`) |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct: un transformer decoder-only denso con normalizacion RMSNorm, activacion SwiGLU, atencion con RoPE y grouped-query attention, tal como define Meta para la familia Llama 3.2. El modelo no introduce cambios arquitectonicos propios; el ajuste se aplica sobre los pesos del modelo base.

El entrenamiento corresponde a un fine-tune de instrucciones sobre la tarea WebShop, segun se deduce del nombre del repositorio y de la referencia al proyecto `github.com/patrickamadeus/imagined-experience` (rama `repro/srreal`). El autor indica que se publican solo los pesos, que el estado del optimizador permanece en la maquina de entrenamiento y que la carpeta `resume/` del repositorio contiene la configuracion exacta, los hashes del dataset y el commit de git. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El nombre sugiere un esquema de entrenamiento con memoria simulada (MemoSim) y batch size 4, pero no se detalla su funcionamiento.

## Capacidades

- Generacion de texto e instrucciones: hereda las capacidades del Llama-3.2-3B-Instruct, incluyendo seguimiento de instrucciones en formato conversacional.
- Razonamiento y codigo: no se documentan capacidades especificas adicionales; se asumen las del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el ajuste esta orientado a la tarea WebShop, un entorno de agente con acciones secuenciales, pero no se documenta el formato de interaccion ni el rendimiento.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles; el modelo base es solo texto.

## Casos de uso

- Investigacion en agentes para entornos de compra simulada: el checkpoint puede emplearse para reproducir o comparar el entrenamiento MemoSim sobre WebShop, ya que el autor publica la configuracion y los hashes del dataset.
- Reproducibilidad de experimentos: al tratarse de un paso intermedio (4.500 de 5.053), es util para analizar la evolucion del entrenamiento y comparar checkpoints intermedios frente al final.
- Evaluacion de tecnicas de memoria simulada: el nombre del run sugiere un mecanismo de memoria que puede estudiarse en tareas de decision secuencial con recompensa.
- Fine-tuning posterior como punto de partida: al estar basado en Llama-3.2-3B-Instruct, puede servir como inicializacion para experimentos academicos sobre tareas de agente.
- Analisis de olvido catastrofico: comparar este checkpoint con el modelo base permite medir cuanto se degradan las capacidades generales tras el ajuste especifico.
- Docencia y practicas de ajuste fino: util como ejemplo de publicacion de checkpoints intermedios con metadatos de reproducibilidad.

No se recomienda su uso en produccion ni en aplicaciones de cara al usuario sin una evaluacion previa, dado que no hay model card descriptiva ni resultados de benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16): aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas; habria que generarlas a partir de los safetensors (por ejemplo, con llama.cpp) para reducir requisitos.
- GPU recomendadas: una RTX 4090 (24 GB) o A100/H100 para servir con margen; una RTX 3090 o 4080 tambien seria suficiente en fp16 para inferencia basica.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16; con cuantizacion a 8 bits o 4 bits cabria en GPUs de 8 GB o menos, aunque esas cuantizaciones no estan publicadas.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, previa conversion de los safetensors al formato correspondiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim (este) | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32K tokens (128K en variantes) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128K tokens | MIT | Hugging Face |

La comparacion con alternativas es limitada porque no hay datos de rendimiento de este checkpoint. Frente al modelo base, la unica diferencia documentada es el ajuste sobre WebShop y el checkpoint intermedio; frente a Qwen2.5-3B y Phi-3.5-mini, la licencia llama3.2 es mas restrictiva que Apache 2.0 o MIT para ciertos usos comerciales.

## Limitaciones y advertencias

- Ausencia de model card descriptiva: no se documentan capacidades, formato de prompts, datos de entrenamiento ni evaluacion.
- Riesgo de alucinacion: inherente a los modelos de 3B; sin evaluacion especifica no puede cuantificarse.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de ajuste, que no se describe.
- Contexto e idiomas: no se confirma que el fine-tune preserve la ventana de 128K del modelo base ni el soporte multilingue.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de cualquier despliegue.
- Checkpoint intermedio: al ser el paso 4.500 de 5.053, no es el modelo final del entrenamiento; su rendimiento puede diferir del checkpoint completo.
- Sin cuantizaciones publicadas: requiere conversion manual para despliegue ligero.
- Uso en produccion desaconsejado sin evaluacion previa: cero descargas y cero likes indican que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.4500.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`, segun la model card)
- Paper, blog o demo: no disponibles en la informacion proporcionada.
