# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.5248.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.5248.5248 es un ajuste fino (fine-tune) completo del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio indica que se trata de un experimento de entrenamiento por refuerzo (las siglas SR, ILSR y el identificador de paso 5.248.5248 apuntan a un proceso de optimizacion tipo RL sobre el entorno WebShop) realizado sobre el checkpoint final de una ejecucion de 5.248 pasos con tamano de batch 4 y semilla 2. El autor lo describe como "weights only": unicamente se publican los pesos, mientras que el estado del optimizador permanece en la maquina de entrenamiento.

El modelo hereda la arquitectura y el tokenizador de Llama 3.2 3B Instruct, con 3.606.752.256 parametros reales segun los safetensors del repositorio (7,2 GB en total). No se anade informacion sobre el dataset, la composicion de tokens ni hiperparametros mas alla de la referencia al repositorio de GitHub github.com/patrickamadeus/imagined-experience, rama repro/srreal, y a la carpeta resume/ que contiene la configuracion exacta, los hashes del dataset y el commit de git.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card sustantiva ni evaluaciones publicadas. Resulta util como referencia para reproducir experimentos de RL sobre WebShop con Llama 3.2 3B, pero no esta pensado como modelo de produccion ni como base generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero el fine-tune no lo declara explicitamente) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU, tal como define Meta para la familia Llama 3.2. El fine-tune no modifica la topologia: los safetensors publicados suman 3.606.752.256 parametros, coherentes con el checkpoint base.

El entrenamiento se realizo sobre el checkpoint final de una ejecucion de 5.248 pasos con batch size 4 y semilla 2, bajo el brazo "SRreal" de la rama repro/srreal del repositorio imagined-experience. El nombre del repositorio sugiere un ajuste por refuerzo sobre el entorno WebShop (compra simulada de productos), pero la model card no detalla el algoritmo exacto (PPO, DPO, GRPO u otro), ni el numero de tokens vistos, ni la composicion del dataset, ni si hubo fases de RLHF o DPO adicionales. La carpeta resume/ del repositorio de entrenamiento contiene la configuracion exacta, los hashes del dataset y el commit de git, pero esa informacion no se ha incluido en la model card publicada en Hugging Face.

No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, modos de pensamiento, etc.) mas alla de la herencia directa de Llama 3.2 3B Instruct.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base Llama 3.2 3B Instruct.
- Generacion de codigo y resolucion de problemas matematicos de complejidad media, limitados por el tamano de 3B parametros.
- Soporte de tool calling y function calling, siempre que el fine-tune no haya degradado esta capacidad (no hay evaluacion que lo confirme).
- Capacidad de seguir instrucciones y mantener el formato de chat de Llama 3.2 Instruct.
- Posible especializacion en tareas de compra simulada o interaccion con entornos tipo WebShop, segun el nombre del repositorio, aunque no se documenta el comportamiento resultante.
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada; se asume la herencia del modelo base, sin garantia.
- No se documenta modo thinking, vision, audio ni otras capacidades especiales.

## Casos de uso

- Reproduccion de experimentos de RL sobre WebShop: el checkpoint permite retomar la evaluacion del brazo SRreal en el paso 5.248 y comparar con otras ejecuciones del mismo repositorio imagined-experience.
- Investigacion en ajuste por refuerzo con Llama 3.2 3B: util como punto de partida para estudiar como cambia el comportamiento del modelo base tras 5.248 pasos de RL sobre un entorno de compra.
- Analisis de degradacion o deriva (drift) respecto al modelo base: al ser un fine-tune completo, permite medir cuanto se aleja del Llama 3.2 3B Instruct original en tareas generales.
- Prototipado de agentes de compra simulada: si el entrenamiento ha funcionado, el modelo podria emplearse en entornos de comercio electronico sintetico para generar trayectorias de navegacion y seleccion de productos.
- Baseline para comparativas de metodos de RL: sirve como referencia cuantitativa en estudios que comparen PPO, DPO u otros algoritmos sobre el mismo entorno y modelo base.
- Docencia y experimentacion academica: el reducido tamano (3B) y la licencia Llama 3.2 permiten desplegarlo en una unica GPU consumer para clases o talleres sobre RL aplicado a agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB; en 4 bits, en torno a 2,5-3 GB (aunque no se publican cuantizaciones oficiales, es posible generarlas con llama.cpp o bitsandbytes a partir de los safetensors).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en produccion; RTX 4090, RTX 4080 o RTX 3090 para inferencia local en FP16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con bitsandbytes son compatibles al tratarse de un checkpoint Llama 3.2 estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.5248.5248 | 3,6B | No disponible | llama3.2 | Hugging Face (0 descargas) | Fine-tune RL sobre WebShop, sin benchmarks publicados |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face (oficial) | Modelo base, ampliamente evaluado y con soporte de la comunidad |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face (oficial) | Alternativa con licencia permisiva y buen rendimiento en codigo y matematicas |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face (oficial) | Alternativa con licencia MIT y contexto largo |

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad ni alucinacion para este checkpoint concreto; se desconoce si el RL sobre WebShop ha degradado el alineamiento del modelo base.
- El fine-tune completo sobre un entorno especifico (WebShop) puede provocar olvido catastrofico en tareas generales de conversacion, codigo o matematicas.
- La model card no documenta el dataset de entrenamiento, el algoritmo de RL ni los hiperparametros, lo que dificulta la reproducibilidad mas alla de la carpeta resume/ del repositorio de GitHub.
- Licencia llama3.2: permite uso comercial bajo las condiciones de Meta, pero incluye restricciones de atribucion ("Built with Llama") y clausulas de uso aceptable que deben revisarse antes de desplegar en produccion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de la comunidad sobre su calidad o estabilidad.
- No se publican cuantizaciones oficiales ni versiones GGUF; cualquier despliegue en CPU o GPU de baja VRAM requiere generar las cuantizaciones a partir de los safetensors.
- No se declaran idiomas soportados; se asume la herencia del modelo base, pero el fine-tune podria haber reducido el rendimiento en idiomas distintos del ingles.
- El checkpoint se publica sin estado del optimizador, por lo que no es posible reanudar el entrenamiento exactamente desde este punto sin la maquina original.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.5248.5248
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
