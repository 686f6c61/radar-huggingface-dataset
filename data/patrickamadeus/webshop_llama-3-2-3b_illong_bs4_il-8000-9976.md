# patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.8000.9976

## Resumen

webshop_Llama-3.2-3B_ILlong_bs4_IL.8000.9976 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de los pesos correspondientes al paso 8.000 de un entrenamiento planificado a 9.976 pasos, dentro de un experimento denominado "imagined experience" cuyo repositorio es github.com/patrickamadeus/imagined-experience (rama repro/srreal, run NR_RUN=srrwsillong, brazo IL). El nombre del modelo sugiere un entrenamiento orientado a la tarea WebShop, un entorno de compra simulada para agentes.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct: un transformer decoder-only de aproximadamente 3.600 millones de parametros. No se ha publicado informacion sobre la composicion del dataset de ajuste, el numero de tokens de entrenamiento ni los hiperparametros mas alla de los metadatos del checkpoint (batch size 4 segun el nombre del run). El repositorio ocupa 7,2 GB y contiene unicamente los pesos en formato safetensors, junto con una carpeta `resume/` con la configuracion exacta de entrenamiento, hashes del dataset y el commit git.

Su relevancia es limitada y de caracter experimental: cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni model card detallada. Es un artefacto de investigacion reproducible mas que un modelo listo para produccion, aunque su trazabilidad (config, hashes y commit) lo hace util para quien quiera replicar el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct de Meta: un transformer decoder-only con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU, entrenado originalmente con datos multilingues y alineado mediante RLHF. El checkpoint aqui descrito no modifica esa arquitectura; solo sustituye los pesos por los resultantes de un ajuste fino adicional.

El ajuste fino se ejecuto con batch size 4 (bs4) sobre un esquema de 9.976 pasos, de los cuales se publican los pesos del paso 8.000 (aproximadamente el 80% del entrenamiento). El nombre del run (ILlong) y el brazo (IL) apuntan a una variante de "imagined experience" con secuencias largas, probablemente en el contexto del entorno WebShop. No se dispone de informacion sobre el numero de tokens vistos, la composicion del dataset, el uso de RLHF/DPO en esta fase ni innovaciones tecnicas adicionales. El repositorio `resume/` contiene la configuracion exacta, los hashes del dataset y el commit git, lo que permite reproducir el entrenamiento, pero esos datos no estan detallados en la model card.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones y dialogos multi-turno, presumiblemente reforzado por el ajuste en WebShop.
- Posible especializacion en tareas de agente dentro de entornos de compra simulada (seleccion de productos, navegacion de catalogo), aunque no se documenta explicitamente.
- Soporte de tool calling / function calling: no confirmado en la model card; el modelo base lo soporta parcialmente, pero el ajuste fino puede haberlo alterado.
- Capacidades multilingues: no disponibles (el modelo base es multilingue, pero no se especifica el efecto del ajuste).
- Modo thinking, vision o audio: no disponible; el modelo base 3B Instruct no incluye vision ni audio.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint incluye configuracion, hashes y commit en `resume/`, lo que permite replicar el entrenamiento y comparar el paso 8.000 con el modelo final.
- Estudio de "imagined experience" en agentes: util para investigadores que analicen como el ajuste con experiencias simuladas afecta al comportamiento de un LLM de 3B en entornos tipo WebShop.
- Baseline en evaluaciones de agentes de compra: sirve como punto de comparacion frente a otros ajustes del mismo modelo base en tareas de navegacion de catalogo y seleccion de productos.
- Prototipado de agentes conversacionales de bajo coste: al ser un modelo de 3B, puede desplegarse en una sola GPU consumer para experimentar con dialogos multi-turno.
- Fine-tuning posterior: al estar en safetensors y bajo licencia llama3.2, puede servir como punto de partida para nuevos ajustes en dominios especificos.
- Analisis de degradacion por entrenamiento parcial: comparar el paso 8.000 con el modelo base permite estudiar el efecto de un entrenamiento incompleto (80% del schedule) sobre las capacidades originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- Cuantizacion a 8 bits: en torno a 4 GB de VRAM; a 4 bits: en torno a 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para experimentacion en fp16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16 (por ejemplo RTX 3060 Ti, RTX 4060 Ti 16 GB) y en tarjetas con 6 GB o mas si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al ser un modelo de 3B, tambien es viable en CPU con llama.cpp.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_ILlong_bs4_IL.8000.9976 | 3,6 B | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (segun model card de Meta) | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K (ampliable) | Apache 2.0 | Hugging Face, muy extendido |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | MIT | Hugging Face, ampliamente usado |

La comparativa de rendimiento no esta disponible para este checkpoint; los datos de contexto y licencia de los modelos alternativos provienen de sus model cards publicas y deben verificarse en la fuente original.

## Limitaciones y advertencias

- Modelo experimental sin model card detallada: no se documentan datos de entrenamiento, evaluacion ni comportamiento esperado.
- Entrenamiento incompleto: los pesos corresponden al paso 8.000 de 9.976, por lo que el ajuste no esta finalizado y puede presentar inestabilidad.
- Riesgo de sobreajuste a la tarea WebShop: el ajuste puede degradar capacidades generales del modelo base (razonamiento, codigo, matematicas) fuera del dominio de entrenamiento.
- Sesgos: no evaluados; hereda los sesgos del modelo base Llama 3.2 3B Instruct y los del dataset de ajuste, que no se describe.
- Alucinacion: no medida; el ajuste en entornos simulados puede aumentar la tendencia a inventar acciones o productos inexistentes.
- Limitaciones de contexto e idioma: no documentadas; no se confirma que el contexto largo del modelo base se conserve tras el ajuste.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribucion; debe revisarse antes de cualquier despliegue en produccion.
- Sin pipeline declarado ni descargas: no hay evidencia de uso ni validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.8000.9976
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
