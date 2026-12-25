# strangelab/MiniCPM-OCR-Jev-mmproj-Q5_K_M-GGUF

## Resumen

MiniCPM-OCR-Jev-mmproj-Q5_K_M-GGUF es una cuantizacion experimental publicada por strangelab sobre el modelo base openbmb/MiniCPM-OCR-Jev de OpenBMB. El paquete combina el decodificador Q4_K_M oficial de OpenBMB con un proyector de vision Q5_K_M mas compacto, reduciendo la descarga total a 1.534.774.944 bytes frente a los 1.945.777.664 bytes del par Q4_K_M con proyector F16.

Su proposito no es transcribir texto, sino puntuar regiones OCR: el modelo recibe dos imagenes (el recorte original y la transcripcion candidata renderizada de nuevo a imagen) y una hipotesis de texto, y devuelve una puntuacion (`prob_1`) que permite priorizar que regiones deben pasar por revision humana. Es un modelo de decision de 1.881.829.184 parametros, distribuido en formato GGUF para llama.cpp, con licencia Apache 2.0 e idiomas declarados ingles y chino.

La relevancia practica del paquete es el ahorro de espacio (411 MB menos que el par Q4 de OpenBMB y 164 MB menos que su par IQ3_XS) manteniendo un comportamiento muy similar en la evaluacion declarada sobre JevOCRBench, lo que lo hace util en despliegues locales donde el presupuesto de disco y memoria es limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (decodificador multimodal MiniCPM-OCR Jev con proyector de vision separado) |
| Parametros totales | 1.881.829.184 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | 32768 tokens (valor usado en la linea de comandos de ejemplo de la model card) |
| Tipos de cuantizacion | Decodificador Q4_K_M; proyector de vision Q5_K_M |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyecto de vision en fichero mmproj separado |

## Arquitectura y entrenamiento

Se trata de un paquete cuantizado, no de un modelo entrenado por el autor. El decodificador Q4_K_M se toma sin cambios de la release GGUF oficial de OpenBMB (revision 6bd2b4b932bbab92de97cea4cc6a754db96fc848) y el proyector de vision Q5_K_M se obtiene cuantizando el proyector F16 de OpenBMB con el cuantizador de llama.cpp b13548. Ambos derivan de openbmb/MiniCPM-OCR-Jev, distribuido bajo Apache 2.0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica de este repositorio es concreta: sustituir el proyector F16 por uno Q5_K_M y reutilizar el decodificador Q4_K_M, lo que reduce el peso total sin cambiar el decodificador. La model card indica que en el conjunto de 240 registros de cribado ambos pares Q4 aceptaron 112 correctos y 21 incorrectos con las mismas 107 revisiones, aunque las decisiones individuales variaron; con un umbral ajustado el par compacto acepto cuatro registros incorrectos adicionales al generar menos revisiones humanas.

## Capacidades

- Puntuacion de regiones OCR: compara una imagen original con la transcripcion candidata renderizada a imagen y devuelve una puntuacion (`prob_1`) de calidad.
- Priorizacion para revision humana: las puntuaciones permiten ordenar regiones y decidir cuales requieren supervision.
- Entrada multimodal de dos imagenes mas texto candidato, gestionada por el servicio de puntuacion de OpenBMB.
- Procesamiento de texto, formulas y tablas: la model card menciona ejemplos de texto, formula y tabla con puntuaciones medidas de 0,00250, 0,97081 y 0,00097 respectivamente.
- Multilingue limitado a ingles y chino segun los metadatos del repositorio.
- No se declaran capacidades de tool calling, agentes, modo de razonamiento explicito ni audio.

## Casos de uso

- Control de calidad en pipelines OCR: tras un motor de reconocimiento, el modelo puntua cada region y solo las de baja confianza pasan a revision, reduciendo el coste de supervision manual sobre volumenes altos.
- Digitalizacion de documentos con formulas: los ejemplos de la model card cubren formulas con puntuaciones muy discriminantes, por lo que sirve para detectar transcripciones erroneas de expresiones matematicas.
- Validacion de tablas extraidas: las regiones tabulares se comparan contra su render para detectar desplazamientos de columnas o celdas vacias antes de publicar el dato.
- Revision en servidor local sin conexion: el paquete GGUF de 1,5 GB se despliega con llama.cpp en una maquina individual, adecuado para entornos con requisitos de privacidad o sin acceso a la nube.
- Despliegue en Apple Silicon: el backend probado por el autor es un Mac con Apple Silicon, con llama-server en el puerto 18499 y el servicio de puntuacion en el 18501; util para prototipos y demos locales.
- Filtrado previo a extraccion estructurada: ordenar regiones por probabilidad y descartar automaticamente las muy seguras antes de alimentar un sistema de RAG o una base de datos documental.
- Investigacion sobre umbrales de confianza: el modelo devuelve `prob_1` y un campo de error, lo que permite calibrar politicas de aceptacion automatica sobre documentos propios; la model card advierte de que los datos publicados no establecen un umbral universal.
- Gestion de colas de revision: mantener los elementos fallidos en la cola y asignar capacidad de revision segun la distribucion de puntuaciones observada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en JevOCRBench, 180 paginas fuente sin tocar, con 88 de 180 registros revisados:

