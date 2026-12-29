# Xylolabs/clairic-Tenstorrent-Tensix

## Resumen

Xylolabs/clairic-Tenstorrent-Tensix es una version cuantizada de Cloudflare/clairic, empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). La cuantizacion emplea formatos de bloque en coma flotante: `bfloat4_b` en las capas MLP, `bfloat8_b` en la atencion y `bf16` en normas y embeddings, con los pesos empaquetados como tiles Tensix en la carpeta `bfp4-packed/`. El repo ocupa 22,4 GB en formato empaquetado.

El modelo resuelve un problema de despliegue: permite ejecutar el base model Cloudflare/clairic sobre aceleradores Tenstorrent mediante el runtime `tensix-runner` y los kernels `tensix-kernels`, sin depender de GPU en el bucle de inferencia. Es relevante ahora porque la cuantizacion BFP4 reduce el peso a 4 bits en el bloque MLP manteniendo una fidelidad medida de KL media 0,02552 frente a BF16 y un Top-1 del 93,65 %, y los datos publicados con Blackhole p300c alcanzan 48,41 tok/s sostenidos en configuracion de 4 chips con 267,7 W.

No hay informacion publicada sobre parametros totales, longitud de contexto, idiomas ni arquitectura interna del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Cloudflare/clairic; formato de pesos Tensix) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4: MLP `bfloat4_b`, atencion `bfloat8_b`, normas y embeddings `bf16`; despaquetado a BF16 opcional |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`); unpack a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base Cloudflare/clairic: no se indica si es transformer denso, MoE o hibrido, ni el numero de parametros, cabezas, capas o la longitud de contexto. Lo que si se documenta es la transformacion aplicada: una cuantizacion post-entrenamiento con forma de bloque en coma flotante (block floating-point) orientada al hardware Tensix, que asigna `bfloat4_b` a las capas MLP, `bfloat8_b` a las capas de atencion y mantiene `bf16` en normas y embeddings. Los pesos resultantes se almacenan como tiles Tensix empaquetados en `bfp4-packed/`.

El proceso de cuantizacion se apoya en la herramienta `tensix-bfp-gptq` (cuantizacion post-entrenamiento de tipo GPTQ sobre bloques BFP) y en `tensix-kernels` para la ejecucion de los kernels sobre TT-NN. No se detallan datos de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. La fidelidad medida frente a BF16 se reporta como KL media de 0,02552 y Top-1 del 93,65 %, con coincidencia greedy-32 de 32/32 frente a transformers y PCC por capa >= 0,999993 en 1, 2 y 4 chips.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`) sobre NPU Tenstorrent Wormhole y Blackhole.
- Decodificacion trazada (`--trace`) con el runtime `tensix-runner`; la model card indica decodificacion plana con MTP desactivado en las mediciones publicadas.
- Despaquetado de pesos a BF16 para inspeccion o conversion con `tensix_bfp.packed unpack`.
- Coincidencia de salida codiciosa con la implementacion de referencia en transformers (32/32 en la prueba reportada).
- No se documentan capacidades de tool calling, agentes, vision, audio, modo thinking ni multilingues en la informacion disponible.

## Casos de uso

- Inferencia de generacion de texto en aceleradores Tenstorrent: el paquete incluye los pesos en tiles Tensix listos para `tensix-runner`, de modo que el despliegue evita la conversion manual de safetensors convencionales a formatos BFP compatibles con `tt-metal`/`ttnn`.
- Servicio de chat o completado en un TT-QuietBox 2 con 4 chips Blackhole: con 48,41 tok/s sostenidos y 267,7 W medidos, es adecuado para cargas interactivas con concurrencia baja (batch 1) donde interesa el consumo energetico por token (5,529 J/tok en 4 chips).
- Evaluacion de fidelidad de cuantizacion en pipelines de investigacion: la disponibilidad de `bfp4-packed` y la ruta de unpack a BF16 permiten comparar KL y Top-1 frente al base model Cloudflare/clairic con la misma infraestructura de kernels.
- Prototipado en preproduccion sobre hardware no NVIDIA: util si el entorno de desarrollo usa Wormhole o Blackhole y se quiere validar el comportamiento del base model antes de migrar a otro backend.
- Integracion en agentes de codificacion: la model card propone un prompt de arranque para que un agente ejecute el modelo en `tensix-runner`, lo que sirve como caso de automatizacion de entornos de prueba, no como capacidad de tool calling del modelo.
- Analisis de rendimiento y eficiencia energetica de precisiones bajas: los datos de prefill pp512 (2.095,03 tok/s en 4 chips) y decode d4096 (44,99 tok/s) sirven para comparar configuraciones de 1, 2 y 4 chips antes de fijar un dimensionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Los unicos datos numericos son de fidelidad de cuantizacion y de rendimiento en hardware Tenstorrent Blackhole.

