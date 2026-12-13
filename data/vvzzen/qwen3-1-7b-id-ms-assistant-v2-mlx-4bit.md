# vvzzen/qwen3-1.7b-id-ms-assistant-v2-mlx-4bit

## Resumen

Qwen3-1.7B ID/MS assistant v2 MLX 4-bit es una cuantizacion en 4 bits del modelo Qwen3-1.7B de Alibaba, afinado mediante un adaptador LoRA (version 2) por el usuario vvzzen para tareas de asistencia y tool calling en indonesio (id), malayo (ms) e ingles (en). El resultado se ha convertido con `mlx_lm.convert` a 4 bits con group size 32, generando un paquete de 1,09 GB pensado para inferencia en dispositivo sobre Apple Silicon (familia M1/M2/M3/M4). El modelo base subyacente es `vvzzen/qwen3-1.7b-id-ms-assistant-lora-v2`, que a su vez deriva del Qwen3-1.7B original.

La relevancia de esta publicacion es doble: por un lado, demuestra un flujo completo de ajuste fino con LoRA sobre un modelo pequeno (1.720.574.976 parametros) y su cuantizacion posterior para despliegue local; por otro, aporta una evaluacion comparativa entre variantes (v1 y v2, 4 bits con group size 64 y 32, y 8 bits) sobre conjuntos de desarrollo y test congelados. La mejora reportada es notable: la version v2 en 4 bits con group size 32 alcanza un 90% en el conjunto de desarrollo (60 ejemplos) y un 99% en el test congelado (100 ejemplos), frente al 75% de la v1 en 4 bits.

El interes practico reside en que ofrece capacidades de asistente con tool calling en un tamano que cabe en memoria unificada de equipos consumer Apple, con licencia Apache 2.0 y pesos en formato safetensors para MLX. No obstante, se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, y sin pipeline declarado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado con LoRA y cuantizado a 4 bits para MLX |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen3-1.7B base) |
| Tipos de cuantizacion | 4 bits con group size 32 (esta version); existen variantes 4 bits group size 64 y 8 bits del mismo autor |
| Idiomas soportados | indonesio (id), malayo (ms), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. Sobre el se aplico un adaptador LoRA (version 2) orientado a tareas de asistente y tool calling en indonesio y malayo, que posteriormente se fusiono con los pesos base. El resultado se convirtio con `mlx_lm.convert` a 4 bits con group size 32, obteniendo un artefacto de 1,09 GB optimizado para Apple Silicon.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se documenta el proceso de evaluacion: se usaron decodificacion greedy y el prompt definido en `src/prompting.py` del repositorio del autor, y las puntuaciones se obtuvieron con mlx-lm sobre Colab (CUDA), verificando que la variante 4 bits de la v1 ofrece el mismo 75% tanto en CUDA como en un M1. El codigo y la evaluacion estan publicados en el repositorio GitHub del autor (carpeta v2/).

## Capacidades

- Generacion de texto y conversacion multi-turno en indonesio, malayo e ingles.
- Tool calling / function calling, segun los tags del modelo y el enfasis del ajuste LoRA.
- Asistencia general orientada a tareas de agente, con soporte de razonamiento multi-paso segun el diseno del adaptador.
- Capacidades multilingues limitadas a los tres idiomas declarados (id, ms, en).
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.
- Inferencia en dispositivo sobre Apple Silicon mediante la libreria MLX.

## Casos de uso

