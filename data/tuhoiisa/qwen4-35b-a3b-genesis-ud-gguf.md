# tuhoiisa/Qwen4-35B-A3B-Genesis-UD-GGUF

## Resumen
Qwen4-35B-A3B-Genesis-UD-GGUF es una suite de cuantizacion GGUF de precision mixta (formato Unsloth Dynamic v3.1, prefijo `UD-*`) del modelo LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF, una variante afinada del Qwen4-35B-A3B de Qwen. La publica el usuario tuhoiisa en Hugging Face y su proposito es ofrecer versiones comprimidas del modelo base para ejecucion local con llama.cpp, LM Studio, Ollama y Strata, manteniendo la mayor calidad posible por bit.

Se trata de un modelo MoE con 35B parametros y 3B activos segun la nomenclatura del modelo base, con pipeline declarado `image-text-to-text` (multimodal) y metadatos del Hub que registran 56.376.690.560 parametros totales entre todos los archivos del repositorio. El repositorio incluye cuantizaciones desde 3 bits hasta 6 bits, con tamano total de 226,4 GB, y un proyector multimodal aparte en BF16.

Su relevancia practica es que permite desplegar un modelo MoE multimodal de gran tamano en hardware consumer o en una sola GPU profesional, usando pesos GGUF compatibles con el ecosistema llama.cpp y con endpoints compatibles, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, segun nombre `Qwen4-35B-A3B` y tag `qwen4_moe`; arquitectura interna detallada no disponible |
| Parametros totales | 35B (segun nombre del modelo base); 56.376.690.560 segun metadatos de pesos del Hub |
| Parametros activos | 3B (segun nomenclatura `A3B`) |
| Longitud de contexto | no disponible en la model card (el ejemplo de llama.cpp usa `--ctx-size 32768`) |
| Tipos de cuantizacion | UD-IQ3_XXS, UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL (Unsloth Dynamic v3.1, mix de precisiones con imatrix); proyector vision en BF16 |
| Idiomas soportados | Ingles (`en`) y multilingue (sin lista de idiomas detallada) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, LM Studio, Ollama, Strata v0.2.35+) |

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B, un transformer con arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce de forma marcada el coste de inferencia frente a un modelo denso de tamano comparable. La variante Genesis procede de LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF, sobre la que tuhoiisa genera las cuantizaciones.

Las cuantizaciones se construyen desde el GGUF BF16 original aplicando exactamente 912 reglas por tensor de Unsloth Dynamic v3.1 (912/912) junto con la importance matrix (`imatrix`) de unsloth/Qwen4-35B-A3B-GGUF. El proceso asigna precisiones distintas a tensores de distinta sensibilidad, de modo que capas criticas conservan mas bits y otras se comprimen mas. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF, DPO u otro ajuste por preferencias.

## Capacidades
- Generacion de texto conversacional multiturno (pipeline declarado `conversational`).
- Multimodalidad imagen-texto: el repositorio incluye el proyector vision `mmproj-Qwen4-35B-A3B-Genesis-BF16.gguf` (861 MiB) para entrada de imagenes junto con texto.
- Razonamiento y modo de pensamiento: los tags `reasoning` indican soporte de razonamiento; la model card no ofrece detalles sobre etiquetas think ni sobre modo thinking explicito.
- Generacion de codigo (tag `coding`).
- Uso agentico y multi-paso (tag `agentic`).
- Soporte multilingue (tag `multilingual`, con `en` como idioma principal documentado).
- Compatibilidad con endpoints compatibles y servidores GGUF via llama-server con `--jinja`.

