# Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix

## Resumen

Gemma 4 26B A4B IT Tenstorrent Tensix es una exportación cuantizada del modelo multimodal google/gemma-4-26B-A4B-it, realizada por Xylolabs para ejecutarse en aceleradores NPU Tensix de Tenstorrent (Blackhole y Wormhole). El modelo base es un transformer de tipo Mixture of Experts (MoE) con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, orientado a tareas de imagen-texto-a-texto (image-text-to-text).

La contribución principal de esta ficha no es el modelo base, sino el formato de pesos: empaquetado por bloques tile-packed en los tipos de datos de bloque `bfloat4_b` y `bfloat8_b` nativos de Tensix, con el resto de componentes (routers, head, visión y capas no cuantizadas) en `bf16`. El repositorio ofrece dos carpetas descargables: `bfp4-packed/` (17,926 GB, cuantización de 4 bits) y `bfp8-packed/` (30,168 GB, cuantización de 8 bits).

Es relevante porque permite desplegar un MoE multimodal de 26B en hardware Tenstorrent con consumo energético medido por debajo de 200 W en configuraciones de 1 a 4 chips, algo relevante para despliegue en edge y entornos con presupuesto térmico restringido. Requiere `tensix-runner` v0.2.0 o superior y `tensix-kernels` v0.2.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, multimodal (image-text-to-text) |
| Parametros totales | 26B (según el identificador del modelo base) |
| Parametros activos | Aproximadamente 4B (indicado por el sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (carpeta `bfp4-packed/`) y `bfloat8_b` (carpeta `bfp8-packed/`); componentes no cuantizados en `bf16` |
| Idiomas soportados | no disponible en la ficha; los benchmarks de KL se miden sobre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (tile-packed), `bf16` en las partes no cuantizadas |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base google/gemma-4-26B-A4B-it: un transformer MoE con 26B de parámetros totales y unos 4B activos por token, con capacidad de entrada de imagen y texto (pipeline `image-text-to-text`). La cuantización aplicada sobre esa arquitectura afecta a las capas de atención, MLP y expertos enrutados, que se almacenan en `bfloat4_b` o `bfloat8_b` con disposición de tiles Tensix; los routers, la cabeza de salida, el codificador de visión y el resto de capas permanecen en `bf16`. Esto último explica que el modelo siga siendo multimodal aun con expertos en 4 bits.

El proceso de cuantización corresponde a un esquema de bloques de punto flotante (block floating point, BFP) con GPTQ, según la documentación del proyecto `tensix-bfp-gptq`. El autor reporta métricas de fidelidad frente al modelo base sobre 8.048 posiciones de chat en inglés y coreano (WikiText-2 de test y Wikipedia en coreano): la variante `bfp4-packed/` obtiene una KL media de 0,14638 y un top-1 del 87,24 %, mientras que `bfp8-packed/` alcanza una KL media de 0,00804 y un top-1 del 96,97 %. No consta información sobre el dataset de entrenamiento del modelo base, el número de tokens vistos, la composición del corpus ni la existencia de fases de RLHF o DPO en la información disponible.

## Capacidades

- Generación multimodal de texto a partir de imagen y texto (`image-text-to-text`): admite entradas de imagen (`--image` en `tensix-runner` v0.2.0).
- Generación de texto autoregresiva con decodificación en modo `plain decode` por defecto y kernels trazados (`--kernels`), con soporte de ejecución eager o traced (se reporta equivalencia eager/traced en 32/32 casos sobre 2 y 4 chips).
- Razonamiento y conversación multi-turno como modelo instruct (`-it`).
- Ejecución distribuida en paralelo de tensor (TP2 y TP4) sobre 2 y 4 chips Tensix.
- Capacidad multilingüe: no documentada en la ficha; las métricas de fidelidad de cuantización se calculan sobre inglés y coreano, lo que confirma soporte para estos dos idiomas pero no su cobertura completa.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o modo de razonamiento extendido específicas.

## Casos de uso

- Inferencia multimodal en edge con presupuesto térmico limitado: con 65,2 W medidos en un solo chip Blackhole p300c y 88,67 tok/s en tg128 d0, el modelo encaja en despliegues con refrigeración pasiva o cajas TT-QuietBox de 180 W TDP donde no caben GPUs de datacenter.
- Prototipado de asistentes visuales en hardware Tenstorrent: el uso de `tensix-runner run <carpeta> --image` permite procesar imagen y texto sin depender de CUDA, útil para equipos que validan cargas multimodales sobre Wormhole o Blackhole.
- Evaluación de cuantización bfloat4 frente a bfloat8: el propio autor publica tablas de KL y top-1 y métricas de prettiness/PCC por capa (mínimo 0,999774–0,999984), lo que permite usar el modelo como banco de pruebas para medir pérdida de calidad de BFP en MoE.
- Servicios de generación con requisito de bajo consumo energético: los datos de energía por token (0,662 J/tok en 1 chip bfp4) hacen viable dimensionar soluciones por vatio frente a alternativas en GPU para throughput moderado (menos de 130 tok/s sostenidos).
- Generación de respuestas conversacionales en inglés y coreano: combinando el top-1 del 96,97 % en `bfp8-packed/` sobre posiciones de WikiText-2 y Wikipedia en coreano, es una opción razonable para asistentes de texto en esos dos idiomas con pérdida mínima respecto al base.
- Despliegue escalado por TP4 para mayor throughput: con 4 chips bfp8 se alcanzan 3.219 tok/s de prefill (pp512) y 108,94 tok/s sostenidos, adecuado para servir peticiones concurrentes en un clúster Tenstorrent interno sin GPU.
- Integración en pipelines con `transformers`: la librería declarada es `transformers`, con pesos safetensors, lo que facilita cargas e inspecciones del checkpoint en entornos Python aunque la ejecución optimizada requiera `tensix-runner`.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización y rendimiento en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 2.676 | 88,67 | 79,07 | 98,52 | 65,2 | 0,662 |
| bfp4-packed | 2 (TP2) | 2.611 | 92,74 | 87,29 | 115,86 | 109,8 | 0,948 |
| bfp4-packed | 4 (TP4) | 3.004 | 94,99 | 95,76 | 122,82 | 200,6 | 1,633 |
| bfp8-packed | 2 (TP2) | 2.874 | 93,38 | 88,02 | 102,04 | 118,6 | 1,162 |
| bfp8-packed | 4 (TP4) | 3.219 | 96,00 | 92,03 | 108,94 | 205,5 | 1,887 |

| Carpeta | Tamaño (GB) | KL media | Top-1 (%) |
|---|---:|---:|---:|
| bfp4-packed | 17,926 | 0,14638 | 87,24 |
| bfp8-packed | 30,168 | 0,00804 | 96,97 |

Las métricas KL y top-1 se evalúan sobre 8.048 posiciones de chat en inglés y coreano (WikiText-2 test y Wikipedia en coreano). La concordancia entre ejecución eager y trazada se reporta como 32/32 en 2 y 4 chips, con PCC mínimo por capa entre 0,999774 y 0,999984. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/ memoria del acelerador: no aplica VRAM; los pesos pesan 17,926 GB (`bfp4-packed/`) y 30,168 GB (`bfp8-packed/`) en disco, sin cuantizar a bf16 el primer contenedor ocupa del orden de un múltiplo de esa cifra (no desglosado). El repo completo ocupa 44,0 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole y Wormhole). Los benchmarks se midieron en Blackhole p300c dentro de TT-QuietBox 2 con 180 W TDP.
- Configuraciones verificadas: 1 chip, 2 chips (TP2) y 4 chips (TP4). No hay datos publicados para Wormhole ni para más de 4 chips.
- Cabe en GPU consumer: no, este checkpoint no está pensado para CUDA; está empaquetado en tiles Tensix y requiere `tensix-runner`.
- Software: `tensix-runner` v0.2.0 o superior, `tensix-kernels` v0.2.0 o superior para `bfp8-packed/`, `ttnn 0.83.0`, y `tensix-bfp-gptq` para descomprimir a `bf16` con `python -m tensix_bfp.packed unpack`.
- Latencia y throughput: prefill pp512 entre 2.611 y 3.219 tok/s según configuración; decodificación entre 79,07 y 96,00 tok/s a 128 tokens; consumo entre 65,2 y 205,5 W; energía entre 0,662 y 1,887 J por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-26B-A4B-it Tenstorrent Tensix | 26B totales / ~4B activos | no disponible | bfloat4_b, bfloat8_b (BFP bloque, GPTQ) | Apache 2.0 | Hugging Face, ejecución con tensix-runner |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | no disponible | bf16 original | Apache 2.0 (según checkpoint derivado) | Hugging Face |
| Otras exportaciones cuantizadas de modelos gemma 4 | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparador documentado en la información disponible es el modelo base. No consta en la ficha información de benchmarks del base en paralelo, por lo que la comparación de calidad solo puede hacerse mediante la KL y el top-1 frente a las distribuciones del modelo original, tal y como reporta el autor (0,00804 de KL y 96,97 % de top-1 para la variante de 8 bits).

