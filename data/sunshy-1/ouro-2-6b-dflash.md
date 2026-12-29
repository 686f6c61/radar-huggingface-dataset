# sunshy-1/Ouro-2.6B-DFlash

## Resumen

Ouro-2.6B-DFlash es un modelo borrador (draft model) paralelo entrenado para acelerar la inferencia de ByteDance/Ouro-2.6B mediante decodificacion especulativa (speculative decoding). Lo desarrolla el autor sunshy-1 como parte del proyecto LoopedSpec-Bench, asociado al articulo "The Generalist Edge: Revisiting Speculative Decoding for Looped Transformers" (arXiv:2612.41996). No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo Ouro-2.6B verifica en paralelo, reduciendo la latencia de generacion.

El modelo se enmarca en la familia de transformers con bucles (looped transformers), una arquitectura en la que las capas se reutilizan varias veces por token, lo que complica la aplicacion clasica de decodificacion especulativa. DFlash aborda ese problema con un borrador paralelo que genera propuestas en bloque y se combina con verificacion por arbol (DDTree, que reutiliza los mismos pesos). El repositorio ocupa 0,9 GB y los metadatos del Hub indican 432.052.224 parametros en los pesos completos.

Es relevante ahora porque la decodificacion especulativa es una de las tecnicas mas extendidas para reducir la latencia de modelos de lenguaje en produccion, y este trabajo extiende la tecnica a arquitecturas looped, un nicho poco cubierto hasta la fecha. El modelo tiene un uso muy especializado: solo tiene sentido junto al modelo objetivo Ouro-2.6B y dentro del framework LoopedSpec-Bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model paralelo para decodificacion especulativa sobre transformer con bucles (looped transformer); verificacion por arbol con DDTree |
| Parametros totales | 432.052.224 (metadatos del Hub) |
| Parametros activos | No disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (config.json + model.safetensors) |
| Modelo base / objetivo | ByteDance/Ouro-2.6B |
| Framework | PyTorch |
| Tamano del repositorio | 0,9 GB |
| Descargas (Hub) | 29 |
| Fecha de creacion | 2026-12-25 |

## Arquitectura y entrenamiento

DFlash es un borrador paralelo (parallel draft model) disenado especificamente para Ouro-2.6B, un transformer con bucles de ByteDance. En un transformer looped, el mismo bloque de capas se ejecuta repetidamente por token, lo que altera las suposiciones habituales de la decodificacion especulativa (donde el borrador suele ser un modelo autoregresivo mas pequeno o cabezas adicionales). DFlash propone varios tokens candidatos de forma paralela y la verificacion se realiza con DDTree, un esquema de verificacion por arbol que reutiliza los mismos pesos del borrador.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; el modelo card solo indica que se trata de un draft model entrenado para Ouro-2.6B dentro del proyecto LoopedSpec-Bench y remite al articulo arXiv:2612.41996 para los detalles metodologicos. La evaluacion publicada en el repositorio se centra en dos metricas: speedup (aceleracion) y longitud media de aceptacion (mean acceptance length), tanto para peticiones individuales como para continuous batching.

## Capacidades

- Generacion de tokens candidatos en paralelo para decodificacion especulativa sobre Ouro-2.6B.
- Verificacion por arbol mediante DDTree reutilizando los pesos del propio borrador.
- Evaluacion integrada en el framework LoopedSpec-Bench con tareas como GSM8K.
- Soporte de evaluacion en regimen de peticion unica y de continuous batching.
- No es un modelo de proposito general: no se documentan capacidades de generacion autonoma, razonamiento, codigo, vision, tool calling, agentes ni multilingueismo.
- No se documenta modo de razonamiento (thinking) ni etiquetas think.

## Casos de uso

- Aceleracion de inferencia de Ouro-2.6B en produccion: DFlash se carga junto al modelo objetivo y propone tokens que Ouro-2.6B verifica, reduciendo la latencia por token generado en despliegues con el framework LoopedSpec-Bench.
- Servicio de chat de baja latencia: en escenarios de atencion al cliente o asistentes conversacionales donde Ouro-2.6B es el modelo servido, el borrador permite mantener tiempos de respuesta bajos sin cambiar el modelo de calidad.
- Evaluacion de tecnicas de decodificacion especulativa en investigacion: el repositorio incluye scripts (`code/run.sh --models ouro26 --tasks GSM8K --methods DFlash`) para reproducir los resultados del articulo y comparar DFlash frente a otros metodos.
- Benchmarking de throughput con continuous batching: el modelo card indica que la evaluacion reporta speedup y mean acceptance length tanto en peticiones individuales como en batching continuo, util para dimensionar servidores de inferencia.
- Experimentacion con transformers looped: investigadores que trabajen con arquitecturas de capas reutilizadas pueden usar DFlash como referencia para adaptar decodificacion especulativa a este tipo de modelos.
- Integracion en pipelines de generacion offline: para tareas por lotes donde el cuello de botella es la decodificacion autoregresiva de Ouro-2.6B, el borrador reduce el numero de pasos secuenciales necesarios.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. El modelo card indica que la evaluacion del framework reporta speedup y mean acceptance length para peticiones individuales y continuous batching, pero no incluye las cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 0,9 GB en safetensors, por lo que el borrador en precision de entrenamiento ocupa alrededor de 1 GB, mas el modelo objetivo Ouro-2.6B (2,6B parametros) que debe cargarse en paralelo.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del borrador (432 M parametros) y del objetivo (2,6B), el conjunto es compatible con GPU de consumo de gama alta, aunque no se documenta una lista oficial.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano combinado, pero no se confirma en la documentacion disponible.
- Opciones de despliegue: el flujo documentado es el framework LoopedSpec-Bench (PyTorch) con los comandos `hf download` y `bash code/run.sh --models ouro26 --tasks GSM8K --methods DFlash`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la evaluacion reporta speedup y mean acceptance length, pero sin cifras en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El modelo no es autonomo: solo funciona como borrador de ByteDance/Ouro-2.6B y requiere cargar el modelo objetivo en `code/models/Ouro-2.6B/`.
- La licencia no esta declarada en la informacion disponible, por lo que no puede confirmarse el uso comercial.
- No se documentan idiomas soportados ni longitud de contexto.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un borrador, la calidad final depende de la verificacion del modelo objetivo.
- El proyecto tiene muy poca traccion en el Hub (29 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la madurez y el soporte comunitario son limitados.
- El articulo asociado (arXiv:2612.41996) es la fuente principal de detalles metodologicos; la model card es minima.
- Requiere seguir el setup especifico de LoopedSpec-Bench; no se documentan integraciones con servidores de inferencia estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sunshy-1/Ouro-2.6B-DFlash
- Modelo objetivo (ByteDance/Ouro-2.6B): https://huggingface.co/ByteDance/Ouro-2.6B/tree/1ed04250da1a9936042725d302e81c8fa2ab5abd
- Coleccion LoopedSpec-Bench: https://huggingface.co/collections/sunshy-1/loopedspec-bench
- Codigo del proyecto: https://github.com/sunshy-1/LoopedSpec-Bench
- Articulo (arXiv:2612.41996): https://arxiv.org/abs/2612.41996
