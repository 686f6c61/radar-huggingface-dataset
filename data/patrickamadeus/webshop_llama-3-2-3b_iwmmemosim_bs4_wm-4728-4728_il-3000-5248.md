# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.3000.5248

## Resumen

El modelo `webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.3000.5248` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` desarrollado por el usuario `patrickamadeus` para la tarea de compra online simulada WebShop. Se trata de un checkpoint intermedio (paso 3.000 de un calendario de 5.248) entrenado en dos etapas: primero como modelo del mundo (world model) sobre 18.911 filas de transiciones (estado, accion) a siguiente observacion, y despues con 15.678 filas expertas del conjunto Early Experience de WebShop.

El modelo tiene 3.606.752.256 parametros y un tamaño de repositorio de 7,2 GB en formato safetensors. Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto de investigacion para reproducir experimentos de agentes de compra online con memoria simulada (IWMmemosim). La model card reporta un resultado de exito del 27,3 y puntuacion de 45,6 en 256 episodios de WebShop, aunque el checkpoint subido no ha completado el calendario de entrenamiento de la segunda etapa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.2, decoder-only) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.606 millones de parametros. El ajuste fino es completo (full fine-tune) mediante LlamaFactory SFT, con learning rate 1e-5, calendario coseno con 3 % de warmup por etapa, precision bf16, AdamW 8-bit paginado, longitud maxima de 4.096 tokens y semilla 0.

El entrenamiento consta de dos etapas. La etapa 1 (`WM.4728.4728`) entrena al modelo como world model con 18.911 filas que mapean (estado, accion) a la siguiente observacion, combinando transiciones expertas reales con alternativas generadas por Llama-3.2-3B-Instruct usando MemoSim r2 (Qwen3.8-27B-FP8 con memoria completa). Esta etapa se completa en 4.728 pasos (1,00 epocas). La etapa 2 (`IL.3000.5248`) entrena con 15.678 filas expertas del conjunto `osunlp/early-experience` (`webshop/expert_sft.jsonl`), pero el checkpoint subido es una instantanea en el paso 3.000 de un calendario de 5.248 (0,77 epocas), por lo que el ajuste no ha concluido. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento en el dominio especifico de WebShop (compra online simulada).
- Modelado del mundo: prediccion de la siguiente observacion dado un estado y una accion.
- Ejecucion de politicas de agente para tareas de compra con objetivos sinteticos.
- Seguimiento de instrucciones heredado de Llama-3.2-3B-Instruct.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito (thinking): no disponible.

## Casos de uso

- Investigacion en agentes de compra online: el modelo sirve como politica base para evaluar estrategias de navegacion y seleccion de productos en el entorno WebShop, con 256 episodios y objetivos sinteticos como protocolo de validacion.
- Modelado del mundo para planificacion: al predecir la siguiente observacion a partir de (estado, accion), puede integrarse en bucles de planificacion basados en simulacion interna antes de ejecutar acciones reales.
- Reproducibilidad de experimentos: el repositorio incluye `resume/` con la configuracion exacta, hashes de datasets y commit de git, lo que permite reproducir la rama `repro/srreal` del proyecto `imagined-experience`.
- Ablaciones de memoria simulada: al ser una de las ramas del estudio IWMmemosim, se usa para comparar el efecto de memorias simuladas frente a otras variantes del mismo run.
- Generacion de datos sinteticos de transiciones: las alternativas generadas por el modelo base con MemoSim r2 alimentan el entrenamiento del world model, y este checkpoint puede reutilizarse para generar nuevas transiciones.
- Fine-tuning posterior en tareas de agente: al estar inicializado desde Llama-3.2-3B-Instruct y entrenado con SFT sobre datos de agente, puede servir como punto de partida para otros entornos de decision secuencial.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Contexto |
|---|---|---|---|
| WebShop (256 episodios, seeds 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4) | Success | 27,3 | Checkpoint en el paso 3.000 de 5.248 |
| WebShop (mismas condiciones) | Score | 45,6 | Checkpoint en el paso 3.000 de 5.248 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB (no se proporcionan cuantizaciones oficiales en el repositorio).
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16, y en tarjetas de 8 GB si se cuantiza a 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan o carguen los pesos safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMmemosim (este) | 3.606 M | 4.096 | Success 27,3 / Score 45,6 | llama3.2 | Hugging Face, 25 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.606 M | 128.000 (modelo base) | no disponible | llama3.2 | Hugging Face, publico |
| Politicas expertas de WebShop (osunlp/early-experience) | no disponible | no disponible | no disponible | no disponible | Hugging Face / GitHub |

La comparativa con alternativas de la misma categoria (agentes WebShop) no esta disponible en la informacion proporcionada. El modelo base Llama-3.2-3B-Instruct es el unico comparable directo por parametros y linaje.

## Limitaciones y advertencias

- Checkpoint intermedio: la etapa 2 esta en el paso 3.000 de 5.248 (0,77 epocas), por lo que el rendimiento puede mejorar al completar el calendario.
- Dominio muy restringido: entrenado exclusivamente para WebShop; no es adecuado para tareas generales de texto, codigo o matematicas.
- Riesgo de alucinacion en la prediccion de observaciones: el world model puede generar transiciones no realistas, especialmente fuera de la distribucion de los datos expertos.
- Sesgos: no se documentan sesgos especificos, pero el modelo hereda los del base Llama-3.2-3B-Instruct y los del dataset Early Experience.
- Idiomas: no se especifican idiomas soportados; se asume ingles por el dataset y el modelo base.
- Licencia llama3.2: permite uso comercial con condiciones (atribucion, aviso de construccion con Llama, politica de uso aceptable); es necesario revisar los terminos completos antes de produccion.
- Estado del repositorio: no incluye el estado del optimizador; solo pesos y carpeta `resume/` con configuracion, hashes y commit.
- Uso en produccion: no recomendado sin evaluacion adicional, dado el bajo numero de descargas (25), la ausencia de pipeline declarado y la falta de datos de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.3000.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Rama de reproduccion: `repro/srreal` en el repositorio anterior
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset Early Experience (WebShop): `osunlp/early-experience` (`webshop/expert_sft.jsonl`)
- Documentacion de convenciones de nombres: `HF_UPLOAD.md` en el repositorio del proyecto
