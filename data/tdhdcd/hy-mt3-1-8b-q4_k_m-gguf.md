# Tdhdcd/Hy-MT3-1.8B-Q4_K_M-GGUF

## Resumen

Hy-MT3 1.8B es un modelo especializado en traduccion automatica desarrollado por Tencent, distribuido originalmente en formato GGUF. Esta ficha concreta corresponde a una re-subida no oficial realizada por el usuario Tdhdcd, que replica sin modificaciones el fichero Q4_K_M de los autores originales. El modelo cuenta con 1.791.080.448 parametros, lo que lo situa en la gama de modelos pequenos optimizados para inferencia local en CPU y GPU de consumo.

La relevancia de esta publicacion radica en su caracter practico: un modelo de traduccion de 1.8B cuantizado a Q4_K_M ocupa 1,3 GB en disco y puede ejecutarse con llama.cpp en hardware modesto, lo que lo hace adecuado para despliegues en el borde, traduccion offline o integracion en pipelines sin dependencia de APIs externas. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

No obstante, la informacion disponible sobre el modelo base es muy limitada: la model card original no detalla la arquitectura interna, los idiomas soportados ni los datos de entrenamiento. Esta ficha refleja unicamente lo que consta en la informacion proporcionada, marcando como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de traduccion, presumiblemente transformer; no confirmado en la informacion) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (esta publicacion); el repositorio base de Tencent ofrece variantes GGUF adicionales no detalladas |
| Idiomas soportados | no disponible (la model card no los enumera; el ejemplo de uso muestra traduccion al ruso) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `Hy-MT3-1.8B-Q4_K_M.gguf`, 1.348.432.160 bytes) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la documentacion proporcionada. Por el tamano (1.8B parametros) y la tarea (traduccion), se trata presumiblemente de un transformer decoder-only ajustado para traduccion, pero la model card no confirma ni detalla esta cuestion.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La unica informacion tecnica concreta es el proceso de cuantizacion: el fichero Q4_K_M fue generado con imatrix (segundo tag de la publicacion), una tecnica que mejora la calidad de la cuantizacion de 4 bits ponderando la importancia de cada peso. El autor de la re-subida indica explicitamente que el fichero es una copia sin cambios del publicado por Tencent, con SHA-256 `bae6e591103654ff43ef0de7d1492f6e6df1f955505f6bb2cc52e86fc399a942`.

## Capacidades

- Traduccion automatica de texto: capacidad principal del modelo, segun el pipeline declarado (`translation`).
- Generacion de texto conversacional: la etiqueta `conversational` sugiere soporte de formato de chat de un solo turno.
- Ejecucion local con llama.cpp: compatible con el ecosistema GGUF y con endpoints compatibles (`endpoints_compatible`).
- Decodificacion determinista: la model card recomienda temperatura 0 y repetition penalty 1,05 para traduccion, lo que indica que el modelo esta pensado para salidas estables y reproducibles.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta orientado a una unica tarea de traduccion.
- Capacidades multilingues: no se enumeran los idiomas; el unico ejemplo documentado traduce al ruso.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Traduccion offline en el borde: con 1,3 GB de pesos Q4_K_M, el modelo puede desplegarse en dispositivos con poca memoria (Raspberry Pi, portatiles sin GPU) usando llama.cpp, lo que permite traducir texto sin conexion ni dependencia de servicios en la nube.
- Traduccion por lotes en pipelines de datos: al ser un modelo pequeno y determinista (temperatura 0), es adecuado para traducir grandes volumenes de documentos, subtitulos o registros de forma reproducible y con bajo coste por token.
- Integracion en aplicaciones de escritorio: herramientas de procesamiento de texto que necesiten traduccion local pueden embeber el modelo via llama.cpp sin enviar datos a terceros, lo que resulta relevante para contenido sensible.
- Preprocesamiento multilingue en investigacion: investigadores que necesiten normalizar corpus a un idioma comun pueden usar el modelo como componente local dentro de un pipeline mayor, evitando costes de API.
- Prototipado rapido de funciones de traduccion: el formato GGUF y la compatibilidad con endpoints permiten levantar un servidor de inferencia en minutos para validar una idea de producto antes de invertir en modelos mayores.
- Traduccion en entornos con restricciones de red: despliegues en instalaciones aisladas (air-gapped) donde no se permite acceso a Internet pero se requiere traduccion de documentacion tecnica o correspondencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original no incluye metricas BLEU, COMET, MMLU ni de ningun otro tipo, y la re-subida tampoco aporta mediciones propias.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con la cuantizacion Q4_K_M (pesos de 1,3 GB mas overhead de contexto y buffers de llama.cpp).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM; tarjetas de consumo como GTX 1050 Ti, RTX 3050, RTX 4060 o superiores son suficientes. Tambien funciona en CPU.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), servidores compatibles con endpoints (por la etiqueta `endpoints_compatible`). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan conversion a safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano, se espera una latencia baja en GPU y moderada en CPU, pero no se aportan cifras verificables.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de traduccion (por ejemplo, NLLB, M2M-100 o Helsinki-NLP) que permitan una comparacion rigurosa. La unica referencia es el propio repositorio base de Tencent (`tencent/Hy-MT3-1.8B-GGUF`), del que esta publicacion es una copia cuantizada.

## Limitaciones y advertencias

- Informacion documental escasa: la model card no detalla arquitectura, idiomas soportados, contexto maximo ni datos de entrenamiento, lo que dificulta evaluar su idoneidad para casos concretos sin pruebas propias.
- Modelo de una sola tarea: esta disenado para traduccion; no debe esperarse razonamiento general, codigo ni matematicas.
- Riesgo de alucinacion en traduccion: como cualquier modelo generativo, puede omitir, anadir o alterar contenido, especialmente en textos largos o con terminologia especializada; la recomendacion de temperatura 0 reduce la variabilidad pero no elimina el riesgo.
- Idiomas no documentados: se desconoce la cobertura real de pares de idiomas; el unico ejemplo publicado traduce al ruso, por lo que conviene validar el par concreto antes de usarlo en produccion.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion, pero se recomienda conservar el aviso de licencia y verificar el `LICENSE.txt` del repositorio original de Tencent.
- Re-subida no oficial: esta publicacion la mantiene un tercero (Tdhdcd), no Tencent; para produccion es preferible descargar el fichero directamente del repositorio oficial y verificar el SHA-256 indicado.
- Contexto desconocido: al no documentarse la ventana de contexto, no se recomienda usarlo con entradas muy largas sin pruebas previas.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/Tdhdcd/Hy-MT3-1.8B-Q4_K_M-GGUF
- Repositorio base oficial de Tencent: https://huggingface.co/tencent/Hy-MT3-1.8B-GGUF
- llama.cpp (runtime compatible): https://github.com/ggml-org/llama.cpp
