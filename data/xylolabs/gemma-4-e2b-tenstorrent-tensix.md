# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix

## Resumen

Xylolabs/gemma-4-E2B-Tenstorrent-Tensix es una exportación cuantizada y empaquetada en tiles de google/gemma-4-E2B, preparada específicamente para las NPU Tensix de Tenstorrent mediante el runtime tensix-runner (v0.2.0 o superior) y el stack tt-metal/ttnn/tt-forge. El modelo base Gemma 4 E2B es un modelo multimodal any-to-any de Google; esta variante mantiene la interfaz any-to-any pero se distribuye en dos carpetas con formatos de precisión block-floating-point: `bfp4-packed/` (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`) y `bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en `bf16`).

La relevancia de esta ficha radica en su enfoque: no es un GGUF convencional para GPU, sino una cuantización orientada al hardware Tensix con valores de fidelidad medidos (KL media frente a BF16 de 0,03708 en `bfp4` y 0,00151 en `bfp8` sobre 8.176 posiciones de texto inglés y coreano) y benchmarks de rendimiento en Blackhole p300c con mediciones de potencia y energía por token. El repositorio ocupa 10,6 GB y está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base google/gemma-4-E2B, etiquetado como any-to-any) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block-floating-point Tensix: `bfloat4_b`, `bfloat8_b` y `bf16` (dos perfiles: `bfp4-packed` y `bfp8-packed`) |
| Idiomas soportados | No disponible en la model card; las pruebas de KL cubren inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (tile-packed) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo base en la información disponible. La model card indica que este repositorio es una exportación cuantizada de google/gemma-4-E2B con empaquetado en tiles para el formato Tensix y que requiere tensix-runner v0.2.0 o posterior. Las capas se cuantizan de forma selectiva: en `bfp4-packed/` se usa `bfloat4_b` para los bloques MLP y `bfloat8_b` para la atención, manteniendo el resto en `bf16`; en `bfp8-packed/` tanto atención como MLP pasan a `bfloat8_b` y el resto permanece en `bf16`.

No se proporcionan datos sobre volumen de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones del modelo base. El proceso de cuantización se asocia al repositorio XylolabsInc/tensix-bfp-gptq, que incluye utilidades para desempaquetar de vuelta a `bf16` con `python -m tensix_bfp.packed unpack`. La fidelidad de la cuantización se reporta con KL media frente a BF16 sobre 8.176 posiciones: 0,03708 para `bfp4-packed/` y 0,00151 para `bfp8-packed/`.

## Capacidades

- Pipeline declarado any-to-any en Hugging Face, heredado del modelo base; no se detallan modalidades concretas en la model card.
- Generación de texto en inglés y coreano: las pruebas de fidelidad de cuantización se realizaron sobre WikiText-2 test y Wikipedia en coreano, lo que confirma funcionamiento en ambos idiomas.
- Coincidencia con `transformers` en 32 de 32 tokens greedy en las mediciones de Blackhole p300c, con PCC mínimo por capa de 0,999972: la cuantización preserva el comportamiento de decodificación del modelo de referencia en esas pruebas.
- Despliegue en NPU Tensix mediante tt-metal, ttnn y tt-forge, con soporte de paralelismo tensorial TP2 y TP4 con `FABRIC_1D_RING`.
- Soporte de decodificación trazada (traced decode) y kernels optimizados en tensix-runner.
- Tool calling, razonamiento multi-paso, modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de texto en NPU Tenstorrent Blackhole: el modelo se ejecuta en chips Blackhole p300c con rendimiento medido de 98–101 tok/s por token generado (tg128) en configuraciones TP2/TP4, adecuado para entornos donde se busca eficiencia energética en lugar de máximo throughput.
- Despliegue con restricciones de consumo: con 60,8 W en 1c y 0,566 J/tok (`bfp4-packed/`), es apto para servidores de borde o racks con presupuesto térmico y energético estricto.
- Prototipado de aplicaciones any-to-any sobre hardware alternativo: permite evaluar flujos multimodales del modelo base Gemma 4 E2B en tarjetas Tenstorrent sin salir del ecosistema tt-metal.
- Evaluación de fidelidad de cuantización en producción: los perfiles `bfp4` y `bfp8` permiten elegir entre 8,585 GB con KL 0,03708 o 9,364 GB con KL 0,00151, un compromiso útil para pipelines sensibles a la precisión.
- Servicio de generación de texto en inglés y coreano: las pruebas de KL cubren ambos idiomas, por lo que es adecuado para asistentes o resúmenes en esos idiomas con verificación contra la salida BF16.
- Validación de pipelines con tensix-runner en CI: la coincidencia token a token con `transformers` (32/32 en greedy) y la mínima PCC por capa permiten usar el modelo como referencia determinista en pruebas de regresión del runtime.
- Flujos de conversión y descompresión: los pesos se pueden desempaquetar a `bf16` con `tensix_bfp.packed unpack`, útil para análisis offline o para reempaquetar con otras configuraciones de precisión.

## Benchmarks y rendimiento

Fidelidad de la cuantización frente a BF16 (KL media sobre 8.176 posiciones de WikiText-2 test e Wikipedia en coreano):

| Carpeta | Formatos | Tamano (GB) | KL media vs BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16` | 8,585 | 0,03708 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`, resto `bf16` | 9,364 | 0,00151 |

