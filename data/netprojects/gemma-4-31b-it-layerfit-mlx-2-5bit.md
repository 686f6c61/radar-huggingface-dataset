# netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit

## Resumen

`netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit` es una cuantizacion de precision mixta del modelo denso `google/gemma-4-31B-it` (31B parametros, multimodal de texto e imagen) realizada con la tecnica propietaria LayerFit de NetProjects, optimizada para Apple Silicon mediante la libreria MLX. El modelo resuelve el problema de ejecutar un modelo de 31B con entrada de imagen en Macs de 24 GB de memoria unificada, reduciendo el peso en disco a 14,1 GB (frente a los 18,4 GB de la variante de 4 bits del mismo autor) mediante una busqueda por capa que asigna mas bits a las componentes mas sensibles (atencion, MLP, embeddings) y menos al resto.

La relevancia de esta build radica en que, con el mismo presupuesto de bits que una cuantizacion estandar de 2.5 bits, LayerFit mejora la fidelidad frente al bf16 original: 87,1% de acuerdo top-1 y KL de 0,3219 en el conjunto de prueba del autor, frente a 77,5% y 0,9041 de la cuantizacion estandar equivalente. Tras la busqueda, las escalas se pulen mediante destilacion desde bf16 (DWQ). El modelo conserva el tower de vision en bf16, por lo que mantiene la capacidad image-text-to-text del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + imagen), base `google/gemma-4-31B-it`; cuantizacion MLX con precision mixta por capa (LayerFit) |
| Parametros totales | 31B (modelo base); recuento de parametros de la build no verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 2.5 bits efectivos con precision mixta por capa; tower de vision y embeddings en bf16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

La build parte de `google/gemma-4-31B-it`, un transformer denso de 31B parametros con capacidad de entrada de imagen (pipeline `image-text-to-text`). La cuantizacion se realiza con LayerFit: en lugar de asignar el mismo numero de bits a todas las capas, el metodo mide cuanto sufre cada componente del modelo (atencion, MLP de cada capa, embeddings) a baja precision y distribuye el presupuesto de bits donde mayor impacto tiene. Posteriormente, las escalas de cuantizacion se refinan mediante destilacion desde el modelo en bf16 con DWQ (mismos bits y formato). La receta exacta de la busqueda esta documentada en `layerfit-recipe.json` dentro del repositorio.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. El tower de vision y los embeddings se mantienen en bf16, lo que explica que el tamano de descarga (14,1 GB) sea mayor que el de los pesos del modelo de lenguaje (12,9 GB).

## Capacidades

- Generacion de texto conversacional con plantilla de chat del modelo base.
- Razonamiento y matematicas: el autor reporta 20/20 en GSM8K con el modo thinking desactivado en su conjunto de prueba, y 47/50 en el conjunto held-out (items 20-69 de GSM8K).
- Generacion de codigo: el ejemplo de uso de la model card es la generacion de una funcion Python.
- Entrada de imagen (image-text-to-text): el tower de vision se conserva en bf16 y se invoca con `--image` en `mlx_vlm.generate`.
- Modo thinking: disponible segun la model card del modelo base; los benchmarks del autor se midieron con thinking desactivado.
- Tool calling, soporte de agentes y capacidades multilingues: no disponibles en la informacion proporcionada (se remite a la model card del modelo base).

## Casos de uso

- Asistente local en Mac con 24 GB: el modelo cabe en memoria unificada de 24 GB y permite conversaciones multimodales (texto e imagen) sin conexion a servicios en la nube, gracias a los 14,1 GB en disco.
- Generacion de codigo en el portatil: el ejemplo oficial genera funciones Python; adecuado para autocompletado y generacion de scripts en un flujo de desarrollo local con MLX.
- Analisis de imagenes con preguntas en lenguaje natural: al conservar el tower de vision en bf16, puede describir capturas, diagramas o documentos escaneados mediante el pipeline image-text-to-text.
- Servidor compatible con OpenAI: `mlx_vlm.server` expone una API compatible con OpenAI en el puerto 8080, lo que permite integrar el modelo en herramientas existentes (clientes, IDEs, scripts) sin cambiar el codigo de cliente.
- Prototipado de agentes y razonamiento multi-paso: el modo thinking del modelo base y la ventana de contexto (no disponible) permiten cadenas de razonamiento; los resultados de GSM8K (47/50 held-out) indican solidez en problemas aritmeticos de varios pasos.
- Evaluacion de cuantizaciones en investigacion: la receta LayerFit y las metricas publicadas (top-1 vs bf16, KL, GSM8K) sirven de referencia reproducible para comparar tecnicas de cuantizacion en Apple Silicon.
- Despliegue en entornos con memoria limitada: la variante de 2.5 bits ocupa 14,1 GB frente a los 18,4 GB de la build de 4 bits, lo que permite ejecutar el modelo en Macs de 24 GB donde la build de 4 bits queda justa.

## Benchmarks y rendimiento

