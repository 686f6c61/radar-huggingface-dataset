# VisualInference/Muse-Glimmer-1.5-30B-MLX-Balanced

## Resumen

Muse-Glimmer-1.5-30B-MLX-Balanced es una conversion independiente a MLX de pesos mixtos 4/6/8 bits del checkpoint BF16 de Meta "Muse-Glimmer-1.5-30B", publicada por VisualInference. El modelo original es multimodal de tipo image-text-to-text, con arquitectura de transformer y un tower de vision en BF16 que se conserva sin cuantizar en la conversion. El repositorio ocupa 21,1 GB, de los cuales 17,27 GB corresponden a los pesos del modelo de lenguaje.

La relevancia de esta ficha es acotada: se trata de un release candidate, no de un modelo validado. El autor indica que la validacion en Apple silicon y las pruebas de agentes multi-turno estan en curso y que el informe de benchmarks esta pendiente. La conversion usa cuantizacion afin mixta de 4, 6 y 8 bits, con un protocolo de calibracion de 416 perturbaciones de proyeccion sobre un prompt separado, y reporta una divergencia KL media de 0,0514 nats y un 91,5 % de coincidencia top-1 frente a Transformers BF16 en una sonda de 820 posiciones de next-token.

No se dispone de datos sobre el numero de parametros reales, la longitud de contexto, los idiomas soportados ni los resultados de benchmarks del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con tower de vision BF16 y proyector; detalles internos no disponibles |
| Parametros totales | No disponible (el nombre comercial indica 30B, pero el recuento no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta 4/6/8 bits con pesos afines MLX (grupo 64 en la referencia uniforme 4-bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Meta que procesa imagen y texto y genera texto. La conversion de VisualInference mantiene el tower de vision y el proyector en BF16 y cuantiza unicamente los pesos del modelo de lenguaje con precision mixta 4/6/8 bits, lo que explica que los pesos de lenguaje ocupen 17,27 GB frente a los 21,11 GB del checkpoint completo antes de cabeceras de fichero.

El proceso de conversion se calibro midiendo 416 perturbaciones de proyeccion sobre un prompt separado del conjunto de evaluacion. La sonda de validacion en MLX CUDA sobre 820 posiciones de next-token dio una divergencia KL media de 0,0514 nats y un 91,5 % de coincidencia top-1 con Transformers BF16; la cuantizacion uniforme 4-bit con grupo 64 obtuvo 0,1145 nats y 86,7 % en la misma sonda. El autor advierte que estas sondas cortas no establecen fiabilidad para agentes. No se incluyen la destilacion INT4 ni el drafter especulativo que Meta distribuye por separado. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Comprension de imagenes mediante el tower de vision en BF16 y el proyector.
- Soporte de llamadas a funciones mediante el template upstream, que emplea llamadas de funcion ATEM y canales de destinatario separados.
- Capacidad de agente multi-turno: el autor menciona pruebas de agentes en curso, pero no hay resultados publicados que la confirmen.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido, audio u otras modalidades: no disponible.

## Casos de uso

- Descripcion y analisis de imagenes en local en Apple silicon: el formato MLX y el peso de 21,1 GB permiten ejecutar el modelo en un Mac con memoria unificada suficiente, sin depender de servicios en la nube.
- Prototipado de asistentes conversacionales con entrada visual: el pipeline image-text-to-text admite conversaciones multi-turno en las que el usuario adjunta imagenes y el modelo responde en texto.
- Evaluacion de cuantizacion mixta: el repositorio sirve como caso de estudio para medir el impacto de precisiones 4/6/8 bits frente a BF16 usando la metrica de divergencia KL y coincidencia top-1 reportada.
- Integracion en pipelines de agentes con function calling: el template upstream define llamadas ATEM y canales de destinatario, lo que permite conectar el modelo a herramientas externas, aunque la fiabilidad en agentes no esta validada.
- Investigacion sobre destilacion y decodificacion especulativa: al excluirse la destilacion INT4 y el drafter de Meta, el checkpoint es util como linea base limpia para comparar tecnicas de aceleracion.
- Despliegue en entornos con memoria limitada: la reduccion de 21,11 GB a pesos de lenguaje de 17,27 GB facilita la carga en equipos donde el BF16 completo no cabe, siempre que se reserve memoria adicional para el sistema operativo, la cache y los buffers temporales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos son las metricas de fidelidad de la cuantizacion:

| Metrica | MLX mixta 4/6/8 bits | MLX uniforme 4-bit (grupo 64) | Referencia |
|---|---|---|---|
| Divergencia KL media (nats) | 0,0514 | 0,1145 | Transformers BF16 |
| Coincidencia top-1 | 91,5 % | 86,7 % | Transformers BF16 |
| Posiciones evaluadas | 820 | 820 | Sonda MLX CUDA |

## Requisitos de hardware

- Memoria: el checkpoint completo ocupa 21,11 GB antes de cabeceras de fichero; los pesos de lenguaje, 17,27 GB. Hay que sumar memoria para el sistema operativo, la cache y los buffers temporales.
- GPU recomendadas: no disponible. El formato esta orientado a Apple silicon (MLX); el autor menciona una sonda en MLX CUDA, pero no publica requisitos de GPU NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada. El tamano de 21,1 GB supera la VRAM de la mayoria de tarjetas de consumo de 16 GB y encaja en tarjetas de 24 GB solo con margen ajustado.
- Opciones de despliegue: MLX-LM 0.32.2 para texto y MLX-VLM para la parte visual. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El informe de benchmarks en Apple silicon esta pendiente segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| VisualInference/Muse-Glimmer-1.5-30B-MLX-Balanced | No disponible (nombre comercial 30B) | No disponible | MLX safetensors mixto 4/6/8 bits | Apache 2.0 | Release candidate, sin benchmarks |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | No disponible | No disponible | safetensors BF16 | Apache 2.0 | Checkpoint upstream de Meta |
| Destilacion INT4 de Meta | No disponible | No disponible | No disponible | Apache 2.0 | Distribuida por separado, no incluida aqui |
| Otros modelos multimodales de ~30B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un release candidate: la validacion en Apple silicon y las pruebas de agentes multi-turno estan en curso y el informe de benchmarks no esta publicado.
- Las metricas de fidelidad provienen de una sonda de 820 posiciones de next-token; el propio autor indica que no establecen fiabilidad para agentes.
- La cuantizacion mixta introduce deriva numerica frente a BF16 (0,0514 nats de KL media, 91,5 % de coincidencia top-1), que puede acumularse en generaciones largas o tareas de razonamiento.
- El tower de vision y el proyector se mantienen en BF16, por lo que la mayor parte del ahorro de memoria recae en el modelo de lenguaje.
- No se incluyen la destilacion INT4 ni el drafter especulativo de Meta; no se debe asumir el rendimiento de esas variantes.
- El template upstream usa llamadas de funcion ATEM y canales de destinatario separados; hay que detener la generacion en los tokens 200008 o 200001.
- Licencia Apache 2.0, pero el autor remite a una politica de uso upstream (USAGE_POLICY.md) que debe revisarse antes de uso comercial.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni longitud de contexto.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-Balanced
- Checkpoint base BF16 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Licencia: LICENSE (en el repositorio de Hugging Face)
- Politica de uso upstream: USAGE_POLICY.md (en el repositorio de Hugging Face)
