# Xylolabs/Qwen3.5-2B-DX-M1

## Resumen
Xylolabs/Qwen3.5-2B-DX-M1 es una cuantizacion preparada para el NPU DEEPX DX-M1 y publicada por Xylolabs, partiendo del modelo base Qwen/Qwen3.5-2B de Alibaba. No es un entrenamiento nuevo, sino una conversion del modelo a grafos DXNN compilados para el acelerador DX-M1, empaquetados con la libreria dxrt y ejecutables a traves del runtime dx-open-runtime.

El paquete divide el grafo entre el NPU y el host. Las capas feed-forward usan pesos de 6 bits, la LM head (cabeza de salida) tambien, mientras que las proyecciones de atencion y de DeltaNet, mas el codificador de vision de grafos de 448x448, usan INT8. El host ejecuta las embeddings, las normalizaciones, la recurrencia DeltaNet, la atencion y el muestreo.

Es relevante ahora porque demuestra inferencia vision-lenguaje en una NPU de consumo o edge de gama baja, con unas metricas verificadas con mediciones publicadas: 21,3 tok/s de decodificacion en un M.2 DX-M1 con PCIe 3.0 x4 y un coste total de 2,72 GiB de grafos. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (deriva de Qwen3.5-2B; grafos DXNN con atencion, DeltaNet y feed-forward) |
| Parametros totales | No disponible (modelo base etiquetado como 2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (en el ejemplo se ejecuta con `--ctx 1024` y `--ctx 512`) |
| Tipos de cuantizacion | Feed-forward y LM head en 6 bits; proyecciones de atencion y DeltaNet en INT8; vision encoder INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-2B) |
| Formato de pesos | Grafos DXNN (libreria dxrt) mas tokenizer empaquetado; repo de 4,3 GB |

## Arquitectura y entrenamiento
El modelo es una conversion de Qwen/Qwen3.5-2B al formato DXNN del runtime dx-open-runtime. Segun la model card, se generan 99 grafos del codificador de vision a 448x448 en INT8 (directorio `vision/`, 323 MiB), 104 grafos de decodificacion y 96 grafos de prompt, con grafos de prefill de 16 tokens. Las capas de alimentacion y la LM head estan cuantizadas a 6 bits, mientras que las demas proyecciones usan INT8. Parte del operador de calculo se queda en el host (embeddings, normalizaciones, recurrencia DeltaNet, atencion y muestreo), lo que reparte carga entre CPU y NPU.

No se describe entrenamiento adicional ni RLHF/DPO: la cuantizacion hereda los pesos del checkpoint Qwen/Qwen3.5-2B. La fuente de datos de entrenamiento del original no se documenta en esta ficha. La integracion con imagenes se realiza mediante el empaquetado de salidas de `vision/` con la opcion `--embeds` y `--splice-token 248056`.

## Capacidades
- Generacion de texto en el formato de chat Qwen, con soporte para etiquetas think en el prompt.
- Preguntas y respuestas en un turno y multi-turno (el ejemplo trabaja con contexto de 512-1024 tokens).
- Razonamiento basico y matematicas sencillas (heredado del base; el benchmark de respuestas has alcanzado 21/33 correctas, mismas que BF16).
- Capacidades de vision-lenguaje mediante el codificador de vision integrado: imagen-texto-a-texto.
- No se documentan tool calling, function calling, agentes, audio ni multilingueidad en la informacion disponible.

## Casos de uso
- Asistente conversacional local en un dispositivo edge con NPU DX-M1: consultas de texto, generacion corta de respuestas y resumen en ventanas de 512-1024 tokens, con 21 tok/s de decodificacion y un TTFT publicado de 747 ms.
- Descripcion y analisis de imagenes en dispositivos embebidos: clasificar escenas, leer carteles o describir objetos usando el vision encoder de 448x448 y las funciones de `--embeds` y `--splice-token`.
- Automatizacion industrial en haz industrial con hardware DEEPX: tareas de inspeccion visual asistida por texto, con la inferencia repartida entre NPU y CPU.
- Asistente de accesibilidad offline en portatil o mini-PC con Ryzen 5 9600X: transcripcion basica de imagenes a texto para usuarios con discapacidad visual en entornos sin red.
- Agentes de bajo consumo para tareas sencillas: aunque la card no documenta tool calling, el modelo puede integrarse en scripts de planificacion minima con el runtime; esta capacidad no esta verificada en el paquete.
- Punto de partida para investigacion y benchmarking de cuantizacion 6 bits en NPU: comparar KL y top-1 frente a BF16 y estudiar el reparto host/NPU.

