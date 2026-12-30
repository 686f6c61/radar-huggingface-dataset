# Xylolabs/Gemma-4-E2B-DEEPX

## Resumen

Gemma-4-E2B-DEEPX es un empaquetado en formato DXNN v9 con cuantizacion INT8 del modelo multimodal google/gemma-4-E2B-it, publicado por Xylolabs para ejecutarse sobre aceleradores NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo entrenado desde cero, sino una version cuantizada del checkpoint oficial de Google adaptada a un backend de inferencia especifico de hardware edge.

El paquete incluye el decodificador de texto y los codificadores de vision (`vision/`, `vision-shared/`) y audio (`audio/`), todos ejecutables en la NPU. La relevancia practica reside en que permite llevar un modelo multimodal de clases "E" (edge) a hardware de bajo consumo con un consumo de memoria residente de 2,69 GiB y una velocidad de decodificacion de 14,40 tok/s en un modulo DX-M1 M.2, con una ventana de contexto operativa de 320 tokens en el ejemplo de arranque publicado.

El repositorio ocupa 10,9 GB, se publica bajo licencia Apache 2.0 (heredada del modelo base) y esta orientado a desarrolladores que necesitan desplegar generacion image-text-to-text en dispositivos edge sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + codificadores de vision y audio) del modelo base Gemma 4 E2B; empaquetado como grafos DXNN v9 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 320 tokens en el ejemplo de arranque publicado; maximo no disponible |
| Tipos de cuantizacion | INT8 (pack DXNN v9) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de google/gemma-4-E2B-it) |
| Formato de pesos | DXNN v9 (graficos propietarios de DEEPX: `pack/` y `graphs/`), tokenizer JSON en `pack/tokenizer.json` |

## Arquitectura y entrenamiento

Gemma-4-E2B-DEEPX es una conversion de google/gemma-4-E2B-it, modelo multimodal de la familia Gemma 4 en su variante E2B ("edge", 2B aproximados segun la nomenclatura). La arquitectura subyacente es un transformer multimodal con codificadores separados para imagen y audio, que se ejecutan en la NPU junto al decodificador de texto. Xylolabs no modifica los pesos originales; los cuantiza a INT8 y los compila a grafos DXNN v9 compatibles con DX-M1.

El paquete integra 114 grafos en `vision/` (procesamiento a 448x448), 66 grafos en `vision-shared/` (vision compartida entre modalidades, segun la nomenclatura del autor) y 123 grafos en `audio/`. El decodificador utiliza una fusion especifica ("fused text decode", introducida el 2026-12-27) que reduce la latencia de 78,40 a 69,46 ms por token. No se publican datos sobre el dataset de entrenamiento original ni sobre el proceso de cuantizacion (calibracion, metodo de cuantizacion, errores por capa); solo se reportan metricas de fidelidad frente a FP32 mediante divergencia KL y precision top-1 en WikiText-2 y un conjunto de chat.

## Capacidades

- Generacion de texto autoregresiva en modo greedy (el ejemplo de arranque usa `--max-new 64`).
- Comprension y generacion image-text-to-text: el paquete incorpora codificadores de vision a 448x448 con `vision/` y `vision-shared/`.
- Entrada de audio: el paquete incluye un codificador `audio/` dedicado (123 grafos), con el token especial 258881.
- Temperaturas/contexto gestionados por el runtime (`--ctx`, `--max-new`, `--threads`).
- Ejecucion completa en NPU DEEPX DX-M1 (decodificador y encoders).
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking ni multilingues especificas en la informacion disponible.

## Casos de uso

- Inferencia multimodal en dispositivos edge sin GPU: el paquete esta disenado para ejecutarse en un DX-M1 M.2 con 2,69 GiB de memoria residente, lo que lo hace adecuado para cajas de vision, kioscos o dispositivos embebidos que necesitan responder preguntas sobre imagenes.
- Atencion al cliente multimodal en local: el modelo puede recibir imagen y texto y responder en castellano u otros idiomas del modelo base; util en entornos con requisitos de privacidad donde no se permite enviar imagenes a la nube.
- Analisis de documentos con imagenes escaneadas: al soportar image-text-to-text, puede describir o resumir capturas y fotos de documentos directamente en la NPU.
- Procesamiento de audio en edge: el codificador `audio/` (42-125 ms NPU) permite transcripcion o descripcion de clips cortos en local sin salida a servidores.
- Prototipado con agentes: la model card incluye una instruccion para que agentes automaticos ejecuten el quickstart, lo que facilita automatizar pruebas y despliegues de la NPU.
- Despliegue en entornos industriales con hardware DX-M1: el runtime `dx-open-runtime` v0.7.4 ofrece una via de instalacion reproducible (Ubuntu 26.04 x86-64 con AVX2/FMA) para integrar el modelo en pipelines de produccion.

