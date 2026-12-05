# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.4000.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.4000.5053 es un checkpoint de ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un artefacto de investigación derivado de un proceso de entrenamiento orientado al entorno WebShop (tareas de compra en tienda web simulada), dentro de un proyecto denominado "imagined-experience" alojado en el repositorio github.com/patrickamadeus/imagined-experience. El nombre del checkpoint codifica el brazo experimental ("MemoSim"), el tamano de batch (bs4) y el paso de entrenamiento (4.000 de 5.053).

El modelo conserva la arquitectura y el tamano del Llama-3.2-3B-Instruct original: un transformer decoder-only denso de 3.212.749.824 parametros. El ajuste parece orientado a reforzar el razonamiento multi-paso y la simulacion de memoria en tareas de agente, aunque la model card no documenta ni el dataset exacto ni la metodologia mas alla de referencias al repositorio y a los hashes de configuracion incluidos en la carpeta `resume/`.

La relevancia de esta ficha es limitada en terminos de adopcion practica: el modelo acumula 0 descargas y 0 likes en el momento de la consulta, no declara pipeline ni idiomas, y la documentacion publicada es minima (solo pesos y metadatos de entrenamiento). Debe interpretarse como un checkpoint intermedio de investigacion, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Llama-3.2-3B-Instruct, 128.000 tokens segun el modelo base, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion causal estandar y 3.212 millones de parametros. No se introduce ninguna modificacion arquitectonica documentada: el checkpoint es un fine-tune sobre el modelo base, por lo que conserva el tokenizador, la cabeza de lenguaje y la ventana de contexto del original.

El entrenamiento corresponde al paso 4.000 de un schedule de 5.053 pasos, dentro del run identificado como `NR_RUN=srrwsmemoq`, brazo `MemoSim`, rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience. El batch size es 4 (bs4) y el checkpoint se publica solo con pesos: el estado del optimizador permanece en la maquina de entrenamiento. La carpeta `resume/` contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit git, pero esa informacion no se detalla en la model card. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO o alguna fase de alineamiento adicional.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base Llama-3.2-3B-Instruct.
- Seguimiento de instrucciones conversacionales, dado que el punto de partida es la variante Instruct.
- Razonamiento orientado a agentes y simulacion de memoria, segun el nombre del brazo experimental (`MemoSim`) y el entorno WebShop.
- Soporte de tool calling / function calling: no confirmado en la model card; el modelo base Llama-3.2-3B-Instruct lo soporta, pero el fine-tune no lo documenta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en agentes de compra web: el checkpoint esta entrenado sobre el entorno WebShop, por lo que sirve para reproducir experimentos de navegacion y seleccion de productos en tiendas simuladas, comparando el brazo `MemoSim` con otras variantes del proyecto.
- Reproducibilidad de experimentos: la carpeta `resume/` con configuracion, hashes de dataset y commit git permite reanudar o auditar el entrenamiento en la maquina original, lo que lo hace util para validacion de resultados academicos.
- Estudio de memoria y simulacion en agentes: el nombre del brazo sugiere que el modelo fue ajustado para mantener estado interno o simular experiencias previas; puede emplearse como caso de estudio en papers sobre memoria en LLMs.
- Fine-tuning posterior como punto de partida: al ser un checkpoint intermedio de Llama-3.2-3B-Instruct, puede servir como inicializacion para experimentos que quieran partir de un modelo ya expuesto a tareas de agente.
- Evaluacion comparativa de checkpoints intermedios: util para analizar como evoluciona el rendimiento a lo largo del schedule (paso 4.000 de 5.053) frente al modelo base y al checkpoint final.
- Docencia y divulgacion: ejemplo practico de publicacion de checkpoints de investigacion con metadatos de reproducibilidad (hashes, commit, configuracion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,4 GB solo para pesos (3.212 millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica, 8-10 GB para contextos moderados.
- VRAM estimada en cuantizacion 8 bits: alrededor de 3,2-4 GB; en 4 bits (GGUF Q4_K_M), aproximadamente 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16, y en tarjetas con 4-6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers con accelerate, siempre que se conviertan los pesos safetensors a GGUF para las rutas de CPU/consumer.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.4000.5053 | 3.212 M | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint de investigacion, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3.212 M | 128.000 tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base, con benchmarks publicados por Meta |
| Qwen2.5-3B-Instruct | 3.090 M | 32.768 tokens (128K en variantes) | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y benchmarks publicados |
| Phi-3.5-mini-instruct | 3.800 M | 128.000 tokens | MIT | Hugging Face | Alternativa con licencia permisiva y benchmarks publicados |

## Limitaciones y advertencias

- Modelo de investigacion sin validacion externa: 0 descargas y 0 likes, sin benchmarks ni evaluaciones publicadas.
- La model card no documenta el dataset de entrenamiento, el numero de tokens ni el proceso de alineamiento, lo que impide evaluar sesgos y calidad.
- Riesgo de alucinacion inherente al modelo base Llama-3.2-3B-Instruct, potencialmente agravado por el fine-tune en un dominio especifico (WebShop) sin datos de validacion.
- Idiomas soportados no declarados; se asume el comportamiento multilingue del modelo base, pero no esta confirmado.
- Licencia llama3.2: uso comercial permitido bajo los terminos de la Llama 3.2 Community License, con restricciones (por ejemplo, umbral de 700 millones de usuarios mensuales para licencia adicional) y obligacion de incluir el aviso "Built with Llama".
- Checkpoint intermedio (paso 4.000 de 5.053): no es el modelo final del schedule y puede presentar un rendimiento inferior al checkpoint completo.
- Solo se publican pesos; el estado del optimizador no esta disponible, lo que limita la reanudacion exacta del entrenamiento fuera de la maquina original.
- No apto para produccion sin una evaluacion previa exhaustiva en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.4000.5053
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
