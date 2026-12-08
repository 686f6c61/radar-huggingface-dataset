# patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.1500.5080

## Resumen

webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.1500.5080 es un checkpoint intermedio de ajuste fino (fine-tuning) publicado por el usuario patrickamadeus sobre el modelo base meta-llama/Llama-3.2-3B-Instruct. No se trata de un modelo nuevo entrenado desde cero, sino de una instantanea de pesos correspondiente al paso 1.500 de un calendario de entrenamiento de 5.080 pasos, dentro de una ejecucion denominada NR_RUN=srrwsmemoqr3s4, brazo MemoSimR3S4, en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience.

El nombre del repositorio sugiere un ajuste orientado a tareas de tipo WebShop (navegacion y compra simulada en entornos web) combinado con alguna variante de memoria o simulacion (MemoSim), pero la model card no documenta la composicion del dataset ni la tarea concreta. El checkpoint se publica como "weights only": el estado del optimizador permanece en la maquina de entrenamiento y no se incluye en el repositorio. El subdirectorio resume/ contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git.

Por su naturaleza experimental y su nula traccion (0 descargas, 0 likes en el momento de la consulta), este modelo debe considerarse material de investigacion reproducible mas que un artefacto listo para produccion. Su interes radica en documentar un punto intermedio de un proceso de entrenamiento por refuerzo o simulacion sobre Llama 3.2 3B Instruct, con trazabilidad de configuracion y datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar; el modelo base admite cuantizacion a 8 y 4 bits) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,9 GB |
| Paso de entrenamiento | 1.500 de 5.080 |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, con 3.212.749.824 parametros totales. El checkpoint no modifica la topologia del modelo base; solo actualiza los pesos mediante un proceso de ajuste fino adicional del que la model card no detalla el algoritmo exacto. La nomenclatura MemoSimR3S4 y la referencia al repositorio imagined-experience apuntan a un entrenamiento por simulacion con memoria, posiblemente con aprendizaje por refuerzo o imitacion sobre trayectorias, pero esta informacion no se confirma en la documentacion disponible.

El entrenamiento se ejecuto con un tamano de lote de 4 (bs4) y un calendario total de 5.080 pasos, del cual este repositorio contiene el paso 1.500. La trazabilidad se garantiza mediante el subdirectorio resume/, que almacena la configuracion exacta, los hashes del dataset y el commit de git de la rama repro/srreal. No se especifican el numero de tokens vistos, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Llama-3.2-3B-Instruct.
- Seguimiento de instrucciones conversacionales multi-turno, propia del ajuste instruct del modelo original.
- Capacidad potencial de navegacion y decision en entornos web simulados (WebShop), segun sugiere el nombre del checkpoint, aunque no verificada en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado para este checkpoint concreto; el modelo base Llama-3.2-3B-Instruct lo soporta de forma nativa.
- Capacidades multilingues: no disponibles; el modelo base esta entrenado principalmente en ingles con soporte limitado de otros idiomas.
- Modo de razonamiento extendido (thinking mode): no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion en aprendizaje por refuerzo sobre entornos web: el checkpoint permite reproducir y comparar el estado del modelo en el paso 1.500 frente a otros puntos del calendario, gracias a la configuracion y hashes guardados en resume/.
- Estudio de trayectorias de entrenamiento: util para analizar como evolucionan las capacidades de navegacion y decision a lo largo de los 5.080 pasos planificados, comparando checkpoints intermedios.
- Reproducibilidad experimental: el repositorio incluye commit de git, hashes de dataset y configuracion, lo que facilita replicar el entrenamiento en otra maquina.
- Evaluacion de tecnicas de memoria o simulacion (MemoSim): permite medir el efecto de la variante R3S4 frente a otros brazos del mismo estudio.
- Base para ajuste fino posterior en tareas de agentes web: al partir de Llama-3.2-3B-Instruct, puede reutilizarse como punto de partida en pipelines de investigacion sobre agentes.
- Prototipado de bajo coste en investigacion academica: con 3.200 millones de parametros, es viable en una unica GPU de gama alta para experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 8-10 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 3,5-4 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): aproximadamente 2-2,5 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia en precision completa; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 o cuantizada.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16, y en tarjetas con 4-6 GB en cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors. El formato nativo es safetensors, por lo que requiere conversion a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimR3S4 (este) | 3.212.749.824 | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3.090 millones | 32.768 tokens (hasta 128.000 con configuracion) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.800 millones | 128.000 tokens | MIT | Hugging Face |

La comparativa se limita a parametros, contexto y licencia, ya que no hay datos de rendimiento publicados para este checkpoint. Frente a las alternativas, la principal diferencia es su caracter experimental y la ausencia de evaluacion publica.

## Limitaciones y advertencias

- Checkpoint intermedio: representa el paso 1.500 de 5.080, por lo que no es un modelo final ni esta validado como tal.
- Sin evaluacion publicada: no hay benchmarks, lo que impide conocer su rendimiento real en tareas objetivo.
- Dataset y tarea no documentados: la model card no describe la composicion de los datos ni el objetivo exacto del ajuste.
- Riesgo de alucinacion: inherente a los modelos de 3.000 millones de parametros, especialmente en tareas de razonamiento complejo.
- Sesgos: heredados del modelo base Llama-3.2-3B-Instruct, sin mitigaciones adicionales documentadas.
- Idiomas: no se especifican; se espera un rendimiento predominante en ingles y limitado en castellano.
- Licencia llama3.2: impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; conviene revisar los terminos antes de cualquier despliegue en produccion.
- Sin estado del optimizador: el repositorio no permite reanudar el entrenamiento tal cual; solo contiene pesos y configuracion.
- Traccion nula: 0 descargas y 0 likes, sin comunidad que valide su calidad.
- No apto para produccion sin validacion previa: su uso debe limitarse a investigacion y experimentacion controlada.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.1500.5080
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
