# patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.2000.5248

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre el entorno WebShop, un benchmark de compras online. Lo publica el usuario `patrickamadeus` como parte del proyecto `imagined-experience`, una linea de trabajo sobre modelos del mundo ("world models") y aprendizaje por imitacion aplicados a tareas de agentes. El modelo combina dos etapas de entrenamiento: primero un modelo del mundo que predice la siguiente observacion a partir de estado y accion, y despues un ajuste con transiciones expertas de WebShop.

El checkpoint subido corresponde al paso 2.000 de una planificacion de 5.248 pasos en la segunda etapa (aproximadamente 0,51 epocas sobre 15.678 filas expertas), por lo que no es un modelo final sino una instantanea a mitad de entrenamiento. La relevancia es acotada: sirve como evidencia reproducible de un experimento de investigacion concreto, no como modelo de proposito general. No se han publicado datos de arquitectura propios mas alla de los heredados de Llama 3.2 3B Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, ajuste fino completo) |
| Parametros totales | 3.606.752.256 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); contexto nativo de Llama 3.2 3B Instruct: 128.000 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors bf16; cuantizacion no documentada) |
| Idiomas soportados | no disponibles (heredados de Llama 3.2: 8 idiomas oficiales, no verificados para este checkpoint) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Etapas de entrenamiento | 2 (world model 6.215/6.215 pasos; imitation learning 2.000/5.248 pasos) |
| Descargas / likes | 29 / 0 |
| Fecha de creacion | 2026-12-12 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: un transformer decoder-only con atencion por grupos (GQA), RoPE y normalizacion RMSNorm, entrenado originalmente por Meta con un contexto nativo de 128.000 tokens. Este repositorio aplica un ajuste fino completo con LlamaFactory en precision bf16, tasa de aprendizaje 1e-5, programacion coseno con 3 % de warmup por etapa, AdamW de 8 bits con paginacion, longitud maxima de 4.096 tokens y semilla 0.

El entrenamiento se divide en dos etapas documentadas en el nombre del modelo. La primera (`WM.6215.6215`) usa 24.860 filas de "modelo del mundo": pares (estado, accion) que predicen la siguiente observacion real, mezclando transiciones expertas con alternativas propuestas por Llama-3.2-3B-Instruct y sus resultados reales; se completan 6.215 pasos, equivalentes a 1,00 epoca. La segunda (`IL.2000.5248`) usa 15.678 filas expertas de `osunlp/early-experience` (`webshop/expert_sft.jsonl`) y se detiene en el paso 2.000 de 5.248 (0,51 epocas). Un paso equivale a una actualizacion del optimizador con 4 filas efectivas (batch 4). El estado del optimizador no se incluye en el repositorio; solo se publican los pesos y la carpeta `resume/` con configuracion, hashes del dataset y commit.

## Capacidades

- Generacion de texto autoregresiva en el dominio de WebShop (instrucciones de compra, acciones sobre el entorno).
- Prediccion de la siguiente observacion dado un estado y una accion (capacidad de modelo del mundo aprendida en la primera etapa).
- Seguimiento de instrucciones basicas heredado de Llama 3.2 3B Instruct, aunque el ajuste lo especializa hacia el dominio.
- Razonamiento de multiples pasos dentro de episodios de agente (hasta 15 pasos por episodio en la evaluacion).
- Capacidades multilingues: no verificadas para este checkpoint; heredadas teoricamente de Llama 3.2 (8 idiomas oficiales).
- Tool calling / function calling: no documentado para este checkpoint.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision y audio: no disponibles (Llama 3.2 3B Instruct es solo texto).

## Casos de uso

- Investigacion en modelos del mundo para agentes: el checkpoint permite reproducir y analizar la primera etapa (prediccion de transiciones estado-accion) en el entorno WebShop, util para estudiar como un modelo pequeno aprende dinamica de entorno.
- Evaluacion de aprendizaje por imitacion en entornos web: sirve para comparar checkpoints intermedios (paso 2.000 de 5.248) frente al modelo final y medir la curva de exito y puntuacion en WebShop.
- Generacion de trayectorias sinteticas de compra: el modelo puede producir secuencias de acciones plausibles sobre catalogo WebShop, utiles como datos de aumento para entrenar otros agentes.
- Reproduccion de experimentos de investigacion: junto con `resume/` (configuracion, hashes, commit) permite replicar el ajuste con LlamaFactory en entornos academicos con una sola GPU de 24 GB.
- Linea base para comparativas de agentes: al estar evaluado con el protocolo de `verl-agent` (256 episodios, semillas 1000+, 1.000 productos, 15 pasos, temperatura 0,4), sirve como referencia en estudios de agentes de compra.
- Aprendizaje de politicas con refuerzo posterior: el checkpoint intermedio puede inicializar etapas de RL o DPO sobre WebShop sin partir del modelo base de Meta.
- Docencia y replicacion de pipelines de fine-tuning completo: demuestra un flujo completo con dos etapas, nombres de checkpoint trazables y publicacion solo de pesos.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| WebShop success rate | 10,2 | 256 episodios, semillas 1000+, 1.000 productos, metas sinteticas, 15 pasos, temperatura 0,4 |
| WebShop score | 31,7 | Mismo protocolo; pesos en la actualizacion 2.000 de 5.248 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,2 GB solo de pesos, mas overhead de activaciones y cache KV; en torno a 9-12 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, unos 2-2,5 GB (no documentada por el autor).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluacion a escala; RTX 4090 o RTX 3090 (24 GB) suficientes para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantizacion, en GPUs de 8-12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversion a GGUF, no incluida en el repo), Ollama (previa conversion), transformers con safetensors.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (webshop_Llama-3.2-3B_IWMreal) | 3,6 B | 4.096 en entrenamiento (128.000 nativo) | success 10,2; score 31,7 | llama3.2 | Hugging Face, 29 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | no disponible | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente WebShop de `osunlp/early-experience` | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Agentes basados en verl-agent | no disponible | no disponible | no disponible | no disponible | GitHub |

La comparativa cuantitativa con alternativas no esta disponible en la informacion proporcionada; el modelo base Llama 3.2 3B Instruct es la referencia natural, pero no hay datos de su rendimiento en WebShop sin ajuste.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.000 de 5.248): el rendimiento puede mejorar o degradarse respecto al modelo final; no debe tratarse como version estable.
- Dominio muy restringido: el ajuste esta especializado en WebShop; su rendimiento fuera de ese entorno no esta documentado y probablemente sea inferior al del modelo base.
- Riesgo de alucinacion: como todo modelo de 3 B de parametros, puede generar acciones u observaciones inventadas; en tareas de agente esto puede traducirse en bucles o acciones invalidas.
- Sesgos: no se ha documentado analisis de sesgos para este checkpoint; hereda los de Llama 3.2 3B Instruct.
- Idioma: no hay evaluacion multilingue; el entrenamiento usa datos en ingles de WebShop.
- Licencia `llama3.2`: impone restricciones de uso comercial y requiere aceptar la licencia de Llama 3.2; revisar los terminos de Meta antes de cualquier despliegue.
- No incluye estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este repositorio sin reconstruir el estado.
- No se han publicado datos de cuantizacion, latencia ni throughput; cualquier despliegue en produccion requiere mediciones propias.
- Repositorio con 29 descargas y 0 likes: sin validacion comunitaria ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.2000.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Entorno WebShop (benchmark): no disponible en la informacion proporcionada
- Herramienta de evaluacion verl-agent: no disponible en la informacion proporcionada