## Benchmarks y rendimiento

Hardware: DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, `dxm1-open 3.2.2`, temperatura <= 70 C. Medidas con 128 tokens de prompt WikiText-2 y 128 tokens greedy, media de 2 ejecuciones (2026-12-23).

| Metric | Value |
|---|---:|
| Decode | 21,3 tok/s (47,01 ms/tok) |
| TTFT (dx-open-runtime v0.7.0, mediana 4 ejecuciones) | 747 ms |
| NPU graphs | 2,72 GiB (104 decodificacion, 96 prompt) |
| WikiText-2 KL / top-1 | 0,0102 / 94,8% |
| Chat KL / top-1 | 0,0077 / 96,8% |
| Answer check | 21/33 (BF16: 21/33) |
| Vision encoder (448x448, vision/, 99 grafos) | 190 ms NPU / 1,27 s wall (323 MiB, coseno 0,962-0,970) |

No constan resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM/NPU: los grafos DXNN suman 2,72 GiB. Vision encoder 323 MiB. Repositorio completo 4,3 GB.
- Hardware minimo: NPU DEEPX DX-M1, Ubuntu 26.04 x86-64, CPU con AVX2/FMA, `dxm1-open` firmware 2.8.1 (medido), `dx-open-runtime` v0.5.0-0.7.4.
- GPU convencionales (A100, H100, RTX 4090): no son el objetivo; el paquete esta compilado para DX-M1 y no se documenta ejecucion en GPU via vLLM, llama.cpp, Ollama o TGI.
- Latencia: 47 ms por token en decode, TTFT 747 ms, vision encoder 190 ms en NPU (1,27 s wall).
- Despliegue: `dx_open_vlm` en `dx-open-runtime`, con lineas de comandos publicadas para prefill, contexto (`--ctx`) y maximo de tokens (`--max-new`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-DX-M1 | ~2B (etiqueta base) | No disponible | Apache 2.0 | Hugging Face (libreria dxrt), 0 descargas |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | Apache 2.0 | Hugging Face oficial |
| Otros VLM edge INT8/6-bit para NPU | No disponible | No disponible | Variable | No disponible |

No hay datos de benchmarks comparativos con otros modelos en la informacion disponible.

## Limitaciones y advertencias
- La cuantizacion de 6 bits e INT8 degrada ligeramente la calidad: WikiText-2 KL 0,0102 y top-1 94,8 frente a BF16; en chat, KL 0,0077 y top-1 96,8; no se pierde ninguna respuesta en la comprobacion de 21/33.
- Requiere firmware especifico (`dxm1-open 2.8.1` para los benchmarks) y versiones concretas de `dx-open-runtime` (v0.7.4 en el quickstart).
- El reparto host/NPU implica que sin CPU con AVX2/FMA no funciona.
- El modelo no esta afiliado ni respaldado por DEEPX Co., Ltd.; las marcas DEEPX y DX-M1 son de su propietario.
- No se documentan sesgos, idiomas soportados ni restricciones de licencia adicionales mas alla de la licencia Apache 2.0 y su aviso (NOTICE) del modelo base.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Uso comercial permitido bajo Apache 2.0, siempre respetando el NOTICE del proyecto y los terminos del modelo base Qwen.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-DEEPX
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Script de instalacion (v0.7.4): https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-2b-deepx/
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de instalacion de uv: https://astral.sh/uv/0.14.0/install.sh
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, no incluido en la informacion proporcionada)
