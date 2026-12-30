# Thox-ai/ThoxMini-3B

## Resumen

ThoxMini-3B es un adaptador LoRA de rango 16 publicado por Thox-ai sobre el modelo base meta-llama/Llama-3.2-3B-Instruct. Forma parte de la linea de asistentes locales de la compania para su dispositivo ThoxMini y se distribuye como repositorio PEFT en safetensors junto con una conversion Q4_K_M en GGUF lista para ejecutar con llama.cpp u Ollama. El ajuste se realizo sobre un corpus de 1.565 ejemplos de instruccion redactados por Thox, orientado a respuestas breves y a llamadas a herramientas.

El modelo no introduce arquitectura propia: hereda el transformer decoder-only de Llama 3.2 3B Instruct, con su ventana de contexto de 128.000 tokens y su tokenizador. Su interes practico esta en el empaquetado local-first: el adaptador pesa 97 MB y el GGUF tiene 2,02 GB, lo que permite ejecucion en dispositivos con 8 a 12 GB de RAM como los allwinner A733 que montan los dispositivos ThoxMini y ThoxClip, con un pico medido de 5.980 MB a 32.768 tokens de contexto.

La publicacion incluye una evaluacion propia (THOX standard evaluation) que muestra un compromiso claro: el modelo supera al base en tasa de emision de llamadas a herramienta (94,5% frente a 87,7%) y reduce mucho la longitud de las respuestas, pero empeora en GSM8K (59,3% frente a 70,0%), MATH L1-4 y ARC-Challenge. Es, por tanto, un asistente de respuestas cortas para el ecosistema THOX, no una mejora general del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptador LoRA de rango 16 |
| Parametros totales | 3B (heredados del modelo base; el adaptador LoRA anade 97 MB de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredados del base; en los dispositivos THOX se documenta ejecucion con 32.768) |
| Tipos de cuantizacion | GGUF Q4_K_M incluido; otras cuantizaciones no documentadas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (PEFT adapter) y GGUF (Q4_K_M, 2,02 GB) |

## Arquitectura y entrenamiento

ThoxMini-3B es un ajuste fino mediante LoRA de rango 16 sobre meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.000 millones de parametros. El repositorio incluye el adaptador (`adapter_model.safetensors`, 97.307.544 bytes, SHA256 `df729d5105f0811ab03be2e6693e640344c77845c45005e06d4a7244cac2a83d`) y un GGUF Q4_K_M fusionado (`thoxllama-3b:latest`, 2.019.373.952 bytes, SHA256 `3bcfb6e420667731de4f31845fde0e78557e28db8e4ed7ea897832de30776dfa`).

El entrenamiento es SFT supervisado sobre un corpus de 1.565 ejemplos de instruccion redactados por THOX, segun la seccion "About this model" de la model card, que el propio autor advierte que procede de una version anterior de la ficha y no se ha vuelto a medir. No se documentan datos sobre numero total de tokens vistos, composicion detallada del dataset, ni si hubo RLHF o DPO adicionales. La innovacion tecnica principal no esta en el ajuste sino en el empaquetado: adaptador PEFT y GGUF en un mismo repositorio publico sin gating, con pruebas de ejecucion en dispositivos de borde con 8-12 GB de RAM.

## Capacidades

- Generacion de texto conversacional en ingles con estilo de respuesta muy breve: mediana de 7 tokens en preguntas de ARC frente a 62 del modelo base.
- Llamada a funciones (tool calling) en formato nativo de Llama 3.2: 94,5% de emision de llamada en los 146 prompts de evaluacion de funcion.
- Razonamiento matematico elemental supeditado al base: 59,3% en GSM8K, por debajo del 70,0% del Llama 3.2 3B Instruct original.
- Conocimiento de ciencias a nivel escolar: 65,3% en ARC-Challenge (base: 70,0%).
- Capacidad de abstencion de llamadas cuando ninguna herramienta aplica: 33,0% de casos correctos (base: 52,0%), lo que la hace una capacidad debil.
- Multilingue: solo ingles declarado.
- Modo de razonamiento tipo thinking: no se documenta soporte; la evaluacion se hizo "no thinking mode".

