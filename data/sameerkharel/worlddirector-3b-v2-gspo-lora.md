# sameerkharel/WorldDirector-3B-v2-GSPO-LoRA

## Resumen

WorldDirector-3B-v2-GSPO-LoRA es un adaptador LoRA publicado por el usuario sameerkharel sobre el modelo base `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, una version cuantizada a 4 bits del Qwen2.5-3B-Instruct. El repositorio contiene exclusivamente los pesos del adaptador en formato safetensors (0,3 GB), no un modelo completo, y esta etiquetado con peft, lora y sft, lo que indica un ajuste fino supervisado del modelo base.

El nombre sugiere un ajuste orientado a tecnicas de optimizacion tipo GSPO (Group Sequence Policy Optimization), aunque la model card no documenta ni el algoritmo ni los datos de entrenamiento: es una plantilla sin completar en la que todos los campos figuran como "More Information Needed". Tampoco se declaran licencia ni idiomas soportados, y el repositorio no registra descargas ni likes.

Su relevancia es limitada por ahora: es un experimento pequeno y reciente (creado y actualizado el 31 de diciembre de 2026) que solo puede evaluarse cargando el modelo base cuantizado de Unsloth y aplicando el adaptador con PEFT. Cualquier uso en produccion requiere verificar primero la calidad del ajuste mediante benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) con adaptador LoRA |
| Parametros totales | 3B en el modelo base; rango y numero de parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la del modelo base Qwen2.5-3B-Instruct es de 32.768 tokens) |
| Tipos de cuantizacion | El modelo base referenciado esta cuantizado en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponibles declarados (el modelo base soporta multiples idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), tamano del repo 0,3 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de PEFT (version 0.22.0 registrada en la model card) sobre `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, un transformer decoder-only de 3.000 millones de parametros cuantizado a 4 bits mediante bitsandbytes y optimizado por Unsloth. Las etiquetas del repositorio indican entrenamiento con SFT usando la libreria TRL sobre el stack de Unsloth.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF o DPO, ni sobre los hiperparametros (learning rate, rango LoRA, epocas). El sufijo "GSPO" del nombre apunta a Group Sequence Policy Optimization, pero la model card no confirma ni detalla ese procedimiento. La unica referencia tecnica enlazada es el articulo de Lacoste et al. (arXiv:1910.09700) sobre impacto ambiental, que aparece en la plantilla por defecto y no describe el entrenamiento del modelo.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento y matematicas de nivel basico a intermedio, segun las capacidades del modelo base de 3B.
- Generacion de codigo y soporte de instrucciones, sujeto a la calidad del ajuste LoRA.
- Soporte de tool calling y function calling: el modelo base Qwen2.5-Instruct lo incluye, pero no se ha verificado que el adaptador lo preserve.
- Capacidades multilingues: no disponibles en la model card; el modelo base soporta mas de 29 idiomas.
- Cualquier capacidad especial anadida por el ajuste (modo thinking, agentes, etc.) no esta documentada.

## Casos de uso

- Prototipado de asistentes conversacionales ligeros: cargar el modelo base en 4 bits y aplicar el adaptador con PEFT permite desplegar un chatbot de 3B en hardware de consumo, util para pruebas de concepto rapidas.
- Experimentacion con tecnicas de optimizacion por politicas: el nombre del adaptador lo hace interesante como referencia para investigadores que quieran replicar o comparar ajustes tipo GSPO sobre modelos pequenos cuantizados.
- Evaluacion comparativa de adaptadores LoRA: al ser un adaptador pequeno (0,3 GB), se puede intercambiar sobre el mismo modelo base para medir diferencias de comportamiento en tareas concretas.
- Generacion de texto en entornos con recursos limitados: el modelo base en 4 bits cabe en GPUs de 8 GB, lo que permite ejecutar el adaptador en portatiles con RTX 3060 o superiores para tareas de resumen o reescritura.
- Base para ajuste adicional (fine-tuning incremental): el adaptador puede servir como punto de partida para entrenar nuevas capas LoRA sobre dominios especificos sin reentrenar el modelo completo.
- Investigacion academica sobre cuantizacion y adaptadores: permite estudiar la interaccion entre pesos cuantizados a 4 bits y adaptadores de bajo rango en tareas de instruccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base cuantizado a 4 bits ocupa aproximadamente 2-2,5 GB de pesos; con overhead de activaciones y KV cache, se recomienda un minimo de 6-8 GB de VRAM para contextos moderados. El adaptador anade una cantidad marginal (0,3 GB en disco).
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); para mayor throughput, A10G, L4, A100 o H100.
- Cabe en GPU de consumo: si, en GPUs de 8 GB o superiores con cuantizacion 4 bits; con cuantizaciones GGUF mas agresivas (Q4_K_M, Q5_K_M) podria ejecutarse en 6 GB.
- Opciones de despliegue: transformers + PEFT (necesario para cargar el adaptador LoRA); vLLM y TGI con soporte de adaptadores LoRA; llama.cpp y Ollama solo si se fusiona el adaptador con el modelo base y se convierte a GGUF (el autor no proporciona esa conversion).
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 3B en 4 bits, se esperan decenas de tokens por segundo en GPUs de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WorldDirector-3B-v2-GSPO-LoRA (este) | 3B base + adaptador LoRA | no disponible | no disponible | Hugging Face (0 descargas) | Adaptador sin documentar |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens | Qwen Research / Apache 2.0 segun variante | Muy amplia | Modelo base de referencia |
| Llama-3.2-3B-Instruct | 3B | 128.000 tokens | Llama 3.2 Community License | Muy amplia | Alternativa de Meta con contexto mayor |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Muy amplia | Alternativa de Microsoft |

No hay datos de rendimiento del adaptador que permitan una comparacion cuantitativa; la comparativa se limita a parametros, contexto y disponibilidad.

## Limitaciones y advertencias

- La model card esta sin completar: no hay informacion sobre datos de entrenamiento, hiperparametros, licencia ni evaluacion, lo que impide auditar el modelo.
- La ausencia de licencia explicita impide determinar las condiciones de uso comercial; debe consultarse la licencia del modelo base (Qwen) y asumirse que el adaptador no anade permisos adicionales.
- Riesgo de alucinacion alto en modelos de 3B, agravado en un adaptador no evaluado; no se recomienda su uso en tareas criticas sin validacion exhaustiva.
- Sesgos: desconocidos, pero heredados del modelo base y potencialmente amplificados por el dataset SFT no documentado.
- El adaptador solo funciona con el modelo base exacto referenciado (`unsloth/Qwen2.5-3B-Instruct-bnb-4bit`); cargarlo sobre otra version o cuantizacion puede fallar o degradar el comportamiento.
- Al estar cuantizado el modelo base a 4 bits, la calidad de generacion sera inferior a la de Qwen2.5-3B-Instruct en precision completa.
- Contexto efectivo no verificado: el modelo base admite 32.768 tokens, pero no se ha comprobado que el ajuste respete esa ventana.
- El repositorio no tiene descargas ni likes, y el autor no ofrece ejemplos de uso ni codigo de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/sameerkharel/WorldDirector-3B-v2-GSPO-LoRA
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Articulo de impacto ambiental citado en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
- No se han encontrado papers, blogs, repositorios ni demos adicionales especificos de este modelo.
