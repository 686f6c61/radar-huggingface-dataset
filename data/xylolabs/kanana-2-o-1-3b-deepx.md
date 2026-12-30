# Xylolabs/kanana-2-o-1.3b-DEEPX

## Resumen

kanana-2-o-1.3b-DEEPX es un paquete de pesos cuantizados en INT8 y compilados en formato DXNN v9 para la NPU DEEPX DX-M1, derivado del modelo multimodal kakaocorp/kanana-2-o-1.3b de Kakao. Lo publica Xylolabs bajo el repositorio Xylolabs/kanana-2-o-1.3b-DEEPX y se ejecuta mediante el runtime dx-open-runtime, que permite inferencia local de las tres modalidades (texto, vision y audio) sobre hardware de borde.

El modelo base es un modelo omnimodal de 1.3b parametros con soporte para koreano e ingles, según las etiquetas del repositorio. El paquete DEEPX incluye el decodificador de texto, la torre de vision y la torre de audio, distribuidas en 432 grafos de NPU. El repositorio ocupa 3.0 GB y fue creado el 14 de diciembre de 2026, con una actualizacion el 29 de diciembre de 2026.

Su relevancia actual reside en que demuestra la portabilidad de un modelo multimodal de 1.3b a un acelerador de borde con capacidad de inferencia en tiempo real: 19.12 tok/s de decodificacion de texto en un DX-M1 M.2 y 288.2 ms para codificar 11 segundos de audio, manteniendo una fidelidad muy alta respecto al modelo FP32 (KL de 0.005708 en WikiText-2 y coseno de 0.999242 en el codificador de audio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal omnimodal (decodificador de texto, torre de vision y torre de audio) cuantizado en INT8 y empaquetado como DXNN v9 |
| Parametros totales | 1.3b (modelo base kakaocorp/kanana-2-o-1.3b) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de quickstart usa ctx 512 y max-new 128) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Ingles y koreano (etiqueta korean; el benchmark reporta respuestas EN/KO) |
| Licencia | kanana-open-license (Kanana Open License Agreement, de kakaocorp/kanana-2-o-1.3b) |
| Formato de pesos | DXNN v9 (pack de dx-open-runtime); no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base kanana-2-o-1.3b es un modelo omnimodal con tres torres: un decodificador de texto, un codificador de vision y un codificador de audio. El paquete DEEPX cuantiza el conjunto a INT8 y lo compila en 432 grafos de NPU para el chip DEEPX DX-M1, ejecutandose a traves de dx-open-runtime. El front-end de audio incorpora dos de sus tres convoluciones en el NPU (carpeta audio_front), segun el changelog del 25 de diciembre de 2026.

La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO. Si se documenta el proceso de conversión: la cuantizacion INT8 preserva la calidad del modelo FP32 con un KL de 0.005708 en WikiText-2 (94.96% top-1, PPL 35.597) y un KL de 0.004941 en chat (93.95% top-1). Las respuestas greedy en ingles y koreano son identicas al BF16 (28/33 en ambos casos), y la salida del codificador de audio tiene un coseno de 0.999242 frente a FP32 sobre 139 tokens de prueba. El codificador de audio no es bit-identico a la version anterior: en una prueba de 120 clips simulados se observaron diferencias en 12 transcripciones (4 en palabras).

## Capacidades

- Generacion de texto en ingles y koreano, con calidad de respuesta equiparable al modelo BF16 (28/33 en respuestas greedy).
- Comprension de imagen mediante el codificador de vision en NPU (coseno de 0.989223 frente a FP32 sobre 4 imagenes COCO).
- Reconocimiento de voz y comprension de audio: entrada de log-mel 128 x frames, con 3.76% de errores en 120 clips simulados (frente a 3.84% del modelo FP32).
- Inferencia multimodal completa sobre NPU de borde con el runtime dx-open-runtime.
- Ejecucion en modo prefill y decodificacion incremental (parametros --prefill, --ctx, --max-new).
- Insercion de embeddings personalizados mediante --embeds y --splice-token.
- No se documenta en la model card soporte de tool calling, function calling, modo de razonamiento extendido ni capacidades adicionales de agentes.

## Casos de uso

- Asistentes de voz en dispositivos de borde: el modelo codifica 11 segundos de audio en 288.2 ms sobre DX-M1, lo que permite transcribir y responder en tiempo real sin salir del dispositivo.
- Traduccion y atencion al cliente en koreano e ingles: con 19.12 tok/s de decodificacion y respuestas greedy equivalentes al modelo BF16, es viable en terminales de atencion en kioscos o equipos de mostrador.
- Procesado visual en el borde: descripcion de imagenes o extraccion de informacion de fotos de producto con una huella de memoria de 0.100 GiB para el codificador de vision.
- Aplicaciones de accesibilidad multimodal: transcripcion de audio y analisis de imagen en paralelo para entornos con conectividad limitada, usando el runtime local y sin acceso a la nube.
- Pipelines de automatizacion industrial con NPU: integracion mediante los ejecutables compilados (dxm1_new_rt, kanana_vis_enc, kanana_aud_enc) en cadenas de captura y respuesta de baja latencia.
- Prototipado e investigacion sobre cuantizacion de modelos multimodales en hardware especifico, aprovechando los benchmarks publicados de fidelidad frente a FP32 y los datos cruzados de NPU del repositorio npu-benchmarks.