Resultados publicados por el autor (harness propio, pesos del modelo de lenguaje frente a su conversion bf16 en MLX, texto con plantilla de chat, acuerdo top-1 y KL sobre tokens de respuesta, GSM8K con thinking desactivado, medido en MacBook Pro M5 Max el 29 de noviembre de 2026):

| Build | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 2.5-bit (esta build) | 12,9 GB | 87,1% | 0,3219 | 20/20 |
| Estandar 2.5-bit (mismos bits en todas las capas) | 12,9 GB | 77,5% | 0,9041 | 20/20 |
| unsloth/gemma-4-31b-it-UD-MLX-3bit | 19,5 GB | 90,6% | 0,1851 | 20/20 |

Conjunto held-out (respuestas de chat de ultrachat test_sft y GSM8K items 20-69, no vistos durante la busqueda ni el ajuste):

| Build | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 2.5-bit (esta build) | 12,9 GB | 87,8% | 0,1728 | 47/50 |
| unsloth/gemma-4-31b-it-UD-MLX-3bit | 19,5 GB | 91,5% | 0,0801 | 47/50 |
| bf16 original (referencia) | - | 100% | 0 | 47/50 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, etc.) para esta build; la model card remite a la del modelo base para las puntuaciones publicadas.

## Requisitos de hardware

- Memoria sugerida por el autor: 24 GB de memoria unificada en Mac (frente a 24 GB justos o 32 GB para la build de 4 bits de 18,4 GB, y 24 GB para la build de 3 bits de 14,6 GB).
- Tamano en disco: 14,1 GB (pesos de texto: 12,9 GB; el resto corresponde al tower de vision y embeddings en bf16).
- GPU: exclusivamente Apple Silicon (M1/M2/M3/M4/M5 y variantes Pro/Max/Ultra); no es compatible con CUDA ni con GPUs NVIDIA.
- Cabe en consumer GPU: si, en Macs con 24 GB o mas de memoria unificada; el autor lo probo en un MacBook Pro M5 Max.
- Despliegue: `mlx-vlm` (probado con la version 0.7.11) mediante `python -m mlx_vlm.generate` o `python -m mlx_vlm.server` (API compatible con OpenAI en el puerto 8080). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan el formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso en disco | Top-1 vs bf16 (held-out) | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| LayerFit MLX 2.5-bit (esta build) | 31B (base) | No disponible | 14,1 GB | 87,8% | Apache-2.0 | Apple Silicon (MLX) |
| LayerFit MLX 3-bit (mismo autor) | 31B (base) | No disponible | 14,6 GB | No disponible | Apache-2.0 | Apple Silicon (MLX) |
| LayerFit MLX 4-bit (mismo autor) | 31B (base) | No disponible | 18,4 GB | No disponible | Apache-2.0 | Apple Silicon (MLX) |
| unsloth/gemma-4-31b-it-UD-MLX-3bit | 31B (base) | No disponible | 19,5 GB | 91,5% | No disponible | Apple Silicon (MLX) |
| google/gemma-4-31B-it (bf16 original) | 31B | No disponible | No disponible | 100% (referencia) | Apache-2.0 | Multiplataforma |

La build de 2.5 bits de LayerFit ofrece el menor tamano (14,1 GB) del grupo a cambio de una perdida de fidelidad moderada frente al bf16 (87,8% de acuerdo top-1 en held-out), mientras que la build de 3 bits de unsloth ocupa 5,4 GB mas y alcanza 91,5%. La variante TCQ de 2.5 bits del mismo autor ocupa 11,1 GB pero requiere `--trust-remote-code`.

## Limitaciones y advertencias

- La cuantizacion a 2.5 bits introduce degradacion medible: 87,8% de acuerdo top-1 frente al bf16 en el conjunto held-out del autor y KL de 0,1728; tareas sensibles a precision pueden verse afectadas.
- Los benchmarks publicados son del harness propio del autor (acuerdo top-1 y KL sobre tokens de respuesta, GSM8K con thinking desactivado), no evaluaciones estandar independientes; deben interpretarse con cautela.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se remite a la model card del modelo base.
- Riesgo de alucinacion: inherente al modelo base; no se han publicado evaluaciones especificas para esta build cuantizada.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 segun el autor, igual que el modelo base; el archivo `NOTICE` describe la conversion. No obstante, conviene verificar la licencia del modelo base `google/gemma-4-31B-it` en su propia model card antes de uso comercial.
- Dependencia de plataforma: solo funciona en Apple Silicon con MLX y `mlx-vlm`; no hay soporte para CUDA, vLLM, llama.cpp ni Ollama.
- El modelo no esta afiliado a Google; LayerFit es una marca registrada de NetProjects.
- La model card indica que el recuento de parametros no esta verificado y que el tamano de descarga incluye el tower de vision en bf16, por lo que el peso real de los pesos de lenguaje es de 12,9 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Build LayerFit MLX 4-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-4bit
- Build LayerFit MLX 3-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-3bit
- Build LayerFit TCQ MLX 2.5-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Build comparable de unsloth: https://huggingface.co/unsloth/gemma-4-31b-it-UD-MLX-3bit
- Sitio del autor: https://netprojects.com
