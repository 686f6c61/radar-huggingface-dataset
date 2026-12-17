# Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix

## Resumen

Muse-Glimmer-30B-Tenstorrent-Tensix es una cuantizacion del modelo multimodal meta-models/Muse-Glimmer-30B, publicada por Xylolabs y orientada especificamente a aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El repositorio no contiene pesos en formato convencional para GPU, sino dos variantes empaquetadas en block floating point (BFP4 y BFP8) pensadas para ejecutarse sobre la pila de software tt-metal/ttnn de Tenstorrent.

El modelo base es un modelo de 30.000 millones de parametros con capacidad image-text-to-text (entrada de imagen y texto, salida de texto). La cuantizacion aplica bfloat4_b y bfloat8_b a las capas de atencion y MLP, manteniendo el resto en bf16, con el objetivo de reducir la huella de memoria y encajar el modelo en NPUs Tensix manteniendo una fidelidad numerica controlada frente al BF16 original.

Su relevancia es acotada pero clara: es una de las pocas conversiones publicadas de un modelo multimodal de 30B para hardware Tenstorrent, un ecosistema alternativo a NVIDIA/AMD que necesita pesos pre-cuantizados y empaquetados en el layout de tiles que espera tt-metal. El repo ocupa 50,1 GB, tiene licencia Apache 2.0 y registra 100 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; transformador con vision, detalles no publicados) |
| Parametros totales | 30B (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 (con USAGE_POLICY.md del modelo base) |
| Formato de pesos | safetensors empaquetados en tiles Tensix (bfp4-packed/, bfp8-packed/); conversion a rejilla BF16 safetensors para Transformers mediante tensix_bfp.packed unpack |

## Arquitectura y entrenamiento

El modelo base es meta-models/Muse-Glimmer-30B, un modelo multimodal de 30.000 millones de parametros con pipeline image-text-to-text. La model card no detalla la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion ni modulo de vision), por lo que esos datos quedan como no disponibles.

