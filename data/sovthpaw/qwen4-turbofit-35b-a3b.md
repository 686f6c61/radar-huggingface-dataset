# sovthpaw/Qwen4-TurboFit-35B-A3B

## Resumen

TurboFit Qwen4-35B-A3B es un paquete de inferencia local publicado por el usuario sovthpaw en Hugging Face, construido sobre el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion empaquetada que incluye los pesos cuantizados en GGUF, un motor de inferencia propio (denominado coli, con un binario C vinculado a CUDA y una variante CPU-only), adaptadores LoRA y un instalador de un solo comando. El objetivo declarado es que el usuario descargue un unico repositorio y pueda ejecutar el modelo sin tener que ensamblar pesos, motores ni configuracion por su cuenta.

El modelo base es un transformer hibrido con arquitectura MoE (mezcla de expertos) segun la informacion de la model card: 40 capas, de las cuales 30 son Gated DeltaNet y 10 son atencion completa. El nombre comercial sugiere 35B de parametros totales con 3B activos, aunque la model card no desglosa esa cifra de forma explicita. La longitud de contexto soportada por el motor incluido alcanza los 65.536 tokens (bandera `--ctx 65536`), con un suelo declarado de 64K en el instalador.

La relevancia de esta publicacion es practica: propone un flujo de despliegue llave en mano para hardware modesto, con un rango que va desde tarjetas de ~3 GiB o ~5 GiB de RAM utilizable hasta equipos con 16 GB o mas de VRAM. Sin embargo, la ficha debe leerse con cautela: el autor reconoce limitaciones importantes en el motor empaquetado (falta de soporte de adaptadores) y el repositorio presenta senales de empaquetado poco convencionales, como un recuento de parametros en safetensors de solo 6.881.280 frente a los 75 GB de tamano del repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 40 capas (30 Gated DeltaNet + 10 atencion completa) |
| Parametros totales | 35B segun denominacion del modelo; no disponible desglose oficial en la model card |
| Parametros activos | 3B segun denominacion del modelo (A3B); no confirmado en la model card |
| Longitud de contexto | 65.536 tokens en el motor incluido (`--ctx 65536`); suelo de 64K en el instalador |
| Tipos de cuantizacion | IQ2_XXS (23,4 GB, 2 shards), IQ3_XXS (27,9 GB, 1 shard), UD-Q4_K_M (35,2 GB, 2 shards) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); adaptador LoRA en GGUF y sidecar en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina capas Gated DeltaNet (un tipo de atencion lineal con estado recurrente) con capas de atencion completa. Segun la model card, el motor verifica y afirma por test que la configuracion consta de 40 capas: 30 Gated DeltaNet y 10 de atencion completa. La contabilidad de KV cache refleja ese hibrido: solo 10 capas se contabilizan como atencion con cache clasica, mientras que las 30 restantes mantienen un estado recurrente de tamano fijo. La componente MoE se evidencia en el almacenamiento de expertos fusionados como `mlp.experts.gate_up_proj` y `mlp.experts.down_proj` en el checkpoint liberado.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card del paquete TurboFit no documenta el proceso de entrenamiento original de Qwen4-35B-A3B, solo el proceso de conversion y empaquetado. Como innovacion tecnica destacable del paquete, el motor incluido aprovecha la cabeza MTP (multi-token prediction) presente en el GGUF, con una medicion de 3,00 tokens por forward al 100% de aceptacion en la prueba realizada por el autor. Tambien se menciona un adaptador opcional de profundidad recurrente (loop-adapter) que solo funciona en la via vLLM/strata, no en la via GGUF.

## Capacidades

- Generacion de texto y razonamiento: el motor devuelve contenido en un canal de razonamiento (`reasoning_content`) separado del texto final, segun las pruebas citadas en la model card.
- Razonamiento multi-paso: la presencia de un canal de razonamiento dedicado y de una cabeza MTP sugiere soporte para cadenas de pensamiento, aunque no se documenta formalmente.
- Codigo y matematicas: no disponible; la model card no detalla capacidades especificas por dominio.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible; no se documenta ningun framework de agentes.
- Capacidades multilingues: no disponible; el campo de idiomas no esta relleno.
- Modo thinking: si, el motor expone `reasoning_content` como canal separado.
- Vision o audio: no disponible; no se mencionan modalidades adicionales.
- Adaptadores: incluye un adaptador LoRA de tipo Hermes (r=32 sobre q/k/v/o_proj, 80 tensores) que puede acoplarse con `--lora` en llama.cpp, aunque el motor propio del paquete no soporta adaptadores.

## Casos de uso