- Asistente conversacional local en indonesio y malayo: el modelo puede gestionar dialogos multi-turno en un portatil Apple Silicon sin conexion, gracias a su tamano de 1,09 GB en 4 bits y a su ajuste especifico en esos idiomas.
- Integracion de tool calling en aplicaciones de escritorio para macOS: al estar empaquetado en MLX, se puede invocar desde apps nativas que necesiten llamar a funciones o APIs estructuradas en indonesio o malayo.
- Prototipado rapido de agentes en regiones de habla indonesia y malaya: util para validar flujos de agente y function calling antes de escalar a modelos mayores, con coste cero de API.
- Automatizacion de tareas de atencion al cliente en mercados del sudeste asiatico: el modelo puede clasificar intenciones y generar respuestas en id/ms, con la ventaja de ejecutarse en local para cumplir requisitos de privacidad.
- Educacion y demostraciones de ajuste fino: sirve como ejemplo reproducible de pipeline LoRA + cuantizacion MLX, con codigo y evaluacion publicados en GitHub.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de group size 32 frente a 64 y de 4 frente a 8 bits en tareas de asistencia y tool calling, usando los conjuntos dev y test del autor.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las tasas de acierto del autor sobre sus propios conjuntos de evaluacion (dev de 60 ejemplos y test congelado de 100 ejemplos), medidas con decodificacion greedy y el prompt del repositorio:

| Modelo | Dev (60) | Test congelado (100) |
|---|---|---|
| v1, 4 bits group size 64 | no disponible | 75% |
| v2, 4 bits group size 64 | 82% | no ejecutado |
| v2, 4 bits group size 32 (este) | 90% | 99% |
| v2, 8 bits | 93% | 100% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1,1 GB solo para los pesos en 4 bits; con overhead de inferencia y contexto, el consumo real sera mayor y dependera de la longitud de contexto y del runtime MLX.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX. El autor verifico resultados en un M1 y en Colab con CUDA usando mlx-lm.
- Cabe en GPU consumer: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada; tambien se ha ejecutado en entornos CUDA mediante mlx-lm, aunque el formato esta optimizado para Apple.
- Opciones de despliegue: mlx-lm (libreria declarada), y en general el ecosistema MLX. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3-1.7B ID/MS assistant v2 MLX 4-bit (este) | 1,72 B | no disponible | id, ms, en | Apache 2.0 | safetensors MLX 4-bit | Ajuste LoRA especifico id/ms, 99% en test propio |
| Qwen3-1.7B base | 1,72 B | no disponible en la informacion | multilingue (segun Qwen3) | Apache 2.0 | safetensors | Sin ajuste especifico id/ms ni tool calling especializado |
| vvzzen/qwen3-1.7b-id-ms-assistant-lora-v2 (modelo base del adaptador) | 1,72 B | no disponible | id, ms, en | Apache 2.0 | safetensors | Version sin cuantizar MLX del mismo ajuste |
| v2 8 bits del mismo autor | 1,72 B | no disponible | id, ms, en | Apache 2.0 | MLX 8-bit | 93% dev y 100% test; mayor huella de memoria |

No se dispone de comparaciones con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes en el momento de la consulta; no hay validacion independiente de los resultados reportados.
- Los benchmarks son propios del autor, sobre conjuntos pequenos (60 y 100 ejemplos) y con un prompt concreto; no son directamente comparables con evaluaciones estandar.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3, puede heredar sesgos del modelo base y del corpus de ajuste.
- Riesgo de alucinacion: inherente a modelos de 1,7 B y acentuado en tareas de tool calling si el esquema de funciones no se valida externamente.
- Limitaciones de idioma: solo id, ms y en; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3 y del dataset de ajuste.
- Caveat para produccion: el formato MLX limita el despliegue a entornos Apple Silicon o a runtimes compatibles; no se documenta soporte en vLLM, TGI o llama.cpp.
- No se especifica la longitud de contexto efectiva tras el ajuste ni el comportamiento con contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/vvzzen/qwen3-1.7b-id-ms-assistant-v2-mlx-4bit
- Modelo base del adaptador: https://huggingface.co/vvzzen/qwen3-1.7b-id-ms-assistant-lora-v2
- Repositorio de codigo y evaluacion: https://github.com/vvzzen/id-ms-assistant-lora (carpeta v2/)
- Modelo Qwen3-1.7B original: no disponible en la informacion proporcionada (referencia habitual: https://huggingface.co/Qwen/Qwen3-1.7B)
