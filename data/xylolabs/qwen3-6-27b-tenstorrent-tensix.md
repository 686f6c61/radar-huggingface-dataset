# Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix

## Resumen

Qwen3.6-27B-Tenstorrent-Tensix es una redistribucion cuantizada del modelo Qwen3.6-27B, publicada por Xylolabs, en la que los pesos se empaquetan en formato de bloque de coma flotante (BFP) con el objetivo de ejecutarse sobre aceleradores NPU de Tenstorrent, en concreto las generaciones Wormhole y Blackhole basadas en nucleos Tensix. El repositorio no contiene un modelo nuevo: es una conversion del modelo base de Qwen de 27.000 millones de parametros a pesos `bfloat4_b` y `bfloat8_b` para la pila `tt-metal`/`ttnn` y el runtime `tensix-runner`.

La relevancia practica es doble. Por un lado, demuestra que un modelo multimodal de 27B (pipeline `image-text-to-text`) puede empaquetarse en 20,6 GB en BFP4 sin perdida apreciable de calidad: el KL medio frente al modelo de referencia es de 0,031 en BFP4 y 0,00081 en BFP8, medido sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano. Por otro lado, aporta cifras de rendimiento y eficiencia energetica sobre Blackhole que sirven para dimensionar despliegues en hardware no NVIDIA, un terreno poco documentado para modelos de esta escala.

El repositorio tiene un tamano total de 46,5 GB, esta licenciado bajo Apache 2.0 (igual que el modelo base) y su proposito declarado es la inferencia en NPU Tenstorrent, no la inferencia en GPU. La model card menciona compatibilidad con imagen y texto a partir de `tensix-runner` v0.2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No detallada en la model card; el modelo base Qwen3.6-27B incluye capas de atencion, DeltaNet y MLP (la card nombra explicitamente "Attention, DeltaNet & MLP") |
| Parametros totales | 27B (segun el nombre y el `base_model` Qwen/Qwen3.6-27B) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) y BFP8 (`bfloat8_b`) de bloque, con el resto de capas en `bf16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` empaquetados en carpetas `bfp4-packed/` (20,606 GB) y `bfp8-packed/` (32,770 GB), descomprimibles a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

No hay informacion publicada en la model card sobre el entrenamiento del modelo base: no se indican numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. Tampoco se detalla la arquitectura completa de Qwen3.6-27B mas alla de que contiene bloques de atencion, DeltaNet y MLP. El trabajo de Xylolabs se limita a la conversion de pesos: aplica cuantizacion de bloque en coma flotante a las capas de atencion, DeltaNet y MLP, y conserva el resto en `bf16`.

Los vectores cuantizados se disenan para los nucleos Tensix de Tenstorrent, con soporte de las bibliotecas `tt-metal`/`ttnn` y de `tt-forge`. Segun la card, la calidad se controla midiendo la divergencia KL frente al modelo de referencia en 16.240 posiciones (WikiText-2 y Wikipedia en coreano, con y sin plantilla de chat): 0,03097 en BFP4 y 0,00081 en BFP8. Tambien se verifican coincidencias exactas en decodificacion greedy de 32 tokens frente a `transformers`, con `layer PCC >= 0,999976` en las configuraciones BFP4 con TP4 y BFP8 con TP2/TP4. No se menciona decodificacion especulativa; de hecho, las cifras de rendimiento se realizan con "MTP off".

## Capacidades

- Generacion de texto multimodal: el pipeline declarado es `image-text-to-text`, con soporte de entrada de imagen mediante el flag `--image` en `tensix-runner` v0.2.0 o superior.
- Procesamiento de texto en lenguaje natural, con plantillas de chat y sin ellas (la evaluacion KL cubre ambos modos).
- Compatibilidad con el ecosistema Qwen3.6-27B al ser un modelo derivado por cuantizacion, aunque la card no enumera capacidades especificas como tool calling, agentes o modo de razonamiento.
- Ejecucion en NPU Tenstorrent Wormhole y Blackhole, con paralelismo de tensor por chips (TP2 y TP4 documentados).
- Inferencia en precision mixta BFP4/BFP8 sobre `bf16` para las capas no cuantizadas.
- Descompresion y conversion a BF16 mediante la herramienta `tensix-bfp-gptq`.
- Ejecucion asistida por agentes de codigo mediante una instruccion de arranque en la propia model card.

