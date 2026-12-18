# SectileLabs/muse_glimmer_30b_nvfp4

## Resumen

Muse-Glimmer-30B NVFP4 es un paquete de inferencia publicado por SectileLabs que empaqueta el modelo base Muse-Glimmer-30B (desarrollado por meta-models) en formato GInfer con pesos cuantizados a NVFP4. No se trata de un modelo nuevo, sino de una redistribución optimizada para el motor de inferencia propietario de Sectile Labs, GInfer, y para su interfaz GChat. El paquete incluye además un drafter DFlash2 para decodificación especulativa, lo que apunta a un diseño orientado a baja latencia y alta concurrencia.

El repositorio contiene seis ficheros `.ginfer` de aproximadamente 22,4 GB cada uno, correspondientes a distintas configuraciones de tensor-parallel (TP1, TP2 y TP4) y dos variantes de drafter (Q4 y NVFP4). Los pesos objetivo están en NVFP4, lo que restringe la ejecución a GPUs Blackwell (RTX 50xx y PRO). El modelo base y el drafter se distribuyen bajo licencia Apache 2.0.

La relevancia de esta ficha es limitada para evaluaciones generales: el formato no es safetensors ni GGUF, no hay información pública sobre arquitectura, contexto, idiomas ni benchmarks, y el repositorio no registra descargas ni likes en la fecha de consulta. Su interés principal es para usuarios del ecosistema GInfer que necesiten desplegar Muse-Glimmer-30B en Blackwell con cuantización NVFP4 y decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-30B; arquitectura no detallada en la información proporcionada) |
| Parametros totales | 30B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos objetivo); drafter en Q4 o NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GInfer (`.ginfer`), no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Muse-Glimmer-30B. Lo que sí se documenta es el proceso de empaquetado: los pesos de las capas de texto provienen de RedHatAI/Muse-Glimmer-30B-NVFP4 (cuantizado por Red Hat con LLM Compressor) y se convierten al layout de GInfer sin recuantización. La torre de visión se toma en BF16 oficial del modelo base meta-models/Muse-Glimmer-30B (revisión `a4e59da5`). El drafter DFlash2 proviene de z-lab/Muse-Glimmer-30B-DFlash2 (revisión `b54ffdd1`) y Sectile Labs lo cuantiza a Q4 o NVFP4 según la variante del paquete.

