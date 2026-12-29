# vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-tp_main

## Resumen

`Llama-3.1-8B-twinpath-14b8b-merge-tp_main` es un checkpoint del estudiante de una ejecución TwinPath (destilación de conocimiento entre tokenizadores distintos) en la que se destila un profesor `Qwen/Qwen2.5-14B-Instruct` sobre un estudiante `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT`. Lo publica el usuario de Hugging Face `vukien2301` y se corresponde con la ejecución `14b8b-merge`, semilla 0, usando indicaciones de preferencia de `HuggingFaceH4/ultrafeedback_binarized`.

El modelo es un transformer denso de 8.030.261.248 parámetros en bfloat16, con el tokenizador incluido. El enfoque TwinPath hace coincidir eventos de siguiente token del profesor tras DPO sobre respuestas de ambos modelos y del profesor antes de DPO sobre texto plano, lo que permite transferir el comportamiento de un modelo de 14B con tokenizador distinto a un estudiante de 8B derivado de Llama.

Es relevante como ejemplo abierto y reproducible de destilación cruzada entre familias (Qwen2.5 → Llama 3.1), un caso poco cubierto por la documentación pública, aunque el repositorio tiene 0 descargas y 15 likes en el momento de la consulta, y no publica métricas comparativas de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), destilado con TwinPath |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (depende del modelo base Llama 3.1) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el Hub; sujeta a la licencia de `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` y de Meta Llama |
| Formato de pesos | safetensors en bfloat16, con tokenizador |

## Arquitectura y entrenamiento

El modelo es una variante densa de Llama 3.1 con 8.030.261.248 parámetros. El procedimiento TwinPath transfiere eventos de siguiente token entre un profesor y un estudiante con tokenizadores diferentes: en la modalidad densa descrita (\"Dense TwinPath\"), se usan los eventos del profesor tras DPO sobre respuestas generadas por ambos modelos y los del profesor antes de DPO sobre texto plano. El profesor es `Qwen/Qwen2.5-14B-Instruct` (revisión `cf98f3b3bbb4`) y el estudiante base `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` (revisión `0deaf1b0b334`), ejecución `14b8b-merge` con semilla 0.

El conjunto de indicaciones de preferencia procede de `HuggingFaceH4/ultrafeedback_binarized`. El repositorio incluye un fichero `training.json` con los ajustes de entrenamiento y la pérdida de cada actualización, aunque dichos valores no están recogidos en el README. No se indica el número total de tokens de entrenamiento, la composición detallada del corpus ni si se aplicó RLHF o DPO adicional al estudiante final.

## Capacidades

- Generación de texto conversacional e instruccional, al partir de un SFT de Llama 3.1.
- Destilación de comportamientos de preferencia (DPO) del profesor Qwen2.5-14B-Instruct, lo que puede trasladar estilos de respuesta y razonamiento del modelo de 14B.
- Compatible con la API de `transformers` (`AutoModelForCausalLM` y `AutoTokenizer`).
- Etiquetado como `text-generation-inference` y `endpoints_compatible` en el Hub, lo que indica compatibilidad con despliegue gestionado.
- Capacidades de tool calling, agentes, matemáticas, visión o modo de razonamiento: no disponibles en la documentación del repositorio.
- Capacidades multilingües: no disponibles; los idiomas soportados figuran como no disponibles.

## Casos de uso

- **Destilación de modelos grandes a 8B para despliegue en GPU única:** servir el estudiante TwinPath en sustitución de Qwen2.5-14B-Instruct cuando no hay memoria para 14B, aprovechando que el comportamiento de preferencia del profesor se ha transferido.
- **Investigación sobre destilación cruzada de tokenizadores:** reutilizar el checkpoint y el `training.json` como referencia reproducible en experimentos de alineación de eventos de siguiente token entre tokenizadores Llama y Qwen.
- **Generación conversacional con comandos de preferencia:** usar el modelo como base de un asistente en un entorno de pruebas, dado que el SFT base y las indicaciones de UltraFeedback orientan las respuestas a preferencias humanas.
- **Modelo de partida para experimentos de ajuste fino con DPO:** el checkpoint ya ha sido expuesto a pérdidas de preferencia, por lo que es un punto de inicio razonable para ajustes posteriores sobre pares de respuestas.
- **Despliegue de bajo coste mediante text-generation-inference:** el Hub lo marca como compatible con endpoints, lo que facilita montar una API gestionada sin infraestructura propia.
- **Evaluación comparativa de estudiantes 8B derivados de Llama 3.1:** medir, frente al modelo base `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT`, si la destilación desde Qwen2.5-14B-Instruct mejora la calidad de respuesta en tareas abiertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada en bfloat16:** en torno a 16 GB de pesos (8.030.261.248 parámetros × 2 bytes) más caché KV y activaciones; por tanto, alrededor de 16-20 GB según la longitud de secuencia.
- **VRAM estimada en cuantización de 8 bits:** aproximadamente 8-9 GB de pesos; en 4 bits, aproximadamente 4-5 GB, aunque no se publican tipos de cuantización del autor y habría que generar GGUF/AWQ/GPTQ a partir de los safetensors.
- **GPU recomendadas:** A100 40 GB o H100 80 GB para bfloat16 con contextos largos; L40S 48 GB o A10G 24 GB también encajan en bfloat16 para secuencias moderadas.
- **GPU de consumo:** cabe en una RTX 4090 de 24 GB en bfloat16 y con holgura en cuantizaciones de 8 y 4 bits; en GPUs de 8 GB solo sería viable en 4 bits.
- **Opciones de despliegue:** `transformers` (procedimiento indicado por el autor), text-generation-inference (etiqueta `text-generation-inference` en el Hub) y, mediante conversión a GGUF, llama.cpp y Ollama.
- **Latencia y throughput:** no disponibles en la documentación del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-tp_main` | 8.030.261.248 | no disponible (base Llama 3.1) | no publicado | no disponible; sujeta a licencia del base y de Meta Llama | Hub, 0 descargas, 15 likes |
| `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` (modelo base) | no disponible (familia Llama 3.1 8B) | no disponible | no publicado | no disponible | Hub |
| `Qwen/Qwen2.5-14B-Instruct` (profesor) | 14B | no disponible | benchmarks públicos de Qwen2.5-14B-Instruct | Apache 2.0 en versiones previas; verificar licencia vigente | Hub |

## Limitaciones y advertencias

- No se documentan sesgos, pero al derivar de Llama 3.1 y de un SFT sobre datos abiertos hereda los sesgos de esas fuentes.
- Riesgo de alucinación no cuantificado; ningún benchmark ni evaluación de seguridad está publicada.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingüe equivalente al de Llama 3.1 original.
- Licencia no indica declarada en el repositorio: el uso comercial depende de la licencia de `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` y de la licencia de Meta Llama, conviene verificarla antes de producción.
- Repositorio con 0 descargas y 15 likes: se trata de un experimento de investigación sin validación comunitaria.
- La destilación cruzada de tokenizadores implica que ciertas capacidades del profesor Qwen2.5-14B-Instruct pueden no transferirse completamente.
- No se publican los ajustes de entrenamiento en el README (solo en `training.json`), lo que dificulta reproducir el procedimiento sin revisar el checkout.

## Enlaces

- Hugging Face: https://huggingface.co/vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-tp_main
- Modelo base: https://huggingface.co/xsample/Llama-3.1-MIG-Tulu-3-8B-SFT
- Profesor: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
