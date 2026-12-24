# Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit

## Resumen

Qwen3-VL-4B-Instruct-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon del modelo multimodal Qwen3-VL-4B-Instruct de Qwen (Alibaba), publicada por Xylolabs. El modelo original es un modelo de vision y lenguaje de 4.000 millones de parametros de la familia Qwen3-VL, con arquitectura `qwen3_vl`, capaz de procesar imagenes y texto conjuntamente (pipeline `image-text-to-text`) en tareas conversacionales.

La version MLX-4bit reduce el espacio de pesos a 2.318 GB mediante cuantizacion de precision mixta por debajo de 4,5 bits por peso, lo que permite ejecutar el modelo en equipos Mac con 16 GB de memoria unificada y una ventana de contexto de 32K, algo impracticable con el checkpoint BF16. La libreria de ejecucion es MLX (`mlx-lm`), el framework de Apple para inferencia en GPU integrada de Apple Silicon.

Su relevancia actual radica en que ofrece un VLM relativamente pequeno y de licencia Apache 2.0 ejecutable localmente en portatiles Mac sin GPU dedicada, con una perdida de precision documentada (KL media de 0,056 en WikiText-2 frente al BF16) y una tasa de coincidencia top-1 del 88,06 %, lo que permite evaluar el compromiso calidad/memoria frente a las variantes de 8, 6 y 3 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_vl (transformer multimodal de vision y lenguaje) |
| Parametros totales | 4B segun el nombre del modelo base (no verificado en la ficha) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit MLX (precision mixta, por debajo de 4,5 bpw); el autor publica tambien 8-bit, 6-bit y 3-bit |
| Idiomas soportados | no disponible (campo de idiomas vacio en la ficha; el modelo base Qwen3-VL es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX para `mlx-lm`), tamano de repo 2.3 GB |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion, no a un entrenamiento. El autor indica que el checkpoint deriva de `Qwen/Qwen3-VL-4B-Instruct` en la revision `ebb281ec` y que la cuantizacion es de 4 bits para el runtime MLX de Apple Silicon, con un peso medio por debajo de 4,5 bpw. El modelo base pertenece a la arquitectura `qwen3_vl` de Qwen, un transformer con codificador visual y decodificador de lenguaje, disenado para entrada imagen-texto y salida de texto conversacional.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni del procedimiento de cuantizacion (calibracion, esquema de grupos o capas protegidas). El autor compara la fidelidad de la cuantizacion frente a la referencia BF16 mediante divergencia KL y coincidencia top-1 en WikiText-2, chat y prosa reservada, lo que indica que se realizo una evaluacion de degradacion pero no se especifica el metodo de calibrado.

## Capacidades

- Generacion de texto conversacional a partir de entradas que combinan imagenes y texto (pipeline `image-text-to-text`).
- Comprension de imagenes y respuesta en lenguaje natural sobre su contenido, al ser un modelo de la familia Qwen3-VL.
- Razonamiento multimodal de un turno o multi-turno dentro de la ventana de contexto de 32K.
- Capacidades de agente y funcionamiento interactivo del modelo base, aunque no se documentan detalles de tool calling en la ficha.
- Ejecucion local en Apple Silicon mediante `mlx_lm.generate` con una unica linea de comando.
- Modo instructivo (`-Instruct`), orientado a seguir instrucciones del usuario en formato de chat.

## Casos de uso

