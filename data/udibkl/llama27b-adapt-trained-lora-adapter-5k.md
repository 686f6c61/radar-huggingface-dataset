# udibkl/llama27b-adapt-trained-lora-adapter-5k

## Resumen

El repositorio `udibkl/llama27b-adapt-trained-lora-adapter-5k` contiene un adaptador LoRA (Low-Rank Adaptation) para el modelo base `meta-llama/Llama-2-7b-hf`. Segun la model card, el adaptador se ha derivado de un adaptador LoRA originalmente entrenado sobre 50.000 muestras, reajustandolo sobre un subconjunto de 5.000 muestras denominado "Astra split". La tematica declarada en el titulo es la deteccion o el tratamiento de inyeccion SQL, aunque la model card no aporta detalles sobre el dataset, el objetivo de entrenamiento ni las metricas obtenidas.

Se trata, por tanto, de un artefacto de investigacion de autor individual (`udibkl`), publicado con la libreria PEFT y pesos en formato safetensors, con un tamano de repositorio de aproximadamente 0,5 GB, coherente con un adaptador de bajo rango sobre un modelo de 7.000 millones de parametros. No es un modelo completo: requiere descargar el modelo base de Meta y cargar el adaptador encima.

La relevancia de esta ficha es limitada desde el punto de vista de produccion: no hay licencia declarada, no hay idiomas declarados, no hay pipeline asignado y no se publican resultados de evaluacion. Debe tratarse como un experimento reproducible mas que como un componente listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Llama-2-7b) |
| Parametros totales | no disponible (adaptador de bajo rango; el modelo base tiene 7.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama-2-7b soporta 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se apoya en la arquitectura de Llama-2-7b, un transformer decoder-only con 32 capas, atencion multi-cabeza con RoPE y normalizacion RMSNorm, entrenado originalmente por Meta sobre 2 billones de tokens. Sobre esa base, el autor aplica LoRA, una tecnica de ajuste parametrizado eficiente que congela los pesos originales e inserta matrices de bajo rango en determinadas proyecciones lineales, reduciendo drasticamente el numero de parametros entrenables y el coste de almacenamiento.

Segun la model card, el adaptador publicado es una segunda adaptacion: parte de un adaptador ya entrenado sobre 50.000 muestras y se reajusta sobre 5.000 muestras del "Astra split". No se especifica la composicion del dataset, el rango de LoRA, el alpha, el dropout, la tasa de aprendizaje, el numero de epocas ni si hubo etapas de RLHF o DPO. Tampoco se detalla la configuracion exacta del adaptador mas alla de indicar que debe cargarse "con la configuracion de adaptador correspondiente", lo que obliga a inspeccionar el `adapter_config.json` del repositorio para reproducir la carga.

## Capacidades

- Generacion de texto y continuacion de secuencias heredadas del modelo base Llama-2-7b.
- Razonamiento basico y respuesta a instrucciones en la medida en que el adaptador no haya degradado las capacidades originales (no verificado).
- Especializacion declarada en el dominio de inyeccion SQL, segun el titulo del repositorio; el alcance exacto (deteccion, clasificacion, generacion de payloads o explicacion) no se documenta.
- Soporte de tool calling: no disponible de forma nativa en Llama-2-7b; requeriria plantillas externas.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el modelo base esta entrenado mayoritariamente en ingles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre ajuste eficiente: el adaptador sirve como ejemplo reproducible de reajuste de un LoRA existente sobre un subconjunto reducido, util para estudiar el olvido catastrofico y la transferencia entre splits.
- Experimentacion en seguridad de aplicaciones: si la especializacion declarada se confirma, podria emplearse para clasificar consultas o cadenas sospechosas de inyeccion SQL en un entorno controlado, siempre con validacion humana.
- Generacion de datos sinteticos de prueba: el adaptador podria producir ejemplos etiquetados de intentos de inyeccion SQL para aumentar datasets de entrenamiento de clasificadores, previa evaluacion de calidad.
- Educacion y formacion: analisis de como un modelo de lenguaje pequeno se comporta ante entradas maliciosas, con fines didacticos en cursos de seguridad.
- Punto de partida para fine-tuning adicional: al ser un adaptador PEFT ligero, puede combinarse o reentrenarse sobre dominios especificos con coste reducido.
- Comparacion de metodologias de adaptacion: util para medir el efecto de reducir el dataset de 50.000 a 5.000 muestras sobre el rendimiento final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa unos 0,5 GB, pero requiere cargar el modelo base Llama-2-7b. En fp16 se necesitan aproximadamente 14 GB de VRAM; en 8 bits, unos 7-8 GB; en 4 bits (GPTQ/AWQ/GGUF), entre 4 y 5 GB.
- GPU recomendadas: A100 40 GB o H100 para fp16 con lotes grandes; RTX 4090 (24 GB) para fp16 con lote pequeno; RTX 3090 o 4080 para cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB si se cuantiza el modelo base; en 16 GB o mas en fp16.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA en versiones recientes; llama.cpp y Ollama requieren convertir el adaptador a GGUF y fusionarlo o cargarlo como LoRA compatible.
- Latencia y throughput estimados: no disponibles; dependeran del hardware, la cuantizacion y el backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| udibkl/llama27b-adapt-trained-lora-adapter-5k | Adaptador sobre 7B | no disponible (base: 4.096) | no disponible | Hugging Face, 96 descargas |
| meta-llama/Llama-2-7b-hf | 7B | 4.096 | Llama 2 Community License | Hugging Face, ampliamente usado |
| Adaptadores LoRA genericos para Llama-2-7b | Variable | 4.096 | Depende del autor | Multiples repositorios en Hugging Face |
| Mistral-7B-v0.1 | 7B | 8.192 | Apache 2.0 | Hugging Face |

La comparacion con alternativas especializadas en seguridad no es posible con la informacion disponible, ya que no se han publicado metricas ni descripcion funcional detallada.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial permitido; ademas, hereda las restricciones de la Llama 2 Community License del modelo base.
- Falta de documentacion sobre el dataset, el objetivo de entrenamiento y las metricas: imposible evaluar su calidad o su idoneidad para produccion.
- Riesgo elevado de alucinacion y de comportamiento impredecible, especialmente al tratarse de un reajuste sobre solo 5.000 muestras.
- Posible olvido catastrofico respecto al adaptador original de 50.000 muestras; no se documenta ninguna comparacion.
- Idiomas no declarados; el modelo base esta orientado al ingles, por lo que el rendimiento en castellano es incierto.
- Es un adaptador, no un modelo autonomo: requiere el modelo base y la configuracion exacta de PEFT para funcionar.
- No apto para uso en seguridad real sin validacion humana: un falso negativo en deteccion de inyeccion SQL tendria consecuencias graves.
- Autor individual sin historial verificable; sin proceso de revision ni mantenimiento documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/udibkl/llama27b-adapt-trained-lora-adapter-5k
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Libreria PEFT: https://github.com/huggingface/peft
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Paper de Llama 2: https://arxiv.org/abs/2307.09288
