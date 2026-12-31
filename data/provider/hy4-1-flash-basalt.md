# Provider/Hy4.1-flash-Basalt

## Resumen

Hy4.1-flash-Basalt es un empaquetado de un solo archivo del modelo `tencent/Hy4.1-flash` de Tencent, distribuido por el autor "Provider" en formato Basalt. El modelo subyacente es un MoE disperso de 220.000 millones de parametros totales y unos 12.000 millones activos por token, con arquitectura Hyper-Connections, atencion MLA, una tabla de memoria Engram de 64.000 millones de parametros, contexto nativo de 1M tokens y vision nativa.

El paquete combina cuantizacion NVFP4 para los expertos enrutados con un borrador especulativo DFly2.1 incluido, disenado para el motor Basalt a partir de la version 0.12.0. El objetivo es ejecutar un modelo de 220B en GPUs Blackwell, desde una RTX 5070 Ti de 16 GB (con expertos en RAM del sistema y NVMe) hasta una RTX PRO 6000 de 96 GB donde todo el modelo activo cabe en VRAM.

Su relevancia actual radica en que demuestra decodificacion de 115-169 tok/s en una sola GPU Blackwell de 96 GB y 32,4 tok/s en una GPU de consumo de 16 GB, gracias a la combinacion de expertos NVFP4, el borrador especulativo DFly2.1 y el streaming por filas de la tabla Engram desde NVMe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso con Hyper-Connections y atencion MLA; tabla de memoria Engram; vision nativa |
| Parametros totales | 220.000 millones (aprox.) |
| Parametros activos | ~12.000 millones por token |
| Longitud de contexto | 1M tokens nativos (hasta 8K verificado en benchmarks; 5,2K en prueba needle-in-a-haystack) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (capas densas, MLA, embeddings), F8_E4M3_RAW (tabla Engram), BF16 (proyector de vision y borrador DFly2.1 en disco; Q8_0/Q4_0 en carga) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (etiqueta `other`, enlace a LICENSE en el repo) |
| Formato de pesos | Basalt (archivo unico `Hy4.1-flash-NVFP4.basalt`, 147,86 GiB); repos hermanos en GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE disperso que activa una porcion pequena de los 512 expertos enrutados por capa (capas 1-41), con dimension latente 1536x1536. Incorpora Hyper-Connections para el flujo de informacion entre capas y atencion MLA (Multi-head Latent Attention). La tabla Engram de 64.000 millones de parametros actua como memoria de n-gramas con acceso O(1), no como un producto matricial, y se transmite por filas desde NVMe o se fija en RAM.

El paquete se genero directamente desde los pesos BF16 de `tencent/Hy4.1-flash` con un unico redondeo determinista a NVFP4 y Q8_0. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion principal del empaquetado es el borrador especulativo DFly2.1 (5 capas, que apunta a las capas 25-41 del modelo), que redacta hasta 7 tokens por paso con una ventana de verificacion de 8 tokens y se comprime a Q8_0/Q4_0 en carga, ocupando 0,56 GiB de VRAM.

## Capacidades

