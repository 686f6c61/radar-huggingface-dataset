# xavier188/Qwen4-35BA3B-Uncensored

## Resumen

Qwen4-35BA3B-Uncensored es una distribucion en formato GGUF del modelo multimodal Qwen4-35B-A3B, publicada por el usuario xavier188 en Hugging Face. Se trata de una cuantizacion lista para usar en llama.cpp y LM Studio que conserva las capacidades de comprension de imagen y texto del modelo base de Qwen, pero con el alineamiento de seguridad relajado: el autor declara una tasa de rechazo medida del 2,5% en cada variante incluida.

El modelo base es un Mixture-of-Experts (MoE) de la familia Qwen4, con 35B parametros nominales y un total real de 56.376.690.560 parametros en los pesos safetensors del repositorio original. La distribucion incluye dos cuantizaciones (Q4_K_M y Q8_0) y un proyector visual independiente en f16, necesario para el procesamiento de imagenes. El repositorio ocupa 97 GB en total.

Es relevante para desarrolladores que quieren ejecutar un modelo multimodal de gran tamano en hardware local con llama.cpp, con API compatible con OpenAI, y sin las restricciones de rechazo del modelo original. La licencia es Apache 2.0, lo que permite uso comercial, aunque el caracter "uncensored" exige moderacion propia en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal, segun modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (pesos safetensors del modelo base) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible (los ejemplos de llama.cpp usan `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF); proyector visual mmproj en f16 |
| Idiomas soportados | ingles (tag `en`); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj separado para vision |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: 35B parametros nominales con aproximadamente 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La variante multimodal incorpora un proyector visual que se distribuye como archivo separado (`mmproj-Qwen4-35B-A3B-f16.gguf`) y que debe cargarse junto al modelo para habilitar la comprension de imagenes. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

Esta publicacion concreta no reentrena el modelo: aplica cuantizacion GGUF (Q4_K_M y Q8_0) sobre los pesos del modelo base y, segun el autor, un proceso de "uncensoring" que reduce la tasa de rechazo al 2,5%. No se especifica la tecnica exacta empleada para ese desalineamiento (abliteracion, fine-tuning o modificacion de plantillas). La innovacion practica es la disponibilidad de un paquete GGUF multimodal completo, con instrucciones de despliegue para llama-cli, llama-server y LM Studio.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Comprension de imagenes (image-text-to-text) mediante el proyector mmproj en f16.
- Razonamiento y respuesta a preguntas visuales cuando se carga el mmproj.
- Servidor compatible con la API de OpenAI (`/v1`) a traves de llama-server, lo que permite integrarlo en aplicaciones existentes.
- Uso con llama.cpp: soporte de offload a GPU (`-ngl 999`) y flash attention (`-fa on`).
- Tasa de rechazo reducida (2,5% medido por el autor), orientada a evitar negativas del modelo ante peticiones que otros modelos rechazarian.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la informacion proporcionada.
- Soporte multilingue: solo se declara ingles.

## Casos de uso

- Chat local con comprension de imagenes: cargar el GGUF Q4_K_M junto con el mmproj en llama-server y subir imagenes desde el navegador en `http://127.0.0.1:8080` para preguntas visuales, sin enviar datos a servicios externos.
- Asistente de escritorio integrado en LM Studio: buscar el repositorio, descargar Q4_K_M o Q8_0, seleccionar el mmproj como proyector visual y conversar con soporte de imagenes en una interfaz grafica.
- Backend compatible con OpenAI para prototipos: apuntar aplicaciones que ya usan la API de OpenAI a `http://127.0.0.1:8080/v1` y sustituir el proveedor en la nube por inferencia local.
- Procesamiento de documentacion con imagenes: extraer y describir contenido de capturas, diagramas o figuras en un pipeline interno, usando el modelo como paso de vision-lenguaje.
- Investigacion sobre alineamiento y seguridad: comparar las respuestas del modelo con las del Qwen4-35B-A3B original para estudiar el efecto del desalineamiento en la tasa de rechazo.
- Entornos con requisitos de privacidad: desplegar el modelo en una maquina aislada para tareas de analisis de texto e imagen donde no se permite salida de datos a terceros.
- Generacion de contenido creativo sin filtros: redaccion de ficcion o material que modelos con alineamiento estandar rechazarian, con revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado por el autor es la tasa de rechazo del 2,5% para cada variante incluida (Q4_K_M y Q8_0), medida con prompts no especificados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un MoE de 56B parametros en Q4_K_M requiere del orden de 30-35 GB de memoria para los pesos, y Q8_0 del orden de 55-60 GB; el mmproj f16 anade una cantidad adicional no especificada. Estas cifras son estimaciones a partir del tamano del repositorio y no estan confirmadas por el autor.
- GPU recomendadas: no disponible. Por capacidad de memoria, Q4_K_M encaja en GPUs de 48 GB (A6000, L40S) o en configuraciones multi-GPU; Q8_0 requiere 80 GB (A100, H100) o varias GPUs.
- GPU de consumo: Q4_K_M no cabe en una RTX 4090 (24 GB) de forma completa; seria necesario offload parcial a RAM del sistema, con la penalizacion de latencia correspondiente.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Parametros de ejecucion sugeridos por el autor: `-ngl 999` (offload completo a GPU) y `-fa on` (flash attention).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35BA3B-Uncensored (esta ficha) | 56,4B totales / 3B activos | no disponible | Si (mmproj) | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / 3B activos | no disponible | Si | Apache 2.0 | safetensors |
| Otras cuantizaciones GGUF del mismo base | no disponible | no disponible | Si | Apache 2.0 | GGUF |

La comparacion con alternativas de otros fabricantes no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es el desalineamiento de seguridad y el formato GGUF listo para llama.cpp; frente a otras cuantizaciones del mismo base, el valor anadido es el empaquetado con mmproj y las instrucciones de despliegue.

## Limitaciones y advertencias

- Modelo "uncensored": puede generar contenido inseguro, ilegal, explicito o sesgado, y aceptar peticiones que otros modelos rechazarian. El propio autor advierte de ello.
- No debe exponerse directamente al publico sin moderacion de entrada y salida y controles de acceso.
- Riesgo de alucinacion: el autor recomienda verificar las salidas importantes; el modelo puede ser incorrecto o enganoso.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Longitud de contexto: no declarada; los ejemplos usan 8192 tokens, por lo que no se debe asumir una ventana mayor sin verificacion.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el desplegador.
- Procedencia del desalineamiento no documentada: no se especifica la tecnica aplicada, lo que dificulta evaluar posibles degradaciones en razonamiento o coherencia.
- Repositorio con muy poca traccion (900 descargas, 1 like) y sin benchmarks publicados: la calidad de la cuantizacion y del proceso de uncensoring no esta validada de forma independiente.
- El proyector visual es imprescindible para vision; sin el mmproj el modelo funciona solo como texto.

## Enlaces

- Repositorio del modelo: https://huggingface.co/xavier188/Qwen4-35BA3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
- Descarga Q4_K_M: https://huggingface.co/xavier188/Qwen4-35BA3B-Uncensored/resolve/main/Qwen4-35B-A3B-Q4_K_M-Uncensored-X188.gguf
- Descarga Q8_0: https://huggingface.co/xavier188/Qwen4-35BA3B-Uncensored/resolve/main/Qwen4-35B-A3B-Q8_0-Uncensored-X188.gguf
- Descarga mmproj: https://huggingface.co/xavier188/Qwen4-35BA3B-Uncensored/resolve/main/mmproj-Qwen4-35B-A3B-f16.gguf
