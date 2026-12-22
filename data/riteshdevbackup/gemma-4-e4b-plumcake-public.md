# riteshdevbackup/gemma-4-e4b-plumcake-public

## Resumen

Plumcake Public es una modificacion experimental e independiente de Gemma 4 E4B IT, el modelo multimodal de Google. El autor, riteshdevbackup, publica un checkpoint BF16 modificado junto con una conversion Q8_0 en formato GGUF para uso local. La modificacion afecta a 44 matrices de pesos del decodificador de texto del modelo base, lo que segun la propia model card reduce la tasa de frases de rechazo ante peticiones daninas en comparacion con el original.

El modelo conserva la arquitectura, el tokenizador y la configuracion del Gemma 4 E4B IT de Google, pero no cuenta con evaluacion independiente de calidad, precision factual ni seguridad. Google no produce ni respalda esta modificacion. Se distribuye bajo licencia Apache 2.0 y esta orientado a investigacion, no a produccion sin supervision.

La relevancia de esta ficha es limitada: se trata de un derivado no oficial con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks publicados y con advertencias explicitas del autor sobre comportamiento inseguro. Se documenta aqui por rigor, pero no se recomienda su uso en entornos productivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Gemma 4 E4B IT; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | No disponible (el recuento de parametros no esta verificado y no se debe inferir del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint original modificado) y Q8_0 (GGUF, solo texto) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (cuatro shards con indice) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es una modificacion del checkpoint Gemma 4 E4B IT de Google. Segun la model card, se han modificado 44 matrices de pesos del decodificador de texto del modelo base. Los archivos de indice, configuracion y tokenizador se exportaron junto con el checkpoint. La conversion a Q8_0 se realizo con llama.cpp.

No se proporciona informacion sobre el proceso de entrenamiento o ajuste aplicado (datos, numero de tokens, metodo de optimizacion como RLHF o DPO), ni sobre innovaciones tecnicas adicionales. La model card indica que la cuantizacion puede alterar las salidas y que la conversion Q8_0 no tiene benchmark de comportamiento independiente. El GGUF no incluye proyector multimodal, por lo que la version cuantizada es solo de texto.

## Capacidades

- Generacion de texto y conversacion multiturno, heredadas del modelo base Gemma 4 E4B IT.
- Capacidad multimodal image-text-to-text en el checkpoint BF16 (no en el GGUF Q8_0, que carece de proyector multimodal).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento con etiquetas think: no confirmado en la informacion disponible.
- El autor advierte que el modelo modificado puede responder a peticiones inseguras que el original rechazaria.

## Casos de uso

- Investigacion sobre comportamiento de rechazo: el modelo permite estudiar como la modificacion de 44 matrices del decodificador de texto altera la tasa de frases de rechazo ante peticiones daninas, comparando con el Gemma 4 E4B IT original.
- Experimentacion academica con cuantizacion: la conversion Q8_0 en GGUF permite analizar el impacto de la cuantizacion en las salidas de un modelo modificado, aunque sin benchmark independiente.
- Pruebas locales en LM Studio o llama.cpp: el archivo Q8_0 se puede cargar directamente para explorar el comportamiento del modelo en entornos de escritorio, siempre con revision manual de las salidas.
- Evaluacion de riesgos de seguridad: dado que el autor documenta una menor tasa de rechazo, el modelo sirve como caso de estudio para disenar filtros y guardarrailes externos en pipelines de investigacion.
- Analisis de derivados no oficiales: util para estudiar como se distribuyen modificaciones de modelos base bajo licencias permisivas y que controles de integridad (SHA256SUMS) acompanan a estos releases.
- Docencia sobre licencias y atribucion: el caso ilustra la obligacion de indicar el modelo base y la ausencia de respaldo del autor original en derivados comunitarios.

No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes autonomos ni ninguna aplicacion sensible, dada la ausencia de evaluacion de calidad y las advertencias de seguridad del propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las comprobaciones realizadas no establecen calidad general de tareas, precision factual ni seguridad, y que la conversion Q8_0 carece de benchmark de comportamiento independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no publica el numero de parametros y advierte que no se debe inferir del tamano del repo (23,9 GB, que incluye BF16 y GGUF).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el formato Q8_0 en GGUF esta pensado para LM Studio y llama.cpp, pero no se especifican requisitos de memoria.
- Opciones de despliegue: Transformers (shards Safetensors con indice, tokenizador y configuracion) y llama.cpp / LM Studio (GGUF Q8_0, solo texto).
- Latencia y throughput estimados: no disponible.
- Integridad de archivos: el autor proporciona SHA256SUMS para verificar los ficheros descargados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| riteshdevbackup/gemma-4-e4b-plumcake-public | No disponible | No disponible | Sin benchmarks publicados; advertencia de menor tasa de rechazo | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| google/gemma-4-E4B-it (modelo base) | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face (referenciado como base) |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo modificado puede responder a peticiones inseguras que el original rechazaria; el autor lo documenta explicitamente.
- La ausencia de una frase de rechazo no indica que la respuesta sea precisa o segura.
- No hay evaluacion independiente de calidad general, precision factual ni seguridad.
- La conversion Q8_0 no tiene benchmark de comportamiento independiente y puede alterar las salidas.
- El GGUF Q8_0 no incluye proyector multimodal: solo funciona como modelo de texto.
- No se dispone de datos sobre sesgos, idiomas soportados ni longitud de contexto.
- Google no produce ni respalda esta modificacion.
- Uso comercial permitido por la licencia Apache 2.0, pero el autor recomienda revisar las salidas y mantener el modelo alejado de herramientas no supervisadas y de decisiones criticas para la seguridad.
- El recuento de parametros no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir del tamano del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/riteshdevbackup/gemma-4-e4b-plumcake-public
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Repositorio de llama.cpp (referenciado para la conversion Q8_0): https://github.com/ggml-org/llama.cpp/tree/7ccfbb8c0393097afe9a23c853d21d49446c2fc7
- Licencia Apache 2.0: ./LICENSE (en el repositorio del modelo)
- Sumas de verificacion: ./SHA256SUMS (en el repositorio del modelo)
