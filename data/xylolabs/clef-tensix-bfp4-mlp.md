# Xylolabs/clef-Tensix-BFP4-MLP

## Resumen

clef-Tensix-BFP4-MLP es una versión cuantizada de Cloudflare/clef distribuida por Xylolabs y empaquetada específicamente para las NPU Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo original es un "decision-model" de clasificación de texto, y esta variante aplica cuantización de bloque en coma flotante (block floating point) para ejecutar inferencia sobre aceleradores Tenstorrent mediante el stack tt-metal/ttnn.

La cuantización es selectiva: las capas MLP se almacenan en formato `bfloat4_b` (BFP4, 4 bits por elemento), las capas de atención y DeltaNet en `bfloat8_b` (BFP8) y el resto de los tensores permanecen en `bf16`. Los pesos se distribuyen como mosaicos Tensix empaquetados (`bfp4-packed/`) que ocupan 23,371 GB en el repositorio, con una divergencia media KL frente a BF16 de 0,00939 medida sobre 44 registros (55 preguntas, entre 152 y 16.384 tokens).

La relevancia práctica reside en que ofrece una implementación funcional de un modelo clasificador sobre hardware Tenstorrent Blackhole con métricas medidas de rendimiento (hasta 2.094,75 tok/s de prefill y 48,42 tok/s sostenidos en decodificación con 4 chips), lo que permite evaluar despliegues de bajo consumo (77,6 W por chip en p300c) fuera del ecosistema GPU convencional. La licencia Apache 2.0 coincide con el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet y MLP (modelo base Cloudflare/clef); pesos cuantizados para Tenstorrent Tensix |
| Parámetros totales | No disponible (el recuento de parámetros del repositorio no está verificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | Hasta 16.384 tokens en los registros de evaluación del benchmark KL |
| Tipos de cuantización | BFP4 (`bfloat4_b`) en MLP; BFP8 (`bfloat8_b`) en atención y DeltaNet; `bf16` en el resto; formato empaquetado de mosaicos Tensix |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en mosaicos Tensix (`bfp4-packed/`); desempacables a BF16 |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef es un decision-model de clasificación de texto. La variante de Xylolabs no reentrena el modelo, sino que aplica cuantización post-entrenamiento con formato de coma flotante por bloques (block floating point) adaptado al hardware Tensix. La asignación de precisiones es jerárquica: los bloques MLP, que concentran la mayor parte de los parámetros, se reducen a 4 bits (`bfloat4_b`); las capas de atención y DeltaNet se mantienen a 8 bits (`bfloat8_b`); y las capas restantes conservan `bf16` para limitar la degradación de la salida.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable es el empaquetado en mosaicos Tensix nativos y el método de cuantización (implementado en `tensix-bfp-gptq`), que permite ejecutar el modelo sobre NPU Tenstorrent con kernels de `tensix-kernels`. Los pesos pueden desempacarse a BF16 mediante el comando `python -m tensix_bfp.packed unpack`.

## Capacidades

- Clasificación de texto (pipeline `text-classification`) y toma de decisiones basada en opciones, con distribución de probabilidad sobre opciones permitidas.
- Evaluación de registros largos: el benchmark KL cubre entradas de entre 152 y 16.384 tokens, lo que indica soporte de contexto largo.
- Ejecución sobre NPU Tenstorrent Wormhole y Blackhole mediante `tt-metal`/`ttnn` y `tensix-runner`.
- Cuantización selectiva por tipo de capa para reducir huella de memoria sin colapsar la calidad (KL media de 0,00939 frente a BF16).
- Soporte de los idiomas inglés y coreano.
- No hay evidencia en la información disponible de soporte de tool calling, modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Clasificación de documentos largos: el modelo procesa registros de hasta 16.384 tokens, por lo que puede clasificar informes, contratos o hilos de conversación sin trocear artificialmente el contenido.
- Despliegue en infraestructura Tenstorrent: útil en entornos con NPU Blackhole o Wormhole donde se busque evitar GPU NVIDIA/AMD y aprovechar el consumo medido (77,6 W por chip en p300c).
- Inferencia de bajo consumo energético: la medición de 4,116 J/tok con un chip Blackhole permite valorar este modelo para despliegues con restricciones de energía.
- Servicio de clasificación multi-idioma inglés/coreano: adecuado para moderación o enrutamiento de contenido procedente de mercados anglófonos y surcoreanos.
- Investigación en cuantización BFP: el repositorio, junto con `tensix-bfp-gptq` y `tensix-kernels`, sirve como base reproducible para comparar técnicas de cuantización de 4 y 8 bits sobre hardware Tenstorrent.
- Evaluación comparativa de precisión: el benchmark KL frente a BF16 (0,00939 de media en 55 preguntas) permite validar si la pérdida de calidad es aceptable antes de migrar a producción.
- Prototipado de modelos de decisión en pipelines de CI: la compatibilidad con `tensix-runner` y el desempacado a BF16 facilitan pruebas de regresión en entornos automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica dos grupos de métricas:

| Métrica | Valor |
|---|---|
| KL media frente a BF16 (BFP4) | 0,00939 |
| Registros evaluados | 44 (55 preguntas) |
| Rango de longitud de entrada | 152 a 16.384 tokens |

Rendimiento medido en Blackhole p300c (límite de placa 180 W, batch 1, decodificación trazada simple, MTP desactivado):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 972,41 | 18,39 | 18,03 | 18,86 | 77,6 | 4,116 |
| bfp4-packed | 2 | 1.426,32 | 28,48 | 28,06 | 29,81 | 143,6 | 4,819 |
| bfp4-packed | 4 | 2.094,75 | 45,60 | 44,98 | 48,42 | 271,3 | 5,602 |

La salida greedy-32 coincide con `transformers` (32/32) y la PCC por capa es igual o superior a 0,999992 en configuraciones de 1, 2 y 4 chips.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Blackhole o Wormhole (Tensor / Tensix cores). No es un modelo pensado para ejecución estándar en GPU.
- Tamaño de pesos: el repositorio ocupa 23,4 GB (pesos empaquetados BFP4/BFP8 en `bfp4-packed/`).
- VRAM estimada: no disponible como cifra específica de GPU; en NPU dependerá de los chips empleados. Con la configuración de 1 chip Blackhole se mide prefill 972,41 tok/s y decodificación 18,39 tok/s.
- GPU recomendadas: no disponible (el empaquetado es específico de Tenstorrent Tensix). La opción de GPU pasaría por desempacar a BF16 y ejecutar con el modelo base Cloudflare/clef.
- Cabe en GPU de consumo: no disponible; el formato no es directamente compatible con CUDA.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` (tt-metal/ttnn 0.83.0), `tensix-bfp-gptq` para desempacar a BF16, y el stack `transformers` para la versión BF16 del modelo base.
- Latencia y rendimiento: ver tabla de benchmarks. Configuración TT-QuietBox 2 con 1, 2 y 4 chips Blackhole.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (decision-models de Cloudflare/clef ni cuantizaciones Tenstorrent equivalentes). El autor referencia "rivals" en `BENCHMARKS.md`, pero el contenido no se ha facilitado.

## Limitaciones y advertencias

- Solo se admite ejecución nativa en NPU Tenstorrent (Wormhole/Blackhole); fuera de ese hardware hay que desempacar a BF16 y usar el modelo base.
- Idiomas limitados a inglés y coreano; el rendimiento en otros idiomas no está evaluado.
- La cuantización BFP4 en capas MLP introduce una divergencia media KL de 0,00939 frente a BF16, que debe validarse en el caso de uso concreto.
- No hay recuento verificado de parámetros ni datos de entrenamiento del modelo base; el tamaño exacto de pesos en BF16 tras desempacar no se detalla.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de robustez o calibración para la versión cuantizada.
- Licencia Apache 2.0: permite uso comercial, pero el autor indica que las modificaciones se documentan en `NOTICE` y los scripts auxiliares en `CODE_LICENSE`; conviene revisar ambos ficheros.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- El repositorio se actualizó por última vez el 2026-12-22 y las métricas de rendimiento corresponden a versiones concretas de `tensix-runner` y `tensix-kernels`, por lo que pueden variar con futuras revisiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-Tensix-BFP4-MLP
- Modelo base Cloudflare/clef: https://huggingface.co/Cloudflare/clef
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/clef-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados (referenciado en la model card): `BENCHMARKS.md` en el repositorio del modelo
