# Xylolabs/Llama-3.1-8B-Instruct-CoreML

## Resumen

Llama-3.1-8B-Instruct-CoreML es un paquete de pesos en formato Core ML del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por Xylolabs y optimizado para ejecutarse en el Apple Neural Engine. Se trata de una conversión y cuantización a 8 bits del modelo instructivo original de Meta, pensada para desplegar generación de texto en hardware Apple Silicon (macOS 15 o posterior) sin necesidad de GPU dedicada ni de servidores en la nube.

El modelo conserva el comportamiento instructivo del original (generación de texto, razonamiento y código) y añade un runtime propio incluido en el repositorio (`llama.py`) con lectura de prompt y generación de tokens de forma secuencial. Con pesos de 8 bits, el paquete ocupa 8,1 GB y soporta hasta 4.096 tokens de contexto combinando prompt y respuesta.

Es relevante porque ofrece una vía de inferencia local con bajo consumo energético y una fidelidad muy alta al modelo original: la divergencia KL medida frente a FP32 en WikiText-2 es de 0,00041 y el token más probable coincide en el 98,8 % de los casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1 8B Instruct), convertido a Core ML para Apple Neural Engine |
| Parametros totales | 8B (aprox.) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 4.096 tokens (prompt + respuesta) |
| Tipos de cuantizacion | Pesos de 8 bits |
| Idiomas soportados | No disponible (la model card incluye evaluaciones en ingles y coreano) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | Core ML (paquete .mlmodel/.mlpackage); tamano del repo 8,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer denso de Llama 3.1 8B Instruct de Meta, con decodificacion autoregresiva y atencion completa. Xylolabs no entrena el modelo: realiza una conversion a Core ML y una cuantizacion de los pesos a 8 bits para que las operaciones se ejecuten sobre el Apple Neural Engine. El repositorio declara la relacion `base_model_relation: quantized` respecto a meta-llama/Llama-3.1-8B-Instruct.

No se detalla en la informacion disponible el corpus de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se documentan en esta ficha. La innovacion tecnica destacable es la propia conversion Core ML con pesos de 8 bits y el bundle de inferencia asociado, que incluye lectura de prompt (prefill) y muestreo manual mediante las funciones `read` y `logits`.

## Capacidades

- Generacion de texto autoregresiva en formato instruccional.
- Lectura de prompt (prefill) y generacion token a token con acceso a logits para implementar bucles de muestreo propios.
- Razonamiento y generacion de codigo heredados del modelo base Llama 3.1 Instruct.
- Capacidad multilingue heredada del modelo base; la model card incluye evaluaciones en ingles y coreano.
- Ejecucion en el Apple Neural Engine de hardware Apple Silicon con un consumo medido de 0,95 J por token generado y 0,032 J por token leido.
- El repositorio incluye un script de inicio (`llama.py`) y un prompt de arranque para agentes de programacion.
- No se documenta soporte explicito de tool calling, function calling, modo thinking ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Asistentes locales en macOS: el modelo puede ejecutarse integramente en el Neural Engine de un Mac con Apple Silicon, sin conexion a la nube, aprovechando la licencia y el formato Core ML para aplicaciones de escritorio.
- Procesamiento de texto privado en dispositivo: para resumir, clasificar o reescribir documentos que no deben salir del equipo, dado que la inferencia se realiza localmente con un contexto de hasta 4.096 tokens.
- Generacion de codigo en editores nativos de macOS: integrable mediante las funciones `read` y `logits` en un bucle de muestreo propio dentro de una app o extension de editor.
- Prototipado rapido en Mac mini con M4: con 222 tokens/s de lectura de prompt y 6,3 tokens/s de generacion, es adecuado para demos y pruebas de concepto con latencias interactivas.
- Aplicaciones con requisitos energeticos: el consumo de 0,95 J por token lo hace viable en entornos con bateria o dispositivos con restricciones termicas.
- Chatbots multi-turno de contexto moderado: con un contexto efectivo de 4.096 tokens (prompt y respuesta juntos) cubre conversaciones cortas y medias.
- Inferencia offline en el borde para tareas de procesamiento de texto por lotes donde no se requiera baja latencia estricta.

## Benchmarks y rendimiento

