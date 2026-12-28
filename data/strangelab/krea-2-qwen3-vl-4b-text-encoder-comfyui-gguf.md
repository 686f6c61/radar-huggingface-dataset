# strangelab/Krea-2-Qwen3-VL-4B-Text-Encoder-ComfyUI-GGUF

## Resumen

Krea-2-Qwen3-VL-4B-Text-Encoder-ComfyUI-GGUF es una cuantización en formato GGUF del codificador de texto y visión Qwen3-VL-4B-Instruct, publicada por strangelab para su uso como text encoder del pipeline de generación de imágenes Krea 2 dentro de ComfyUI. El modelo base es la variante Instruct de Qwen3-VL en su versión de 4B de parámetros (4.437.815.808 pesos completos según los metadatos del Hub), un transformer multimodal que acepta texto e imágenes y produce representaciones conjuntas a lo largo de doce capas.

El problema que resuelve es el coste de memoria y disco del codificador estándar del flujo Krea 2: frente a los 5,24 GB del fichero FP8 y los 4,86 GB del INT8 originales, esta cuantización Q4 ocupa 3,75 GB en un único fichero GGUF que además incluye los pesos de visión, de modo que no se necesita un `mmproj` separado. Se carga con el nodo CLIPLoader (GGUF) del plugin ComfyUI-GGUF seleccionando el tipo `krea2`. Solo se distribuye el codificador de prompts y referencias visuales; el modelo de difusión, su loader y el VAE siguen siendo necesarios y no se reemplazan.

Su relevancia práctica es que permite ejecutar un codificador multimodal de 4B en máquinas domésticas y de gama de consumo, con una degradación mínima frente a BF16 (coseno medio de 0,995341 en cinco prompts de texto y 0,99088 en ocho fotografías de referencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de texto y visión), base Qwen3-VL-4B-Instruct; doce capas |
| Parametros totales | 4.437.815.808 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF, fichero unico Q4_K_M con capas q8 tempranas ("Q4_K_M-Q8-early"); referencia de comparacion FP8 e INT8 a 5,24 GB y 4,86 GB respectivamente |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3.752.356.224 bytes en el fichero publicado; 3,8 GB de tamano total del repositorio) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen3-VL-4B-Instruct original, no un entrenamiento nuevo. Hereda por tanto la arquitectura del codificador multimodal de Qwen3-VL: un backbone de transformer con componentes de atención y proyección sobre tokens visuales y Texto. La cuantización conserva las doce capas del encoder de prompt de Krea 2, algo relevante porque el autor documenta que con los ficheros GGUF separados de Qwen (Qwen3-VL-4B-Instruct-GGUF) en la versión del plugin city96 el loader detectó 2.560 características en lugar de las 30.720 esperadas, como si hubiera identificado un modelo solo de texto.

Los pesos de visión están integrados en el mismo fichero GGUF, por lo que el nodo no requiere un fichero `mmproj` adicional. La cuantización se diseñó manteniendo las capas iniciales en Q8 (etiqueta `Q8-early`) y el resto en Q4_K_M, una estrategia que prioriza las capas de menor profundidad en precisión más alta para preservar la calidad de las representaciones de entrada.

No se dispone de datos sobre el corpus de entrenamiento, el número de tokens, el uso de RLHF o DPO ni del procedimiento de destilación o alineación; esos detalles pertenecen al modelo base Qwen3-VL-4B-Instruct y no se han documentado en la ficha de esta cuantización. Los experimentos de cuantización publicados se limitan a mediciones de fidelidad numérica frente a BF16 y a dos pruebas de renderizado en ComfyUI.

## Capacidades

- Codificación de prompts de texto para el pipeline de imagen a partir de texto de Krea 2, con 30.720 características de salida en el nodo `krea2`.
- Codificación de imágenes de referencia para flujos de transferencia de estilo: el fichero incluye los pesos de visión y acepta fotografías como entrada de referencia.
- Coincidencia casi exacta con BF16 en embeddings de texto: coseno medio de 0,995341 sobre cinco prompts, sin muestreo de difusión implicado.
- Coincidencia alta en entradas de imagen: coseno medio de toda la tensor de 0,99088 y peor caso de 0,945327 sobre ocho fotografías Kodak reservadas.
- Integración directa con ComfyUI mediante CLIPLoader (GGUF) y el plugin ComfyUI-GGUF 1.1.10, con ComfyUI 0.50.0 y frontend 1.62.3 probados.
- Funcionamiento solo en CPU: en un M4 ejecutó ocho entradas de imagen con una mediana de 3,0658 segundos por llamada.
- Idiomas: inglés y chino, según los metadatos del modelo.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking propias de este paquete; el pipeline declarado es text-to-image.

## Casos de uso