## Casos de uso

- Despliegue en NPU Tenstorrent en entornos de investigacion: el modelo esta empaquetado especificamente para `tensix-runner` y la pila `tt-metal`, por lo que es una opcion directa para equipos que ya trabajan con Wormhole o Blackhole y quieren evaluar un 27B sin depender de CUDA.
- Servicio de chat multimodal con presupuesto de memoria reducido: la variante BFP4 ocupa 20,6 GB empaquetados, lo que permite cargar el modelo en configuraciones de una o dos placas Blackhole frente a los 32,8 GB de BFP8.
- Analisis de imagenes con explicacion textual: al ser un modelo `image-text-to-text`, se puede usar para describir imagenes, responder preguntas sobre ellas y generar contenido a partir de entrada visual, utilizando la opcion `--image` del runtime.
- Evaluacion comparativa de cuantizacion en hardware no NVIDIA: los datos de KL y de coincidencia greedy permiten medir el coste de pasar de BF16 a BFP4 y BFP8 sobre el mismo modelo base.
- Benchmarking y perfilado creados de despliegue: las cifras de `pp512`, `tg128`, `d4096` y consumo energetico (J/tok) sobre Blackhole p300c permiten estimar latencia, throughput y eficiencia en configuraciones de uno, dos y cuatro chips.
- Investigacion sobre formacion estocastica o universitaria: el modelo esta bajo Apache 2.0, lo que facilita su uso y distribucion en cursos, laboratorios y talleres de arquitectura de hardware.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares). Se publican unicamente metricas de calidad de cuantizacion y de rendimiento en hardware Tenstorrent.

Metricas de calidad (KL medio sobre 16.240 posiciones, frente al modelo de referencia):

| Variante | Tamano empaquetado (GB) | Mean KL |
|---|---:|---:|
| bfp4-packed | 20,606 | 0,03097 |
| bfp8-packed | 32,770 | 0,00081 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP, TT-NN 0.83.0):

