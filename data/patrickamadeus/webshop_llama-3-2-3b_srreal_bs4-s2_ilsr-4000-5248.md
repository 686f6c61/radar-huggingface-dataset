# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.4000.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.4000.5248 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento de 5.248 pasos, concretamente el paso 4.000, por lo que no es un modelo final sino una instantanea parcial de un proceso de entrenamiento en curso. El nombre del repositorio sugiere un entrenamiento orientado a tareas de tipo WebShop (entornos de compra simulada para agentes) con una estrategia de aprendizaje por refuerzo o preferencias (las siglas SR, ILSR y los parametros bs4-s2 apuntan a batch size 4 y una segunda semilla o etapa).

El modelo hereda la arquitectura y el tamano del Llama 3.2 3B Instruct de Meta: un transformer denso de 3.606.752.256 parametros con una ventana de contexto de 128.000 tokens en su version original. El repositorio ocupa 7,2 GB en formato safetensors y no incluye el estado del optimizador, que permanece en la maquina de entrenamiento. No se han publicado resultados de evaluacion, idiomas soportados ni detalles del dataset mas alla de las referencias a hashes y al repositorio de codigo del autor.

La relevancia de esta ficha es limitada para produccion: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card descriptiva de capacidades ni benchmarks. Resulta util, eso si, como referencia para quienes sigan la linea de trabajo del autor sobre agentes en entornos WebShop o quieran reproducir el entrenamiento a partir del codigo enlazado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU, tal como define Meta para la familia Llama 3.2. El ajuste fino parte de los pesos Instruct oficiales y se entrena con un esquema de 5.248 pasos y batch size 4 (segun la nomenclatura `bs4-s2`), del cual se publica el checkpoint del paso 4.000. El nombre del run (`srrws_s2`, rama `repro/srreal`) y la referencia al repositorio `github.com/patrickamadeus/imagined-experience` indican un experimento de investigacion sobre aprendizaje a partir de experiencia imaginada o simulada, probablemente en el entorno WebShop.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o aprendizaje por refuerzo con recompensa verificable. La model card solo indica que el estado del optimizador no se publica y que el directorio `resume/` contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducibilidad pero no aporta detalles tecnicos en la propia ficha. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento general: heredadas del modelo base Llama 3.2 3B Instruct, aunque el ajuste fino puede haber alterado el equilibrio de capacidades hacia la tarea objetivo.
- Razonamiento multi-paso y uso de herramientas: el modelo base soporta tool calling y function calling; no se confirma que el ajuste fino lo preserve.
- Capacidades de agente en entornos de compra simulada: el nombre del repositorio (WebShop) sugiere entrenamiento especifico para navegacion y toma de decisiones en tiendas simuladas.
- Capacidades multilingues: no disponibles en la informacion proporcionada; el modelo base cubre ocho idiomas oficiales (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes), pero no se verifica que el ajuste fino los mantenga.
- Modo thinking o vision: no disponible; Llama 3.2 3B es un modelo de texto sin vision (la variante 11B es la multimodal).
- No se documentan capacidades especiales adicionales en la model card.

## Casos de uso

- Investigacion en agentes WebShop: el checkpoint permite reproducir o continuar experimentos de aprendizaje por refuerzo en entornos de compra simulada, comparando el paso 4.000 con el modelo base para medir la evolucion del entrenamiento.
- Reproduccion de experimentos: gracias al directorio `resume/` con hashes de dataset y commit de git, un investigador puede reentrenar el modelo desde cero y validar los resultados del autor.
- Fine-tuning posterior como punto de partida: al ser un checkpoint intermedio, puede servir como inicializacion para experimentos propios de ajuste con preferencias en tareas de decision secuencial.
- Evaluacion de degradacion por sobreajuste: comparar el paso 4.000 con el modelo base Instruct permite estudiar como un entrenamiento de refuerzo estrecho afecta a capacidades generales como generacion de codigo o matematicas.
- Docencia y divulgacion: util para explicar en un curso o taller el ciclo completo de un fine-tuning con RL, desde la configuracion hasta los checkpoints intermedios.
- Prototipado interno de agentes conversacionales de compra: con las debidas cautelas por la falta de evaluacion, puede integrarse en un sandbox para probar flujos de atencion al cliente con decision de compra, usando vLLM o llama.cpp para servir los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de KV cache; en la practica se recomiendan 16 GB o mas para contextos largos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits (GGUF Q4_K_M), en torno a 2,5 GB.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para servicio en BF16 con contextos largos y concurrencia; RTX 4090 (24 GB) o RTX 3090 para inferencia en BF16 de un solo usuario.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4-8 bits; en FP16 requiere al menos 12-16 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; el formato safetensors es compatible con todos ellos.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 3B, en una RTX 4090 se esperan decenas de tokens por segundo en BF16, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal (este) | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigacion, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con evaluacion publicada por Meta |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buen rendimiento en codigo |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa con licencia MIT y contexto largo |

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 4.000 de 5.248, por lo que no representa el modelo final del entrenamiento y su calidad puede ser inferior a la del checkpoint completo.
- Ausencia total de evaluacion: no hay benchmarks, ni comparaciones, ni descripcion de capacidades en la model card; no es apto para produccion sin una evaluacion propia exhaustiva.
- Riesgo de sobreajuste a la tarea WebShop: el entrenamiento estrecho puede degradar capacidades generales del modelo base, como generacion de codigo, matematicas o instrucciones fuera de dominio.
- Alucinacion: como todo modelo de lenguaje, puede inventar informacion; el riesgo aumenta al no haberse documentado el dataset de ajuste.
- Idiomas no verificados: no se confirma que el ajuste fino preserve el multilingueismo del modelo base; el uso en castellano requiere validacion previa.
- Licencia Llama 3.2: el uso comercial esta sujeto a la Llama 3.2 Community License, que incluye restricciones (por ejemplo, la clausula de 700 millones de usuarios mensuales y las politicas de uso aceptable de Meta).
- Repositorio sin mantenimiento aparente: cero descargas y cero likes en la fecha de consulta, sin issues ni discusion; no hay soporte del autor.
- Trazabilidad limitada: los detalles de entrenamiento solo estan en el directorio `resume/` y en el repositorio de GitHub, no en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.4000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de codigo del autor: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