## Limitaciones y advertencias

- Riesgo de degradación por cuantización: en `bfp4-packed/` la KL media asciende a 0,14638 y el top-1 baja al 87,24 %, pérdida notable frente al 96,97 % de `bfp8-packed/`. Para tareas sensibles conviene usar la variante de 8 bits o la descomprimida a `bf16`.
- Hardware específico: el repo no funciona en GPU NVIDIA/AMD ni en CPU con la pila habitual; requiere Tensix, `tensix-runner` y los kernels correspondientes. El pipeline `transformers` declarado no garantiza inferencia funcional fuera de Tenstorrent.
- Cobertura idiomática: los benchmarks de fidelidad solo cubren inglés y coreano; no hay evidencia publicada del rendimiento en castellano ni en otros idiomas.
- No consta longitud de contexto, ventana de atención ni esquema de RoPE del modelo base en la información disponible, lo que impide dimensionar usos de contexto largo.
- No se documentan capacidades de tool calling, agentes, sesgos conocidos o políticas de uso responsable en la info disponible, pese a tratarse de un modelo instruct.
- Proyecto comunitario: Xylolabs indica que no está afiliado ni avalado por Tenstorrent Inc.; los nombres Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; conviene validar estabilidad de kernels y reproducibilidad antes de llevarlo a producción.
- La licencia Apache 2.0 se aplica al checkpoint derivado; verificar los términos del modelo base google/gemma-4-26B-A4B-it antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Cuantización BFP/GPTQ y herramientas de desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: archivo `BENCHMARKS.md` dentro del repositorio del modelo