- Generacion de texto y razonamiento en dominios de matematicas combinatorias y codigo algoritmico.
- Generacion de codigo en Python (el paquete incluye benchmarks con implementaciones de LRU Cache verificadas y con pruebas unitarias).
- Soporte de llamada a herramientas (tool calling) paralela en un solo turno, con dos herramientas OpenAI simultaneas.
- Capacidades de agente y razonamiento multi-paso.
- Vision nativa mediante el proyector `mmproj` en BF16 (0,97 GiB), que se carga con la opcion `--vision`.
- Contexto largo nativo de 1M tokens; recall exacto verificado en pruebas needle-in-a-haystack de 5,2K tokens.
- Decodificacion especulativa integrada mediante DFly2.1, con hasta 8 tokens verificados por paso.
- Generacion de JSON estructurado y prosa creativa sostenida.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en produccion: el modelo genera codigo algoritmico (por ejemplo, LRU Cache en O(1)) con pruebas unitarias y tasa de acierto verificada en 34,6-169,1 tok/s segun plataforma, integrable en pipelines de revision o CI/CD.
- Automatizacion de agentes con tool calling: soporta llamadas paralelas a dos herramientas en un turno con 89,4 tok/s de decodificacion, adecuado para flujos multi-paso donde el agente invoca varias APIs antes de responder.
- Analisis de documentos largos: con 1M tokens de contexto nativo y recall exacto verificado a 5,2K tokens (755 tok/s de procesamiento de prompt), permite resumir o consultar archivos extensos sin troceado.
- Atencion al cliente multi-turno: la ventana de 1M tokens y la prosa sostenida permiten mantener historiales largos sin recorte, con 115-169 tok/s en GPU Blackwell profesional.
- Extraccion y generacion de JSON estructurado: el benchmark de JSON estructurado con 600 tokens generados a 34,2 tok/s demuestra fiabilidad para pipelines de extraccion de datos.
- Razonamiento matematico y combinatorio: resuelve problemas como combinatoria de 4 digitos estrictamente crecientes con ejecucion verificada, util para tutoria automatizada o validacion de ejercicios.
- Asistente multimodal con vision: con `--vision` activado y el proyector `mmproj` de 0,97 GiB, el modelo puede analizar imagenes junto con texto.
- Despliegue en hardware de consumo: con una RTX 5070 Ti de 16 GB y 70 GiB de RAM de host mas NVMe para expertos en frio, obtiene 32,4 tok/s ponderados, viable para prototipado y uso personal.

## Benchmarks y rendimiento

| Plataforma | Prueba | Tokens generados | Velocidad de decodificacion | TTFT | Notas |
|---|---|---|---|---|---|
| 1x RTX PRO 6000 96 GB (DFly2.1) | Python Coding (temp 0,0) | 768 | 169,1 tok/s | 0,2 s | 68% aceptacion, longitud media 3,6, cache 100% hit / 0% PCIe |
| 1x RTX PRO 6000 96 GB (DFly2.1) | Matematicas combinatorias (temp 0,0) | 350 | 154,6 tok/s | 0,1 s | 59% aceptacion, longitud media 3,1 |
| 1x RTX PRO 6000 96 GB (DFly2.1) | Roleplay creativo (temp 0,7) | 768 | 115,6 tok/s | 0,1 s | 52% aceptacion, longitud media 2,1 |
| 1x RTX PRO 6000 96 GB (sin DFly2.1) | Matematicas combinatorias (4 digitos crecientes) | 451 | 80,3 tok/s | 0,4 s | PASS, cache 100% hit |
| 1x RTX PRO 6000 96 GB (sin DFly2.1) | Codigo algoritmico (LRU Cache O(1)) | 1.428 | 83,3 tok/s | 0,2 s | PASS, ejecutado y probado |
| 1x RTX PRO 6000 96 GB (sin DFly2.1) | Tool calling paralelo (2 herramientas) | 176 | 89,4 tok/s | 0,6 s | PASS |
| 1x RTX PRO 6000 96 GB (sin DFly2.1) | Needle-in-a-haystack 5,2K tokens | 288 | 25,7 tok/s | 7,4 s | PASS, prompt a 755 tok/s |
| 1x RTX 5070 Ti 16 GB (DFly2.1) | Python Coding (temp 0,0) | 512 | 34,6 tok/s | 1,25 s | 9,8 GiB VRAM + 70,2 GiB RAM |
| 1x RTX 5070 Ti 16 GB (DFly2.1) | Matematicas combinatorias (temp 0,0) | 350 | 34,7 tok/s | 0,99 s | — |
| 1x RTX 5070 Ti 16 GB (DFly2.1) | JSON estructurado (temp 0,0) | 600 | 34,2 tok/s | 1,14 s | — |
| 1x RTX 5070 Ti 16 GB (DFly2.1) | Prosa creativa (temp 0,7) | 400 | 26,6 tok/s | 0,86 s | — |

## Requisitos de hardware