## Casos de uso

- Asistente de voz o boton de accion en dispositivos THOX: el GGUF Q4_K_M usa 5.980 MB de pico en un allwinner A733 con 12 GB de RAM, por lo que puede correr residente en el dispositivo sin nube y responder con textos de pocas palabras, adecuado para una interfaz sin pantalla.
- Orquestacion de acciones locales (encender luz, crear recordatorio, consultar calendario): la tasa de emision de llamada de 94,5% hace que el modelo sea viable para emitir tool calls en un router de acciones siempre que las herramientas disponibles cubran todos los intents; conviene un filtro posterior porque la precision exacta del 29,5% es baja.
- Asistente de escritorio ligero en el host de ThoxKey: la carga GGUF de 2,02 GB puede ejecutarse en un PC de 8 GB de RAM sin GPU dedicada usando llama.cpp u Ollama.
- Respuestas rapidas y concisas en interfaces embebidas: la mediana de 7 tokens en ciencias y 103 en GSM8K reduce el consumo de radio o pantalla y acelera el tiempo hasta primer token util.
- Prototipado de adaptadores sobre Llama 3.2 3B: el repositorio sirve como ejemplo reproducible de publicacion conjunta de pesos PEFT safetensors y GGUF con hashes y evaluacion proprio.
- Base para experimentos de destilacion de estilo sobre un modelo pequeno en entornos de investigacion: el corpus de 1.565 ejemplos y el rango LoRA 16 son faciles de reproducir sin infraestructura de entrenamiento pesada.
- Evaluacion de derivas de fine-tuning: util como estudio de caso de como un SFT reducido puede mejorar la disposicion a llamar a herramientas a costa de degradar razonamiento y precision.

## Benchmarks y rendimiento

Evaluacion THOX standard, publicada por el autor (2026-12-29, 150 items por conjunto, Ollama 0.40.26, sin thinking mode, Apple M4 Pro). La ficha advierte de que las diferencias de +-4 puntos a 150 items son ruido razonable.

| Test | Base (Llama-3.2-3B-Instruct) | ThoxMini-3B |
|---|---|---|
| GSM8K accuracy | 70,0% | 59,3% |
| MATH L1-4 accuracy | 66,0% | 50,0% |
| ARC-Challenge accuracy | 70,0% | 65,3% |
| Tool calls: llamada nativa emitida | 87,7% | 94,5% |
| Tool calls: exact match | 37,7% | 29,5% |
| Sin llamada cuando ninguna herramienta aplica | 52,0% | 33,0% |
| GSM8K mediana de tokens de respuesta | 161 | 103 |
| MATH mediana de tokens de respuesta | 240 | 166 |
| ARC mediana de tokens de respuesta | 62 | 7 |

En el GGUF Q4_K_M, la tabla resumen publicada reporta: GSM8K 59,3%, MATH L1-4 50,0%, ARC-C 65,3%, tool calls 95% nativas y 29,5% exactas. No hay resultados publicados de MMLU, HumanEval ni de la suite de seguridad.

## Requisitos de hardware

