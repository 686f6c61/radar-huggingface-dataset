# patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.3500.5080

## Resumen

webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.3500.5080 es un ajuste fino completo (full fine-tune) del modelo instructivo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de un checkpoint intermedio de un experimento de investigacion orientado a agentes que operan en entornos de compra online, concretamente el benchmark WebShop. El modelo no es un asistente generalista, sino un artefacto de investigacion con un proposito muy acotado: ejecutar tareas de navegacion y compra en un entorno simulado.

El modelo parte de la arquitectura transformer decoder-only de Llama 3.2 con 3.212.749.824 parametros (aproximadamente 3,2 mil millones), licencia Llama 3.2 y pesos en formato safetensors. El checkpoint corresponde al paso 3.500 de un calendario de 5.080 pasos de entrenamiento supervisado (SFT) realizado con LlamaFactory, con un tamano de lote efectivo de 4 filas y una longitud maxima de 4.096 tokens.

Su relevancia es fundamentalmente metodologica: forma parte de la linea de trabajo "imagined-experience" del autor, en la que se combinan filas de expertos del dataset Early Experience de WebShop con filas de reflexion generadas por un modelo de mundo (Qwen3.8-27B) para mejorar el comportamiento agentico. Los resultados reportados son modestos (20,3 de exito y 23,8 de puntuacion en WebShop), lo que lo situa como una pieza de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2 no disponible en la informacion |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, no declarados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion causal estandar. No se introducen modificaciones arquitectonicas: el trabajo se centra en el regimen de entrenamiento y en la composicion del dataset. El entrenamiento se realizo con LlamaFactory en modalidad SFT, con tasa de aprendizaje 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0.

El dataset de la etapa 1 (ILSR) combina dos fuentes mezcladas y barajadas: 15.678 filas de expertos del split Early Experience de WebShop (osunlp/early-experience, webshop/expert_sft.jsonl) y 4.641 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de resultados de MemoSim r3, usando un modelo de mundo Qwen3.8-27B con reglas de dominio S4 (sin U2, D-126) y filtradas con el modelo base (D-108, D-122). En total son 20.319 filas, lo que supone aproximadamente 0,69 epocas en el paso 3.500. El checkpoint publicado es un snapshot intermedio: el estado del optimizador permanece en la maquina de entrenamiento y no se distribuye. El directorio `resume/` del repositorio contiene la configuracion exacta, los hashes del dataset y el commit de git.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados de Llama-3.2-3B-Instruct.
- Ejecucion de tareas agenticas en el entorno WebShop: navegacion por catalogo, busqueda de productos, seleccion de opciones y finalizacion de compra.
- Razonamiento multi-paso dentro de la interaccion con el entorno (hasta 15 pasos por episodio en la evaluacion reportada).
- Aprendizaje por imitacion de trayectorias de expertos mas reflexiones sinteticas, orientado a mejorar la politica del agente.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion; se infiere del modelo base pero no esta documentado para este checkpoint.
- Capacidades multilingues: no declaradas en la model card.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en agentes para entornos web: el modelo sirve como politica de referencia para experimentos de WebShop, permitiendo comparar variantes de dataset (expertos frente a expertos mas reflexiones) bajo el mismo esquema de SFT.
- Reproducibilidad de experimentos: al incluir `resume/` con configuracion, hashes y commit, permite replicar el entrenamiento y auditar la composicion exacta de los datos.
- Estudio de aprendizaje por imitacion con datos sinteticos: util para analizar como afectan las filas de reflexion generadas por un modelo de mundo al rendimiento del agente en tareas de compra.
- Punto de partida para ajustes posteriores: al ser un snapshot intermedio de un full fine-tune, puede usarse como inicializacion para continuar el entrenamiento o para experimentar con otras etapas.
- Evaluacion de agentes en entornos simulados: integrable en pipelines tipo verl-agent para medir exito y puntuacion con semillas y productos sinteticos controlados.
- Analisis de degradacion respecto al modelo base: permite estudiar que capacidades generales se conservan o se pierden tras un ajuste fino intensivo en un dominio estrecho.

## Benchmarks y rendimiento

Evaluacion reportada por el autor en WebShop: 256 episodios generados como validacion de verl-agent (semillas 1000+, 1.000 productos, objetivos sinteticos), 15 pasos por episodio, temperatura 0,4, pesos en la actualizacion 3.500 de 5.080.

| Metrica | Valor |
|---|---|
| Exito (success) | 20,3 |
| Puntuacion (score) | 23,8 |
| Episodios evaluados | 256 |
| Pasos por episodio | 15 |
| Temperatura | 0,4 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,5-7 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto de 4.096 tokens conviene reservar 10-12 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: A100, H100 o L40S para evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) y en tarjetas de 8 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama previa conversion a GGUF (no publicada), y el stack de verl-agent para evaluacion agentica.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimR3S4 (este) | 3,21 B | 4.096 (entrenamiento) | Agente WebShop, SFT con expertos + reflexiones | llama3.2 | Hugging Face, 25 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 K (nativo) | Asistente generalista | llama3.2 | Hugging Face, ampliamente disponible |
| osunlp/early-experience (politicas WebShop) | no disponible | no disponible | Agente WebShop con datos de expertos | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de benchmarks no esta disponible.

## Limitaciones y advertencias

- Modelo de investigacion: es un snapshot intermedio (paso 3.500 de 5.080) y no un checkpoint final; el rendimiento puede no representar el del entrenamiento completo.
- Rendimiento modesto: 20,3 de exito en WebShop indica que la politica falla en la mayoria de episodios, por lo que no es adecuado para uso autonomo en compras reales.
- Dominio muy estrecho: entrenado exclusivamente con datos de WebShop; fuera de ese entorno es probable que degrade hacia el comportamiento del modelo base o genere respuestas incoherentes.
- Riesgo de alucinacion: heredado de Llama 3.2 y potenciado por el ajuste en un dominio concreto; puede inventar productos, precios o acciones no validas en el entorno.
- Sesgos: no documentados por el autor; se heredan los del modelo base y los del dataset Early Experience, sin analisis de sesgo publicado.
- Datos sinteticos: parte del entrenamiento usa reflexiones generadas por Qwen3.8-27B, lo que puede introducir errores sistematicos del modelo de mundo.
- Licencia Llama 3.2: impone restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); es necesario revisar los terminos antes de cualquier despliegue.
- Idiomas: no se declaran capacidades multilingues especificas para este checkpoint.
- Sin variantes cuantizadas oficiales: la conversion a GGUF u otros formatos corre a cargo del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.3500.5080
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de expertos WebShop: https://huggingface.co/datasets/osunlp/early-experience
- Documentacion de Llama 3.2: https://www.llama.com/
