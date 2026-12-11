# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Meta Llama 3.1 8B optimizada especificamente para aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole con nucleos Tensix). Desarrollada por Xylolabs, la publicacion aplica un esquema de block floating point (BFP) combinado con GPTQ para reducir el peso del modelo de los aproximadamente 16 GB en BF16 a unos 7 GB empaquetados, manteniendo una divergencia KL media de 0,03860 frente al modelo original en BF16.

El modelo resuelve un problema concreto de despliegue: ejecutar un LLM de 8.000 millones de parametros en hardware Tensix con memoria DRAM limitada, sin recurrir a cuantizaciones de proposito general (GGUF/AWQ) que no aprovechan los formatos nativos `bfloat4_b` y `bfloat8_b` del stack `tt-metal`/`ttnn`. La cuantizacion se aplica de forma selectiva: las proyecciones de atencion y las capas gate/up del MLP usan BFP4, mientras que la proyeccion down del MLP mantiene BFP8 y el resto de tensores permanece en BF16.

Es relevante para equipos que trabajan con hardware de inferencia alternativo a GPU y necesitan integrar Llama 3.1 en pipelines de produccion sobre Tenstorrent, con una perdida de calidad medida y documentada, y con artefactos empaquetados listos para cargar mediante `tensix-runner`. El repositorio incluye tanto pesos en formato de rejilla (compatibles con `transformers`) como versiones empaquetadas en tiles Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado en block floating point |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.1: 128.000 tokens, no confirmado en esta ficha) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en atencion y MLP gate/up; BFP8 (`bfloat8_b`) en MLP down; resto en BF16. Variantes empaquetadas en tiles Tensix |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (carpetas `bfp4/`, `bfp8/`, `bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only denso con atencion por grupos (GQA) y 8.030 millones de parametros. Sobre esa base, Xylolabs aplica una cuantizacion post-entrenamiento de tipo GPTQ adaptada al formato block floating point de Tensix, donde los valores se agrupan en bloques con un exponente compartido y mantisa reducida. El esquema es mixto por capa: `bfloat4_b` para las proyecciones de atencion y para gate/up del MLP, `bfloat8_b` para la proyeccion down del MLP (la mas sensible a error por su rol en la salida residual) y BF16 para el resto de tensores.

No se ha realizado un reentrenamiento completo ni un ajuste fino adicional: el modelo es el checkpoint preentrenado de Meta, sin plantilla de chat. La validacion de calidad se hace mediante divergencia KL sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M. Los resultados reportados son KL media de 0,03860 para BFP4 y 0,00095 para BFP8. Las carpetas `-packed` contienen los mismos valores almacenados como bytes de tiles Tensix, con identidad tensor a tensor verificada frente a las carpetas de rejilla (salvo el signo del cero negativo).

## Capacidades

- Generacion de texto autoregresiva en ocho idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes).
- Continuacion de texto y prompt completion; el modelo no incluye plantilla de chat ni ajuste por instrucciones.
- Razonamiento basico y respuesta a preguntas derivados del preentrenamiento de Llama 3.1.
- Generacion de codigo y matematicas a nivel de modelo base (sin post-entrenamiento especifico de instrucciones).
- No se documenta soporte nativo de tool calling ni function calling en esta publicacion.
- No se documenta modo de razonamiento extendido, vision ni audio.
- Capacidad multilingue limitada a los ocho idiomas listados en la model card.

## Casos de uso

- Inferencia en NPU Tenstorrent: despliegue de Llama 3.1 8B en Wormhole o Blackhole usando `ttnn` y `tensix-runner`, aprovechando los formatos BFP nativos para reducir el uso de DRAM a unos 7 GB por instancia.
- Servicio de continuacion de texto en dominios tecnicos: el modelo base es adecuado para autocompletado de documentacion, plantillas y codigo donde no se requiere seguir instrucciones.
- Procesamiento multilingue en produccion: cubre ocho idiomas con un unico checkpoint, util para pipelines de traduccion o resumen en entornos con hardware Tenstorrent.
- Evaluacion comparativa de cuantizaciones: la publicacion incluye metricas KL frente a BF16 y Q4_K_M, lo que permite auditar el impacto de BFP4/BFP8 antes de adoptarlo en un sistema.
- Prototipado en laboratorio con hardware no-GPU: investigadores que ya disponen de tarjetas Tensix pueden validar cargas de trabajo LLM sin depender de CUDA.
- Generacion de embeddings o features internos: el modelo puede usarse como extractor de representaciones en pipelines de recuperacion o clasificacion, aunque no esta optimizado para ello.
- Fine-tuning posterior sobre BFP: las carpetas de rejilla (`bfp4/`, `bfp8/`) se cargan con `transformers` en BF16, lo que permite adaptar el modelo y volver a cuantizar despues.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Solo reporta divergencia KL frente a BF16:

| Variante | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 (`bfp4/`) | 6,967 | 0,03860 |
| BFP4 empaquetado (`bfp4-packed/`) | 6,985 | 0,03860 |
| BFP8 (`bfp8/`) | 9,517 | 0,00095 |
| BFP8 empaquetado (`bfp8-packed/`) | 9,535 | 0,00095 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: aproximadamente 7 GB para BFP4 y 9,5 GB para BFP8 en formato empaquetado; el repo completo ocupa 43,4 GB.
- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole con nucleos Tensix; no esta pensado para GPU convencional.
- Compatibilidad con GPU de consumo: las carpetas de rejilla pueden cargarse en BF16 con `transformers` (unos 16 GB en BF16), lo que requiere GPUs con 16 GB o mas (RTX 4090, A100 40 GB, etc.), pero el objetivo real es Tensix.
- Despliegue: `ttnn` y `tensix-runner` (commit 1cd8d64 o posterior) para las carpetas empaquetadas; `transformers` para las carpetas de rejilla.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Llama-3.1-8B-Tenstorrent-Tensix-BFP4 (este) | 8,03 B | no disponible | BFP4/BFP8 mixto | Llama 3.1 | Tensix (Wormhole/Blackhole) |
| meta-llama/Llama-3.1-8B | 8,03 B | 128.000 | BF16 | Llama 3.1 | GPU/CPU |
| Llama-3.1-8B-Instruct (AWQ/GPTQ) | 8,03 B | 128.000 | INT4 | Llama 3.1 | GPU |
| Llama-3.1-8B GGUF Q4_K_M | 8,03 B | 128.000 | Q4_K_M | Llama 3.1 | CPU/GPU |

La diferencia clave frente a las alternativas es el formato BFP nativo de Tensix y la validacion KL documentada; las cuantizaciones INT4/GGUF no son directamente ejecutables en `ttnn` sin conversion.

## Limitaciones y advertencias

- Es un modelo preentrenado: no sigue instrucciones ni incluye plantilla de chat; para uso conversacional requiere ajuste o prompting especifico.
- La cuantizacion BFP4 introduce una KL media de 0,03860 frente a BF16, superior a la de BFP8 (0,00095); puede degradar tareas sensibles a precision.
- La validacion KL se limita a 8.184 posiciones de ingles y coreano, aunque el modelo declara ocho idiomas; la cobertura de evaluacion es parcial.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que el rendimiento real en tareas no esta cuantificado en la informacion disponible.
- Licencia Llama 3.1 con Acceptable Use Policy: restricciones para uso comercial a gran escala y obligaciones de atribucion; revisar antes de desplegar en produccion.
- El modelo esta pensado para hardware Tenstorrent; su uso en GPU requiere cargar las carpetas de rejilla en BF16 y pierde la ventaja de tamano.
- Riesgo de alucinacion y sesgos heredados del checkpoint original de Meta; no se documenta mitigacion adicional.
- El repositorio es grande (43,4 GB) por incluir cuatro variantes; descargar solo la carpeta necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
- Licencia: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix/blob/main/LICENSE