## Benchmarks y rendimiento

Entorno de medida segun la model card: DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X y dxm1-open 3.2.2, con 128 tokens de entrada y salida para texto.

| Metrica | Valor |
|---|---|
| Memoria DX-M1 en decodificacion de texto | 1.212 GiB (2.269 GiB con prefill) |
| Memoria vision / audio | 0.100 GiB / 0.132 GiB |
| TTFT / velocidad de decodificacion de texto | 840.68 ms / 19.12 tok/s |
| WikiText-2 KL frente a FP32 | 0.005708 (94.96% top-1, PPL 35.597) |
| Chat KL frente a FP32 | 0.004941 (93.95% top-1) |
| Respuestas greedy EN/KO (--prefill) | 28/33 (BF16: 28/33) |
| Coseno de vision frente a FP32 | 0.989223 (4 imagenes COCO) |
| Coseno de audio frente a FP32 | 0.999242 (139 tokens) |
| Encoder de audio, 11 s de habla | 288.2 ms (fw 2.8.1, dxm1-open 3.2.3, 6 hilos) |
| Voz a texto, 120 clips simulados | 3.76% de errores (FP32: 3.84%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 (el benchmark usa un modulo M.2 por PCIe 3.0 x4). La model card no indica compatibilidad con otras NPU de DEEPX.
- Huella de memoria en DX-M1: 1.212 GiB en decodificacion de texto, 2.269 GiB con prefill, 0.100 GiB en vision y 0.132 GiB en audio.
- GPU convencionales (A100, H100, RTX 4090): no se documenta ejecucion en GPU; el paquete es DXNN v9 y depende de dx-open-runtime.
- Despliegue: dx-open-runtime con el driver dxm1-open; los ejecutables se compilan con g++ (C++20, -O3, OpenMP) a partir de dxm1_new_rt, kanana_vis_enc y kanana_aud_enc.
- Ruta de inferencia: la guia de inicio incluye la descarga del repositorio con hf, la compilacion del runtime, la tokenizacion con tokenizers<1 y la ejecucion con --pack y --graphs.
- Latencia y throughput conocidos: TTFT de 840.68 ms y 19.12 tok/s en texto; 288.2 ms para el encoder de audio con 6 hilos.
- Repositorio: 3.0 GB de tamano total.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y backend | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Xylolabs/kanana-2-o-1.3b-DEEPX | 1.3b | no disponible | DXNN v9 INT8, dx-open-runtime | kanana-open-license | 19.12 tok/s, KL 0.005708 en WikiText-2 |
| kakaocorp/kanana-2-o-1.3b | 1.3b | no disponible | pesos originales (precisión no disponible) | kanana-open-license | no disponible en la informacion proporcionada |
| Alternativas de ~1.3b en formato de borde | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y a su derivado cuantizado. No se dispone de datos sobre otras alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia kanana-open-license es de tipo "other" y remite al Kanana Open License Agreement de kakaocorp/kanana-2-o-1.3b; es necesario revisar el archivo LICENSE y NOTICE antes de cualquier uso comercial o redistribucion.
- El uso debe cumplir las leyes aplicables y las Guidelines for Responsible AI de Kakao, obligacion que se extiende a cualquier tercero que reciba los archivos.
- El paquete esta compilado especificamente para la NPU DEEPX DX-M1 y el runtime dx-open-runtime: no es portable a GPU o CPU sin conversion adicional.
- El codificador de audio no es bit-identico a la version anterior; en 12 de 120 clips simulados las transcripciones pueden diferir (4 en palabras), lo que puede afectar a pipelines que asuman salidas deterministas.
- La model card no documenta la longitud de contexto maxima, la composicion del corpus de entrenamiento ni sesgos conocidos.
- El soporte linguistico documentado se limita a ingles y koreano; no hay datos de rendimiento en castellano.
- El proyecto es una iniciativa comunitaria de Xylolabs, sin afiliacion ni respaldo de DEEPX Co., Ltd.; las marcas DEEPX y DX-M1 pertenecen a DEEPX.
- Riesgo de alucinacion y comportamiento en dominios abiertos: no se documentan evaluaciones de seguridad ni de generacion de codigo o matematicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-DEEPX
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-deepx/
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dx-open-driver: https://github.com/XylolabsInc/dx-open-driver
- Benchmarks cruzados de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guidelines for Responsible AI de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Archivo BENCHMARKS.md: en la raiz del repositorio del modelo (no se proporciona URL directa)
- Archivo LICENSE y NOTICE: en la raiz del repositorio del modelo (no se proporciona URL directa)
- Paper o blog asociado: no disponible en la informacion proporcionada
