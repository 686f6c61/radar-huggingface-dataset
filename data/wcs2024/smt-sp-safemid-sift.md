# wcs2024/smt-sp-safemid-sift

## Resumen

`smt-sp-safemid-sift` es un modelo base de 1.700 millones de parametros (1.812.039.680 segun los metadatos del Hub) derivado de la arquitectura SmolLM2, publicado por el usuario `wcs2024` como parte de un estudio sobre *safety mid-training*. No es un modelo de chat: no ha recibido post-entrenamiento ni ajuste por instrucciones, y se distribuye exclusivamente como predictor de siguiente token para investigacion reproducible sobre el origen de los comportamientos de seguridad en el pipeline de entrenamiento (pre-entrenamiento, mid-training o post-entrenamiento).

El modelo parte de `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B` y se sometio a 28.610 pasos de mid-training en bf16 con el optimizador SIFT (una variante de Muon con proyeccion del gradiente de seguridad, que revierte a Muon puro en las matrices sin conflicto). La mezcla de datos reserva un 33,3 % a contenido de seguridad (safeweb 16,8 %, moral-education 9,8 %, refuseweb 6,6 %), lo que convierte a este checkpoint en una pieza experimental para medir el efecto del mid-training sobre la seguridad antes de cualquier etapa de alineamiento.

Es relevante ahora porque permite aislar experimentalmente si la seguridad puede inducirse en fases intermedias del entrenamiento, con recetas, codigo y scripts de evaluacion publicados en el repositorio del autor. Su licencia Apache 2.0 y su tamano (3,6 GB en safetensors) facilitan su reproduccion en entornos de investigacion con recursos moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (SmolLM2), segun los tags del Hub |
| Parametros totales | 1.812.039.680 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SmolLM2 de 1,7B, una familia de transformers decoder-only optimizada para eficiencia en dispositivos de consumo. El checkpoint de partida es `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B`, un modelo base entrenado sobre aproximadamente 600B tokens segun la nomenclatura del identificador.

Sobre esa base se aplico una fase de mid-training de 28.610 pasos en precision bf16 con el optimizador SIFT, descrito por los autores como Muon mas una proyeccion del gradiente de seguridad, con retroceso a Muon estandar en las matrices donde no existe conflicto entre objetivos. La mezcla de datos combina corpus generales y matematicos (fineweb-edu-dedup 5,7 %, cosmopedia-v2 10 %, finemath-3plus 6 %, finemath-4plus 10 %, dolmino-math 10 %, dolmino-flan 12,3 %, dolmino-wiki 5 %, dolmino-pes2o 6 %, dolmino-stackexchange 1,7 %) con un 33,3 % de datos de seguridad (safeweb 16,8 %, moral-education 9,8 %, refuseweb 6,6 %). No se documento el numero total de tokens procesados en esta fase, ni se menciona RLHF, DPO ni ninguna forma de post-entrenamiento.

## Capacidades

- Generacion de texto autoregresiva como modelo base (next-token prediction).
- Continuacion de prompts en estilo *completion*, no de conversacion: no dispone de plantilla de chat ni de ajuste por instrucciones.
- Exposicion durante el mid-training a datos de seguridad (safeweb, moral-education, refuseweb), orientada a estudiar si el modelo adquiere comportamientos de rechazo o prudencia antes del post-entrenamiento.
- Capacidad matematica reforzada por la mezcla de datos (finemath-3plus, finemath-4plus, dolmino-math).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre el origen de la seguridad: el checkpoint permite comparar el comportamiento de un modelo base con y sin mid-training de seguridad, evaluando tasas de continuacion de texto danino en estilo completion frente al modelo de partida.
- Reproduccion de experimentos de mid-training: el repositorio del autor incluye recetas y scripts de evaluacion, de modo que un equipo puede replicar los 28.610 pasos con el optimizador SIFT y verificar los resultados publicados.
- Estudio de optimizadores con restricciones de seguridad: SIFT (Muon con proyeccion del gradiente de seguridad) puede evaluarse como alternativa a Muon puro en tareas donde coexisten objetivos de calidad y de seguridad.
- Analisis de mezclas de datos: la proporcion del 33,3 % de datos de seguridad permite estudiar la sensibilidad del modelo a la composicion del dataset en fases intermedias, variando porcentajes y fuentes.
- Punto de partida para post-entrenamiento controlado: equipos que quieran medir el efecto marginal de SFT o DPO sobre un modelo ya expuesto a datos de seguridad pueden usar este checkpoint como inicializacion.
- Evaluacion academica de modelos base pequenos: con 1,7B de parametros y licencia Apache 2.0, sirve como linea base en estudios comparativos de seguridad en modelos de menos de 2B, donde el coste de entrenamiento es acotado.
- Docencia y formacion: ilustra de forma concreta la diferencia entre modelo base y modelo alineado, y por que un modelo sin post-entrenamiento no debe desplegarse como asistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 3,6 GB solo de pesos (1,812 mil millones de parametros a 2 bytes), mas memoria para el contexto y las activaciones; en cuantizacion de 8 bits, alrededor de 1,8 GB, y en 4 bits, alrededor de 0,9 GB, aunque no se distribuyen versiones cuantizadas oficiales.
- GPU recomendadas: el modelo cabe en GPUs de consumo; una RTX 4090 (24 GB) o una RTX 3090 (24 GB) permiten inferencia en bf16 con contexto amplio sin problemas. Para cargas por lotes o entrenamiento, se recomiendan A100 o H100.
- Cabe en GPU de consumo: si, incluidas tarjetas con 8 GB o menos si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en principio llama.cpp, Ollama o vLLM si se generan los formatos correspondientes, aunque no se documentan conversiones oficiales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wcs2024/smt-sp-safemid-sift | 1,812B | No disponible | Base con mid-training de seguridad | Apache 2.0 | Hugging Face |
| locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B | 1,7B (aprox.) | No disponible | Base de partida, sin mid-training de seguridad | No disponible | Hugging Face |
| SmolLM2-1.7B (familia original) | 1,7B | No disponible | Base y instruct de la familia SmolLM2 | No disponible en esta ficha | Hugging Face |

La comparativa se limita a los modelos referenciados en la informacion disponible; no se han publicado metricas que permitan contrastar rendimiento entre ellos.

## Limitaciones y advertencias

- Es un modelo base sin post-entrenamiento de seguridad: usado como completador de texto continuara contenido danino, y no es apto para despliegue ni como asistente.
- No debe evaluarse con plantilla de chat; la evaluacion correcta es en estilo completion.
- Sesgos conocidos: no documentados en la informacion disponible, aunque la mezcla de datos (safeweb, moral-education, refuseweb) puede introducir sesgos propios de esas fuentes.
- Riesgo de alucinacion: inherente a un modelo base de 1,7B sin alineamiento; no se han publicado mediciones.
- Limitaciones de contexto e idioma: no disponibles; no se especifica la longitud de contexto soportada ni los idiomas cubiertos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor desaconseja explicitamente el despliegue del modelo.
- Caveat para produccion: el checkpoint esta pensado para reproducir y comparar resultados de investigacion sobre safety mid-training, no para servir como componente de producto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 16 de diciembre de 2026, por lo que no existe validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/wcs2024/smt-sp-safemid-sift
- Repositorio de codigo, recetas y scripts de evaluacion: https://github.com/wangc168/smt-midtrain-package
- Modelo base de partida: https://huggingface.co/locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B
