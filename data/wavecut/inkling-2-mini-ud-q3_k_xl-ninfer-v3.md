# WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-v3

## Resumen

Inkling 2 Mini es un modelo de lenguaje multimodal desarrollado por Thinking Machines, publicado originalmente en Hugging Face bajo licencia Apache 2.0. Se trata de un transformer con arquitectura de bucle (looped transformer) y mezcla de expertos (MoE) de 26.400 millones de parametros totales, con 3.400 millones activos por token. El artefacto descrito aqui es una cuantizacion en formato GGUF (UD-Q3_K_XL) preparada por el usuario WaveCut para el motor de inferencia NInfer v3, que preserva los bloques ggml originales sin recuantizar las matrices.

El modelo resuelve tareas de generacion de texto, razonamiento, codigo, tool calling y procesamiento de imagenes (pipeline image-text-to-text). Su relevancia actual radica en que combina una ventana de contexto amplia mediante atencion con tabla de distancias aprendida, decodificacion especulativa con dos drafters (DSpark y DFlash2) y un esquema MoE de 128 expertos enrutados que permite un equilibrio entre calidad y coste computacional. Esta cuantizacion de 3 bits esta pensada para reducir requisitos de VRAM manteniendo una divergencia KL baja (0,0174) respecto a la version de 8 bits.

El artefacto concreto ocupa 44 GB en el repositorio e incluye la torre de vision en Q8_0, el drafter DSpark y el drafter DFlash2 (este ultimo cuantizado a Q8_G32). Requiere versiones especificas del motor NInfer (2026-11-24.1 o superior para DSpark, 2026-11-24.7 o superior para DFlash2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con mezcla de expertos (MoE) |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones (3,4B) por token |
| Longitud de contexto | No disponible de forma explicita; la atencion usa una tabla de 1.024 distancias aprendidas y ventanas de 1.024 posiciones en la mayoria de capas |
| Tipos de cuantizacion | UD-Q3_K_XL (3 bits); expertos enrutados en NVFP4, IQ3_XXS, IQ2_S, IQ3_S, IQ2_XS, Q3_K, IQ4_NL; atencion en Q8_0, Q6_K, Q5_K, Q4_K; torre de vision en Q8_0; drafter DFlash2 en Q8_G32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato NInfer v3) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer con bucles: 24 capas almacenadas que se ejecutan como 48 visitas, distribuidas en un preludio (capas 0-5), un nucleo (capas 6-17) que se repite tres veces con los mismos pesos y una coda (capas 18-23). Cada visita mantiene sus propias claves, valores e historiales de convolucion. La atencion usa 24 cabezas de consulta sobre 8 cabezas KV de 128 dimensiones, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y mecanismo de sinks; las capas 5, 11, 17 y 23 atienden sobre todas las posiciones, mientras que el resto lo hace sobre ventanas de 1.024 posiciones.

