# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.5000.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.5000.5052 es un ajuste fino (fine-tune) del modelo base meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento mas largo: concretamente, los pesos corresponden al paso 5.000 de un calendario de 5.052 pasos, dentro de una ejecucion identificada como NR_RUN=srrwsq38_s2, brazo SRreal, en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a la tarea WebShop (entornos de compra simulados para agentes), aunque la model card no lo confirma de forma explicita.

El modelo hereda la arquitectura y el tokenizador de Llama 3.2 3B Instruct, un transformer denso de aproximadamente 3.600 millones de parametros con licencia comunitaria Llama 3.2. El repositorio ocupa 7,2 GB en formato safetensors y no incluye el estado del optimizador, que permanece en la maquina de entrenamiento. El directorio `resume/` contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git.

La relevancia de esta publicacion es limitada y de caracter experimental: no tiene descargas ni likes, no declara pipeline ni idiomas, y no aporta resultados de evaluacion. Debe tratarse como un artefacto de investigacion reproducible mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.2 3B Instruct: 128.000 tokens, segun el modelo base) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B Instruct, un transformer decoder-only denso con atencion por grupos (GQA) y tokenizador BPE de Llama 3. Sobre esa base se aplico un ajuste fino supervisado cuyo detalle completo no se documenta en la model card: solo se indica el identificador de la ejecucion (srrwsq38_s2), el brazo experimental (SRreal), la rama del repositorio (repro/srreal) y el punto de parada (paso 5.000 de 5.052). El nombre del checkpoint incluye referencias a un tamano de batch de 4 (bs4) y a una semilla o configuracion s2, ademas de la etiqueta ILSR.5000.5052.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO o preferencias. Tampoco se detallan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, mezcla de expertos). El autor indica que los pesos son "weights only" y que la reproducibilidad se apoya en el directorio `resume/`, que contiene la configuracion, los hashes del dataset y el commit de git del repositorio imagined-experience.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Seguimiento de instrucciones en formato chat (el modelo base es Instruct).
- Capacidad potencial de actuacion en entornos tipo WebShop (compra simulada), segun sugiere el nombre del checkpoint; no confirmado en la model card.
- Soporte de tool calling / function calling: no documentado en este checkpoint (el modelo base lo soporta, pero el ajuste fino puede alterar este comportamiento).
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en agentes de compra simulada: el checkpoint puede evaluarse en entornos WebShop para medir si el ajuste fino mejora la seleccion de productos y la navegacion por el catalogo, dado que el nombre del modelo apunta a esa tarea.
- Reproduccion de experimentos: util para replicar la ejecucion srrwsq38_s2 a partir de la configuracion y los hashes incluidos en `resume/`, comparando el paso 5.000 con el checkpoint final.
- Analisis de estabilidad del entrenamiento: al ser un checkpoint intermedio (paso 5.000 de 5.052), permite estudiar la evolucion de las capacidades del modelo en las ultimas etapas del ajuste.
- Baseline para comparativas de fine-tuning: sirve como referencia frente a otros ajustes del mismo modelo base en tareas de decision secuencial.
- Prototipado de asistentes de compra: en un entorno controlado y con supervision humana, puede probarse como generador de acciones en un flujo de compra simulado.
- Estudio de degradacion de capacidades: permite medir si un ajuste fino especifico sobre Llama 3.2 3B Instruct conserva o pierde habilidades generales (instrucciones, tool calling) respecto al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 7,2 GB solo para pesos, mas overhead de activaciones y cache KV (aproximadamente 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se publican artefactos cuantizados.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para fp16 con contexto largo; RTX 3090/4080 y GPUs de 12-16 GB para fp16 con contexto corto.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8 bits, y en 6-8 GB en 4 bits (requiere cuantizar manualmente, ya que el repo solo ofrece safetensors).
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; no se proporcionan recetas oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.5000.5052 | 3,6 B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigacion |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con evaluaciones publicadas |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (128k en variantes) | Apache 2.0 | Hugging Face | Alternativa abierta con benchmarks publicos |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa de Microsoft con licencia permisiva |

La comparacion de rendimiento con estos modelos no es posible: el checkpoint no publica evaluaciones y su naturaleza experimental impide asumir paridad con el modelo base.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al heredar Llama 3.2 3B Instruct, arrastra los sesgos del modelo base y de los datos de ajuste fino, que no se describen.
- Riesgo de alucinacion: alto en tareas abiertas, como en cualquier modelo de 3B; el ajuste fino especifico puede incrementarlo fuera del dominio de entrenamiento.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados ni se confirma la ventana de contexto efectiva tras el ajuste.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones de uso comercial, atribucion "Built with Llama" y restricciones para entidades con mas de 700 millones de usuarios mensuales; debe revisarse antes de cualquier despliegue.
- Caveat de produccion: es un checkpoint intermedio (paso 5.000 de 5.052) sin evaluacion publicada, sin pipeline declarado y con cero descargas; no es adecuado como dependencia de produccion sin una validacion exhaustiva.
- El estado del optimizador no se incluye, por lo que la reanudacion exacta del entrenamiento requiere la maquina original o la configuracion de `resume/`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.5000.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