- Asistente de escritorio en Mac sin GPU dedicada: con 2.318 GB de pesos y 16 GB de memoria unificada, el modelo cabe en un MacBook Air o Mac mini y permite responder preguntas sobre capturas de pantalla o imagenes arrastradas a una interfaz conversacional.
- Extraccion de informacion de documentos escaneados en local: el modelo puede recibir una imagen de factura, recibo o formulario y devolver campos estructurados en texto, sin enviar los documentos a servicios en la nube, lo que encaja con el procesamiento de imagen-texto y la licencia permisiva.
- Analisis de graficos y capturas de paneles en flujos de trabajo de investigacion: un investigador puede pasar automaticamente figuras de articulos o graficos exportados a una demo para obtener descripciones y valores aproximados con contexto de 32K para varias imagenes por sesion.
- Prototipado rapido de demos de vision por computador en portatil: el checkpoint se ejecuta con `mlx_lm.generate` sin infraestructura de servidor, por lo que sirve para validar prompts multimodales antes de migrar a un despliegue en GPU.
- Generacion asistida de texto a partir de imagenes en herramientas de accesibilidad: descripciones alternativas para imagenes de una coleccion local en un portatil de gama media con 16 GB de memoria.
- Evaluacion de compromiso de cuantizacion: como referencia practica para comparar las variantes 3, 4, 6 y 8 bits del mismo autor, usando las metricas KL y top-1 publicadas, en procesos de seleccion de checkpoint para produccion en Mac.
- Clasificacion y moderacion de imagenes en entornos privados: etiquetar contenido visual con instrucciones textuales dentro de un pipeline local, aprovechando que el modelo y el runtime son ejecutables sin conexion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de cuantizacion frente a la referencia BF16 (divergencia KL media y coincidencia top-1 en token), no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,318 | 0,056242 | 88,06 % | 0,054782 | 89,84 % | 0,057289 | 88,00 % | - |
| Xylolabs MLX 8-bit | 4,274 | 0,002275 | 98,22 % | 0,001722 | 98,20 % | 0,003709 | 97,69 % | - |
| Xylolabs MLX 6-bit | 3,437 | 0,003875 | 97,84 % | 0,002506 | 97,84 % | 0,002732 | 97,43 % | - |
| Xylolabs MLX 3-bit | 2,061 | 0,102170 | 87,72 % | 0,095687 | 88,61 % | 0,080917 | 86,22 % | 6/7 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: la tabla del autor indica encaje con 32K de contexto en MacBook Air y Mac mini con 16 GB, MacBook Pro y Mac mini con 24 GB, 36 GB, 48 GB y 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB.
- Peso del checkpoint: 2,318 GB en disco y en memoria; el resto del presupuesto de memoria se consume en cache KV y estado de la aplicacion, por lo que 16 GB es el minimo documentado para 32K de contexto.
- GPU dedicadas: no se documentan requisitos para NVIDIA; el formato MLX esta pensado para Apple Silicon (M-series), no para CUDA.
- No cabe en GPU consumer NVIDIA en su forma actual por incompatibilidad de runtime; para esos entornos habria que usar el checkpoint original Qwen3-VL-4B-Instruct con otro formato.
- Opciones de despliegue: `mlx_lm.generate --model Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit --prompt "Hello"` y la guia Model Zoo del autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa | Licencia | Runtime |
|---|---|---|---|---|---|
| Xylolabs MLX 4-bit (esta ficha) | 4B | 32K | KL 0,056 / top-1 88,06 % (WikiText-2, frente a BF16) | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs MLX 6-bit | 4B | 32K | KL 0,0039 / top-1 97,84 % | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs MLX 8-bit | 4B | 32K | KL 0,0023 / top-1 98,22 % | Apache 2.0 | MLX (Apple Silicon) |
| Qwen/Qwen3-VL-4B-Instruct (BF16) | 4B | 32K (segun ficha del modelo base) | referencia | Apache 2.0 | Transformers, vLLM y otros |

No se dispone en la informacion proporcionada de comparativas frente a otros VLM de tamano similar (por ejemplo de otras familias de vision-lenguaje), por lo que no se incluyen cifras de terceros.

## Limitaciones y advertencias

- Degradacion medible por cuantizacion: frente al BF16, la variante 4-bit presenta una divergencia KL media de 0,056 y una coincidencia top-1 del 88,06 % en WikiText-2; en tareas sensibles a precision puede acumular errores frente a las variantes 6 u 8 bits, que son entre 14 y 24 veces menores en KL.
- El autor etiqueta la variante de 4 bits como destinada a entornos con memoria limitada; no la presenta como sustituta sin perdidas del checkpoint original.
- Es una cuantizacion de terceros (Xylolabs), no publicada por Qwen; la responsabilidad de la calidad del proceso de cuantizacion recae en el publicador, y la ficha no detalla el metodo de calibracion.
- Riesgo de alucinacion inherente a los VLM de 4B: las descripciones de imagenes y la lectura de texto en capturas pueden contener errores, especialmente en documentos densos o de baja resolucion; no se documenta el procedimiento de entrenamiento (RLHF/DPO) ni mitigaciones por lo que este riesgo no puede acotarse.
- Idiomas soportados no disponibles en la ficha; el modelo base Qwen3-VL es multilingue, pero no hay datos verificados en esta ficha sobre el rendimiento por idioma tras la cuantizacion.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; conviene conservar el aviso de licencia y la referencia al modelo base Qwen3-VL-4B-Instruct.
- Dependencia de Apple Silicon y de la libreria `mlx-lm`: no es desplegable en GPU NVIDIA, AMD o servidores x86 con CUDA sin convertir a otro formato y runtime.
- Contexto documentado de 32K solo en combinacion con los perfiles de memoria indicados; superarlo no esta verificado en la informacion disponible.
- El recuento de parametros de la ficha aparece sin verificar (4B por nombre); no debe usarse para inferir VRAM ni tamano real de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del proyecto TenSix: https://github.com/XylolabsInc/tensix-bfp-gptq