## Casos de uso
- Asistente de documentacion tecnica con imagenes de diagramas: cargando el proyector vision y una cuantizacion Q4_K_XL se pueden hacer preguntas sobre capturas de arquitectura, planos o diagramas de flujo junto con el texto asociado.
- Agente de programacion en local: la combinacion de codigo y uso agentico permite ejecutar tareas de edicion, refactor y generacion de tests integradas en el flujo de desarrollo mediante llama-server con endpoints compatibles.
- Chat de atencion al cliente multilingue: el soporte multilingue y conversacional permite gestionar sesiones multiturno en varios idiomas con la cuantizacion IQ4_XS o Q4_K_XL segun el presupuesto de memoria.
- Analisis de capturas de pantalla en soporte tecnico: con la variante multimodal se pueden interpretar capturas de error o configuraciones para diagnosticar incidencias.
- Inferencia en estacion de trabajo de un solo GPU: con UD-IQ3_XXS (26,76 GiB) o UD-IQ4_XS (29,84 GiB) se puede mantener un MoE de 35B activando solo 3B por token, reduciendo el coste de generacion frente a un denso equivalente.
- Prototipado de agentes de vision y lenguaje sin salida a la nube: la licencia Apache 2.0 y el formato GGUF permiten desplegar en entornos on-premise con Ollama o llama.cpp.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de seis niveles permite medir el compromiso calidad/memoria en tareas concretas del usuario antes de elegir una version de produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada por cuantizacion (tamano del archivo, anadir margen para contexto KV):
  - UD-IQ3_XXS: 26,76 GiB (28,7 GB).
  - UD-IQ4_XS: 29,84 GiB (32,0 GB).
  - UD-IQ4_NL: 30,83 GiB (33,1 GB).
  - UD-Q4_K_XL: 33,75 GiB (36,2 GB).
  - UD-Q5_K_XL: 40,23 GiB (43,2 GB).
  - UD-Q6_K_XL: 48,63 GiB (52,2 GB), repartida en tres shards.
  - Proyector vision BF16: 861 MiB adicionales.
- GPU recomendadas: no hay recomendaciones explicitas en la informacion; por tamano, las cuantizaciones IQ3_XXS e IQ4_XS caben en GPUs de 32 GB (por ejemplo A100 40 GB o RTX 5090 de 32 GB) con margen para contexto, mientras que Q4_K_XL y superiores requieren 48 GB o mas (A100 80 GB, H100, H200) o descarga parcial a RAM.
- Cabe en GPU consumer: si, en GPUs de 24-32 GB baja cuantizacion (IQ3_XXS, IQ4_XS) con contexto moderado, compensando los expertos no residentes con RAM del sistema; requiere verificacion propia por el margen de contexto KV y el proyector vision.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja`, `--ctx-size`, `--mmproj`), LM Studio, Ollama y Strata v0.2.35+; tambien endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion. Al ser MoE con 3B activos se espera un coste por token inferior al de un denso de 35B, pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Genesis-UD-GGUF (este) | 35B totales / 3B activos | no disponible | Si (proyector BF16) | Apache 2.0 | GGUF (6 cuantizaciones) | Cuantizacion UD v3.1 con imatrix |
| LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF | 35B totales / 3B activos | no disponible | Si | Apache 2.0 | GGUF BF16 | Modelo base del que se parte |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible en la informacion | no disponible | Arquitectura base original |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | no disponible | no disponible en la informacion | GGUF | Origen de la imatrix y del perfil de cuantizacion |

## Limitaciones y advertencias
- Las cuantizaciones de 3 y 4 bits introducen perdida de calidad respecto al BF16; en tareas de razonamiento o codigo conviene validar IQ3_XXS e IQ4_XS antes de usarlas en produccion.
- Los metadatos del Hub registran 56.376.690.560 parametros, cifra superior a la nomenclatura `35B`; debe tratarse como dato de repo agregado y no como parametros totales del modelo.
- No hay informacion sobre sesgos, idiomas soportados distintos del ingles ni evaluaciones de alucinacion.
- La longitud de contexto real no esta documentada; el ejemplo de llama.cpp usa 32768 tokens, pero no confirma el limite del modelo.
- Para multimodalidad es necesario cargar el proyector `mmproj` ademas de los pesos; omitirlo desactiva la vision.
- La licencia Apache 2.0 se hereda del modelo base; la model card indica que se incluye LICENSE, pero conviene verificar las condiciones del proyecto Qwen4 subyacente para uso comercial.
- La cuantizacion UD-Q6_K_XL esta dividida en tres shards y debe apuntarse llama-server al shard `00001`.
- Repositorio de 226,4 GB: el espacio en disco es un requisito practico si se quieren probar varias cuantizaciones.

## Enlaces
- Hugging Face: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Genesis-UD-GGUF
- Modelo base: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF
- Arquitectura base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfiles Unsloth Dynamic e imatrix: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