Lo especifico de este repositorio es la cuantizacion. Xylolabs aplica block floating point (BFP) en dos niveles: BFP4 con formato bfloat4_b en atencion y MLP y el resto en bf16 (23,409 GB empaquetados, KL medio frente a BF16 de 0,03407), y BFP8 con bfloat8_b en atencion y MLP y el resto en bf16 (35,991 GB empaquetados, KL medio de 0,00089). La metrica KL se calcula sobre 15.880 posiciones de texto en ingles y coreano (test de WikiText-2 y Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat del modelo. Los pesos se empaquetan en el layout de tiles que consume tt-metal v0.81.1 sobre Wormhole y Blackhole. El modelo se carga con transformers 5.x (5.22.1 o superior) mediante AutoModelForImageTextToText o MuseGlimmerForConditionalGeneration, no con AutoModelForCausalLM, y sin codigo remoto.

## Capacidades

- Generacion de texto condicionada por imagen y texto (pipeline image-text-to-text).
- Comprension multimodal: descripcion de imagenes, respuesta a preguntas visuales y dialogos con soporte de plantilla de chat.
- Razonamiento y generacion de texto en ingles y coreano segun la evaluacion de fidelidad publicada (otros idiomas no verificados).
- Ejecucion sobre NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal/ttnn y tt-forge.
- Inferencia distribuida con paralelismo de tensor y de datos (el demo de referencia usa configuracion dp1-tp4-b1-greedy).
- Soporte de cuantizacion dual BFP4/BFP8 con desempaquetado a BF16 para transformers.
- No se documenta soporte de tool calling, function calling, modo thinking ni audio.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: desplegar un modelo de 30B con entrada de imagen y texto sobre nodos Wormhole o Blackhole, usando la variante BFP4 (23,4 GB) cuando la memoria del NPU sea limitada o BFP8 (36 GB) cuando se priorice fidelidad numerica.
- Evaluacion de fidelidad de cuantizacion: comparar la divergencia KL de BFP4 y BFP8 frente al BF16 del modelo base en tareas de texto en ingles y coreano para decidir el formato de despliegue.
- Procesamiento de documentos con imagen en entornos on-premise: clasificacion, extraccion y resumen de documentos escaneados o capturas, ejecutando el modelo localmente sobre aceleradores Tensix sin GPU NVIDIA.
- Investigacion en compiladores y kernels: usar los pesos empaquetados como banco de pruebas para desarrollar y validar kernels ttnn/tt-metal de atencion y MLP en bfloat4_b y bfloat8_b.
- Sistemas de accesibilidad y descripcion de imagenes en coreano o ingles: generar descripciones y respuestas conversacionales sobre imagenes con la plantilla de chat del modelo.
- Integracion en pipelines de transformers 5.x: cargar el modelo con AutoModelForImageTextToText para prototipado en Python y, tras desempaquetar a rejilla BF16 con tensix_bfp.packed unpack, ejecutar pruebas de referencia fuera del NPU.
- Despliegue con paralelismo de tensor en clusters Tensix: servir el modelo en configuracion tp4 (cuatro dispositivos) para reducir latencia por token en cargas de inferencia interactivas.

## Benchmarks y rendimiento

La unica metrica publicada es la divergencia KL media frente al modelo en BF16, calculada sobre 15.880 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat:

| Variante | Formatos | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | bfloat4_b en atencion y MLP; resto bf16 | 23,409 | 0,03407 |
| Xylolabs BFP8 | bfloat8_b en atencion y MLP; resto bf16 | 35,991 | 0,00089 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a BENCHMARKS.md del repositorio para el detalle de archivos y comparativas, no incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria del acelerador: 23,4 GB para la variante BFP4 empaquetada y 36,0 GB para BFP8; el repo completo ocupa 50,1 GB en disco.
- Hardware objetivo: NPUs Tenstorrent Tensix, generaciones Wormhole y Blackhole. No esta pensado para GPU NVIDIA/AMD en su formato empaquetado.
- GPU de consumo: no aplica en formato nativo; tras desempaquetar a BF16 safetensors, un modelo de 30B en bf16 requiere del orden de 60 GB de memoria, lo que excede cualquier GPU de consumo actual.
- Pila de software: tt-metal v0.81.1 (segun su INSTALLING.md), ttnn, tt-forge y transformers 5.22.1 o superior para el camino de Transformers.
- Despliegue: demo de referencia en tt-metal con pytest models/demos/muse_glimmer_30b/demo/text_demo.py y configuracion dp1-tp4-b1-greedy; variable MESH_DEVICE obligatoria para el entorno Tensix; TT_CACHE_PATH para la cache de compilacion.
- vLLM, llama.cpp, Ollama y TGI: no disponibles para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Formato | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Tenstorrent-Tensix (BFP4/BFP8) | 30B | no disponible | Tenstorrent Wormhole/Blackhole | safetensors empaquetados en tiles | Apache 2.0 |
| meta-models/Muse-Glimmer-30B (base) | 30B | no disponible | GPU generica | BF16 safetensors | Apache 2.0 |
| Otras conversiones para Tensix de modelos 30B | no disponible | no disponible | Tenstorrent | no disponible | no disponible |

La comparativa se limita al modelo base, del que este repositorio es una cuantizacion: misma arquitectura y licencia, con reduccion de tamano de 50,1 GB de repo a 23,4 GB (BFP4) o 36,0 GB (BFP8) empaquetados y una divergencia KL medida de 0,03407 y 0,00089 respectivamente. No se dispone de datos de otros modelos comparables en la misma categoria de hardware en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,03407 frente a BF16, notablemente superior a la de BFP8 (0,00089); para tareas sensibles a la precision conviene usar BFP8 o validar con el modelo base.
- Los pesos estan empaquetados en el layout de tiles de Tensix: no se pueden cargar directamente en transformers sin desempaquetar a rejilla BF16 con tensix_bfp.packed unpack.
- Requiere tt-metal v0.81.1 y transformers 5.22.1 o superior; versiones anteriores no son compatibles con el modelo ni con el pipeline image-text-to-text.
- La evaluacion de fidelidad solo cubre ingles y coreano; el rendimiento en otros idiomas no esta verificado.
- No hay datos publicados de contexto maximo, arquitectura interna ni benchmarks de tareas, lo que dificulta estimar calidad en produccion.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan analisis especificos en la informacion disponible.
- Licencia Apache 2.0, pero sujeta al USAGE_POLICY.md del modelo base; revisar sus restricciones antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El numero de descargas (100) y de likes (0) indica una adopcion muy limitada, con poca validacion comunitaria del funcionamiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Repositorio de la herramienta de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia y politica de uso: LICENSE y USAGE_POLICY.md dentro del repositorio de Hugging Face
- Cambios respecto al modelo base: NOTICE dentro del repositorio de Hugging Face