Rendimiento en Blackhole p300c (TT-QuietBox 2, batch 1, decodificacion trazada, ttnn 0.83.0, tensix-runner de 2026-12-17 a 2026-12-18 salvo donde se indica):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c traced `--kernels` | 3.572 | 86,74 | 88,40 | 60,8 | 0,566 |
| `bfp4-packed/` | 2c TP2 traced `--kernels` | 4.726 | 98,48 | 96,24 | 99,6 | 0,833 |
| `bfp4-packed/` | 4c TP4 traced `--kernels` | 4.285 | 98,05 | 97,92 | 174,1 | 1,447 |
| `bfp8-packed/` | 1c traced `--kernels` | 5.122 | 85,16 | 82,19 | 55,6 | 0,556 |
| `bfp8-packed/` | 2c TP2 traced `--kernels` | 5.045 | 97,95 | 92,62 | 105,1 | 0,937 |
| `bfp8-packed/` | 4c TP4 traced `--kernels` | 5.229 | 101,80 | 98,01 | 186,0 | 1,573 |
| `bfp4-packed/` | 1c traced stock (2026-12-12) | 8.024 | 45,1 | 43,9 | 48,6 | 1,08 |
| `bfp8-packed/` | 1c traced stock (2026-12-12) | 7.747 | 42,4 | 41,4 | 54,0 | 1,27 |

Todas las filas coinciden con `transformers` en 32/32 tokens greedy, con PCC mínimo por capa ≥ 0,999972. Las tablas completas están en BENCHMARKS.md del repositorio.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole y Wormhole, según los tags del repositorio); los benchmarks publicados se midieron en Blackhole p300c en TT-QuietBox 2.
- Memoria: el perfil `bfp4-packed/` ocupa 8,585 GB y `bfp8-packed/` 9,364 GB; el repositorio completo pesa 10,6 GB.
- No está pensado para GPU consumer (RTX 4090, etc.) ni para CPU con llama.cpp/Ollama: es un formato específico de tiles Tensix y requiere tensix-runner v0.2.0 o posterior.
- Despliegue soportado: tensix-runner con kernels optimizados (`--kernels`) o modo stock; paralelismo TP2 y TP4 con `FABRIC_1D_RING`.
- Consumo y rendimiento medidos en 1c: 55,6–60,8 W con kernels y 0,556–0,566 J/tok en `--kernels`; en modo stock 48,6–54,0 W pero con la mitad de throughput de decodificación (42,4–45,1 tok/s frente a 85,16–86,74 tok/s).
- Latencia aproximada: en 1c traced `--kernels`, entre 11 y 12 ms por token en decode; en TP2/TP4 baja a unos 10 ms por token con mayor consumo (99,6–186,0 W).
- Escalado: TP2 no mejora sustancialmente el decode respecto a 1c en `--kernels` (98,5 frente a 86,7 tok/s) pero sí el prefill (4.726 frente a 3.572 tok/s); TP4 no añade throughput frente a TP2 y casi duplica el consumo.

## Comparativa con modelos similares

No se dispone de información sobre otros modelos comparables en la información proporcionada. Como referencia, el propio repositorio incluye dos perfiles del mismo modelo:

| Perfil | Tamano | KL media vs BF16 | Decode 1c `--kernels` | Energia 1c |
|---|---:|---:|---:|---:|
| `bfp4-packed/` | 8,585 GB | 0,03708 | 86,74 tok/s | 0,566 J/tok |
| `bfp8-packed/` | 9,364 GB | 0,00151 | 85,16 tok/s | 0,556 J/tok |

La comparativa con alternativas de la misma categoría (otros modelos cuantizados para NPU Tensix o modelos any-to-any de tamaño equivalente) se indica como no disponible.

## Limitaciones y advertencias

- Dependencia estricta de hardware Tenstorrent Tensix y de tensix-runner v0.2.0 o superior: no se puede cargar con `transformers` directamente en formato tile-packed sin desempaquetar antes a `bf16`.
- La model card declara explícitamente que es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- La cuantización `bfloat4_b` introduce un error no trivial (KL 0,03708 frente a 0,00151 en `bfp8`); para tareas sensibles a la precisión conviene validar contra la salida BF16 o usar `bfp8-packed/`.
- Los benchmarks publicados son de batch 1 y decodificación greedy trazada; no hay datos de cargas concurrentes, batch mayor ni contextos distintos de 0 y 4096.
- La fidelidad medida se limita a 32 tokens greedy por fila y a 8.176 posiciones de texto inglés y coreano; el comportamiento en otros idiomas o en entradas multimodales no está verificado en la información disponible.
- No se documentan sesgos ni riesgos de alucinación específicos; el modelo hereda los del base google/gemma-4-E2B, que no están descritos aquí.
- Licencia Apache 2.0 en este repositorio, con cambios listados en NOTICE; conviene revisar también la licencia y términos del modelo base Gemma 4 E2B antes de uso comercial.
- El modo stock es sensiblemente más lento en decode (42–45 tok/s frente a 85–87 tok/s), aunque con menor potencia; elegir `--kernels` si el objetivo es throughput.
- Repositorio con 35 descargas y 0 likes en el momento de la consulta: ecosistema joven y poco validado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e2b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: BENCHMARKS.md dentro del repositorio de Hugging Face