Los datos publicados corresponden a la fidelidad de la cuantizacion frente al modelo original en FP32, medidos en el Neural Engine, no a benchmarks estandar de calidad tipo MMLU o HumanEval.

| Texto | Divergencia KL (vs. FP32) | Mismo token mas probable |
|---|---|---|
| WikiText-2 | 0,00041 | 98,8 % |
| Wikipedia en coreano | 0,00038 | 99,1 % |
| Texto plano, ingles y coreano | 0,00044 | 99,2 % |
| Chats, ingles y coreano | 0,00191 | 98,5 % |

Rendimiento en Mac mini con M4:

| Tarea | Velocidad | Energia |
|---|---|---|
| Generacion de respuesta | 6,3 tokens/s | 0,95 J por token |
| Lectura de prompt | 222 tokens/s | 0,032 J por token |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware minimo: Apple Silicon con macOS 15 o posterior.
- Disco: aproximadamente 17 GB libres; cerca de la mitad los reserva macOS para la copia que prepara para el Neural Engine.
- Memoria: no se indica un minimo de RAM en la informacion disponible; el repo ocupa 8,1 GB y el modelo usa pesos de 8 bits.
- Arranque: la primera ejecucion tarda entre 1,5 y 2 minutos mientras macOS prepara esa copia; las siguientes, cerca de 1 segundo.
- Despliegue: paquete Core ML con script `llama.py` incluido; dependencias `coremltools`, `numpy`, `tokenizers` y `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no ejecutan formatos Core ML orientados al Neural Engine.
- Rendimiento de referencia: en Mac mini con M4, 222 tokens/s de lectura de prompt y 6,3 tokens/s de generacion.
- No es un formato pensado para GPU NVIDIA ni consumer GPU x86; la ejecucion se limita al Neural Engine y al hardware Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Instruct-CoreML | 8B | 4.096 tokens | Core ML (8 bits) | Llama 3.1 Community | Orientado a Neural Engine; 222 tok/s prefill, 6,3 tok/s decode en M4 |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 131.072 tokens (segun Llama 3.1) | Safetensors | Llama 3.1 Community | Modelo original en BF16/FP32; sin optimizacion para Apple Silicon |
| Otros paquetes Core ML de Llama 3.1 8B | 8B | No disponible | Core ML | Llama 3.1 Community | Existen conversiones de terceros; no se dispone de datos comparativos en la informacion |

El contexto efectivo de esta conversion queda limitado a 4.096 tokens, muy por debajo del contexto nativo de Llama 3.1, lo que es una diferencia relevante frente al modelo original.

## Limitaciones y advertencias

- La ventana de contexto se restringe a 4.096 tokens combinando prompt y respuesta, frente a los 131.072 tokens de Llama 3.1 original.
- Sesgos: hereda los sesgos del modelo base Llama 3.1 Instruct; no se documentan evaluaciones de sesgo especificas para esta cuantizacion.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de 8B; la cuantizacion a 8 bits introduce una divergencia adicional (KL de hasta 0,00191 en chats).
- Idiomas: la model card solo aporta evaluaciones en ingles y coreano; el comportamiento en castellano u otros idiomas no se ha documentado.
- Licencia: Llama 3.1 Community License; su uso comercial esta sujeto a los terminos de la licencia, junto con LICENSE, USE_POLICY.md y NOTICE del repositorio.
- Compatibilidad: requiere Apple Silicon y macOS 15 o posterior; no ejecutable en GPU NVIDIA ni en entornos Linux/Windows.
- Estado del repositorio: 0 descargas y 0 likes en la informacion disponible, y actualizacion reciente; conviene validar la calidad y el mantenimiento antes de uso en produccion.
- Preparacion de la primera ejecucion: requiere 1,5 a 2 minutos y aproximadamente 17 GB de espacio libre en disco.
- No se documentan capacidades de tool calling ni de agentes; el prompt incluido en la card esta orientado a lanzar la inferencia desde un agente de programacion, no a un modo agente del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-CoreML
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio del proyecto Tensix BFP GPTQ (referenciado en los activos de la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia, politica de uso y avisos: LICENSE, USE_POLICY.md y NOTICE dentro del repositorio de Hugging Face
