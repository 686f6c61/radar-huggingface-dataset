# Xylolabs/Qwen3-1.7B-ctx1024-CoreML

## Resumen

Qwen3-1.7B-ctx1024-CoreML es una conversion a Core ML de Qwen/Qwen3-1.7B publicada por Xylolabs, pensada para ejecutarse en el Apple Neural Engine (ANE) mediante su runtime xyloNPU. El paquete lleva pesos cuantizados a 8 bits y ocupa 2,1 GB en el repositorio, con una ventana maxima de 1.024 tokens compartida entre prompt y respuesta.

El modelo resuelve el despliegue local en Apple silicon sin depender de APIs en la nube: en un Mac mini con chip M4 reporta 68 ms hasta el primer token y 24 tokens por segundo de generacion. Su relevancia practica esta en la combinacion de un modelo base de 1,7B parametros con un formato nativo para ANE y un servidor compatible con la API de chat estilo OpenAI.

Esta variante "ctx1024" es la version recortada en contexto: el autor recomienda el paquete Qwen3-1.7B-CoreML, con los mismos pesos, que admite 2.048 tokens y es mas rapido en todas las longitudes. Las etiquetas think del modelo original se omiten en este empaquetado: xyloNPU responde sin paso de razonamiento y con decodificacion greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), exportada a Core ML para Apple Neural Engine |
| Parametros totales | 1,7B (heredados de Qwen/Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (prompt y respuesta combinados) |
| Tipos de cuantizacion | 8 bits (pesos cuantizados) |
| Idiomas soportados | no disponible en la ficha; la evaluacion incluye WikiText-2 y Wikipedia en coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (libreria coreml); tamano del repo 2,1 GB |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada de Qwen3-1.7B, un transformer de 1,7B parametros de la familia Qwen3. Xylolabs aplica cuantizacion de 8 bits y exporta el grafo a Core ML para que las operaciones se ejecuten en el Apple Neural Engine a traves de xyloNPU v0.4.0. No se detalla en la informacion disponible el metodo exacto de cuantizacion (por ejemplo, si es GPTQ, aunque el repositorio de la organizacion se denomina tensix-bfp-gptq) ni los datos de entrenamiento del modelo base.

La validacion de fidelidad frente al original en FP32 mide divergencia KL de 0,0010 en WikiText-2 (98,6% de coincidencia en el token mas probable) y 0,0009 en Wikipedia en coreano (98,2% de coincidencia). Segun el autor, es la variante de 8 bits o menos mas cercana al original entre las comparadas en su BENCHMARKS.md. El empaquetado no ejecuta el modo de razonamiento del modelo original y fija decodificacion greedy. El primer arranque tarda unos 50 segundos porque macOS prepara el modelo para el ANE; el segundo, unos 12 segundos, y a partir del tercero, unos 2 segundos.

## Capacidades

- Generacion de texto conversacional en un empaquetado Core ML optimizado para ANE.
- Servidor local compatible con la API de chat estilo OpenAI en `http://127.0.0.1:8000/v1` mediante `xylo-npu serve`.
- Inferencia local con decodificacion greedy, sin paso de razonamiento (etiquetas think desactivadas en el runtime).
- Contexto de hasta 1.024 tokens compartidos entre prompt y respuesta.
- Capacidades multilingues no documentadas en la ficha; hay evaluacion de fidelidad en coreano e ingles.
- No se documentan tool calling, function calling, capacidades de agente, vision, audio ni modo thinking.

## Casos de uso

- Asistente conversacional local en Mac: con 68 ms hasta el primer token en M4 y 24 tokens/s, es adecuado para un chat de escritorio que debe responder con baja latencia sin conexion a internet ni costes de API.
- Preguntas y respuestas sobre fragmentos cortos: la ventana de 1.024 tokens sirve para resumir notas, correos o fichas breves donde el documento y la respuesta caben en el limite.
- Prototipado rapido de aplicaciones de texto en Apple silicon: el servidor `xylo-npu serve` expone una API compatible con OpenAI, lo que permite reutilizar clientes y codigo existentes sin cambios.
- Automatizacion de tareas de procesado de texto en un Mac mini: clasificacion, reescritura o extraccion sobre entradas cortas ejecutadas en el ANE, liberando CPU y GPU para otras cargas.
- Demos y pruebas de concepto de inferencia en dispositivo para equipos que ya trabajan con Core ML: el paquete se integra en el flujo xyloNPU con un unico comando de descarga y ejecucion.
- Evaluacion comparativa de cuantizacion en ANE: sirve como referencia para medir divergencia KL y coincidencia de tokens frente al modelo original en FP32 antes de elegir otro empaquetado.
- Uso educativo y de investigacion en entornos sin acceso a GPU dedicada: un modelo de 1,7B en 2,1 GB cabe en un equipo de sobremesa Apple con disco libre suficiente (unos 8,5 GB durante la compilacion).

## Benchmarks y rendimiento

Datos publicados por el autor (fidelidad frente al original en FP32, medidos en el Neural Engine):

| Prueba | Divergencia KL | Coincidencia en el token mas probable |
|---|---|---|
| WikiText-2 | 0,0010 | 98,6% |
| Wikipedia en coreano | 0,0009 | 98,2% |

Rendimiento reportado en Mac mini con M4: 68 ms hasta el primer token y 24 tokens por segundo.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a un BENCHMARKS.md del repositorio con las condiciones de medida.

## Requisitos de hardware

- Hardware: Apple silicon con macOS 15 o posterior; el modelo se ejecuta en el Apple Neural Engine.
- Memoria y disco: el repositorio ocupa 2,1 GB y el autor indica unos 8,5 GB de disco libre, la mayor parte para las copias que macOS compila.
- No cabe en GPU consumer x86 (NVIDIA, AMD) en este formato: es un paquete Core ML exclusivo para ANE. En ese sentido, "consumer GPU" equivale a los chips M-series de Apple.
- Software: `uv`, Rust 1.100 o posterior y xyloNPU v0.4.0 o posterior; instalacion con `MATURIN_PEP517_ARGS="--features ane" uv pip install '.[exports]'`.
- Despliegue: runtime xyloNPU con los comandos `xylo-npu fetch`, `xylo-npu run` y `xylo-npu serve` (API estilo OpenAI en el puerto 8000). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Tiempos de arranque: unos 50 s la primera vez, 12 s la segunda y 2 s a partir de la tercera.
- Latencia y throughput: 68 ms al primer token y 24 tokens/s en Mac mini M4 segun el autor; no hay datos para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-ctx1024-CoreML | 1,7B | 1.024 tokens | Core ML, 8 bits | Apache-2.0 | 68 ms TTFT, 24 tok/s en M4; KL 0,0010 en WikiText-2 |
| Xylolabs/Qwen3-1.7B-CoreML | 1,7B | 2.048 tokens | Core ML, mismos pesos | Apache-2.0 | Mas rapido en todas las longitudes y mayor contexto segun el autor; cifras concretas no disponibles |
| Qwen/Qwen3-1.7B (original) | 1,7B | no disponible en la informacion | Pesos originales (safetensors) | Apache-2.0 | Referencia en FP32 para la comparacion de fidelidad |
| Otras build de 8 bits o menos comparadas en BENCHMARKS.md | no disponible | no disponible | no disponible | no disponible | Peor KL que esta build segun el autor; datos no disponibles |

## Limitaciones y advertencias

- Contexto recortado a 1.024 tokens compartidos entre prompt y respuesta: insuficiente para documentos largos, historiales de conversacion extensos o tareas de agente con muchos pasos.
- El paquete no ejecuta el modo de razonamiento del modelo original y usa decodificacion greedy, lo que limita la calidad en tareas que requieren cadena de pensamiento o muestreo.
- Dependencia fuerte de la plataforma: solo Apple silicon con macOS 15 o posterior, xyloNPU v0.4.0 y el toolchain Rust indicado; no es portable a Linux ni a GPUs de otros fabricantes.
- Herramienta y runtime jovenes (v0.4.0) y modelo con pocas descargas (332) y ninguna valoracion; el mantenimiento y la compatibilidad futura no estan garantizados.
- Riesgo de alucinacion habitual en modelos de 1,7B, agravado por la ausencia de razonamiento explicito en este empaquetado.
- Idiomas soportados no declarados en la ficha; la evaluacion solo cubre ingles y coreano, por lo que el rendimiento en castellano no esta medido.
- Licencia Apache-2.0 con NOTICE adicional en el repositorio: conviene revisarlo antes de redistribuir el paquete Core ML.
- La variante ctx1024 es estrictamente inferior a Qwen3-1.7B-CoreML segun el propio autor; solo tiene sentido si se busca el paquete mas pequeno o una ventana reducida deliberadamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-ctx1024-CoreML
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Paquete alternativo con contexto de 2.048 tokens: https://huggingface.co/Xylolabs/Qwen3-1.7B-CoreML
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-ctx1024-coreml/
- Repositorio xyloNPU: https://github.com/XylolabsInc/xyloNPU
- Repositorio tensix-bfp-gptq (usado en los assets de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
