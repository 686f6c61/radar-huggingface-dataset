# Yuukitake/Fukidashi-MT-1.8B-VI

## Resumen

Fukidashi-MT-1.8B-VI es un checkpoint de traduccion de manga al vietnamita desarrollado por Yuukitake, obtenido mediante un fine-tune con LoRA sobre el modelo base tencent/Hy-MT3-1.8B. El modelo traduce texto fuente en ingles, japones y chino hacia vietnamita, con un enfasis declarado en el dominio del manga (traduccion de dialogos y globos de texto). Se distribuye en dos artefactos: un GGUF cuantizado en Q4_K_M listo para servirse con llama.cpp y un archivo complementario que contiene el adaptador LoRA.

El modelo tiene un tamano de repositorio de 1,4 GB y una licencia Apache 2.0, lo que facilita su uso comercial y su integracion en herramientas de traduccion asistida. Su relevancia actual reside en que cubre un nicho poco atendido por los modelos generalistas: la traduccion de manga con un modelo pequeno (1,8B parametros) que puede ejecutarse en hardware modesto y desplegarse como endpoint compatible con llama.cpp.

El propio autor es transparente sobre el estado del modelo: el benchmark actual de Fukidashi en Linux obtuvo 6 de 23 lineas aceptables en las paginas de manga japones muestreadas, y recomienda usar el lore del capitulo y revisar las lineas dudosas en el editor. Es, por tanto, un checkpoint experimental orientado a un flujo de trabajo asistido por humano, no un traductor autonomo de calidad de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tencent/Hy-MT3-1.8B; fine-tune con LoRA) |
| Parametros totales | 1,8B (segun el nombre del modelo y el modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en, ja, zh, vi |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado Q4_K_M) y adaptador LoRA en archivo complementario |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base tencent/Hy-MT3-1.8B en la informacion proporcionada. El checkpoint se describe como un fine-tune del modelo base mediante LoRA, entrenado con texto fuente en ingles, japones y chino para traducir hacia vietnamita. El autor indica que el adaptador LoRA se distribuye en un archivo complementario junto al GGUF cuantizado.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Traduccion de texto de ingles, japones y chino hacia vietnamita, con enfasis en el dominio del manga.
- Generacion de texto conversacional (el modelo esta etiquetado como "conversational").
- Despliegue como endpoint compatible con llama.cpp gracias al formato GGUF.
- Aplicacion del adaptador LoRA sobre el modelo base para reproducir el fine-tune.
- Capacidades multilingues limitadas a los cuatro idiomas declarados (en, ja, zh, vi).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion asistida de manga japones a vietnamita: el modelo se integra en un editor de traduccion donde el traductor revisa y corrige las lineas generadas, aprovechando que el autor recomienda usar el lore del capitulo y revisar las lineas dudosas.
- Traduccion de manga chino a vietnamita: el modelo acepta texto fuente en chino, lo que permite cubrir obras de origen chino con el mismo pipeline.
- Traduccion de manga ingles a vietnamita: cubre obras ya localizadas al ingles que necesitan una version en vietnamita.
- Prototipado de pipelines de traduccion automatica: al ser un modelo de 1,8B en GGUF Q4_K_M, puede ejecutarse en hardware modesto para validar flujos de traduccion antes de escalar a modelos mayores.
- Servicio de traduccion local mediante llama.cpp: el GGUF puede servirse como endpoint compatible con llama.cpp, lo que permite desplegar el modelo en entornos sin GPU dedicada o con requisitos de privacidad.
- Investigacion sobre fine-tuning con LoRA en tareas de traduccion de dominio especifico: el checkpoint y el adaptador LoRA sirven como referencia reproducible para experimentos de adaptacion de modelos de traduccion pequenos.
- Generacion de subtitulos o dialogos para contenido audiovisual de origen japones, chino o ingles, con revision humana posterior.

## Benchmarks y rendimiento

El unico dato de rendimiento publicado en la informacion disponible es el benchmark propio del autor:

| Benchmark | Resultado |
|---|---|
| Fukidashi Linux benchmark (paginas de manga japones muestreadas) | 6/23 lineas aceptables |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, COMET, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa no verificada, un modelo de 1,8B en Q4_K_M suele ocupar alrededor de 1-1,5 GB de pesos, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del GGUF Q4_K_M y el tamano del repositorio (1,4 GB), aunque no hay confirmacion oficial.
- Opciones de despliegue: llama.cpp (el autor indica que el GGUF puede servirse mediante un endpoint compatible con llama.cpp).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fukidashi-MT-1.8B-VI | 1,8B (no verificado) | no disponible | apache-2.0 | Hugging Face (GGUF + LoRA) |
| tencent/Hy-MT3-1.8B (modelo base) | 1,8B | no disponible | no disponible | Hugging Face |
| Alternativas de traduccion de similar tamano | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad limitada: el propio autor reporta 6/23 lineas aceptables en el benchmark de manga japones, lo que indica que el modelo no es apto para traduccion autonoma sin revision humana.
- Riesgo de alucinacion y errores de traduccion en lineas ambiguas o con contexto de capitulo; el autor recomienda usar el lore del capitulo y revisar las lineas dudosas en el editor.
- Cobertura de idiomas restringida a en, ja, zh y vi; no se documenta soporte para otros idiomas.
- Longitud de contexto no disponible, lo que impide evaluar su comportamiento en documentos largos.
- El modelo esta orientado al dominio del manga; su rendimiento fuera de ese dominio no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base tencent/Hy-MT3-1.8B, cuya licencia no se detalla en la informacion disponible.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Checkpoint experimental con pocas descargas y likes (0 en el momento de la consulta), sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Yuukitake/Fukidashi-MT-1.8B-VI
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
