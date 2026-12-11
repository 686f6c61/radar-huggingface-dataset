# PapaJonas/ucu-hw4-gemma3-4b-math-lora

## Resumen

ucu-hw4-gemma3-4b-math-lora es un adaptador LoRA (Low-Rank Adaptation) construido sobre el modelo base google/gemma-3-4b-it de Google. Lo publica el usuario PapaJonas en Hugging Face y, por el nombre del repositorio, parece corresponder a una practica academica (hw4) orientada a mejorar el rendimiento en matematicas de Gemma 3 en su variante de 4.000 millones de parametros y ajustada para instrucciones. El repositorio contiene unicamente los pesos del adaptador en formato safetensors mediante la libreria PEFT (version 0.22.0), con un tamano total de 0,2 GB.

El modelo hereda la arquitectura y las capacidades del Gemma 3 4B IT: un transformer decoder-only con ventana de contexto de 128.000 tokens, soporte multilingue y modalidad de texto e imagen. El adaptador no modifica la arquitectura, sino que anade matrices de bajo rango entrenadas para una tarea concreta (razonamiento matematico), de modo que para utilizarlo es necesario cargar primero el modelo base y despues aplicar el adaptador.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigacion sin documentacion tecnica, sin datos de entrenamiento declarados y sin resultados de evaluacion publicados. Resulta util como ejemplo de flujo de trabajo con PEFT sobre Gemma 3 y como punto de partida para quien quiera reproducir o continuar un ajuste de matematicas, pero no debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base google/gemma-3-4b-it) con adaptador LoRA |
| Parametros totales | 4.000 millones en el modelo base; el adaptador ocupa 0,2 GB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Gemma 3 4B IT) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite cuantizaciones habituales (GGUF, int8, int4) mediante herramientas externas |
| Idiomas soportados | no disponible en la model card; el modelo base Gemma 3 soporta mas de 140 idiomas |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-4b-it, un transformer decoder-only de 4.000 millones de parametros con atencion por ventanas deslizantes y contexto de 128.000 tokens. El ajuste se realiza mediante LoRA, tecnica descrita en el paper arXiv:1910.09700 citado en las etiquetas del repositorio, que congela los pesos del modelo base e inserta matrices de bajo rango entrenables en determinadas capas. El repositorio solo contiene los pesos del adaptador (0,2 GB), no una copia completa del modelo.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos, la configuracion de hiperparametros (rango, alpha, dropout, tasa de aprendizaje) ni si se aplicaron tecnicas de RLHF o DPO. La model card es la plantilla por defecto de Hugging Face con todos los campos marcados como "[More Information Needed]". El unico indicio sobre el objetivo del entrenamiento es el sufijo "math" del nombre del repositorio, que sugiere un ajuste orientado a tareas matematicas, sin que exista documentacion que lo confirme.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Gemma 3 4B IT.
- Razonamiento matematico: el nombre del repositorio indica un ajuste especifico en esta area, aunque no hay evaluacion publicada que lo respalde.
- Capacidades multimodales de entrada (texto e imagen), heredadas del modelo base.
- Soporte multilingue amplio, heredado de Gemma 3.
- Posible soporte de tool calling y function calling, segun las capacidades del modelo base, no verificado en el adaptador.
- No se documenta ningun modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Experimentacion academica con PEFT: el adaptador sirve como ejemplo reproducible de como ajustar Gemma 3 4B IT con LoRA para una tarea concreta, util en cursos y talleres de fine-tuning.
- Investigacion en ajuste de matematicas: punto de partida para comparar estrategias de LoRA sobre modelos de 4.000 millones de parametros en tareas de aritmetica y algebra.
- Prototipado de asistentes de resolucion de problemas: se puede cargar el adaptador junto al modelo base en un entorno de desarrollo para probar respuestas a problemas matematicos antes de invertir en un ajuste completo.
- Base para ajustes incrementales: al ser un adaptador pequeno (0,2 GB), es facil de versionar y combinar con otros adaptadores mediante tecnicas de merging, lo que permite iterar rapidamente.
- Docencia sobre modelos generativos: permite ilustrar en clase la diferencia entre pesos base y adaptadores, y el flujo de carga con transformers y PEFT.
- Evaluacion comparativa interna: util para medir, con un conjunto de pruebas propio, si un ajuste LoRA mejora a Gemma 3 4B IT en matematicas antes de decidir si merece la pena escalar el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bf16 requiere aproximadamente 8-9 GB; en cuantizacion de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB. El adaptador anade un consumo marginal (inferior a 1 GB).
- GPU recomendadas: A100 o H100 para despliegues de produccion con contexto largo; RTX 4090, RTX 3090 o L40S para desarrollo.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en bf16 y en tarjetas de 6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA; llama.cpp y Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ucu-hw4-gemma3-4b-math-lora | 4.000 M (base) + adaptador | 128.000 | no disponible | Hugging Face (0 descargas) |
| google/gemma-3-4b-it | 4.000 M | 128.000 | Gemma Terms of Use | Hugging Face, muy extendido |
| Qwen2.5-Math-7B | 7.000 M | 4.096 | Apache 2.0 | Hugging Face |
| Meta-Llama-3.1-8B-Instruct | 8.000 M | 128.000 | Llama 3.1 Community License | Hugging Face |

La comparacion con Qwen2.5-Math-7B y Llama 3.1 8B es orientativa por categoria (modelos pequenos de razonamiento y matematicas); no hay datos de rendimiento del adaptador que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card no describe datos, hiperparametros ni evaluacion, lo que impide validar el ajuste.
- Licencia no declarada: no se puede confirmar el uso comercial; ademas, el adaptador hereda las restricciones de los Gemma Terms of Use del modelo base.
- Riesgo de sobreajuste: un adaptador LoRA entrenado para una tarea concreta puede degradar capacidades generales del modelo base.
- Riesgo de alucinacion: inherente a los modelos generativos; sin evaluacion no se puede descartar que el ajuste lo incremente en matematicas.
- Idiomas no declarados: aunque el modelo base es multilingue, no hay garantia de que el ajuste conserve ese rendimiento.
- Sin mantenimiento: cero descargas y cero likes en el momento de la consulta; no hay senales de soporte ni actualizaciones.
- No apto para produccion sin una evaluacion propia previa sobre el dominio objetivo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/PapaJonas/ucu-hw4-gemma3-4b-math-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Paper de LoRA: https://arxiv.org/abs/1910.09700
- Libreria PEFT: https://github.com/huggingface/peft
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
