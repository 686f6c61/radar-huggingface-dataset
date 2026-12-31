# OpenLatentLab/LATENT-Roam

## Resumen

LATENT-Roam es un paquete de cuantizaciones GGUF publicado por OpenLatentLab (LATΞNT LABS) a partir de los pesos de AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF, un modelo de 30B derivado a su vez de Muse-Glimmer-1.5-30B de Meta. El modelo se distribuye como text-generation orientado a exploracion creativa y generacion de mundos ficticios, con un caso de uso declarado muy especifico: el diseno de lanzamientos de tokens (coin launch planning) sobre cualquier cadena.

El repositorio contabiliza 27.854.794.240 parametros en los metadatos del Hub y un tamano total de 225,2 GB, que corresponde al conjunto de 17 cuantizaciones GGUF alternativas (no a un unico archivo). La edicion incluye recetas de generacion portables, un manifiesto de integridad y una configuracion de la aplicacion LATΞNT, pero los pesos conservan los bytes originales del modelo base, por lo que no hay un reentrenamiento propio.

Su relevancia practica es acotada: se publica el 31 de diciembre de 2026 con 0 descargas y 0 likes, sin datos de idiomas ni benchmarks, y bajo una licencia Apache 2.0 que hereda las condiciones del modelo base. Es util como referencia de despliegue local en cuantizaciones de 2 a 4 bits sobre equipos con poca memoria, pero la ausencia de evaluacion publicada obliga a validar su comportamiento antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante en la informacion disponible) |
| Parametros totales | 27.854.794.240 (~27,9 B, segun metadatos del Hub; el nombre comercial indica 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la receta recomienda un limite de respuesta de 4.096 tokens) |
| Tipos de cuantizacion | GGUF: IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, Q2_K, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 y variantes RCO/GSQ-RCO propietarias |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |
| Repo total | 225,2 GB (17 archivos GGUF alternativos) |
| Rango de tamano por archivo | de 7,95 GB (GSQ-RCO-7950M-IQ2_XXS_S) a 29,61 GB (Q8_0) |
| Metodo de cuantizacion | imatrix |

## Arquitectura y entrenamiento

La arquitectura es de tipo transformer, segun la etiqueta de pipeline text-generation y el conjunto de cuantizaciones GGUF, pero la informacion disponible no incluye detalles sobre el numero de capas, dimensiones de atencion, tipo de atencion, funcion de activacion ni si emplea atencion lineal o decodificacion especulativa. Tampoco se documenta si el modelo base es denso o mezcla de expertos; el recuento de parametros totales (27,85 B) coincide con la denominacion de 30B dentro del margen habitual de redondeo.

No hay datos de entrenamiento publicados en la informacion disponible: se desconoce el numero de tokens, la composicion del corpus, el uso de RLHF, DPO o cualquier otra etapa de alineacion. La cadena de procedencia documentada es Meta (creacion de Muse Glimmer 1.5 30B), AtomicChat (edicion "Uncensored" y cuantizaciones GGUF) y OpenLatentLab (receta de generacion, manifiesto de integridad y empaquetado de la edicion LATΞNT Roam). Las cuantizaciones se realizaron con imatrix, y el autor advierte que cambiar el runtime, el hardware, el contexto o la cuantizacion puede alterar los resultados, por lo que propone fijar la semilla (seed 42 en "Seed Lock") para comparaciones reproducibles. La receta recomendada usa temperatura 0,7, penalizacion de repeticion 1,08 y un limite de 4.096 tokens por respuesta.

## Capacidades

- Generacion de texto en modo conversacional (etiqueta `conversational` en el Hub).
- Exploracion creativa y worldbuilding: construccion de mundos ficticios y desarrollo de una misma idea a traves de varias disciplinas.
- Planificacion de lanzamiento de tokens ("coin launch planning"): desarrollo de casos de uso, exploracion de opciones de distribucion y definicion de ensayos en testnet.
- Consistencia con semilla fija: la "Seed Lock" permite comparar dos versiones de un prompt manteniendo la semilla constante.
- Ejecucion en local con runtime compatible con GGUF; la aplicacion LATΞNT anade "Mods" propietarios que no estan disponibles en runtimes genericos.
- El autor declara que los pesos son una edicion "Uncensored" del modelo base, es decir, con las restricciones de contenido reducidas por parte de AtomicChat.
- Tool calling / function calling: no disponible (no se documenta soporte).
- Agentes y razonamiento multi-paso: no disponible (no se documenta).
- Vision, audio u otras modalidades: no disponible; el pipeline es exclusivamente text-generation.
- Capacidades multilingues: no disponibles; el Hub no declara idiomas.

## Casos de uso