## Benchmarks y rendimiento

Datos publicados por Xylolabs (26 de diciembre de 2026, DX-M1 M.2, build previa a dx-open-runtime v0.7.2; medianas de dos ejecuciones, 128 tokens de entrada y 128 de salida greedy):

| Metrica | Valor |
|---|---:|
| Memoria DX-M1 residente con S16 | 2,69 GiB |
| Primer token | 424,7 ms (antes 428,6 ms) |
| Velocidad de decodificacion | 14,40 tok/s (69,46 ms/tok); antes 12,76 tok/s (78,40 ms/tok) |
| KL frente a FP32 en simulador, WikiText-2 / chat | 0,03384 / 0,02126 (antes 0,07891 / 0,03921) |
| KL WikiText-2 / top-1 frente a FP32 (4.088 filas) | 0,07926 / 89,41% |
| KL chat / top-1 frente a FP32 (270 filas) | 0,03073 / 93,33% |
| Comprobacion greedy de 33 items | 30/33 (BF16: 30/33) |
| `vision/` (448x448, 114 grafos) | 251 ms NPU / 2,87 s reales (cos 0,997-0,998) |
| `vision-shared/` (66 grafos) | 185 ms NPU / 1,59 s reales (cos 0,997-0,998) |
| `audio/` (123 grafos) | 42-125 ms NPU / 164-474 ms reales (cos 0,977-0,992) |

DEEPX reporta 15,40 tok/s en PC. No se publican resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar del modelo base.

## Requisitos de hardware

- Memoria: 2,69 GiB residentes en el DX-M1 con cuantizacion S16.
- Acelerador objetivo: DEEPX DX-M1 (modulo M.2). No se documenta compatibilidad con GPU NVIDIA, AMD o Apple.
- CPU host: x86-64 con AVX2/FMA; SO Ubuntu 26.04.
- Software: `dx-open-runtime` v0.7.4 (instalador via `curl`), `uv` v0.14.0 y `huggingface-hub` para descarga.
- No cabe en GPU consumer estandar: requiere el NPU DX-M1.
- Despliegue: `dx_open_vlm` del runtime `dx-open-runtime`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token 424,7 ms, decodificacion 69,46 ms/token (14,40 tok/s) en DX-M1 M.2 con 6 hilos. Codificadores entre 42 y 251 ms en NPU segun modalidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Gemma-4-E2B-DEEPX | no disponible | 320 en ejemplo | DXNN v9 INT8 | Apache 2.0 | DX-M1 NPU |
| google/gemma-4-E2B-it | no disponible | no disponible | safetensors / depende del repo base | Apache 2.0 | GPU / CPU |
| Otras cuantizaciones GGUF del mismo base | no disponible | no disponible | GGUF | segun autor | CPU / GPU consumer |

No se dispone de datos de rendimiento comparables con modelos de la misma categoria en el material proporcionado.

## Limitaciones y advertencias

- La cuantizacion INT8 introduce degradacion frente a FP32 (KL de 0,07926 en WikiText-2, top-1 89,41%); no es equivalente al modelo original.
- La ventana de contexto en el ejemplo publicado es de 320 tokens; no se documenta el maximo real ni comportamiento mas alla.
- Compatibilidad exclusiva con hardware DEEPX DX-M1 y el runtime `dx-open-runtime`; no es portable a otros backends sin reconversion.
- Requiere Ubuntu 26.04 x86-64 con AVX2/FMA; no se documenta soporte en ARM.
- Idiomas soportados no disponibles; no se garantiza calidad multilingue.
- Riesgo de alucinacion inherente al modelo base; las comprobaciones publicadas (30/33) son limitadas.
- El proyecto es comunitario e independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Licencia Apache 2.0 heredada del modelo base, con aviso (NOTICE) adicional del autor; revisar `LICENSE` y `NOTICE` para uso comercial.
- El changelog avisa de que hay que descargar de nuevo en carpeta vacia si el paquete es anterior al 2026-12-27, por el cambio de decodificacion fusionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Gemma-4-E2B-DEEPX
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e2b-deepx/
- Instalador del runtime: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Documentacion de referencia del runtime (vision): https://github.com/XylolabsInc/dx-open-runtime/blob/v0.7.4/docs/runtime-reference.md#gemma-4-vision
- Repositorio de Xylolabs: https://github.com/XylolabsInc
- Licencia del modelo Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Instalador de uv: https://astral.sh/uv/0.14.0/install.sh
