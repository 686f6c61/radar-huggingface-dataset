# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB es una cuantizacion extrema del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetada por el desarrollador independiente shinmegamiboson bajo el formato propietario LookAtMyQuant. El checkpoint divide los pesos del modelo Mixture-of-Experts (MoE) en dos niveles: una parte residente en memoria RAM (4,78 GB de pesos calientes, cabezal de salida y expertos enrutados mas usados) y una parte fria almacenada en disco (13,42 GB) que se lee bajo demanda mediante `os.pread` con archivos alineados a 4096 bytes. El objetivo es ejecutar un modelo de 35B parametros totales en entornos con tan solo 5,3 GB de RAM pico, a costa de trafico de lectura desde SSD/NVMe en cada token generado.

La pieza tecnica diferencial es el sistema de enrutamiento conmutable: el checkpoint incluye cuatro conjuntos de routers (`stock`, `balanced`, `sweetspot` y `turbo`) dentro de `steering.safetensors`, lo que permite intercambiar el equilibrio entre precision y trafico de flash sin modificar un solo peso de experto. El modo `stock` alcanza un 88,59% de precision combinada en un suite interno de 263 items leyendo 160 MB por token, mientras que `turbo` reduce la lectura a 53,2 MB por token con un 78,33% de precision. El runtime LookAtMyQuant soporta Apple Silicon (MLX) y NVIDIA CUDA, e incluye un drafter especulativo de 51,9 MB que acelera la decodificacion en Apple Silicon.