- VRAM/RAM para Q4_K_M: pico medido de 5.980 MB ejecutando con 32.768 tokens de contexto en Ollama 0.40.26; el archivo GGUF ocupa 2,02 GB.
- Adaptador safetensors: 97 MB adicionales sobre los pesos completos del base Llama 3.2 3B Instruct (consulta de la licencia y descarga del base requeridas aparte).
- GPU recomendadas: no publicadas por el autor; con 3B y Q4_K_M cabe holgadamente en RTX 3060 12 GB, RTX 4070, RTX 4090 y cualquier A10/H100, y en Apple Silicon desde un M1 de 8 GB.
- Ejecucion en consumer: si, en CPU-only con 8 GB de RAM (caso ThoxKey) y en los SoC allwinner A733 de 12 GB de los dispositivos ThoxMini y ThoxClip.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxllama-3b`), llama.cpp con el GGUF, y vLLM o TGI si se fusiona el adaptador LoRA sobre el base. No se documenta el metodo de fusion.
- Latencia y throughput: no disponibles; no se publican medidas de tokens por segundo. La reduccion de mediana de longitud en ARC (62 a 7 tokens) sugiere latencia percibida menor en ese dominio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento [GH] | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMini-3B | 3B + LoRA r16 | 128k (32k en dispositivos THOX) | GSM8K 59,3%, tool-native 94,5%, exact 29,5% | llama3.2 | Hugging Face (sin gating) y Ollama |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128k | GSM8K 70,0%, tool-native 87,7%, exact 37,7% | llama3.2 | Hugging Face con aceptacion de licencia |
| Llama-3.2-1B-Instruct | 1B | 128k | no evaluado | llama3.2 | Hugging Face |
| No hay otras variantes LoRA del 3B Instruct en la informacion disponible |

ThoxMini-3B no supera al base en razonamiento general, y solo gana en preferencia por emitir llamadas y brevedad. Como alternativa de 3B para pensamiento mas detallado debe preferirse el base. En modelos de 1-3B caben tambien Phi-3-mini y Gemma 2 2B, pero no hay datos en la informacion proporcionada para compararlos con la misma evaluacion THOX.

## Limitaciones y advertencias

- Degrada frente al base en GSM8K (10,7 puntos), MATH L1-4 (16 puntos), ARC-Challenge (4,7 puntos), exact match de tool calls (8,2 puntos) y abstencion cuando no hay herramienta (19 puntos menos). Es un asistente brevísimo, no un configurador general.
- Riesgo de llamar a una herramienta que no aplica: solo el 33% de los 100 prompts sin herramienta valida fueron ignorados correctamente. En produccion es imprescindible validar argumentos y disponibilidad antes de ejecutar.
- Brevidad extrema en ciencias (mediana de 7 tokens) puede recortar contexto y reducir utilidad en preguntas complejas.
- Unico idioma oficial: ingles. No hay validacion en castellano ni multilingue fuera de lo que herede el tokenizador de Llama 3.2.
- Sesgos: no disponible; el autor no publica analisis de sesgo ni datos del contenido del corpus de 1.565 ejemplos THOX.
- La seccion de entrenamiento y caracteristicas de la model card procede de una versión anterior y el autor advierte de que no se volvio a medir. Los datos de evaluacion son de un unico run con conjuntos de 150 items (margen +-4 puntos), por lo que las diferencias pequeñas deben tratarse como empate.
- Licencia: Llama 3.2 Community License. Uso comercial permitido con condiciones (atribucion "Built with Llama", limites de 700 millones de usuarios mensuales, politica aceptable de uso). El nombre "Thox" y los logos no se licencian. Se debe descargar y aceptar los terminos del base meta-llama/Llama-3.2-3B-Instruct ademas del adaptador.
- El repositorio ID Thox-ai/ThoxMini-3B no coincide con el nombre de la model card (ThoxLlama-3B) ni con el nombre en Ollama (Thox-ai/thoxllama-3b); los hashes publicados y el nombre en Ollama son de ThoxLlama-3B.
- El adaptador LoRA sin fusion requiere cargar los pesos completos del base, lo que anula en parte la ventaja del repositorio ligero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxMini-3B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Modelo en Ollama: https://ollama.com/Thox-ai/thoxllama-3b
- Repositorio ThoxLlama-3B (recursos graficos y evaluacion citados en la ficha): https://huggingface.co/Thox-ai/ThoxLlama-3B
- Licencia Llama 3.2 Community License: https://www.llama.com/llama3_2/license/