| Metrica | Valor |
|---|---|
| Aceptaciones automaticas incorrectas | 21 |
| Aceptaciones automaticas correctas | 71 |
| Registros enviados a revision | 88 |

Comparativa de pares declarada en la model card:

| Par | Descarga (bytes) | Aceptaciones incorrectas | Aceptaciones correctas | Enviados a revision |
|---|---:|---:|---:|---:|
| OpenBMB Q4_K_M + proyector F16 | 1.945.777.664 | 23 | 69 | 88 |
| OpenBMB Q4_K_M + proyector Q5_K_M (este) | 1.534.774.944 | 21 | 71 | 88 |

Puntuaciones medidas por el autor sobre los ejemplos incluidos (texto, formula, tabla): 0,00250; 0,97081; 0,00097. En el cribado separado de 240 registros, ambos pares Q4 aceptaron 112 correctos y 21 incorrectos con 107 revisiones; el par compacto acepto cuatro incorrectos adicionales cuando el umbral ajustado redujo las revisiones humanas.

## Requisitos de hardware

- Peso en disco: 1.534.774.944 bytes (decodificador Q4_K_M mas proyector Q5_K_M), aproximadamente 1,5 GB.
- VRAM estimada: no disponible de forma oficial. La model card indica explicitamente que sus datos no establecen un requisito de memoria en ejecucion; como referencia, el par de 1,5 GB cabe holgadamente en GPU de consumo de 8 GB con contexto moderado.
- Backend probado: llama.cpp b13548 sobre Apple Silicon (`-ngl 99`, `-c 32768`, `-np 1`), junto al servicio de puntuacion de OpenBMB.
- Despliegue: llama-server con `-m MiniCPM-OCR-Jev-Q4_K_M.gguf --mmproj mmproj-MiniCPM-OCR-Jev-Q5_K_M.gguf`; el servicio de puntuacion se arranca con backend llama.cpp en el puerto 18501.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Decodificador | Proyector | Descarga | Licencia |
|---|---|---|---|---:|---:|---|
| Este repositorio (strangelab) | 1.881.829.184 | GGUF | Q4_K_M | Q5_K_M | 1,53 GB | apache-2.0 |
| OpenBMB Q4_K_M + F16 | 1.881.829.184 | GGUF | Q4_K_M | F16 | 1,95 GB | apache-2.0 |
| OpenBMB IQ3_XS | no disponible | GGUF | IQ3_XS | no disponible | aprox. 1,70 GB (este par ahorra 164 MB) | apache-2.0 |
| openbmb/MiniCPM-OCR-Jev (original) | no disponible | no disponible | sin cuantizar | F16 | no disponible | apache-2.0 |

En el cribado de 240 registros, los pares Q4 de OpenBMB y este obtuvieron el mismo numero de aceptaciones correctas (112) e incorrectas (21) con 107 revisiones, por lo que la diferencia practica es de tamano de descarga (411 MB menos frente al par F16) y no de comportamiento agregado en ese conjunto.

## Limitaciones y advertencias

- No es un modelo de transcripcion: solo puntua regiones; necesita un motor OCR previo y un servicio de puntuacion que renderice el texto candidato a imagen.
- Datos de evaluacion no verificados (`verified: false` en el model-index) y basados en 180 y 240 registros, un tamano reducido que no garantiza generalizacion.
- No existe un umbral de confianza universal: la model card pide fijar capacidad de revision y validar la politica sobre documentos propios.
- Al ajustar el umbral para reducir revisiones en el cribado de 240 registros, el par compacto acepto cuatro registros incorrectos adicionales.
- Los elementos que devuelvan error deben permanecer en la cola de revision.
- Idiomas declarados solo en y zh; el rendimiento en castellano no esta documentado.
- Licencia Apache 2.0 en el paquete y en el modelo base, que permite uso comercial con las obligaciones habituales de atribucion y aviso.
- Dependencia estricta de llama.cpp b13548 y del servicio de puntuacion de OpenBMB para el flujo documentado; no se declaran otros backends probados.
- Los requisitos de memoria en ejecucion no estan documentados por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/MiniCPM-OCR-Jev-mmproj-Q5_K_M-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-Jev
- Release GGUF oficial de OpenBMB: https://huggingface.co/openbmb/MiniCPM-OCR-Jev-gguf/tree/6bd2b4b932bbab92de97cea4cc6a754db96fc848
- Dataset de evaluacion JevOCRBench: https://huggingface.co/datasets/openbmb/JevOCRBench
- Documentacion de despliegue en llama.cpp de OpenBMB: https://github.com/OpenBMB/MiniCPM-OCR/blob/f8f866102ccfc8b8f8bd5e38549a92624e0cd0dd/docs/llamacpp_deploy_jev_en.md#2-score-service
- Release de llama.cpp b13548: https://github.com/ggml-org/llama.cpp/releases/tag/b13548
