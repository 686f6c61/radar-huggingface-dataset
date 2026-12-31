# Xylolabs/Qwen3-1.7B-tt-model

## Resumen

Qwen3-1.7B-tt-model es un bundle de despliegue publicado por Xylolabs que empaqueta los pesos de Qwen/Qwen3-1.7B en formato bfp8-packed (block floating point de 8 bits) junto con el tokenizador y la plantilla de chat, listo para ejecutarse como servidor de chat de texto sobre un único chip Tenstorrent Blackhole. El autor original del modelo base es Alibaba Qwen; Xylolabs solo realiza la adaptación cuantizada y el empaquetado para el hardware Tensix.

La propuesta resuelve un problema concreto de despliegue: ejecutar un LLM de 1.700 millones de parámetros en aceleradores Tenstorrent sin tener que compilar kernels ni convertir pesos manualmente, utilizando el gestor `tt-model` y el runner `tensix-runner`. Es relevante ahora porque permite validar inferencia local en hardware alternativo a GPU con un modelo Apache-2.0 y cifras de rendimiento publicadas: 162,8 tok/s en decodificación y 11.003 tok/s en prefill sobre un chip Blackhole p300c con un consumo medio de 63 W.

El bundle está etiquetado para Blackhole P150 y TT-QuietBox 2, se instala en Linux x86-64 mediante `tt-model` y expone una API de chat. No incluye datos propios sobre arquitectura, entrenamiento o benchmarks del modelo base: esa información corresponde a la model card de Qwen3-1.7B y aquí se marca como no disponible cuando no aparece en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion del bundle; heredada de Qwen/Qwen3-1.7B (transformer decoder-only, segun el modelo base) |
| Parametros totales | 1.700 millones (derivados del nombre Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (el benchmark mide decodificacion tras 4.096 tokens) |
| Tipos de cuantizacion | bfp8 (bfp8-packed) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | bfp8-packed (formato propietario para Tensix); checkpoint con tokenizer y chat template incluidos |

## Arquitectura y entrenamiento

El bundle no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base. La información disponible indica únicamente que se parte de Qwen/Qwen3-1.7B y que los pesos se convierten a bfp8-packed, un formato de punto flotante en bloque de 8 bits orientado a las unidades Tensix de Tenstorrent. La inferencia no se ejecuta con stacks habituales de GPU, sino con `tensix-runner` y `tensix-kernels` (v0.4.0 en las mediciones publicadas), sobre TT-NN 0.83.0 y SFPI 7.96.0.

El único detalle de entrenamiento o ajuste observable es la cuantización a bfp8: el bundle referencia los pesos empaquetados de Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix en el commit `4d6f8cd2b813`. No se informa de número de tokens, composición del dataset, RLHF ni DPO. El modelo base Qwen3-1.7B soporta modo de razonamiento mediante etiquetas think, que en este bundle está desactivado por defecto y se activa con `"chat_template_kwargs": {"enable_thinking": true}`.

## Capacidades

- Generación de texto en modo chat, con tokenizador y plantilla de chat incluidos en el checkpoint.
- Razonamiento opcional mediante etiquetas think, activable por petición.
- Tool calling / function calling: el changelog del 2026-12-30 indica que las llamadas a herramientas conservan los tipos de los argumentos.
- Streaming de respuestas con soporte de listas y ocultación de cadenas de parada.
- Ejecución como servidor HTTP de chat en el puerto configurado (por ejemplo, 20000).
- Modo de razonamiento desactivado por defecto para reducir latencia en consultas simples.
- Capacidades multilingües: no disponibles en la información del bundle.
- Visión, audio u otras modalidades: no disponibles; el pipeline es text-generation.

## Casos de uso

- Chat local en hardware Tenstorrent: desplegar un asistente conversacional en un TT-QuietBox 2 con un solo chip Blackhole p300c, usando `tt-model serve` y consumiendo la API desde una aplicación interna.
- Validación de rendimiento en aceleradores alternativos: medir throughput y consumo energético (0,36 J por token en decodificación de 512 tokens) para comparar con GPU consumer antes de escalar.
- Automatización de agentes con tool calling: integrar el modelo en un agente que invoque funciones externas, aprovechando que las llamadas conservan los tipos de argumentos.
- Preguntas y respuestas sobre documentación interna: con 4.096 tokens de contexto ya medidos en decodificación a 130 tok/s, el modelo puede gestionar consultas sobre manuales o fichas técnicas en entornos sin GPU.
- Generación de borradores de texto y resúmenes en pipelines batch: el prefill de 11.003 tok/s permite procesar prompts largos con rapidez y después generar respuestas cortas.
- Pruebas de integración y CI en entornos Linux x86-64: usar `tt-model check --no-tools "What is 17 * 24?"` como prueba de humo tras cada actualización del bundle.
- Evaluación de cuantización bfp8: comparar la calidad y la velocidad frente a los pesos originales de Qwen3-1.7B para decidir si el formato es adecuado en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo incluye mediciones de velocidad realizadas el 2026-12-28 en un chip Blackhole p300c de un TT-QuietBox 2 (límite de 180 W), con tensix-runner y tensix-kernels v0.4.0, TT-NN 0.83.0, un usuario, decodificación trazada y CPU boost desactivado. Mediana de tres ejecuciones sobre tres textos en prosa:

| Test | tok/s (mediana) | Rango |
|---|---:|---|
| Prefill, prompt de 512 tokens | 11.003 | 10.820 a 11.018 |
| Decode, 128 tokens desde el inicio | 162,8 | 162,1 a 162,8 |
| Decode, 128 tokens tras 4.096 tokens | 130,0 | 129,6 a 130,1 |

Consumo energético: 63 W de media en una decodificación de 512 tokens, equivalente a 0,36 J por token. No hay comparación con modelos similares en la información proporcionada.

## Requisitos de hardware

- Acelerador obligatorio: un chip Tenstorrent Blackhole (etiquetas `blackhole`, `p150`, `quietbox2`); las mediciones se hicieron en un p300c.
- Host: Linux x86-64; `install.sh` instala TT-NN 0.83.0 y SFPI 7.96.0.
- VRAM en GPU: no aplica; el bundle no está pensado para GPU. La memoria necesaria corresponde a la memoria del chip Blackhole, no especificada en la información disponible.
- GPU consumer: no compatible.
- Despliegue: `tt-model pull Xylolabs/Qwen3-1.7B-tt-model --with-weights` y `tt-model serve Xylolabs/Qwen3-1.7B-tt-model --port 20000`; el lanzador usa `tensix-runner` y `tensix-kernels` con commits fijados en `install.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 162,8 tok/s en decodificación desde el inicio y 130,0 tok/s tras 4.096 tokens; prefill de 11.003 tok/s con prompts de 512 tokens.
- Consumo: 63 W medios y 0,36 J por token en decodificación de 512 tokens.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. La única referencia identificable es el modelo base del que deriva el bundle:

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-tt-model | 1,7 B | no disponible | bfp8-packed | Apache-2.0 | Blackhole (Tensix) |
| Qwen/Qwen3-1.7B | 1,7 B | no disponible | safetensors (modelo base) | Apache-2.0 | GPU / CPU |

No hay terceras alternativas documentadas en la información disponible.

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en chips Tenstorrent Blackhole; no puede ejecutarse en GPU ni en CPU mediante los stacks habituales.
- Plataforma restringida: requiere Linux x86-64 y las versiones TT-NN 0.83.0 y SFPI 7.96.0 que instala `install.sh`.
- Calidad tras cuantización bfp8: no hay benchmarks de precisión publicados que confirmen la degradación frente a los pesos originales de Qwen3-1.7B.
- Ausencia de datos de entrenamiento y evaluación: no se documentan idiomas, sesgos, riesgo de alucinación ni límites de contexto; deben asumirse los del modelo base y verificarse antes de producción.
- Modo de razonamiento desactivado por defecto: las consultas que requieran razonamiento deben activar explícitamente las etiquetas think mediante `chat_template_kwargs`.
- Rendimiento con contexto largo: la decodificación cae de 162,8 a 130,0 tok/s tras 4.096 tokens, por lo que la latencia empeora en conversaciones largas.
- Licencia: el bundle y los pesos son Apache-2.0, permisiva para uso comercial; aun así conviene revisar los términos del modelo base Qwen3-1.7B.
- Marcas registradas: proyecto comunitario independiente, sin afiliación ni respaldo de Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas de Tenstorrent Inc.
- Descargas y likes nulos en Hugging Face: el bundle es muy reciente (creado el 2026-12-21) y no cuenta con validación de la comunidad.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Qwen3-1.7B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix/tree/4d6f8cd2b813f8089ac8fafd140822ba0315c554/bfp8-packed
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-tt-model/
- Gestor tt-model: https://github.com/tenstorrent/tt-model-manager
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantización bfp8/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
