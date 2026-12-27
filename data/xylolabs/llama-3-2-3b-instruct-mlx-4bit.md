# Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit

## Resumen

Llama-3.2-3B-Instruct-MLX-4bit es una version cuantizada a 4 bits del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple Silicon mediante mlx-lm. El modelo base es un transformer decoder-only de 3B parametros de Meta, ajustado para seguir instrucciones y mantener conversaciones, mientras que esta variante reduce los pesos a 1,850 GB para facilitar el despliegue local en equipos con memoria unificada limitada.

Su relevancia practica reside en el compromiso entre tamano y fidelidad numerica: según la model card, los pesos cuantizados tienen un 60% menos de KL medio que otro archivo de 4 bits de tamano similar. En concreto, el archivo declara un KL medio de 0,0433 y un 89,5% de acuerdo top-1 frente a BF16 en WikiText-2, chat y prosa de validacion. Con 1,850 GB de pesos, el autor indica que el modelo cabe con un contexto de 32K en 16 GB de memoria unificada, lo que lo convierte en una opcion realista para inferencia local en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), cuantizado a 4 bits |
| Parametros totales | 3B (modelo base); recuento sin verificar |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K (segun la model card, cabe en 16 GB de memoria unificada) |
| Tipos de cuantizacion | 4-bit, por debajo de 4,5 bits por peso; pesos de 1,850 GB |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | MLX (safetensors), libreria mlx |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Llama 3.2 de Meta, con arquitectura transformer decoder-only densa de 3B parametros y una ventana de contexto de 32K tokens. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO; la model card del modelo base no esta incluida en la informacion proporcionada.

Xylolabs realiza unicamente la conversion y cuantizacion a 4 bits para MLX a partir de los pesos de meta-llama/Llama-3.2-3B-Instruct. La innovacion destacable es el metodo de cuantizacion, que según la model card reduce el KL medio un 60% frente a un archivo de 4 bits de tamano similar publicado por otro autor. La model card incluye comparativas con los propios archivos de Xylolabs (3, 4, 6 y 8 bits): el de 4 bits mantiene un 89,5% de acuerdo top-1 con BF16, frente al 84,8% del de 3 bits y el 97,4% del de 6 bits.

## Capacidades

- Generacion de texto en modo conversacional (pipeline text-generation).
- Seguimiento de instrucciones, alineacion para chat con turnos de usuario y asistente.
- Razonamiento y generacion de codigo, heredados del modelo base Llama 3.2 Instruct.
- Soporte multilingue: no especificado en la informacion disponible.
- Tool calling y function calling: no especificado para esta variante, aunque es una capacidad habitual del modelo base Instruct; conviene verificar en la documentacion de Meta.
- Modo agente y razonamiento multi-paso: la model card propone usar un agente de programacion para ejecutar el "slowstart", pero no documenta capacidades de agente del propio modelo.
- Ejecucion local en equipos Apple Silicon mediante MLX, con API unificada de memoria.

## Casos de uso

- Asistente conversacional local en Mac: con 1,850 GB de pesos y 32K de contexto, el modelo se ejecuta con mlx-lm en cualquier Mac con 16 GB de memoria unificada, evitando el envio de datos a la nube.
- Prototipado de aplicaciones de texto en desarrollo: permite integrar un modelo Instruct en notebooks o scripts de Python locales con una sola llamada a `mlx_lm.generate`, adecuado para pruebas rapidas de prompts.
- Generacion de texto asistida sin conexion: util en entornos sin acceso a internet o con requisitos de privacidad, donde la cuantizacion de 4 bits reduce la huella de memoria.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de la cuantizacion a 4 bits frente a BF16 y a archivos de 8 bits, gracias a las metricas de KL y top-1 publicadas por el autor.
- Base para ajustes ligeros o LoRA en local: el formato MLX permite cargar los pesos en memoria y aplicar tecnicas de modificacion eficiente en Apple Silicon, aunque no se documenta soporte de entrenamiento en la model card.
- Razonamiento y asistencia tecnica en prototipos: el modelo base de 3B Instruct cubre tareas de respuesta a preguntas, resumen y generacion de codigo sencilla; la variante cuantizada conserva el 89,5% de acuerdo top-1 con la version BF16 en el texto de evaluacion del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. La model card publica metricas de fidelidad de cuantizacion frente a BF16 (KL medio y acuerdo top-1):

