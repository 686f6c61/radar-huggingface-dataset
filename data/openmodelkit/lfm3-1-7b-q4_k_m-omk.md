# openmodelkit/LFM3-1.7B-Q4_K_M-OMK

## Resumen

LFM3-1.7B-Q4_K_M-OMK es un paquete de despliegue (kit) publicado por openmodelkit que empaqueta los pesos cuantizados Q4_K_M del modelo LFM3-1.7B de Liquid AI junto con una version concreta y sin modificar del motor llama.cpp (build `b12977`), una receta de inferencia y mediciones de rendimiento reproducibles. No es un modelo nuevo: es una distribucion reproducible orientada a ejecutar el modelo base en hardware de consumo, en este caso validada sobre un Apple M2 Pro con 32 GB de memoria unificada.

El modelo subyacente, LFM3-1.7B, pertenece a la familia LFM3 de Liquid AI y cuenta con 1.728.801.600 parametros totales segun los pesos en safetensors del repositorio base. El kit incluye unicamente la cuantizacion Q4_K_M realizada por Liquid AI (1,1 GB), la receta de ejecucion (contexto de 16384 tokens, repeat_penalty 1.1, temperatura 0.1, top_k 50) y la declaracion de capacidades soportadas (herramientas).

Su relevancia practica reside en la reproducibilidad: al fijar la revision exacta de los pesos (`cd0c74c575b5`), la build del motor y un procedimiento de test estandarizado (`omk test`), permite comparar rendimiento entre maquinas con una base comun. La licencia del modelo es lfm1.0, que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no aplica (no se ha indicado que sea MoE) |
| Longitud de contexto | 16384 tokens (receta del kit) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el kit) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base LFM3-1.7B en la documentacion proporcionada: no se especifica si es un transformer denso, un modelo de espacio de estados o una arquitectura hibrida, ni se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. El repositorio del kit tampoco aporta estos datos, ya que su alcance es el empaquetado y la validacion de inferencia, no la descripcion del modelo.

La innovacion tecnica del kit no esta en el modelo sino en el metodo: fija la revision exacta de los pesos cuantizados por Liquid AI, una build oficial de llama.cpp (`b12977`) sin modificaciones y una receta de sampling concreta, de modo que las mediciones publicadas son reproducibles. Las capacidades declaradas por el kit se limitan a `tools` (uso de herramientas).

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Soporte de herramientas (tool calling / function calling), declarado explicitamente como capacidad `tools` en el kit.
- Ejecucion local en hardware de consumo mediante llama.cpp.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del repositorio).
- Razonamiento multi-paso y agentes: no disponible como capacidad verificada en la informacion proporcionada.
- Vision, audio o modo de razonamiento explicito: no disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: con 1,1 GB de pesos y un consumo pico medido de 1,4 GB, el kit permite levantar un chat en terminal en un portatil Apple Silicon de 8 GB o mas, sin dependencias de red tras la primera descarga.
- Validacion de pipelines con tool calling: la capacidad `tools` declarada permite probar flujos de llamada a funciones en local antes de migrarlos a un modelo mayor, usando la receta fijada (temperatura 0.1, top_k 50) para obtener salidas deterministas.
- Benchmarking reproducible entre maquinas: al fijar la build del motor y el procedimiento `omk test`, sirve para comparar throughput y memoria pico entre distintos equipos con una base comun; el propio kit publica 98,1 tok/s de generacion en un M2 Pro.
- Evaluacion de cuantizaciones Q4_K_M: util para medir la perdida de calidad frente a pesos sin cuantizar en tareas concretas antes de adoptar la cuantizacion en produccion.
- Educacion y experimentacion: el formato de kit (pesos, motor, receta y mediciones en un solo paquete) facilita reproducir resultados en cursos o talleres sin montar manualmente el entorno de llama.cpp.
- Procesamiento por lotes de textos de hasta 16K tokens en equipos modestos: la ventana de contexto de la receta permite tareas de resumen o extraccion sobre documentos medianos con latencia local predecible.

## Benchmarks y rendimiento

El kit publica mediciones de inferencia, no resultados de calidad en benchmarks academicos:

| Metrica | Prompt 130 tok | Prompt 4K tok | Prompt 14K tok |
|---|---|---|---|
| Prefill (tok/s) | 843,8 | 1222,9 | 1100,5 |
| Generacion (tok/s) | 98,1 | 104,4 | 84,0 |

Medido en un Apple M2 Pro de 32 GB con llama.cpp `b12977`, tres prompts con reinicio del motor entre cada uno y 512 tokens de salida. Memoria pico: 1,4 GB. Fecha: 2026-12-13.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: el kit declara un minimo de 8 GB y una memoria pico medida de 1,4 GB con contexto de 16384 tokens.
- Hardware validado: Apple M2 Pro con 32 GB de memoria unificada, macOS 14 o superior.
- GPU dedicadas: no se han publicado mediciones para A100, H100, RTX 4090 ni otras GPU en la informacion disponible.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 1,1 GB de pesos, aunque no hay cifras verificadas en la documentacion.
- Despliegue: llama.cpp `b12977` (build oficial) o el instalador de Open Model Kit (`omk run`); vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Throughput: 98,1 tok/s de generacion y hasta 1222,9 tok/s de prefill en el equipo validado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos comparables en parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Solo se distribuye una cuantizacion (Q4_K_M); no hay variantes en otros niveles de precision dentro del kit.
- La licencia lfm1.0 esta etiquetada como `other` en Hugging Face y debe revisarse en el fichero LICENSE antes de cualquier uso comercial; el kit no aclara los terminos.
- Las mediciones de rendimiento provienen de un unico equipo (Apple M2 Pro); no deben extrapolarse sin validacion a otras plataformas.
- La receta fijada (temperatura 0.1, top_k 50, repeat_penalty 1.1) esta orientada a salidas poco creativas; usos que requieran mayor diversidad necesitaran ajustar el sampling.
- No hay informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni calidad en tareas especificas del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad sobre el kit.
- El instalador se distribuye mediante un script remoto (`curl | sh`); conviene auditar su contenido antes de ejecutarlo en entornos de produccion.

## Enlaces

- Repositorio del kit: https://huggingface.co/openmodelkit/LFM3-1.7B-Q4_K_M-OMK
- Modelo base cuantizado: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Revision fijada de los pesos: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/tree/cd0c74c575b5c416f3011b5b4c298077f26ca8c2
- Proyecto Open Model Kit: https://github.com/openmodelkit/openmodelkit
- Build de llama.cpp: https://github.com/ggml-org/llama.cpp/releases/tag/b12977