- Flujos de estilo con imagen de referencia en ComfyUI: el encoder procesa las fotografías de referencia y su prompt en un único fichero GGUF de 3,75 GB, lo que permite montar el workflow Krea 2 Turbo GGUF con estilo en GPUs de consumo. El autor publica un workflow (`Krea-2-Turbo-GGUF-Style.json`) con los dos nodos de prompt conectados y una comprobación de referencia previa al encolado.
- Ahorro de espacio y de transferencia en instalaciones de ComfyUI: reduce de 5,24 GB (FP8) o 4,86 GB (INT8) a 3,75 GB, es decir, 1,49 GB menos frente al FP8, con el total de cuatro ficheros pasando de 12,21 GB a 10,72 GB, lo que facilita contenedores Docker, entornos portátiles o instalaciones en disco pequeño.
- Inferencia en hardware sin GPU dedicada: con tiempos medianos de 3,07 s por imagen de referencia en CPU M4, es viable generar con el encoder en portátiles Mac o máquinas de servidor sin acelerador, dejando la difusión para otro nodo o infraestructura.
- Reproducción numerica de un resultado de referencia: el coseno medio frente a BF16 es de 0,995341 en texto y 0,99088 en imagen, suficiente para rehacer una serie de prompt y semilla fijas sin almacenar los 5–8 GB de pesos BF16 del encoder.
- Automatizacion de lotes por API de ComfyUI: el paquete está marcado como `endpoints_compatible`, y el ahorro de memoria permite mantener el encoder en residencia mientras rota modelos de difusión, lo que reduce cargas y descargas repetidas por trabajo.
- Sustitucion de emergencia de un encoder Qwen aislado: el fichero incluye las doce capas y el total de 30.720 características, por lo que en caso de que los GGUF oficiales de Qwen produzcan 2.560 características bajo el nodo `krea2`, este archivo documentado por el autor es la alternativa verificada.
- Evaluacion rapida de calidad de cuantizacion: la métrica de coseno por tensor (peor caso de 0,945327 en fotografía) permite decidir si la pérdida de 1,49 GB frente a FP8 afecta a un estilo o categoría de referencia concreta antes de desplegarlo.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index son mediciones de fidelidad del encoder y de tiempos de ejecución en ComfyUI, no puntuaciones de MMLU, HumanEval o GSM8K, que no se han publicado. No hay muestreo de difusión en la primera tabla y la segunda mide una primera imagen completa.

Condiciones del primer bloque: ComfyUI 0.49.0 sobre CPU M4, cinco prompts de texto y ocho fotografías Kodak reservadas, solo encoder, coseno frente a BF16.

| Metrica | Valor |
|---|---|
| Fichero GGUF unico (bytes) | 3.752.356.224 |
| Fichero FP8 de ComfyUI (bytes) | 5.242.467.968 |
| Fichero INT8 de ComfyUI (bytes) | 4.858.559.240 |
| Coseno medio frente a BF16, cinco prompts de texto | 0,995341 |
| Coseno medio de toda la tensor frente a BF16, ocho fotos | 0,99088 |
| Peor coseno de toda la tensor frente a BF16, ocho fotos | 0,945327 |
| Mediana de segundos por foto en CPU, ocho llamadas | 3,0658 |
| Coseno medio INT8 frente a BF16, mismas ocho entradas | 0,999876 |

Condiciones del segundo bloque: Linux con NVIDIA L40S, ComfyUI 0.50.0, dos fotos Kodak, un prompt y una semilla, Q4 manual e importado frente a FP8, mismo modelo de difusión Q3, ocho pasos, 512x512, servidor ComfyUI fresco en cada par, tiempos con la primera carga de modelo incluida y sin descargas ni arranque.

| Metrica | Valor |
|---|---|
| Imagenes identicas al Q4 manual (de dos) | 2 |
| Bytes totales de cuatro ficheros con Q4 | 10.724.793.622 |
| Bytes totales de cuatro ficheros con FP8 | 12.214.905.366 |
| Primera imagen, Q4 importado (s) | 29,488 |
| Primera imagen, FP8 (s) | 19,923 |
| Primera imagen, Q4 manual (s) | 26,2 |
| Segunda imagen, Q4 manual e importado (s) | 14,5 |
| Segunda imagen, FP8 (s) | 14,2 |

La comparativa de la ficha del autor resume la primera imagen en 19,9 s para FP8, 26,2 s para Q4 manual y 29,5 s para Q4 importado, con 14,5 s en segunda imagen para Q4. Ambos caminos Q4 produjeron píxeles idénticos en las dos referencias, mientras que las imágenes FP8 difirieron. Según el autor, esta prueba no establece la calidad general de imagen ni los requisitos de memoria.

## Requisitos de hardware

