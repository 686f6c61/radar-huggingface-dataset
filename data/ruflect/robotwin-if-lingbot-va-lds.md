# RuFlect/RoboTwin-IF-LingBot-VA-LDS

## Resumen

RoboTwin-IF-LingBot-VA-LDS es un checkpoint de inferencia de un modelo de accion mundial (world action model) para robotica, derivado mediante ajuste fino de `robbyant/lingbot-va-posttrain-robotwin`. Lo publica el usuario RuFlect y corresponde al paso 1942 de entrenamiento con supervisión de decodificabilidad lineal (Linear Decodability Supervision, LDS), orientado a la evaluacion RoboTwin-IF Mixed 50. El modelo se distribuye en formato diffusers/safetensors y cuenta con aproximadamente 5.088 millones de parametros en el repositorio (10,2 GB).

El problema que aborda es el seguimiento de instrucciones en modelos de accion para manipulacion robotica: el checkpoint incorpora, durante el entrenamiento, cabezas auxiliares LDS que no se emplean en inferencia, y se evalua con un adaptador de politica personalizado en el evaluador RoboTwin-IF. Su relevancia es acotada pero especifica: sirve como referencia reproducible para investigacion sobre instruction following en world action models, acompanada del articulo arXiv 2611.27401.

No se dispone de informacion sobre arquitectura interna, datos de entrenamiento ni idiomas soportados mas alla de los metadatos del Hub y la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para robotica, libreria diffusers) |
| Parametros totales | 5.088.872.670 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (diffusers; `transformer/diffusion_pytorch_model.safetensors`) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo de difusion para robotica cargado mediante la libreria `diffusers`, con un componente `transformer` que sustituye al del modelo base `robbyant/lingbot-va-posttrain-robotwin`. El checkpoint corresponde al paso 1942 de un ajuste fino con Linear Decodability Supervision (variante "Fine"), en el que se emplearon cabezas auxiliares LDS durante el entrenamiento que no forman parte de la inferencia. No se detallan el numero de tokens, la composicion del dataset, ni si hubo RLHF o DPO.

El protocolo de evaluacion descrito por el autor es relevante para entender el uso previsto: en la evaluacion Mixed 50 la inferencia es sin estado entre fragmentos (chunks), referencia la pose actual medida del efector final y ejecuta los primeros 16 comandos de cada fragmento. Para reproducir la inferencia deben reutilizarse el tokenizer, el codificador de texto, el VAE y la normalizacion de acciones de RoboTwin del modelo base, sustituyendo unicamente el transformer por el de este repositorio.

## Capacidades

- Generacion de acciones roboticas en el marco de RoboTwin-IF (world action model), con ejecucion por fragmentos de 16 comandos.
- Seguimiento de instrucciones en tareas de manipulacion, objeto de estudio del articulo asociado.
- Integracion con el evaluador RoboTwin-IF mediante un adaptador de politica personalizado.
- Inferencia sin estado entre fragmentos, condicionada por la pose medida del efector final.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes ni multilingues.

## Casos de uso

- Evaluacion reproducible de instruction following en robotica: el checkpoint permite reproducir el protocolo Mixed 50 del evaluador RoboTwin-IF con el adaptador de politica, usando el transformer de este repositorio junto con los componentes del modelo base.
- Investigacion sobre supervisión de decodificabilidad lineal: sirve como punto de comparacion frente al modelo base para medir el efecto de las cabezas LDS en el seguimiento de instrucciones.
- Desarrollo de adaptadores de politica: el evaluador RoboTwin-IF acepta adaptadores personalizados, de modo que este checkpoint puede actuar como politica de referencia al integrar nuevas variantes.
- Experimentos de control con ejecucion por fragmentos: el esquema de ejecutar los primeros 16 comandos de cada fragmento y recondicionar con la pose medida es adecuado para estudiar re-planificacion en bucle cerrado.
- Linea base en benchmarks de manipulacion: al estar entrenado especificamente para RoboTwin-IF Mixed 50, resulta util como referencia cuantitativa en comparativas internas de modelos de accion.
- Reproduccion de resultados del articulo: el checkpoint y el codigo del evaluador permiten verificar las cifras publicadas en arXiv 2611.27401.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 10,2 GB y contiene 5.088.872.670 parametros; en precision de 16 bits los pesos del transformer rondarian los 10 GB, por lo que la VRAM necesaria para inferencia es de al menos ese orden mas el overhead de tokenizer, codificador de texto y VAE (no se especifica la cifra exacta).
- No se indican GPU recomendadas por el autor.
- No se confirma que quepa en GPU de consumo; por tamano de pesos, seria necesario al menos una GPU con 16-24 GB en 16 bits, o cuantizacion no documentada.
- Opciones de despliegue: la model card indica cargar el transformer con la implementacion upstream (github.com/Robbyant/lingbot-va) y la libreria diffusers; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboTwin-IF-LingBot-VA-LDS | 5.088.872.670 | no disponible | no disponible | apache-2.0 | Hugging Face (RuFlect) |
| lingbot-va-posttrain-robotwin (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (robbyant) |
| Otros world action models para RoboTwin-IF | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base `robbyant/lingbot-va-posttrain-robotwin`, del que este checkpoint hereda tokenizer, codificador de texto, VAE y normalizacion de acciones, y respecto al cual anade el ajuste fino con LDS en el paso 1942. No hay datos de rendimiento comparado en la informacion disponible.

## Limitaciones y advertencias

- Modelo especializado en robotica y en el benchmark RoboTwin-IF; no es un modelo de proposito general y no se documentan capacidades de texto, codigo o vision fuera de ese dominio.
- El checkpoint es de inferencia: las cabezas auxiliares LDS usadas en entrenamiento no estan disponibles para su uso en produccion.
- La inferencia requiere componentes externos del modelo base (tokenizer, text encoder, VAE y normalizacion de acciones); no es autocontenido.
- El protocolo de evaluacion es especifico (sin estado entre fragmentos, pose del efector final como referencia, 16 comandos por fragmento); desviarse de el puede invalidar los resultados.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto o idioma.
- La licencia apache-2.0 permite uso comercial, pero deben verificarse las condiciones del modelo base y del codigo upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/RuFlect/RoboTwin-IF-LingBot-VA-LDS
- Modelo base: https://huggingface.co/robbyant/lingbot-va-posttrain-robotwin
- Implementacion upstream: https://github.com/Robbyant/lingbot-va
- Evaluador RoboTwin-IF: https://github.com/RuFlect-Intelligence/RoboTwin-IF
- Articulo: https://arxiv.org/abs/2611.27401
