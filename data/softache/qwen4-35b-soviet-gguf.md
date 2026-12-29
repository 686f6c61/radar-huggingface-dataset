# softache/Qwen4-35B-Soviet.gguf

## Resumen

Qwen4-35B-Soviet es un ajuste fino en ruso del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario softache el 28 de diciembre de 2026. El proyecto busca mejorar la calidad del dialogo en ruso sin degradar el resto de idiomas ni habilidades del modelo base, mediante el entrenamiento de la capa de salida (LM Head) combinado con correccion contextual de idioma basada en Rank-1 LoRA y Ridge Regression, ambos integrados directamente en los pesos sin adaptadores externos.

Esta ficha corresponde a las compilaciones GGUF del modelo, construidas a partir de los cuantos de Unsloth del 28 de diciembre sobre el backend Qwen4-35B-A3B, un modelo de arquitectura MoE. El layer de salida modificado se deriva de los pesos oficiales del repositorio de Qwen4 y se convirtio a Q8_0 antes de su integracion. El repositorio acumula un tamano de 87,6 GB y los metadatos del Hub indican 56.376.690.560 parametros totales de pesos.

El autor advierte de que el proyecto es experimental y esta en desarrollo: solo se ha testeado la funcionalidad de las GGUF con un prompt corto y cine de evaluacion disponible se basa en pruebas manuales limitadas. Las descargas y likes son cero a la fecha de la ficha, por lo que se trata de un modelo recien publicado y no validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) segun tag de la model card |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible (nombre del base apunta a ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantos de base Unsloth; LM Head en Q8_0; uso de imatrix |
| Idiomas soportados | ru (ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base Qwen4-35B-A3B, que emplea una arquitectura Mixture of Experts. El proyecto de adaptacion entraina unicamente la capa de salida (lm_head), manteniendo el resto de los pesos congelados. La metodologia combina tres enfoques: un enfoque de tipo Russian-Fix que eleva la probabilidad de los tokens cirilicos y reduce la del resto, con probabilidades balanceadas para conservar la terminologia en ingles; un detector contextual de idioma entrenado como clasificador; y un ajuste estilistico completo de la capa de salida sobre ejemplos en ruso. En la etapa final solo se entreno lm_head.

El conjunto de entrenamiento suma 1.481.506 tokens por epoca, y sigue en expansion. Cerca de la mitad del peso lo compone literatura de ficcion, mayoritariamente clasica rusa, con fragmentos y dialogos de literatura contemporanea, novelas ligeras japonesas y ciencia ficcion. Tambien incluye bloques de juego de rol, dialogos tecnicos, discusiones de historia y filosofia, ademas de un dataset dedicado a dialogos multi-turno sobre juegos, peliculas y anime modernos con un peso de for up to 50.000 tokens.

## Capacidades

- Generacion de texto conversacional y creativo en ruso, con una calidad correctiva o linguistica del idioma.
- Razonamiento y resolucion de problemas: el autor reporta que el modelo respondio correctamente las 5 preguntas de un test de matematicas complejas y las 10 de programacion en modo xhigh.
- Admitido en endpoints compatibles (`endpoints_compatible` en los tags).
- Capacidades multilingues: base orientada a ruso, aunque el ajuste se ha disenado para no degradar el ingles ni otros skills del base.
- Escritura creativa y generacion de dialogo multi-turno (mencionado en tags y datos de entrenamiento).
- No se declaran capacidades de vision, audio, tool calling ni funcion calling en la informacion proporcionada.

## Casos de uso

- Generacion de texto en ruso: aplicaciones conversacionales y de asistencia en ruso donde el ajuste ofrece menor mezcla de tokens latinos y diccionario ruso mas natural.
- Proyectos de escritura creativa: como generacion de ficcion, dialogo de personajes y escritura de relatos en ruso, aprovechando el entrenamiento con literatura clasica y contemporanea.
- Chat conversacional multilingue: un asistente que atiende en ruso pero conserva terminologia tecnica en ingles, gracias al balanceo de probabilidades implementado en el ajuste.
- Juego de rol y narracion interactiva: el dataset incluye bloques de rol, por lo que el modelo puede sostener partidas y dialogos de personaje.
- Evaluacion comparativa de tecnicas de ajuste: interesante para investigadores que estudien tecnicas de adaptacion de idioma mediante entrenamiento de lm_head, LoRA rank-1 y Ridge Regression.
- Generacion y asistencia en programacion en ruso: el autor reporta aciertos en problemas de programacion, aunque sin datos extensos de benchmark publico.
- Despliegue local con llama.cpp u Ollama: el formato GGUF con imatrix permite inferencia en hardware consumer, util para experimentos privados.
- Prototipado de correccion ortografica y estilistica: el ajuste reduce errores de mezcla de alfabeto cirilico-latino, aunque el propio autor advierte de mejoras modestas en textos largos.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Matematicas complejas (5 preguntas, modo xhigh) | 5/5 correctas |
| Programacion (10 preguntas, modo xhigh) | 10/10 correctas |
| Pruebas de mezcla de alfabeto (24 ejecuciones) | 1 mezcla con token latino |
| Evaluacion ciega de estilo y gramatica (12 casos, juez Gemini 3.1 Pro) | Soviet elegido en 7/12 |
| Concordancia con ejemplos de referencia vs. base Basalt | +0,2% a +18% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son resultados de pruebas internas del autor, con muestras muy pequenas y un evaluador automatico (LLM como juez), por lo que deben tomarse como senales preliminares, no como benchmarks de referencia.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial. El repo ocupa 87,6 GB en todos sus archivos GGUF; para una GGUF individual, el consumo depende del tamano del cuantos seleccionado (no se detallan variantes concretas en la informacion disponible).
- GPU recomendadas: no disponibles; por tamano de un modelo MoE de 56B totales con ~3B activos en nombre, la inferencia en formatos cuantizados de 4-8 bits cae en el rango de GPUs con 16-24 GB o superiores, aunque no hay datos oficiales del autor.
- Cabe en GPU consumer: probable con cuantizados agresivos, pero no confirmado por el autor; no se han publicado requisitos de VRAM.
- Opciones de despliegue: llama.cpp, Ollama u otros runtimes GGUF; la model card solo confirma el formato GGUF y menciona endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-Soviet (GGUF) | 56,4B totales (MoE) | no disponible | ru | Apache 2.0 | Ajuste de lm_head para ruso, testado minimamente |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Modelo base: mismo linaje, sin adaptacion rusa |
| Basalt (mencionado por el autor) | no disponible | no disponible | no disponible | no disponible | Referencia comparada en evaluacion interna del autor |

No se dispone de datos publicos de modelos alternativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor afirma que el proyecto esta en desarrollo, con mas de 10 ramas experimentales y efectos modestos.
- La testing funcional de las GGUF se ha limitado a un prompt corto ("un prompt corto").
- La mejora practica del texto ruso es apenas perceptible: en textos largos los errores acumulados no dan (non hay conclusion unanime a favor) del ajuste.
- El unico avance significativo reportado es la reduccion de errores de mezcla de idiomas y la transicion entre lenguas.
- Las pruebas de estilos y gramatica usan un LLM como juez (Gemini 3.1 Pro) sobre 12 casos, muestra insuficiente para conclusiones robustas.
- El dataset de entrenamiento puede ser demasiado pequeno (~1,48M tokens por epoca).
- Aplicacion fuera de escenario agenticos cuestionada por el propio autor.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentada en la model card; el modelo base puede alucinar.
- Restricciones de licencia: Apache 2.0, no restringe uso comercial, pero el repositorio incluye pesos modificados cuyo origen oficial se debe verificar.
- El repo pesa 87,6 GB, lo que complica el despliegue y descarga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/softache/Qwen4-35B-Soviet.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantos Unsloth del base: https://huggingface.co/Qwen/Qwen4-35B-A3B
