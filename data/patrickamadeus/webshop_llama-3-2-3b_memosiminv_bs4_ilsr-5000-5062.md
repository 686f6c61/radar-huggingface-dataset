# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.5000.5062

## Resumen

webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.5000.5062 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo esta especializado en la resolucion de tareas del benchmark WebShop, un entorno de compras online en el que un agente debe navegar por un catalogo de productos y completar objetivos de compra expresados en lenguaje natural. No se trata de un modelo de proposito general, sino de un artefacto de investigacion ligado a un experimento concreto de aprendizaje por imitacion y reflexion.

El nombre del repositorio codifica toda la genealogia del entrenamiento: benchmark (webshop), modelo base (Llama-3.2-3B), brazo experimental (MemoSimInv), tamano de batch (bs4) y etapa de entrenamiento (ILSR.5000.5062, es decir, paso 5.000 de una programacion de 5.062 pasos). Los pesos corresponden a una instantanea tomada al 99 % del entrenamiento, no al checkpoint final. El autor conserva el estado del optimizador en su maquina y solo publica los pesos junto con un directorio `resume/` que contiene la configuracion exacta, los hashes del dataset y el commit de git.

La relevancia de este modelo es acotada: sirve como referencia reproducible para quienes investigan agentes basados en modelos de lenguaje en entornos interactivos, y como evidencia empirica de que un modelo de 3.200 millones de parametros, ajustado con datos expertos y de reflexion, alcanza un 45,3 % de exito en WebShop. No esta pensado para uso en produccion ni para tareas fuera del entorno WebShop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 3.200 millones de parametros, un transformer decoder-only denso con atencion causal estandar. El ajuste fino es completo (no LoRA ni adaptadores), realizado con LlamaFactory en SFT, con tasa de aprendizaje 1e-5, programacion coseno con un 3 % de warmup por etapa, precision bf16, AdamW paginado de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El batch efectivo es de 4 filas por paso, lo que da un total de 20.246 filas recorridas en 5.062 pasos (aproximadamente 0,99 epocas).

Los datos de entrenamiento combinan dos fuentes: 15.678 filas expertas publicadas en osunlp/early-experience (webshop/expert_sft.jsonl) y 4.568 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de resultados del modelo del mundo MemoSim (ronda 2). Las alternativas invalidas se muestran como la pagina sin cambios (MEMOSIM_INVALID=unchanged, decision D-125) y el conjunto se filtra con el modelo base (decisiones D-108 y D-122). Las filas expertas y de reflexion se mezclan y barajan conjuntamente en la etapa ILSR. El brazo experimental se denomina MemoSimInv y pertenece a la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Llama-3.2-3B-Instruct.
- Navegacion interactiva en el entorno WebShop: busqueda de productos, seleccion de opciones y finalizacion de compras a partir de objetivos en lenguaje natural.
- Razonamiento multi-paso dentro de una sesion de compra (hasta 15 pasos por episodio en la evaluacion).
- Aprendizaje por imitacion de trayectorias expertas y de reflexiones sinteticas generadas por un modelo del mundo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible; el modelo no declara capacidades multimodales.

## Casos de uso

- Investigacion en agentes para entornos interactivos: el modelo sirve como linea base reproducible para comparar estrategias de aprendizaje por imitacion y reflexion en WebShop, gracias a que el autor documenta configuracion, hashes de dataset y commit exacto.
- Reproduccion de experimentos: al incluir el directorio `resume/` con la configuracion y los hashes, permite replicar el entrenamiento y verificar los resultados reportados (45,3 de exito y 63,5 de puntuacion).
- Evaluacion de modelos del mundo: las filas de reflexion se generaron con Qwen3.8-27B-FP8 a partir de resultados de MemoSim, de modo que el modelo permite medir el impacto de ese modelo del mundo en el rendimiento del agente.
- Estudio de ajuste fino completo en modelos pequenos: con 3.200 millones de parametros y un presupuesto de 5.062 pasos a batch 4, es un caso util para analizar la eficiencia de datos en SFT.
- Generacion de trayectorias sinteticas: el modelo puede emplearse para producir rollouts de compra que alimenten posteriores etapas de entrenamiento o de evaluacion.
- Analisis de robustez ante alternativas invalidas: el tratamiento MEMOSIM_INVALID=unchanged permite estudiar como aprende el agente a descartar opciones no validas en el catalogo.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden a la evaluacion en WebShop descrita en la model card: 256 episodios generados con el validador de verl-agent (semillas 1000+, 1.000 productos, objetivos sinteticos), 15 pasos por episodio y temperatura 0,4. Los pesos evaluados son los del update 5.000 de 5.062.

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop | Tasa de exito | 45,3 |
| WebShop | Puntuacion | 63,5 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas de proposito general, ni comparaciones directas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos (3.212.749.824 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5 GB de pesos; en 4 bits, alrededor de 2 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o RTX A6000 para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y con holgura en 12-16 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; el repositorio solo incluye safetensors.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.5000.5062 | 3.212.749.824 | 4.096 | WebShop (agente de compras) | llama3.2 | Hugging Face, 20 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 (modelo base) | Proposito general | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen3.8-27B-FP8 (generador de reflexiones) | no disponible | no disponible | Modelo del mundo / generacion | no disponible | no disponible |

La comparacion con el modelo base es la mas informativa: comparten arquitectura y numero de parametros, pero el ajuste reduce la ventana de contexto efectiva a 4.096 tokens y lo especializa en WebShop. No se dispone de datos para comparar el rendimiento de WebShop con otros agentes publicados.

## Limitaciones y advertencias

- Modelo de investigacion: es una instantanea intermedia (paso 5.000 de 5.062), no el checkpoint final; el autor no garantiza que sea el mejor punto de la programacion.
- Dominio muy restringido: esta entrenado exclusivamente para WebShop y su rendimiento fuera de ese entorno no esta caracterizado.
- Ventana de contexto limitada a 4.096 tokens, muy inferior a los 128.000 del modelo base, lo que restringe conversaciones largas y documentos extensos.
- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Llama 3.2 hereda los sesgos del modelo base, no documentados en esta ficha.
- Riesgo de alucinacion: no evaluado; en tareas de agente, una alucinacion puede traducirse en acciones invalidas sobre el catalogo.
- Idiomas soportados: no declarados; la evaluacion se realizo en el entorno WebShop en ingles.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y de redistribucion que deben consultarse antes de cualquier despliegue; el modelo base tambien esta sujeto a ellas.
- Solo se publican pesos: el estado del optimizador no esta incluido, por lo que reanudar el entrenamiento exactamente desde este punto no es posible sin la maquina del autor.
- Trazabilidad dependiente de un repositorio externo: la configuracion, los hashes y las decisiones estan en github.com/patrickamadeus/imagined-experience; si ese repositorio desaparece, la reproducibilidad se pierde.
- Sin datos de cuantizacion publicados: no hay versiones GGUF ni cuantizadas oficiales, lo que obliga a generarlas localmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.5000.5062
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Convencion de nombres y campos de subida: HF_UPLOAD.md en github.com/patrickamadeus/imagined-experience
- Documentacion de diseno: report/DESIGN.md (Amendment 2026-11-30) en el repositorio del experimento
- Registro de decisiones: report/DECISIONS.md (D-107, D-108, D-122, D-125) en el repositorio del experimento