| Variante | Chips | pp512 | tg128 | d4096 | Steady | Consumo (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 1.005,91 | 21,10 | 20,71 | 21,91 | 78,0 | 3,561 |
| bfp4-packed | 2 (TP2) | 1.166,74 | 31,32 | 30,68 | 33,15 | 143,0 | 4,314 |
| bfp4-packed | 4 (TP4) | 2.155,57 | 49,29 | 48,28 | 52,60 | 264,0 | 5,019 |
| bfp8-packed | 2 (TP2) | 1.351,39 | 23,15 | 22,85 | 24,02 | 146,9 | 6,116 |
| bfp8-packed | 4 (TP4) | 2.017,48 | 38,44 | 38,00 | 40,36 | 275,6 | 6,829 |

## Requisitos de hardware

- VRAM/VRAM equivalente: el repositorio ocupa 46,5 GB en disco. La variante BFP4 empaquetada son 20,6 GB y la BFP8 32,8 GB; no se indican requisitos de memoria en NPU distintas de las implicitas en esas cifras.
- GPU compatibles: no se documenta ejecucion en GPU NVIDIA, AMD o Apple. El modelo esta orientado a NPU Tenstorrent Wormhole y Blackhole.
- Configuraciones de NPU documentadas: una, dos (TP2) y cuatro (TP4) chips Blackhole; se menciona tambien compatibilidad con Wormhole sin cifras.
- Opciones de despliegue: `tensix-runner` sobre `tt-metal`/`ttnn`; tambien `tt-forge`. No se indican soporte para vLLM, llama.cpp, Ollama ni TGI.
- Herramientas auxiliares: `tensix-bfp-gptq` para descomprimir a BF16 (util para inspeccion en Python con `transformers`), `tensix-kernels` con los kernels de computo.
- Latencia y throughput medidos: en un solo chip Blackhole, 21,10 tokens por segundo en `tg128` con BFP4; 49,29 con cuatro chips y BFP4; 38,44 con cuatro chips y BFP8. La prefidelizacion (`pp512`) oscila entre 1.005,91 y 2.155,57 tokens por segundo segun configuracion. El consumo por token va de 3,561 J/tok (uno a cuatro chips, BFP4) a 6,829 J/tok (TP4, BFP8).
- Correccion numerica: se comprueba coincidencia exacta en decodificacion greedy de 32 tokens frente a `transformers` en varias configuraciones, con `layer PCC >= 0,999976`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Qwen3.6-27B-Tenstorrent-Tensix (este) | 27B | No disponible | BFP4/BFP8 empaquetados; descompresion a BF16 | Apache 2.0 | NPU Tenstorrent Wormhole y Blackhole |
| Qwen/Qwen3.6-27B (base) | 27B | No disponible | BF16 (formato original de Qwen) | Apache 2.0 | GPU y otros aceleradores |
| Otras cuantizaciones de Qwen3.6-27B (GGUF, AWQ, GPTQ) | 27B | No disponible | No disponible para esta ficha | Segun el derivado | CPU, GPU |
| Alternativas de igual tamano de otros fabricantes (Llama, Mistral, Gemma en ~27-30B) | ~27-30B | No disponible | No disponible en esta informacion | Variable | GPU principalmente |

La comparativa se limita a la informacion disponible. No hay modelos comparables con datos verificados en la model card, y el propio autor no aporta comparaciones frente a rivales salvo la remision a `BENCHMARKS.md`.

## Limitaciones y advertencias

- Restriccion de hardware: no es un modelo ejecutable en GPU convencional segun la documentacion; requiere NPU Tenstorrent y la pila `tt-metal`/`ttnn`. El descomprimido a BF16 esta soportado, pero el firmware y kernels de inferencia no se documentan para CUDA.
- Perdida de calidad: la variante BFP4 introduce una KL media de 0,031 frente a 0,00081 en BFP8; para aplicaciones sensibles a la precision, BFP8 es claramente una mejor opcion siendo la variante mas segura.
- Riesgo de alucinacion: no se documenta; al ser una derivacion de Qwen3.6-27B, hereda las caracteristicas de ese modelo, que no se describen en la card.
- Idiomas: no se listan; aunque la evaluacion KL incluye Wikipedia en coreano ademas de WikiText-2, no hay una lista oficial de idiomas soportados.
- Contexto: no se especifica la longitud de contexto. La maxima posicion evaluada en la tablar es `d4096`, lo que sugiere que se ha probado decodificacion con 4.096 tokens de prefijo, pero no implica un limite oficial.
- Licencia: Apache 2.0, que permite uso comercial. Las modificaciones respecto al modelo base constan en el archivo `NOTICE` del repositorio.
- Marcas: la card declara que es un proyecto comunitario independiente, sin afiliacion, respaldo ni patrocinio de Tenstorrent Inc., y que Tenstorrent, Tensix, Blackhole y Wormhole son marcas de dicha empresa.
- Consumo y rendimiento: las cifras son con batch 1, decodificacion trazada sin MTP y limite de placa a 180 W; otros entornos y versiones de firmware pueden ofrecer resultados distintos.
- Madurez del proyecto: el repositorio tiene 20 descargas y 0 likes; el soporte multimodal requiere `tensix-runner` v0.2.0 o superior.
- La cuantizacion se aplica en bloque a atencion, DeltaNet y MLP, mientras que el resto permanece en `bf16`; por eso el uso de memoria real no es uniforme en `bfloat4_b`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.6-27b-tenstorrent-tensix/
- Runtime de inferencia `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion y descompresion `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Documento de benchmarks del repositorio: `./BENCHMARKS.md` dentro del propio modelo (enlace relativo en la model card)
- Mundos de enlace del proyecto: no disponibles aparte de los anteriores