- Inferencia local en equipos sin GPU: la cuantizacion IQ2_XXS (23,4 GB) esta pensada para ejecucion en RAM con 2-3 GB de VRAM o incluso sin GPU, usando el binario CPU-only `colibri-qwen38`. Adecuado para estaciones de trabajo con 32 GB de RAM o mas.
- Despliegue en tarjetas de gama media: la cuantizacion IQ3_XXS (27,9 GB) esta orientada a GPUs con 4-8 GB de VRAM, que es la configuracion con la que se generaron todas las mediciones publicadas. Util para prototipado en equipos consumer.
- Entornos con 16 GB o mas de VRAM: la cuantizacion UD-Q4_K_M (35,2 GB) ofrece mayor margen de calidad cuando la tarjeta lo permite, por ejemplo en tareas de generacion de texto de calidad media-alta.
- Razonamiento con contexto largo: el motor sirve con `--ctx 65536`, lo que permite procesar documentos extensos, conversaciones multi-turno largas o analisis de codigo de repositorios completos.
- Pruebas de integracion con API compatible: el motor expone un endpoint `/v1/models` y devuelve completions, lo que permite integrarlo con clientes compatibles con la API de OpenAI para validaciones automatizadas.
- Investigacion sobre arquitecturas hibridas: el paquete incluye la configuracion completa (Gated DeltaNet + atencion completa) y el codigo de conversion, lo que lo hace util para estudiar el comportamiento de modelos MoE hibridos en hardware limitado.
- Ajuste fino ligero mediante adaptadores: el adaptador Hermes en GGUF puede acoplarse con llama.cpp `--lora`, aunque no con el motor propio del paquete, lo que limita este caso a despliegues con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta mediciones de infraestructura:

| Medicion | Valor |
|---|---|
| Carga del motor CPU-only | 9,5 s |
| RSS del motor CPU-only | 2,64 GB |
| Tokens por forward con MTP (100% aceptacion) | 3,00 |
| Conversion del checkpoint | 33 shards, 156,6 GB int8, 735 s |
| Contexto servido | 65.536 tokens |

## Requisitos de hardware

- VRAM estimada para inferencia: 2-3 GB para IQ2_XXS, 4-8 GB para IQ3_XXS, 16 GB o mas para UD-Q4_K_M.
- RAM: el instalador declara un suelo de ~5 GiB de RAM utilizable para la via sin GPU; la via RAM-only con IQ2_XXS requiere al menos 23,4 GB de RAM para los pesos mas overhead.
- GPU recomendadas: no se especifican modelos concretos; el binario `qwen38` esta vinculado a CUDA, por lo que funciona con GPUs NVIDIA con drivers CUDA. Para el resto, existe el binario CPU-only `colibri-qwen38` compilado con `-march=x86-64-v2`.
- Cabe en GPU consumer: si, segun las cuantizaciones; IQ2_XXS e IQ3_XXS estan disenadas para GPUs de gama baja y media.
- Opciones de despliegue: motor propio del paquete (`engine/coli` + `engine/qwen38`), llama.cpp para el adaptador LoRA, y via vLLM/strata para el loop-adapter (no soportado en GGUF).
- Latencia y throughput: no disponibles de forma generalizada; el autor advierte que la prueba de completion tardo "muchos minutos" en CPU con la cache de expertos limitada. El motor CPU-only carga en 9,5 s con 2,64 GB RSS.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de modelos comparables que permitan una comparacion rigurosa. Como referencia estructural, el modelo base Qwen/Qwen4-35B-A3B seria el punto de comparacion natural, pero no se dispone de sus especificaciones oficiales en esta ficha.

## Limitaciones y advertencias

- El motor incluido no soporta adaptadores: la model card afirma explicitamente "No adapter support" para el motor propio, por lo que el adaptador Hermes solo es utilizable con llama.cpp.
- El adaptador de profundidad recurrente (loop-adapter) no funciona en la via GGUF; solo es compatible con vLLM/strata.
- La prueba de completion en CPU tardo muchos minutos debido a una cache de expertos limitada, lo que hace inviable el uso interactivo en esa configuracion.
- El recuento de parametros en safetensors (6.881.280) no concuerda con la denominacion de 35B del modelo ni con el tamano del repositorio (75 GB), lo que sugiere un empaquetado atipico o un error de metadatos que conviene verificar antes de confiar en el paquete.
- El autor reconoce que la conversion del checkpoint salta 35 tensores no clasificables (una tabla ngram de 10 millones de entradas) en lugar de abortar, lo que puede afectar a funcionalidades dependientes de esos tensores.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma; el campo de idiomas no esta relleno.
- La licencia Apache 2.0 permite uso comercial, pero se aplica al paquete publicado; conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B de forma independiente.
- El repositorio tiene solo 1 like y fue creado y actualizado en un margen de menos de 24 horas (7 y 8 de diciembre de 2026), lo que indica poca validacion por parte de la comunidad.
- El pipeline no esta declarado, lo que impide verificar el flujo de preprocesado esperado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sovthpaw/Qwen4-TurboFit-35B-A3B
- Proyecto TurboFit en GitHub: https://github.com/SouthpawIN/turbofit
- Script de instalacion remota: https://raw.githubusercontent.com/SouthpawIN/turbofit/main/scripts/turbofit-up
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Hermes de referencia: `harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview` (referenciado en la model card, sin URL directa disponible)