| Archivo | Tamano (GB) | KL medio | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs 3-bit | 1,680 | 0,1044 | 84,8% |
| **Xylolabs 4-bit** | 1,850 | 0,0433 | 89,5% |
| Xylolabs 6-bit | 2,766 | 0,0025 | 97,4% |
| Xylolabs 8-bit | 3,414 | 0,0015 | 98,2% |

El autor indica que el KL medio se mide en WikiText-2, chat y prosa de validacion, y que un KL mas bajo implica probabilidades de token mas cercanas a BF16. No se incluyen resultados de terceros en el archivo disponible.

## Requisitos de hardware

- Memoria: 1,850 GB de pesos, segun la model card; el autor indica que caben con contexto de 32K en 16 GB de memoria unificada. El tamano del repositorio es de 1,9 GB.
- GPU: el formato MLX esta pensado para Apple Silicon; no se documentan requisitos en GPU NVIDIA o AMD en la informacion disponible.
- Compatibilidad con GPU de consumo: cabe en Mac con 16 GB de memoria unificada; no se especifican modelos concretos de chip (M1, M2, M3, M4) en la informacion proporcionada.
- Despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit`); no se documentan opciones para vLLM, llama.cpp, Ollama o TGI porque el formato MLX no es directamente compatible con esos motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-MLX-4bit (Xylolabs) | 3B | 32K | MLX safetensors | Llama 3.2 Community | KL medio 0,0433; 89,5% top-1 |
| Llama-3.2-3B-Instruct-MLX-3bit (Xylolabs) | 3B | 32K | MLX safetensors | Llama 3.2 Community | 1,680 GB; KL 0,1044; 84,8% top-1 |
| Llama-3.2-3B-Instruct-MLX-6bit (Xylolabs) | 3B | 32K | MLX safetensors | Llama 3.2 Community | 2,766 GB; KL 0,0025; 97,4% top-1 |
| Llama-3.2-3B-Instruct-MLX-8bit (Xylolabs) | 3B | 32K | MLX safetensors | Llama 3.2 Community | 3,414 GB; KL 0,0015; 98,2% top-1 |

No se dispone en la informacion proporcionada de datos de otros publicadores (los archivos de terceros se mencionan en BENCHMARKS.md, pero no se incluyen sus valores) ni de comparativas con modelos de otros formatos como GGUF.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos de esta variante cuantizada; el modelo base Llama 3.2 puede heredar sesgos del entrenamiento de Meta, pero la model card no los detalla.
- Alucinacion: no hay datos; con 3B parametros y cuantizacion de 4 bits, el riesgo de respuestas confabuladas debe considerarse en produccion.
- Contexto e idioma: el contexto indicado es de 32K, pero los idiomas soportados no estan disponibles en la ficha; el modelo base de Meta esta orientado a varios idiomas, pero conviene validar el comportamiento en castellano.
- Licencia: Llama 3.2 Community License y Acceptable Use Policy, con restricciones de uso comercial y de redistribucion que deben revisarse antes de desplegar; se incluye un NOTICE sobre la conversion y cuantizacion MLX.
- Compatibilidad: los pesos estan en formato MLX y solo funcionan en Apple Silicon con mlx-lm; no son compatibles directamente con motores GPU como vLLM o llama.cpp.
- El recuento de parametros figura como sin verificar en la informacion del repositorio; el archivo de pesos (1,850 GB) es la referencia practica para planificar memoria.
- La model card propone un prompt para agentes de programacion; conviene no interpretar esa instruccion como una capacidad de agente del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Llama-3.2-3B-Instruct-MLX-3bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
- Llama-3.2-3B-Instruct-MLX-6bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Llama-3.2-3B-Instruct-MLX-8bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Repositorio de Xylolabs en GitHub: https://github.com/XylolabsInc/tensix-bfp-gptq
