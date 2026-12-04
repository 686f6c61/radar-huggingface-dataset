# Xylolabs/Qwen2.5-7B-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-7B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen2.5-7B de Alibaba Qwen, publicada por Xylolabs para su ejecucion nativa en Apple Silicon. El modelo base es un transformer decoder-only denso de 7.615.616.512 parametros, con licencia Apache 2.0 y capacidades de generacion de texto y conversacion. Esta version cuantizada ocupa 8,09 GB en disco y emplea cuantizacion afin de 8 bits con grupos de 64 elementos, manteniendo normas, escalas y sesgos en BF16.

El interes de esta ficha radica en que permite desplegar un modelo de 7B con una fidelidad muy alta respecto al original BF16 en hardware de consumo de Apple. Segun la model card, la divergencia KL media frente a la referencia BF16 en WikiText-2 es de 0,001196 con un 97,73% de coincidencia top-1, y en prosa reservada de 0,000872 con un 97,99% de coincidencia top-1. Son cifras que situan esta cuantizacion muy cerca de la perdida practicamente nula.

El modelo esta pensado para desarrolladores que trabajan en macOS y quieren inferencia local sin GPU dedicada, usando la libreria MLX y la herramienta mlx_lm. La model card documenta encaje en memoria unificada desde 16 GB (con contexto de 8K) hasta 256 GB (con contexto de 32K). No se proporcionan datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32K segun memoria unificada (8K en configuraciones de 16 GB) |
| Tipos de cuantizacion | 8 bits afin con grupos de 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B es un transformer decoder-only denso de la familia Qwen2, con atencion por cabezas agrupadas (GQA) y sesgos QKV, segun la arquitectura publica de Qwen2. Esta version concreta no reentrena el modelo: aplica cuantizacion post-entrenamiento de 8 bits en el formato MLX. La cuantizacion es afin con tamano de grupo 64, y las normas, escalas y sesgos se conservan en BF16 para preservar la precision numerica.

La model card menciona que la calibracion de la variante de 4 bits usa un metodo Hessian OBS, pero para la variante de 8 bits no se detalla el procedimiento de calibracion mas alla de la propia cuantizacion. No se especifican en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO), ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen2.5-7B.
- Razonamiento y matematicas: capacidad esperada del modelo base, aunque no se aportan benchmarks en esta ficha.
- Generacion de codigo: capacidad esperada del modelo base, sin datos especificos en la informacion disponible.
- Soporte multilingue: no disponible en la informacion proporcionada (la model card no lista idiomas).
- Tool calling / function calling: no documentado en esta version cuantizada.
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta version.
- Modo thinking, vision o audio: no disponibles en esta variante.
- Ejecucion local en Apple Silicon mediante MLX y mlx_lm.

## Casos de uso

- Asistente de desarrollo en local en macOS: un desarrollador puede lanzar el modelo con `mlx_lm.generate` en un MacBook Pro de 24 GB o mas y usarlo como asistente de codigo sin conexion, aprovechando la fidelidad de la cuantizacion de 8 bits (97,73% de coincidencia top-1 en WikiText-2).
- Prototipado de aplicaciones de chat: con contexto de hasta 32K en equipos de 24 GB o mas, permite construir demos de conversacion multi-turno con documentos largos sin depender de la nube.
- Procesamiento de documentos extensos en local: la ventana de 32K posibilita resumir y extraer informacion de contratos, informes o articulos en un Mac Studio, manteniendo los datos en el dispositivo.
- Evaluacion de pipelines de cuantizacion: sirve como referencia practica para comparar la variante de 8 bits (8,09 GB) frente a la de 4 bits (4,39 GB) del mismo autor, midiendo el compromiso entre tamano y divergencia KL.
- Educacion e investigacion sin GPU: investigadores sin acceso a A100/H100 pueden ejecutar un 7B con calidad casi BF16 en hardware de consumo Apple para experimentos de prompting y evaluacion cualitativa.
- Generacion de texto por lotes en estaciones de trabajo Mac: en un Mac Studio de 64 GB o 128 GB se puede ejecutar inferencia sostenida con contexto completo de 32K para tareas de generacion y clasificacion de texto.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas.

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 8,09 GB | 4,39 GB |
| WikiText-2 KL media | 0,001196 | 0,032929 |
| WikiText-2 top-1 | 97,73% | 91,15% |
| Held-out KL media | 0,000872 | 0,015313 |
| Held-out top-1 | 97,99% | 93,55% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB para la variante de 8 bits con contexto de 8K (MacBook Air / Mac mini).
- 24 GB o mas: contexto de 32K en MacBook Pro / Mac mini.
- 36 GB, 48 GB, 64 GB, 128 GB y 256 GB: contexto de 32K en MacBook Pro, Mac Studio y Mac Studio Ultra.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX esta pensado para Apple Silicon; para CUDA habria que usar otra cuantizacion del modelo base.
- Cabe en GPU de consumo Apple: si, desde 16 GB de memoria unificada.
- Despliegue: libreria MLX y `mlx_lm` (comando `mlx_lm.generate`). No se documentan opciones para vLLM, llama.cpp, Ollama o TGI en esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-MLX-8bit | 7,6B | 32K | 8 bits MLX | Apache 2.0 | Hugging Face (7 descargas) |
| Xylolabs/Qwen2.5-7B-MLX-4bit | 7,6B | 32K | 4 bits MLX (OBS) | Apache 2.0 | Hugging Face (referenciado por el autor) |
| Qwen/Qwen2.5-7B | 7,6B | 32K (modelo base) | BF16 | Apache 2.0 | Hugging Face (oficial) |

La comparativa con otras familias (Llama 3.1 8B, Mistral 7B) no se incluye porque la informacion proporcionada no aporta datos de rendimiento de tareas que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion de 8 bits introduce una divergencia pequena pero no nula (KL de 0,001196 en WikiText-2).
- Idiomas soportados no declarados en la informacion disponible; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- La ventana de contexto practica depende de la memoria unificada: en equipos de 16 GB se limita a 8K segun la tabla del autor.
- El formato MLX solo es utilizable en Apple Silicon; no es portable a CUDA sin reconvertir.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base Qwen2.5-7B para uso comercial.
- Repositorio con muy poca adopcion (7 descargas, 0 likes) y creado recientemente; no hay validacion externa de las metricas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Variante de 4 bits del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-4bit
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