La capa MoE contiene 128 expertos enrutados, de los cuales 8 se activan por token, con puntuaciones sigmoid y sesgo de seleccion. Usa activacion SiTU sobre la concatenacion [gate; up] con anchura 1152 y no tiene experto compartido. La tabla de tokens y la cabeza de salida no estan atadas (201.024 filas, 200.058 puntuadas, soft cap de 30). El modelo incluye una torre de vision ViT con fila de clase, filas de posicion redimensionadas, cabezas con rotacion 2D, fusion 2x2 y un proyector de dos capas que admite hasta 4.096 posiciones por imagen. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento en bloques propios (etiquetas think).
- Generacion de codigo y soporte de tool calling con argumentos estrictos y salida estructurada (JSON devuelto como llamadas OpenAI).
- Procesamiento de imagenes a traves de la torre de vision (image-text-to-text), con hasta 4.096 posiciones por imagen.
- Decodificacion especulativa con dos drafters: DSpark (por defecto con una peticion en curso) y DFlash2 (opcional con `--spec dflash2`).
- Soporte de agentes y decisiones tipadas, ademas de reranking.
- Concurrencia de una a ocho peticiones con reutilizacion de prefijo de prompt.
- Capacidades multilingues: no disponible (los idiomas no estan documentados).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a la reutilizacion de prefijo de prompt y a las ventanas de atencion de 1.024 posiciones, devolviendo respuestas coherentes en un unico proceso de inferencia.
- Generacion de codigo en produccion: soporta tool calling con argumentos estrictos y salida estructurada, lo que permite integrarlo en pipelines de CI/CD para autocompletar funciones, generar tests o invocar herramientas externas de forma controlada.
- Agentes autonomos con razonamiento multi-paso: el modo de razonamiento en bloques propios y el soporte de decisiones tipadas permiten construir agentes que planifican, ejecutan herramientas y verifican resultados en varios pasos.
- Analisis de documentos con imagenes: la torre de vision integrada (hasta 4.096 posiciones por imagen) permite extraer informacion de capturas, diagramas o formularios junto con el texto asociado en un solo modelo.
- Reranking y clasificacion de candidatos: el modelo ofrece decisiones tipadas y reranking, util para ordenar resultados de busqueda o filtrar respuestas en sistemas RAG.
- Despliegue en hardware con VRAM limitada: esta cuantizacion de 3 bits (44 GB en repositorio) reduce el coste de memoria frente a la version de 8 bits, con una divergencia KL de 0,0174, lo que la hace adecuada para entornos con GPUs de gama alta pero no de datacenter.
- Servicio de inferencia concurrente: el motor NInfer permite de una a ocho peticiones simultaneas con reutilizacion de prefijo, adecuado para APIs internas de generacion de texto e imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad proporcionada es la divergencia KL media de esta cuantizacion (UD-Q3_K_XL) respecto a UD-Q8_K_XL: 0,0174, con el mismo token principal en el 96,3% de las posiciones. Para comparacion, UD-IQ3_XXS presenta una KLD de 0,0269 con 1,97 GB menos de tamano.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 44 GB; se recomienda al menos 48 GB de VRAM para cargar el modelo completo en GPU, aunque el motor permite mantener los expertos enrutados en memoria host fijada o leerlos desde el archivo.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB), RTX 6000 Ada (48 GB) o configuraciones multi-GPU. En GPUs de consumo (RTX 4090 de 24 GB) no cabe el modelo completo en VRAM, pero podria ejecutarse con expertos en memoria host.
- Cabe en consumer GPU: no de forma completa; requiere al menos 48 GB o descarga parcial a memoria host.
- Opciones de despliegue: motor NInfer v3 (rama `master` de iamwavecut/ninfer-all), con soporte de decodificacion especulativa DSpark y DFlash2. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini (este artefacto) | 26,4B | 3,4B | No disponible | Apache 2.0 | GGUF NInfer v3 |
| Inkling 2 Mini UD-IQ3_XXS | 26,4B | 3,4B | No disponible | Apache 2.0 | GGUF NInfer v3 (KLD 0,0269) |
| Inkling 2 Mini UD-Q8_K_XL | 26,4B | 3,4B | No disponible | Apache 2.0 | GGUF (referencia de calidad) |
| Inkling 2 Mini UD-IQ1_M | 26,4B | 3,4B | No disponible | Apache 2.0 | GGUF NInfer v3 |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con modelos de otros desarrolladores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad.
- Limitaciones de contexto o idioma: la ventana de contexto no se especifica de forma explicita; la atencion usa ventanas de 1.024 posiciones en la mayoria de capas, lo que puede limitar el alcance efectivo en tareas de contexto muy largo. Los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base y de los artefactos derivados (Unsloth, ggml-org, incoai).
- Caveat de produccion: el artefacto solo funciona con versiones especificas del motor NInfer (2026-11-24.1 o superior para DSpark, 2026-11-24.7 o superior para DFlash2); las compilaciones estandar de NInfer rechazan este archivo. La cuantizacion de 3 bits introduce una divergencia respecto a la version de 8 bits (KLD 0,0174) que puede afectar a tareas sensibles a la precision.
- El autor del artefacto solicita patrocinio para costear las GPUs de desarrollo, lo que puede afectar a la continuidad del mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Artefacto UD-IQ1_M: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-v3
- Artefacto UD-Q2_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-v3
- Artefacto UD-IQ4_XS: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-v3
- Artefacto APEX-I MiniPlus V2.1: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-v3
- Contacto del autor: https://selit.ski/#contact
