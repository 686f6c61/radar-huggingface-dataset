# Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix

## Resumen

MiniCPM5-2B-Tenstorrent-Tensix es una version cuantizada del modelo MiniCPM5-2B de OpenBMB, adaptada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent con arquitectura Tensix. Se trata de un transformer denso de 2B parametros orientado a despliegue local y en dispositivos con recursos limitados, que el autor original presenta como referencia SOTA en su clase dentro del conjunto de comparacion elegido.

La aportacion de Xylolabs no es el modelo base sino el pipeline de cuantizacion: aplica GPTQ sobre las proyecciones de atencion y MLP del decodificador de texto de 42 capas, empaqueta los pesos en tiles nativos de Tenstorrent y conserva en BF16 los embeddings de tokens, la LM head y los pesos de normalizacion. El resultado se distribuye en formato BFP8 (bfloat8_b), con un unico folder `bfp8/` de 3,176 GB y una media de 10,09 bits por peso.

Es relevante ahora porque abre la puerta a ejecutar un modelo de 2B con capacidades de codigo, matematicas, contexto largo, tool use y tareas agenticas sobre hardware Tenstorrent, una alternativa a las GPU convencionales. Conviene senalar que las mediciones de calidad (KL frente a BF16 y answer gate) figuran como pendientes en la model card, por lo que la validacion numerica completa aun no esta publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decodificador de texto de 42 capas), pesos empaquetados en tiles Tensix |
| Parametros totales | 2B (modelo base MiniCPM5-2B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b) via GPTQ; embeddings, LM head y normalizacion en BF16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix; requiere desempaquetado a grid BF16 antes de la carga |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 2B parametros y 42 capas, segunda entrega de la serie MiniCPM5 de OpenBMB tras MiniCPM5-1B. Segun la model card upstream, escala la misma receta de entrenamiento que el modelo de 1B, orientada a despliegue on-device y entornos con recursos restringidos. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La intervencion de Xylolabs consiste en cuantizacion GPTQ de las proyecciones de atencion y MLP, con empaquetado en tiles nativos de Tenstorrent y uso de cero positivo en los tiles empaquetados. El proceso de decodificacion de los tensores empaquetados reprodujo exactamente los valores de la grid BF16, y la grid decodificada supero la comprobacion de capa `ttsim` sobre Blackhole. Las mediciones completas de KL y de answer gate sobre GPU completa estan pendientes de publicacion.

## Capacidades

- Generacion de texto y razonamiento general en ingles y chino.
- Codigo: la model card upstream situa ventajas frente a modelos de tamano comparable en tareas de programacion.
- Matematicas: rendimiento destacado en su clase segun el autor original.
- Comprension de contexto largo: mencionada como punto fuerte frente a modelos del mismo tamano.
- Tool use / function calling: soportado segun la model card upstream.
- Tareas agenticas y razonamiento multi-paso: incluidas entre las capacidades destacadas.
- Despliegue on-device y en entornos con recursos limitados.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en un IDE o CLI sobre hardware Tenstorrent para autocompletado y generacion de funciones, aprovechando su rendimiento en tareas de programacion dentro de la clase 2B y su baja huella de memoria (3,176 GB empaquetados).
- Automatizacion de atencion al cliente: conversaciones multi-turno en ingles o chino con soporte de tool calling para consultar sistemas internos, desplegado en entornos con aceleradores Tensix donde no se quiere depender de GPU.
- Agentes multi-paso en pipelines internos: encadenamiento de llamadas a herramientas y razonamiento secuencial para tareas como extraccion de datos o enrutamiento de tickets, gracias a las capacidades agenticas declaradas por el autor original.
- Procesamiento de documentos largos: resumen y extraccion de informacion en textos extensos, apoyandose en la ventaja declarada en comprension de contexto largo (longitud exacta no disponible).
- Educacion y tutoria automatizada: generacion de explicaciones y resolucion de problemas matematicos paso a paso en ingles y chino, en dispositivos de borde o laboratorios con hardware Tenstorrent.
- Prototipado e investigacion en hardware alternativo: banco de pruebas para evaluar el pipeline de cuantizacion BFP8 de Xylolabs y la viabilidad de modelos de 2B sobre Tensix antes de escalar a modelos mayores.
- Traduccion tecnica ingles-chino: uso del modelo como motor de traduccion en dominios tecnicos, limitado a los dos idiomas soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de KL medio frente a BF16 y del answer gate estan pendientes, y remite a un fichero `BENCHMARKS.md` y a `accuracy-by-size.csv` sin incluir cifras en el texto. La model card upstream afirma SOTA en la clase 2B y competitividad frente a modelos de 4B, pero sin tablas numericas en el material proporcionado.

## Requisitos de hardware

- VRAM/espacio de pesos: 3,176 GB para los pesos empaquetados en BFP8; el desempaquetado a grid BF16 ocupa mas espacio en disco y memoria.
- Hardware objetivo: aceleradores Tenstorrent con arquitectura Tensix; la comprobacion de capa se realizo sobre Blackhole mediante `ttsim`.
- GPU convencionales: no se documenta soporte de ejecucion en GPU en la informacion disponible; el runner indicado es especifico de Tensix.
- Despliegue: `tensix-bfp-gptq` (desempaquetado) y `tensix-runner` (ejecucion), con revisiones fijadas en los repositorios del autor.
- vLLM, llama.cpp, Ollama o TGI: no se mencionan como opciones de despliegue para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-Tenstorrent-Tensix (este) | 2B | no disponible | Apache 2.0 | Tenstorrent Tensix (BFP8) | Variante cuantizada; calidad pendiente de publicar |
| MiniCPM5-2B (openbmb) | 2B | no disponible | Apache 2.0 | GPU/CPU convencionales | Modelo base en BF16; referencia de calidad |
| MiniCPM5-1B (openbmb) | 1B | no disponible | Apache 2.0 | On-device | Version menor de la misma serie |
| Modelos de 4B clase | 4B | no disponible | variable | GPU | La model card upstream afirma competitividad del 2B frente a esta clase |

Los datos de contexto y benchmarks de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas de calidad de la cuantizacion (KL medio frente a BF16 y answer gate) figuran como pendientes; no hay evidencia numerica publicada de la perdida de calidad.
- Solo se soportan ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas de contexto largo con precision.
- El despliegue esta atado al stack de Xylolabs (`tensix-bfp-gptq` y `tensix-runner`) con revisiones fijadas, lo que limita la portabilidad y exige mantener versiones concretas.
- Requiere hardware Tenstorrent; no se documenta ejecucion en GPU convencionales para esta variante.
- Riesgo de alucinacion inherente a un modelo de 2B; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio por si anaden condiciones adicionales.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay validacion de la comunidad sobre esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Revision fijada del modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/0f09907e77ef694f0741a2afd50bf2a65e9b4c54
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/00823de3459c11e4f02f2f272b9dfb450f9e9aad
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- MiniCPM Wiki (chino): https://openbmb.cn/docs/
- Repositorio GitHub de MiniCPM: https://github.com/OpenBMB/MiniCPM
- UltraData: https://ultradata.openbmb.cn/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-2B-Demo
- MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