Es relevante porque demuestra una via practica para servir modelos MoE de gran tamano en hardware con memoria muy limitada, un escenario comun en portatiles de consumo, estaciones de trabajo modestas y despliegues en el borde. No obstante, se trata de un artefacto experimental con cero descargas y cero likes en el momento de redactar esta ficha, con licencia no declarada y dependiente de un runtime de terceros no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), modelo base Qwen4-35B-A3B, 40 capas (layer_00 a layer_39) |
| Parametros totales | 35B (heredados del modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | No disponible de forma explicita; la model card reporta evaluacion de divergencia en el rango 0-16K y pruebas multi-hop de 8K-32K |
| Tipos de cuantizacion | Formato propietario LookAtMyQuant con split RAM/flash; pesos empaquetados de 16 bits para normas y gates; drafter especulativo de 4 bits opcional |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors empaquetados (`layer_XX_packed.safetensors`, `head_packed.safetensors`, `embed_packed.safetensors`, `steering.safetensors`, `luts.safetensors`) mas archivos binarios frios (`layer_XX_cold.bin`) y tablas n-gram (`ple_ngram.bin`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer Mixture-of-Experts con 35B parametros totales y aproximadamente 3B activos por token, distribuido en 40 capas. La model card no aporta detalles sobre el dataset de entrenamiento, el numero de tokens procesados ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo base y no se reproduce en este checkpoint cuantizado. Lo que si documenta el autor es el proceso de cuantizacion: los pesos se empaquetan en un formato dividido donde las proyecciones densas, el cabezal de salida y los expertos enrutados mas frecuentes permanecen residentes en RAM, mientras que los expertos frios se almacenan en archivos binarios alineados a 4096 bytes y se transmiten mediante `os.pread` con una cache LRU de 256 MB.

La innovacion principal reside en el enrutamiento conmutable y la tabla n-gram de capa 1 con cero RAM. Los cuatro modos de router (`stock`, `balanced`, `sweetspot`, `turbo`) permiten seleccionar en tiempo de ejecucion cuantos expertos frios se consultan por token, alterando el trafico de flash entre 160 MB y 53,2 MB por token. El checkpoint tambien incluye un drafter especulativo de 4 bits de 51,9 MB que verifica 1,87 tokens por paso sin perdida de calidad, y una tabla n-gram de capa 1 que se transmite en streaming para no ocupar memoria. El runtime LookAtMyQuant implementa tanto backend MLX para Apple Silicon como CUDA para NVIDIA.

## Capacidades

- Generacion de texto conversacional y de un solo turno, con soporte de plantilla de chat Qwen4 (`chat_template.jinja`).
- Razonamiento matematico de varios pasos, evaluado en el suite interno con Competition Math, MATH-500 nivel 5 y problemas de ciencia de posgrado.
- Razonamiento multi-hop sobre contextos largos, con pruebas especificas en el rango de 8K a 32K tokens.
- Modo de razonamiento explicito mediante el parametro `thinking=True` en la API Python del runtime.
- Decodificacion especulativa opcional con un drafter de 4 bits para acelerar la generacion en Apple Silicon.
- Seleccion dinamica de router para ajustar precision frente a trafico de disco en tiempo de ejecucion.
- Soporte de backend Apple Silicon (MLX) y NVIDIA CUDA.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia de un MoE de 35B en portatiles de consumo: el split de 5,3 GB de RAM pico permite ejecutar el modelo en equipos con 8 GB de memoria unificada, siempre que se disponga de 13,42 GB libres en SSD NVMe rapido. Adecuado para desarrolladores que quieren probar modelos grandes sin acceso a GPU de datacenter.
- Despliegue en el borde con almacenamiento NVMe: escenarios de inferencia local en estaciones de trabajo modestas o dispositivos con SSD de alta velocidad, donde el trafico de lectura por token (78,4 MB en `sweetspot`) es asumible gracias a anchos de banda NVMe de 12 GB/s o superiores.
- Razonamiento matematico asistido en local: el modo `stock` alcanza un 98,51% en MATH-500 nivel 5 y un 80% en Competition Math, lo que lo hace util para tutoria matematica o verificacion de calculos en entornos sin conexion.
- Analisis de documentos largos con razonamiento multi-hop: el modelo mantiene un 100% en las pruebas multi-hop de 8K-32K en modos `balanced` y `sweetspot`, adecuado para resumen y respuesta sobre contratos, informes o articulos extensos.
- Investigacion en tecnicas de cuantizacion y offloading: el checkpoint y su runtime sirven como banco de pruebas para estudiar el compromiso entre trafico de flash, precision y latencia en modelos MoE con expertos frios.
- Prototipado de asistentes conversacionales en ingles: la plantilla de chat Qwen4 y el modo `thinking` permiten construir prototipos de asistente con razonamiento visible, aunque limitados al idioma ingles y sin garantias de produccion.
- Aceleracion con drafter especulativo en Apple Silicon: el drafter de 51,9 MB eleva el throughput de 61,0 a 71,8 tokens/s en modo `sweetspot` en un M5 Max, util para aplicaciones interactivas en Mac.

## Benchmarks y rendimiento

Resultados del suite interno del autor (263 items combinados) por modo de router:

| Modo de router | Lectura flash/token | Competition Math (60) | MATH-500 L5 (67) | Graduate Science (64) | Multi-hop 8K-32K (72) | Precision combinada | Divergencia 0-16K (nats/token) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `stock` | 160,0 MB | 80,00% | 98,51% | 75,00% | 98,61% | 88,59% | 0,0495 |
| `balanced` | 139,7 MB | 71,67% | 97,01% | 73,44% | 100,00% | 86,31% | 0,0628 |
| `sweetspot` (por defecto) | 78,4 MB | 70,00% | 95,52% | 68,75% | 100,00% | 84,41% | 0,0813 |
| `turbo` | 53,2 MB | 70,00% | 100,00% | 59,38% | 81,94% | 78,33% | 0,1004 |

Velocidad de decodificacion en un solo flujo (suma de kernels GPU medidos mas lecturas frias solapadas, `bs=1`, no throughput de servidor):

| Modo de router | H100 (tokens/s) | Apple M5 Max (tokens/s) | Apple M5 Max + drafter 4 bits (tokens/s) |
|---|---:|---:|---:|
| `stock` | 151,5 | 57,5 | 54,9 |
| `balanced` | 152,8 | 58,3 | 61,8 |
| `sweetspot` (por defecto) | 157,0 | 61,0 | 71,8 |
| `turbo` | 158,8 | 62,1 | 73,8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores son evaluaciones internas del autor sobre el checkpoint cuantizado.

## Requisitos de hardware

- RAM pico: 5,3 GB en modo por defecto (4,78 GB de pesos calientes, 0,256 GB de cache LRU de expertos frios y aproximadamente 0,45 GB de cache KV y overhead del runtime).
- Almacenamiento: 13,42 GB de expertos frios en disco, 18,21 GB totales del repositorio.
- GPU recomendadas: NVIDIA H100 para maximo throughput (151,5-158,8 tokens/s segun modo); Apple Silicon M5 Max para despliegue en portatil (57,5-73,8 tokens/s segun modo y drafter).
- Cabe en GPU de consumo: si, siempre que se disponga de SSD NVMe rapido; el cuello de botella es el ancho de banda de disco, no la VRAM. La model card solo reporta mediciones en H100 y M5 Max, no en RTX 4090 ni similares.
- Almacenamiento requerido: NVMe con ancho de banda medido de 12,51 GB/s en el M5 Max del autor para alcanzar las cifras de decodificacion reportadas.
- Opciones de despliegue: runtime LookAtMyQuant (`pip install git+https://github.com/ShinMegamiBoson/lookatmyquant.git`), con soporte de backend MLX (Apple Silicon) y CUDA (NVIDIA). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de velocidad de decodificacion; las cifras son de un solo flujo y no representan throughput de servidor.

## Comparativa con modelos similares

Comparativa dentro de la propia linea LookAtMyQuant del mismo modelo base:

| Release | RAM pico | Almacenamiento | Precision combinada | Divergencia 0-16K (nats/token) |
|---|---:|---:|---:|---:|
| LookAtMyQuant 19.1 GB | 19,1 GB | 25,12 GB | 90,11% | 0,0206 |
| LookAtMyQuant 14.7 GB | 14,7 GB | 18,02 GB | 88,59% | 0,0495 |
| LookAtMyQuant 11.4 GB | 11,4 GB | 13,37 GB | 85,17% | 0,0922 |
| Este repo (5,3-13,5 GB split) | 5,3 GB | 13,42 GB | 84,41% (`sweetspot`) / 88,59% (`stock`) | 0,0813 / 0,0495 |
| LookAtMyQuant 3.5-10.6 GB mobile split | 3,5 GB | 10,57 GB | 85,17% (`stock`) / 74,90% (`fast`) | 0,0922 / 0,1284 |
| Drafter especulativo 4 bits | 51,9 MB | 51,9 MB | Sin perdida (1,87 tokens/paso) | 0,0000 |

No se dispone de comparativas con modelos de otros autores (por ejemplo, versiones GGUF o AWQ del mismo Qwen4-35B-A3B) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del checkpoint ni del modelo base en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido. Verificar antes de cualquier despliegue en produccion.
- Modelo experimental: cero descargas y cero likes en el momento de la ficha, autor independiente y runtime no estandar; no hay evidencia de uso en produccion.
- Dependencia de un runtime propietario: requiere el paquete LookAtMyQuant, que no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la integracion con infraestructura existente.
- Dependencia critica del almacenamiento: el rendimiento depende del ancho de banda del NVMe; con discos lentos la latencia por token se degrada severamente. Las cifras reportadas asumen 12,51 GB/s en el M5 Max del autor.
- Solo ingles: la model card declara unicamente el idioma ingles, sin soporte documentado de castellano ni otros idiomas.
- Precision degradada respecto al modelo base: el modo por defecto pierde aproximadamente 4,2 puntos porcentuales de precision combinada frente a `stock` (84,41% frente a 88,59%), y el modo `turbo` cae hasta el 78,33%.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de sesgos; al ser una cuantizacion agresiva, la divergencia de 0,0813 nats/token en modo `sweetspot` indica desviaciones medibles respecto a la distribucion original.
- Sin soporte documentado de tool calling, agentes, vision ni audio: no apto para pipelines que requieran function calling o razonamiento agentico multi-paso.
- Benchmarks internos: los resultados provienen de un suite propio de 263 items, no de evaluaciones estandar reproducibles; no son directamente comparables con MMLU, HumanEval o GSM8K.
- Fecha de creacion futura (2026-12-05) en los metadatos de Hugging Face, lo que sugiere posible manipulacion de metadatos o error del autor; tratar con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release 14.7 GB LookAtMyQuant: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Release 19.1 GB LookAtMyQuant: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Release 11.4 GB LookAtMyQuant: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Release 3.5-10.6 GB mobile split: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Drafter especulativo 4 bits: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