La innovación técnica destacable es el uso de decodificación especulativa mediante el drafter DFlash2, empaquetado junto con los pesos objetivo en un único fichero `.ginfer`. Los paquetes están disponibles en configuraciones de tensor-parallel 1, 2 y 4 GPUs; el autor indica que los paquetes TP4 dividen los mismos pesos que los TP1 entre cuatro tarjetas, aunque no se han ejecutado en cuatro GPUs. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: capacidades inferidas del modelo base, sin detalle en la información disponible.
- Visión: el paquete incluye la torre de visión en BF16 oficial. El autor indica que, para visión con el drafter NVFP4, debe usarse TP1.
- Decodificación especulativa: soportada mediante el drafter DFlash2 incluido en cada paquete.
- Tool calling y function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de Muse-Glimmer-30B en GPUs Blackwell con cuantización NVFP4: el paquete está pensado para ejecutarse en GInfer o GChat sobre RTX 50xx o PRO, aprovechando la aceleración NVFP4 nativa de esa generación. Es adecuado cuando el usuario ya opera dentro del ecosistema GInfer y necesita el modelo en un único fichero con verificación de integridad mediante SHA-256.
- Inferencia de baja latencia con decodificación especulativa: el drafter DFlash2 incluido permite generar varios tokens por paso de verificación, reduciendo la latencia percibida en cargas interactivas como chat o autocompletado. La variante Q4 del drafter reduce el coste de memoria frente a la NVFP4.
- Servicio de alta concurrencia en un solo GPU: la variante TP1 (`muse_glimmer_30b_nvfp4_df2q4.ginfer` o `muse_glimmer_30b_nvfp4_df2.ginfer`) ocupa aproximadamente 22,4 GB, lo que permite servir el modelo en una única tarjeta Blackwell de gama alta con margen para el contexto KV.
- Escalado horizontal con tensor-parallel: las variantes TP2 y TP4 permiten repartir los pesos entre dos o cuatro GPUs idénticas, útil cuando se necesita mayor throughput o cuando la tarjeta individual no tiene VRAM suficiente para el contexto deseado. El autor advierte que TP4 no se ha probado en cuatro GPUs.
- Flujos con entrada de imagen: la torre de visión en BF16 permite procesar imágenes, siempre que se use TP1 con el drafter NVFP4 según la nota del autor.
- Integración en pipelines de chat sobre GChat: al ser GChat una interfaz construida sobre GInfer, el paquete se puede cargar directamente sin conversión adicional, lo que simplifica el despliegue en entornos donde ya se usa esa pila.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: cada paquete `.ginfer` ocupa entre 22,36 GB y 22,55 GB en disco; en VRAM se requiere al menos esa cantidad más el espacio para el contexto KV, que no está cuantificado en la información disponible.
- GPU recomendadas: exclusivamente GPUs Blackwell con soporte NVFP4 (RTX 50xx y PRO). No es ejecutable en Ampere, Ada ni Hopper.
- Cabe en consumer GPU: sí, en tarjetas Blackwell de gama alta con al menos 24 GB de VRAM (por ejemplo, RTX 5090), siempre que el contexto KV quepa en el margen restante.
- Opciones de despliegue: únicamente GInfer y GChat. No es compatible con vLLM, llama.cpp, Ollama, TGI ni otros runtimes, porque el formato `.ginfer` no es safetensors ni GGUF.
- Latencia y throughput estimados: no disponible.
- Configuraciones multi-GPU: TP2 y TP4 requieren tarjetas idénticas y que el tamaño de tensor-parallel coincida con el número de GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| SectileLabs/muse_glimmer_30b_nvfp4 | 30B | no disponible | GInfer (NVFP4) | Apache 2.0 | GInfer / GChat |
| meta-models/Muse-Glimmer-30B | 30B | no disponible | safetensors (BF16) | Apache 2.0 | Múltiples runtimes |
| RedHatAI/Muse-Glimmer-30B-NVFP4 | 30B | no disponible | safetensors (NVFP4) | Apache 2.0 (revisión actual) | vLLM y compatibles NVFP4 |
| z-lab/Muse-Glimmer-30B-DFlash2 | no disponible (drafter) | no disponible | no disponible | Apache 2.0 | Depende del runtime |

La diferencia principal frente a las alternativas es el formato propietario GInfer, que limita el despliegue a un único motor, a cambio de incluir el drafter DFlash2 en el mismo fichero y verificación SHA-256 por paquete.

## Limitaciones y advertencias

- Formato propietario: los ficheros `.ginfer` solo se cargan en GInfer y GChat. No se pueden usar con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Restricción de hardware: NVFP4 exige GPU Blackwell (RTX 50xx / PRO). No hay soporte para generaciones anteriores.
- TP4 sin validar: el autor indica que los paquetes TP4 no se han ejecutado en cuatro GPUs; el catálogo TP4 solo lista herramientas.
- Visión limitada: para visión con el drafter NVFP4 debe usarse TP1, según la nota del autor.
- Licencia de los pesos cuantizados: la revisión de RedHatAI/Muse-Glimmer-30B-NVFP4 utilizada (`d5109a1d`) no declaraba licencia; Sectile Labs distribuye esos pesos bajo Apache 2.0 amparándose en que la revisión actual (`e83ead54`) y el modelo base son Apache 2.0. Conviene revisar esta cadena de licencias antes de un uso comercial.
- Sesgos y alucinaciones: no hay información disponible sobre sesgos conocidos ni tasas de alucinación del modelo base.
- Idiomas: no se especifican los idiomas soportados.
- Contexto: no se especifica la longitud de contexto, lo que impide planificar cargas de contexto largo.
- Repositorio sin tracción: 0 descargas y 0 likes en la fecha de consulta; no hay evidencia pública de uso en producción.
- Fecha de creación futura: el repositorio figura creado el 2026-10-20, dato a tener en cuenta al evaluar la madurez del paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SectileLabs/muse_glimmer_30b_nvfp4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Drafter DFlash2: https://huggingface.co/z-lab/Muse-Glimmer-30B-DFlash2
- Pesos NVFP4 de Red Hat: https://huggingface.co/RedHatAI/Muse-Glimmer-30B-NVFP4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