- VRAM y disco del encoder: 3,75 GB de fichero GGUF; el total del workflow de referencia (difusión Q3, encoder Q4, VAE y adaptador de estilo) es de 10,72 GB frente a 12,21 GB con encoder FP8.
- GPU probadas: NVIDIA L40S en Linux, con primera imagen en 29,5 s (Q4 importado) y 26,2 s (Q4 manual) a 512x512 y ocho pasos, frente a 19,9 s con FP8.
- CPU: Apple M4 ejecutó el encoder en CPU con mediana de 3,0658 s por entrada de imagen; las dos pruebas en Mac no completaron una imagen FP8 dentro de los límites del autor.
- Cabe en GPU de consumo: no hay cifras medidas para RTX 4080/4090 en la información disponible, pero un encoder de 3,75 GB deja margen en tarjetas de 8–12 GB siempre que el modelo de difusión Q3 y el VAE se ubiquen en la misma VRAM o se descarguen entre nodos.
- Despliegue: ComfyUI 0.50.0 con plugin ComfyUI-GGUF 1.1.10 y frontend 1.62.3 mediante CLIPLoader (GGUF) con tipo `krea2`; no se documenta soporte de vLLM, TGI, llama.cpp u Ollama para este paquete, pues su función es la carga en ComfyUI.
- Latencia: 14,5 s para la segunda imagen en Q4 frente a 14,2 s en FP8 en L40S; el coste principal del Q4 aparece en la primera imagen, donde la carga de modelo añade entre 6 y 9 s respecto a FP8.
- Memoria: el autor no publica pico de VRAM medido; solo indica que la prueba de dos fotos no sirve para establecer requisitos de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Formato y tamano | Contexto | Licencia | Notas de rendimiento |
|---|---|---|---|---|---|
| Krea-2-Qwen3-VL-4B Text Encoder GGUF (este) | 4,44B | GGUF unico 3,75 GB | No disponible | Apache 2.0 | Coseno 0,995341 en texto y 0,99088 en imagen vs BF16 |
| Qwen/Qwen3-VL-4B-Instruct-GGUF (ficheros oficiales separados) | 4,44B | GGUF | No disponible | Apache 2.0 | El autor reporta 2.560 caracteristicas en lugar de 30.720 con city96 |
| Krea 2 encoder FP8 de ComfyUI | No disponible | FP8, 5,24 GB | No disponible | Apache 2.0 (base) | Primera imagen en L40S: 19,9 s; imagenes distintas al Q4 |
| Krea 2 encoder INT8 de ComfyUI | No disponible | INT8, 4,86 GB | No disponible | Apache 2.0 (base) | Coseno 0,999876 vs BF16 en ocho imagenes |

## Limitaciones y advertencias

- Ambito reducido: el paquete contiene solo el codificador de prompt y referencia; no sustituye al modelo de difusión Krea 2, a su loader ni al VAE, que deben mantenerse.
- Riesgo de deteccion incorrecta del modelo: si el loader identifica un modelo solo de texto, Krea 2 puede recibir 2.560 características en vez de 30.720. El autor documenta que el fichero aporta las doce capas y aconseja el nodo con tipo `krea2`.
- La prueba de renderizado del autor se limita a un prompt, dos fotos, una semilla, ocho pasos y 512x512, y el propio autor advierte de que no permite extraer conclusiones sobre calidad general ni memoria.
- El peor caso de coseno por tensor en imagen baja a 0,945327, de modo que determinadas fotografías de referencia pueden degradarse más que la media.
- Diferencias frente a FP8: la cuantización Q4 puede alterar la imagen generada; en las pruebas del autor las dos rutas Q4 coincidieron entre sí pero se apartaron de FP8. Si se necesita máxima fidelidad, INT8 ofrece 0,999876 de coseno a 4,86 GB.
- Idiomas: solo ingles y chino; prompts en castellano no aparecen entre los casos evaluados y el comportamiento no está medido.
- Sin datos sobre sesgos, tasa de alucinación ni longitud de contexto; el modelo es un encoder para condicionamiento, no un generador de texto que deba auditarse por alucinación, pero hereda los sesgos del corpus de Qwen3-VL-4B-Instruct.
- Licencia Apache 2.0, por lo que el uso comercial está permitido siempre que se respeten las condiciones de atribución; el aviso de licencia de la ficha del modelo base no aparece en la información disponible.
- Descargas incompletas en el frontend: el botón "Download all" omite los dos ficheros GGUF, por lo que hay que descargar el encoder y el modelo de difusión por separado.
- Se recomienda empezar a 0,25 MP con "Refine Prompt" desactivado; el autor elimina la previsualización del workflow original porque podía terminar sin guardar imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/Krea-2-Qwen3-VL-4B-Text-Encoder-ComfyUI-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- GGUF oficiales de Qwen: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
- Plugin ComfyUI-GGUF (city96, revision 6ea2651): https://github.com/city96/ComfyUI-GGUF/tree/6ea2651e7df66d7585f6ffee804b20e92fb38b8a
- Registro del nodo ComfyUI-GGUF: https://registry.comfy.org/nodes/comfyui-gguf
- Modelo de difusion Krea 2 Turbo Q3_K_M (byteshape): https://huggingface.co/byteshape/Krea-2-Turbo-GGUF
- Repositorio Comfy-Org/Krea-2 (VAE y adaptador de estilo): https://huggingface.co/Comfy-Org/Krea-2
- Workflow de estilo: ./workflows/Krea-2-Turbo-GGUF-Style.json
- Ajustes y resultados de la prueba de estilo: ./workflows/style-check.json
