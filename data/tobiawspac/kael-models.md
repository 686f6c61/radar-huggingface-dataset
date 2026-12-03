# tobiawspac/kael-models

## Resumen

Kael es un modelo de lenguaje de muy pequeno tamano desarrollado en el marco del proyecto Kael, un esfuerzo centrado en modelos para el checo. Este repositorio concreto, publicado por el usuario tobiawspac, recopila dos exportaciones GGUF de una generacion anterior del modelo, pensadas para experimentacion y ejecucion en CPU mediante herramientas compatibles con GGUF. Con 8.787.208 parametros y un peso de 33,5 MB, se situa en la categoria de modelos ultraligeros.

La arquitectura es un transformer decoder-only de 4 capas con dimension de modelo 256, que incorpora una capa de mezcla de expertos (MoE) con 4 expertos y 2 activos por token, atencion con query agrupada en configuracion 4/2 y un tokenizador a nivel de byte con vocabulario de 258 entradas. El contexto declarado es de 512 bytes, lo que limita severamente su uso en tareas que requieran memoria extensa.

Su relevancia es acotada: no compite con modelos de proposito general, sino que sirve como banco de pruebas para arquitecturas MoE miniatura, para validar pipelines de cuantizacion GGUF y para experimentos de inferencia en hardware muy modesto. La model card advierte explicitamente de que no es fiable en conversacion libre y de que puede producir informacion incorrecta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE) y atencion con query agrupada |
| Parametros totales | 8.787.208 |
| Parametros activos | 2 de 4 expertos por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 512 bytes |
| Tipos de cuantizacion | GGUF (variantes incluidas en el repo: kael-v1-flash.gguf y kael-v1-flash-ctx512.gguf; niveles de cuantizacion no especificados) |
| Idiomas soportados | Checo (segun la model card); lista oficial de idiomas no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (61 tensores por archivo) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 4 capas con d_model de 256, lo que da una profundidad y anchura muy reducidas. Incorpora una capa MoE con 4 expertos de los cuales 2 se activan por token, un diseno poco habitual en modelos de este tamano y que probablemente busca demostrar viabilidad de enrutamiento disperso en entornos con pocos recursos. La atencion usa query agrupada con 4 cabezas de consulta y 2 de clave/valor, y el tokenizador es a nivel de byte con un vocabulario de solo 258 entradas, lo que evita problemas de vocabulario fuera de dominio pero penaliza la eficiencia de compresion del texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card solo indica que los datos de entrenamiento provienen de fuentes publicas con sus propias licencias. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El segundo archivo GGUF, kael-v1-flash-ctx512.gguf, comparte pesos con el primero pero se presenta como variante con contexto de 512 bytes.

## Capacidades

- Generacion de texto en checo para respuestas simples y directas.
- Aritmetica basica, segun la propia model card.
- Generacion de codigo elemental y ejecucion de instrucciones cortas.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card no lo menciona y el tamano lo hace inviable en la practica.
- Capacidades multilingues: limitadas al checo segun la documentacion; no se declara soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Conversacion multi-turno: no fiable, segun advertencia explicita del autor.

## Casos de uso

- Experimentacion con arquitecturas MoE en miniatura: el modelo permite estudiar el comportamiento de un enrutador con 4 expertos y 2 activos por token en un entorno de 8,8 millones de parametros, util para validacion de hipotesis antes de escalar a modelos mayores.
- Pruebas de pipelines GGUF: sirve para verificar la integracion de herramientas compatibles con GGUF (carga, tokenizacion a nivel de byte, ejecucion en CPU) sin necesidad de descargar pesos de gran tamano.
- Docencia y demostraciones: su huella de 33,5 MB y su ejecucion en CPU lo hacen adecuado para explicar el funcionamiento interno de un transformer con MoE en clases o talleres.
- Generacion de respuestas cortas en checo para prototipos: puede emplearse en maquetas de asistentes donde la calidad linguistica no sea critica y el objetivo sea validar la interfaz.
- Tareas de aritmetica simple y clasificacion de instrucciones breves: util como baseline en experimentos controlados de evaluacion de modelos pequenos.
- Pruebas de inferencia en hardware embebido o de bajo consumo: al caber en memoria de sistemas muy limitados, permite medir latencia y throughput en dispositivos donde otros modelos no cargan.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye dos exportaciones GGUF, lo que facilita comparar el efecto de distintas variantes sobre la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las variantes; el archivo GGUF ocupa 33,5 MB, por lo que la carga completa cabe en memoria RAM o VRAM de cualquier GPU moderna.
- GPU recomendadas: no se requiere GPU; cualquier GPU con al menos 1 GB de memoria libre es suficiente. Funciona en CPU.
- Compatibilidad con GPU de consumo: si, en cualquier modelo consumer (RTX 4090, RTX 3060, GTX 1650, e incluso iGPU con memoria compartida).
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio, entre otros). vLLM y TGI no estan confirmados para esta arquitectura.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera latencia de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kael (este repo) | 8,79 M | 512 bytes | Apache-2.0 | GGUF en Hugging Face |
| Modelos comparables de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos directamente comparables en la misma categoria (transformers MoE de menos de 10 millones de parametros orientados al checo). La comparativa cuantitativa con alternativas no esta disponible.

## Limitaciones y advertencias

- El propio autor advierte de que la conversacion libre no es fiable y de que el modelo puede generar informacion incorrecta; no debe usarse como fuente autoritativa.
- El contexto de 512 bytes es extremadamente reducido y limita cualquier tarea que requiera memoria de turnos previos o documentos largos.
- El vocabulario de 258 entradas a nivel de byte implica una tokenizacion ineficiente y limita la expresividad del modelo.
- Sesgos conocidos: no documentados, pero al entrenarse con datos publicos sin filtrado declarado es probable que herede sesgos de esas fuentes.
- Riesgo de alucinacion: alto, dado el reducido tamano y la advertencia explicita del autor.
- Restricciones de licencia: el codigo y las exportaciones son Apache-2.0, pero los datos de entrenamiento provienen de fuentes con licencias propias que deben respetarse al redistribuir.
- Para produccion: no recomendado en escenarios que requieran precision, cobertura linguistica amplia o contexto largo; su uso adecuado es experimental y educativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tobiawspac/kael-models
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