Fidelidad del paquete `bfp4-packed/` frente a BF16:

| Metrica | Valor |
|---|---|
| KL media a BF16 | 0,02552 |
| Top-1 (%) | 93,65 |
| Coincidencia greedy-32 | 32/32 |
| PCC por capa | >= 0,999993 (1, 2 y 4 chips) |

Rendimiento en Blackhole p300c (limite de placa 180 W, batch 1, decodificacion trazada con MTP desactivado, TT-NN 0.83.0):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 967,24 | 17,91 | 17,64 | 18,75 | 77,5 | 4,132 |
| 2 | 1.420,54 | 28,45 | 28,08 | 29,82 | 144,9 | 4,858 |
| 4 | 2.095,03 | 45,52 | 44,99 | 48,41 | 267,7 | 5,529 |

Las mediciones usan el codigo fuente de `tensix-runner` de 2026-12-15 (1 chip) y 2026-12-17 (2 y 4 chips) con `tensix-kernels` de 2026-12-14.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole. No se documenta ejecucion en GPU.
- Tamano de pesos empaquetados: 22,4 GB en `bfp4-packed/`; la copia despaquetada a BF16 ocupa mas espacio (no se da la cifra exacta).
- Perfil de pruebas publicado: Blackhole p300c con limite de placa de 180 W, en configuraciones de 1, 2 y 4 chips (TT-QuietBox 2). La energia por token empeora al crecer el numero de chips (4,132 J/tok con 1 chip frente a 5,529 J/tok con 4).
- Despliegue: `tensix-runner` (v0.4.0 y posteriores) con `tensix-kernels`, sobre TT-NN 0.83.0. Opciones de despliegue alternativas como vLLM, llama.cpp, Ollama o TGI no estan documentadas para estos pesos.
- La primera ejecucion compila los kernels y es mas lenta.
- Latencia y throughput: prefill pp512 de 967,24 tok/s (1 chip) y 2.095,03 tok/s (4 chips); decode tg128 de 17,91 a 45,52 tok/s segun numero de chips.
- No cabe en GPU de consumo como RTX 4090 porque el formato de pesos es especifico de Tensix (`bfp4-packed/`).

## Comparativa con modelos similares

| Modelo | Relacion | Formato de pesos | Cuantizacion | Licencia | Contexto |
|---|---|---|---|---|---|
| Cloudflare/clairic | Modelo base | no disponible en esta informacion | BF16 (original) | Apache 2.0 | no disponible |
| Xylolabs/clairic-Tenstorrent-Tensix | Cuantizado sobre c) | tiles Tensix en `bfp4-packed/` | BFP4 (MLP `bfloat4_b`, atencion `bfloat8_b`) | Apache 2.0 | no disponible |

No se han encontrado en la informacion proporcionada otros modelos de la misma categoria ni alternativas cuantizadas comparables para comparar parametros, contexto, rendimiento o disponibilidad. La unica comparacion directa citada es la del paquete frente a su base model en BF16, con los valores de KL y Top-1 indicados en la seccion de benchmarks.

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas, longitud de contexto ni riesgos de alucinacion del base model, por lo que no se pueden evaluar en esta ficha.
- La cuantizacion introduce deriva: Top-1 del 93,65 % frente a BF16 implica que una fraccion de las predicciones difiere del modelo original; las evaluaciones de calidad del paquete deben hacerse con la referencia BF16.
- Los pesos estan empaquetados en tiles Tensix y requieren la ruta de unpack a BF16 para usarse fuera de `tt-metal`/`ttnn`; no son un checkpoint GGUF ni safetensors estandar ejecutable directamente en otro runtime.
- El proyecto es una iniciativa comunitaria independiente: no esta afiliado a Tenstorrent Inc. y los nombres Tenstorrent, Tensix, Blackhole y Wormhole son marcas de esa empresa.
- Licencia Apache 2.0 compatible con uso comercial; las modificaciones deben reflejarse en el fichero `NOTICE`, tal como indica la model card.
- Las cifras de rendimiento son de batch 1 y decodificacion trazada sin MTP; el throughput en batch mayor o con MTP activado no se publica.
- No hay documentacion sobre soporte de tool calling, agentes, vision ni audio; asumir esas capacidades no es correcto.
- Las mediciones corresponden a versiones concretas de `tensix-runner`, `tensix-kernels` y TT-NN 0.83.0; otras versiones pueden variar en rendimiento y coincidencia numerica.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/despaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/clairic-tenstorrent-tensix/
- Detalles de benchmarks del repositorio: `BENCHMARKS.md` (en la propia pagina del modelo)
