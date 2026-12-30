# Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP es una cuantización de Qwen2.5-7B-Instruct (desarrollado por Alibaba Qwen) publicada por Xylolabs, empaquetada en tiles Tensix con precisión block floating point para ejecutarse en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El propósito es doble: reducir el peso del modelo sobre NPU Tensix y proporcionar un único artefacto de precisión por carpeta para despliegue determinista en hardware Tenstorrent.

El modelo sigue la arquitectura transformer del Qwen2.5-7B-Instruct base, con aproximadamente 7.600 millones de parámetros, pero aquí el foco está en la cuantización: MLP en `bfloat4_b`, atención en `bfloat8_b` y el resto en `bf16`. La carpeta `bfp4-packed` ocupa 6,269 GB desplagada, con una divergencia media KL de 0,0470 frente a BF16 medida sobre 16.104 posiciones.

Su relevancia actual está en ser una alternativa práctica para equipos que evalúan inferencia de LLMs sobre hardware no-GPU, con benchmarks publicados de throughput, consumo y energía en Blackhole, además de instrucciones de reproducción con `tensix-runner`. La licencia Apache 2.0 coincide con el modelo base, por lo que el uso comercial está permitido sujeta a las condiciones de dicha licencia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen2.5-7B-Instruct), empaquetado en tiles Tensix |
| Parametros totales | No disponible (el base Qwen2.5-7B-Instruct declara 7,6B; ver card base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en esta ficha (consulta la card de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | BFP4: MLP `bfloat4_b`, atención `bfloat8_b`, resto `bf16`; BFP8: atención y MLP `bfloat8_b`, resto `bf16` |
| Idiomas soportados | en (etiqueta de la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`), con conversión a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento de Qwen/Qwen2.5-7B-Instruct. La conversión se realiza con `tensix-bfp-gptq`, que aplica cuantización GPTQ combinada con formatos block floating point (`bfloat4_b`, `bfloat8_b`) y empaqueta los tensores en tiles compatibles con TT-NN y `tt-metal`. En la variante BFP4, las capas MLP usan 4 bits por bloque y la atención usa 8 bits por bloque; el resto de los pesos queda en `bf16`. En la variante BFP8, atención y MLP usan 8 bits por bloque y el resto queda en `bf16`.

No se informa de un entrenamiento adicional del modelo base; se trata de un proceso de cuantización y empaquetado. La divergencia promedio KL frente a BF16 se mide sobre 16.104 posiciones (test de WikiText-2 e Wikipedia en coreano): 0,0470 para BFP4 y 0,00158 para BFP8. En la ficha se indica que la decodificación greedily coincide con `transformers` en 31/32 tokens para BFP4 en 1, 2 y 4 chips, y 32/32 para BFP8, con un mínimo de PCC por capa de 0,999813.

## Capacidades

- Generación de texto en inglés conforme al modelo base Qwen2.5-7B-Instruct (traducción, resumen, QA, redacción).
- Razonamiento matemático y de sentido común heredado del modelo base, sujeto a la degradación por cuantización BFP4/BFP8.
- Generación de código y diálogo instructivo (siguindo las capacidades del Qwen2.5-7B-Instruct original).
- Ejecución en NPUs Tenstorrent Tensix mediante `tensix-runner`, `tt-metal` y `ttnn`.
- Inferencia con decodificación trazada (traced decode) y soporte de multi-chip (hasta 4 chips Blackhole en los benchmarks publicados).
- Conversión a BF16 para inspección o reutilización mediante `tensix_bfp.packed unpack`.

## Casos de uso

- Inferencia en NPUs Tenstorrent: desplegar Qwen2.5-7B-Instruct en TT-QuietBox 2 con Blackhole p300c usando `bfp4-packed/`, con un throughput sostenido medido de 57,98 tok/s en 1 chip y 102,11 tok/s en 4 chips, con un consumo de 75,6 W y 214,9 W respectivamente.
- Servicios de bajo consumo energético: cuando la eficiencia por token es crítica, BFP4 reduce la energía a 1,305 J/token con 1 chip frente a 1,542 J/token del BFP8, útil en despliegues con restricción de potencia (por ejemplo, 180 W TDP por chip).
- Evaluación de cuantización en investigación: comparar BFP4 frente a BFP8 frente a BF16 con la métrica de KL proporcionada (0,0470 y 0,00158) para calibrar el compromiso precisión/rendimiento.
- Prototipado en NPU sin dependencia de GPU: usar `tensix-runner` y `tensix-kernels` (v0.4.0) para ejecutar prompts simples y añadir el modelo a pipelines de prueba con decodificación greedy.
- Asistentes conversacionales en inglés en entornos embebidos: aprovechar Qwen2.5-7B-Instruct para QA y redacción con ventanas de decodificación largas (d4096 medido a 54,28 tok/s en BFP4 con 1 chip).
- Integración en oTensix: referenciar el modelo como `qwen2.5:7b` dentro de oTensix para flujos de despliegue gestionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La ficha únicamente aporta métricas de cuantización (KL a BF16) y de rendimiento en Blackhole p300c (180 W TDP, batch 1, MTP off):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| `bfp4-packed/` | 2 | 6.781,93 | 77,46 | 71,05 | 79,50 | 122,5 | 1,540 |
| `bfp4-packed/` | 4 | 9.213,78 | 99,10 | 88,21 | 102,11 | 214,9 | 2,104 |
| `bfp8-packed/` | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |
| `bfp8-packed/` | 2 | 6.129,51 | 62,56 | 58,91 | 65,72 | 132,7 | 2,019 |
| `bfp8-packed/` | 4 | 7.534,28 | 86,60 | 76,21 | 87,88 | 225,2 | 2,562 |

Además, la ficha indica consistencia con `transformers` en decodificación greedily: 31/32 tokens para BFP4 en 1, 2 y 4 chips y 32/32 para BFP8, con un PCC mínimo por capa de 0,999813.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole). No se proporciona VRAM estimada porque el despliegue es sobre NPU; el tamaño de las carpetas empaquetadas es de 6,269 GB (BFP4) y 9,121 GB (BFP8).
- GPU no aplica: este artefacto no está destinado a inferencia en GPU. No se proporcionan requisitos de VRAM ni GPUs recomendadas (A100, H100, RTX 4090, etc.).
- Consumer GPU: no disponible; el modelo está empaquetado para tiles Tensix y requiere el stack TT.
- Opciones de despliegue: `tensix-runner` (branch v0.4.0 de `tensix-kernels`), `tt-metal`, `ttnn`, `tt-forge` y `oTensix` (nombre corto `qwen2.5:7b`). La conversión a BF16 se realiza con `tensix_bfp.packed unpack`.
- Latencia/throughput: ver tabla de benchmarks. La primera ejecución compila kernels y es más lenta. Medido en Blackhole p300c con TT-NN 0.83.0 y el código fuente de tensix-runner de 2026-12-15 a 2026-12-18.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP | Base Qwen2.5-7B (≈7,6B) | No disponible | BFP4/BFP8 empaquetado Tensix | Apache 2.0 | Hugging Face + `tensix-runner` |
| Qwen/Qwen2.5-7B-Instruct (base) | ≈7,6B | No disponible en esta ficha | BF16 safetensors | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP8 (carpeta `bfp8-packed/`) | Base Qwen2.5-7B (≈7,6B) | No disponible | BFP8 empaquetado Tensix | Apache 2.0 | Misma ficha del repo |

No se conocen, en la información disponible, otras alternativas cuantizadas para NPU Tensix directamente comparables.

## Limitaciones y advertencias

- La ficha etiqueta el modelo con idioma `en`; aunque la medición de KL incluye coreano, no se garantiza calidad multilingüe.
- Riesgo de alucinación inherente al modelo base Qwen2.5-7B-Instruct; la cuantización BFP4 introduce degradación adicional (KL medio 0,0470 frente a 0,00158 de BFP8).
- Requiere hardware Tenstorrent y el stack TT; no es directamente ejecutable en GPU con `transformers` sin convertir antes a BF16 con `tensix-bfp-gptq`.
- La primera ejecución compila kernels y es sensiblemente más lenta.
- El modelo está pensado para batch 1; los benchmarks publicados son batch 1 y MTP off, por lo que el rendimiento con lotes mayores no está cuantificado.
- Proyecto comunitario independiente: no afiliado, avalado ni patrocinado por Tenstorrent Inc. Las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a sus titulares.
- Licencia Apache 2.0 (misma que el base): se permite uso comercial sujeto a las condiciones de la licencia. Las modificaciones respecto al modelo base se documentan en `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels (v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Cuantización/empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