- Worldbuilding asistido en local: el modelo se usa para describir ciudades, sistemas sociales o reglas fisicas ficticias y generar historias alternativas coherentes con una misma pista; el limite de 4.096 tokens de respuesta y la temperatura 0,7 de la receta estan pensados para este tipo de generacion.
- Planificacion de lanzamiento de tokens sobre cadenas publicas: con la hoja de trabajo `COIN-LAUNCH.md`, el modelo sirve para desarrollar un caso de uso, evaluar opciones de distribucion y esbozar un ensayo en testnet; el autor advierte que la firma de monedero y el despliegue quedan en manos del usuario, y que las especificaciones de red deben aportarse como documentacion actualizada de la cadena.
- Escritura y diseno de comunidades: redaccion de materiales fundacionales, normas de comunidad y narrativa de proyecto a partir de un brief, aprovechando la orientacion creativa del modelo.
- Prototipado de prompts en cuantizacion baja: al ofrecer versiones desde 7,95 GB, es util para iterar prompts desde un portatil u ordenador con 8-10 GB de memoria libre antes de pasar a una cuantizacion superior.
- Comparacion reproducible de versiones de un prompt: la combinacion de semilla fija (42), temperatura y penalizacion de repeticion documentadas permite evaluar cambios de redaccion sin que la aleatoriedad domine la comparacion.
- Generacion de texto en entornos aislados: al ejecutarse mediante GGUF sin dependencia de API externa, encaja en entornos sin conexion o con requisitos de soberania de datos, siempre que se apliquen los propios filtros de revision de salida.
- Banco de pruebas de evaluacion interna: no hay benchmarks publicados, de modo que una organizacion puede usar el conjunto de 17 cuantizaciones para medir degradacion entre IQ2_XXS y Q8_0 con su propio conjunto de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada segun el archivo descargado: ~7,95 GB (IQ2_XXS_S), ~9,85 GB (IQ2_M), ~13,68 GB (Q3_K_M), ~16,94 GB (Q4_K_M), ~22,87 GB (Q6_K) y ~29,61 GB (Q8_0). El autor indica que hay que sumar a esas cifras la memoria para el contexto y el overhead del runtime.
- Con cuantizaciones de 2 bits (7,95-9,85 GB) entra en GPU de consumo con 8-12 GB, como RTX 3060 12 GB, RTX 4070 Ti o RTX 4080, aun con margen ajustado.
- Con Q4_K_M (16,94 GB) requiere GPU de 24 GB (RTX 3090, RTX 4090) o ejecucion parcial en CPU.
- Con Q6_K y Q8_0 (22,87 y 29,61 GB) el uso en GPU de consumo no es viable; se recomiendan A100 40/80 GB, H100 o configuraciones con offload en CPU y memoria del sistema abundante.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF; la aplicacion LATΞNT para importar el GGUF junto con la Stack (verifica el tamano en bytes y el SHA-256) y cargar recetas; los "Built-in LATΞNT Mods" solo funcionan dentro de la aplicacion.
- No se documentan latencia ni throughput para ninguna combinacion de hardware.
- El repositorio ocupa 225,2 GB: planificar espacio en disco antes de descargar, o descargar unicamente la cuantizacion seleccionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenLatentLab/LATENT-Roam (esta edicion) | ~27,9 B (metadatos) | no disponible | no | Apache 2.0 | GGUF, 17 cuantizaciones, 0 descargas |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | no disponible | no disponible | no disponible | no disponible en la informacion | GGUF (origen directo de esta edicion) |
| Meta Muse-Glimmer-1.5-30B | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion | enlace citado en la model card, no verificado |

No hay datos comparativos de rendimiento ni de arquitectura en la informacion disponible que permitan establecer una comparativa tecnica con alternativas de la misma categoria.

## Limitaciones y advertencias

- No existe ningun benchmark publicado: no hay evidencia cuantitativa de calidad en razonamiento, codigo, matematicas o conocimiento general.
- El autor advierte explicitamente de que los pesos comunitarios pueden producir texto inexacto, sensible o inesperado, y de que hay que revisar la salida antes de confiar en ella.
- El modelo base ha sido editado en su version "Uncensored"; cabe esperar una menor tendencia a rechazar peticiones, lo que aumenta el riesgo de contenido inapropiado y de alucinacion sin filtros.
- La documentacion carece de longitud de contexto declarada: el unico dato relacionado es el limite de 4.096 tokens por respuesta de la receta, lo que restringe los casos de uso con contextos largos.
- No se declaran idiomas soportados; la calidad en castellano no esta verificada y la model card esta integramente en ingles.
- La licencia del paquete es Apache 2.0, pero esta se aplica a la configuracion de LATΞNT LABS y a los archivos del repo; el autor remite a `NOTICE.md` para la atribucion de los creadores originales. Antes de uso comercial conviene verificar las condiciones heredadas del modelo base de Meta y de la edicion de AtomicChat.
- La reproducibilidad depende del entorno: cambiar runtime, hardware, contexto o cuantizacion altera los resultados, segun el propio autor.
- Los "LATΞNT Mods" propietarios y las Stacks solo funcionan en la aplicacion LATΞNT; en runtimes genericos solo se dispone del GGUF y de los parametros de la receta.
- El modelo ayuda a planificar lanzamientos de tokens, pero no ejecuta operaciones en cadena: la firma de monedero y el despliegue son responsabilidad del usuario, con el riesgo financiero y legal que ello implica.
- La fecha de creacion y actualizacion del repositorio es el 31 de diciembre de 2026 y no registra descargas ni likes: no hay senal de adopcion ni de mantenimiento.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/OpenLatentLab/LATENT-Roam
- Repositorio del modelo base (GGUF sin censura de AtomicChat): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base original citado por el autor (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Organizacion OpenLatentLab en Hugging Face: https://huggingface.co/OpenLatentLab
- Modelos abiertos de LATΞNT LABS: https://openlatent.net/app/#models
- Documentacion de LATΞNT LABS: https://openlatent.net/docs
- Receta de generacion: recipe.json (en la raiz del repositorio)
- Manifiesto de integridad: manifest.json (en la raiz del repositorio)
- Sumas de verificacion SHA-256: SHA256SUMS (en la raiz del repositorio)
- Atribucion y creditos: NOTICE.md (en la raiz del repositorio)
- Hoja de trabajo para lanzamiento de tokens: COIN-LAUNCH.md (en la raiz del repositorio)
- Licencia: LICENSE (en la raiz del repositorio)