- Huella minima: aproximadamente 7 GiB de VRAM para capas densas mas unos 80 GiB de RAM del sistema para expertos enrutados, mas almacenamiento NVMe para la tabla Engram de 59,01 GiB. Se requiere hardware FP4 Blackwell para velocidad NVFP4 nativa.
- RTX 5070 Ti 16 GB: ejecuta el modelo con 9,8 GiB de VRAM y 70,2 GiB de RAM de host, con 9,9 GiB de expertos en frio en NVMe; rendimiento ponderado de 32,4 tok/s.
- RTX PRO 6000 Blackwell 96 GB: caben capas densas (6,6 GiB), DFly2.1 (0,56 GiB) y los 512/512 expertos NVFP4 (77,84 GiB); 100% hit de cache y 0% de PCIe; 115-169 tok/s.
- Cabe en GPU de consumo de 16 GB con Blackwell (RTX 5070 Ti); no se indica compatibilidad con GPUs sin FP4 (por ejemplo, RTX 4090), donde NVFP4 no tendria aceleracion nativa.
- Opciones de despliegue: motor Basalt v0.12.0 o superior (flag `--ple-io direct` para streaming NVMe o `--ple-io ram` para fijar Engram en RAM; `--vision` para multimodal). Repos hermanos en GGUF (`Provider/Hy4.1-flash-GGUF` y variantes) para alternativas de motor.
- La tasa de procesamiento de prompt alcanza 755 tok/s en el caso needle-in-a-haystack de 5,2K tokens.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para comparar con modelos de parametros, contexto o rendimiento equivalentes; la comparativa se limita a los repos hermanos del mismo modelo base:

| Modelo | Cuantizacion | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-Basalt (este) | NVFP4 + Q8_0 + F8_E4M3_RAW | Basalt | 1M | tencent-hy-license | Hugging Face, 24.877 descargas |
| Hy4.1-flash-GGUF | MXFP4_MOE + mmproj | GGUF | 1M | tencent-hy-license | Hugging Face |
| Hy4.1-flash-Uncensored-Basalt | NVFP4 + DFly2.1; Q6_K-Q5_K + DFly2.1 | Basalt | 1M | tencent-hy-license | Hugging Face |
| Hy4.1-flash-Uncensored-GGUF | MXFP4_MOE + mmproj | GGUF | 1M | tencent-hy-license | Hugging Face |
| tencent/Hy4.1-flash (base) | BF16 | safetensors (base) | 1M | tencent-hy-license | Hugging Face |

## Limitaciones y advertencias

- Requiere GPU Blackwell con soporte FP4 para el rendimiento nativo NVFP4; en hardware sin soporte FP4 el rendimiento caera drasticamente.
- La tabla Engram de 59,01 GiB exige almacenamiento NVMe rapido (o unos 59 GiB adicionales de RAM si se fija con `--ple-io ram`), lo que eleva los requisitos totales de memoria.
- La licencia `tencent-hy-license` es del tipo "other"; deben revisarse las restricciones de uso comercial y redistribucion en el archivo LICENSE antes de desplegar en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks publicados son de rendimiento y pruebas concretas, no evaluaciones de fiabilidad general.
- Idiomas soportados no disponibles; no hay garantia documentada de calidad multilingue.
- El borrador DFly2.1 degrada su aceptacion en temperatura alta (52% en roleplay frente a 68% en codigo determinista), por lo que las velocidades maximas se obtienen con temperatura 0.
- El empaquetado es de un tercero (Provider), no del autor original Tencent; las validaciones de seguridad y calidad del modelo base pueden verse afectadas por el proceso de cuantizacion.
- Existe un repositorio hermano "uncensored/abliterated" cuyas modificaciones eliminan filtros de seguridad del modelo base, con los riesgos asociados de generacion de contenido no deseado.
- No hay resultados de benchmarks academicos publicados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Provider/Hy4.1-flash-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Repo hermano en Basalt sin censura: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-Basalt
- Repo hermano GGUF: https://huggingface.co/Provider/Hy4.1-flash-GGUF
- Repo hermano GGUF sin censura: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-GGUF
- Motor Basalt (release v0.12.0): https://github.com/jesdga95/basalt/releases/tag/v0.12.0
