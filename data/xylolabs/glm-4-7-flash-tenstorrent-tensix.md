# Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix

## Resumen

GLM-4.7-Flash-Tenstorrent-Tensix es una cuantización de zai-org/GLM-4.7-Flash empaquetada en formato de tiles para aceleradores Tenstorrent Tensix, publicada por Xylolabs. El modelo base es una arquitectura GLM-4 MoE lite (etiqueta `glm4_moe_lite`) orientada a generación de texto en inglés y chino, y esta variante redistribuye los pesos en block-floating-point (`bfloat4_b`) para su ejecución en hardware Blackhole mediante la pila `tt-metal`, `ttnn` y `tt-forge`.

El repositorio ocupa 20,7 GB en disco y se distribuye en un único directorio `bfp4-packed/` con 20,691 GB de pesos empaquetados. La cuantización cubre MLA, MLP denso, MLP enrutado y MLP compartido en `bfloat4_b`, manteniendo el resto en `bf16`/`float32`. La pérdida medida frente a BF16 es de KL 0,093059 sobre 16.288 posiciones de inglés y coreano.

Su relevancia radica en que permite ejecutar un modelo MoE de gran tamaño en hardware Tenstorrent de consumo/estación (TT-QuietBox 2 con chips Blackhole `p300c`) sin GPU NVIDIA, con rendimiento medido de hasta 56,52 tok/s en decodificación trazada con TP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia GLM-4, etiqueta `glm4_moe_lite`) con MLA |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas usan `max_seq=4224`) |
| Tipos de cuantizacion | Block-floating-point `bfloat4_b` en MLA, MLP denso, MLP enrutado y MLP compartido; resto en `bf16`/`float32` |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles (`bfp4-packed/`); desempaquetables a BF16 para Transformers |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada del GLM-4.7-Flash de zai-org, una arquitectura de mezcla de expertos (MoE) con atención multi-cabeza latente (MLA). Xylolabs no ha entrenado el modelo desde cero: ha aplicado un esquema de cuantización block-floating-point con formato `bfloat4_b` sobre los bloques de MLA y de las capas MLP (densas, enrutadas y compartidas), dejando el resto de tensores en `bf16` o `float32`. Los pesos resultantes se reorganizan en tiles específicos para el formato de datos de Tenstorrent Tensix.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La única métrica de fidelidad publicada es la divergencia KL media frente a BF16: 0,093059 sobre 16.288 posiciones de WikiText-2 (inglés) y Wikipedia en coreano. El despliegue se realiza con `tensix-runner` (v0.2.0 o superior para decodificación trazada), que soporta ejecución eager y trazada con kernels optimizados.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y respuesta a instrucciones heredados del modelo base GLM-4.7-Flash.
- Ejecución en hardware Tenstorrent Blackhole mediante `tt-metal`, `ttnn` y `tt-forge`.
- Decodificación trazada (`--trace`) con kernels optimizados (`--kernels`) para reducir latencia.
- Soporte de paralelismo tensorial (TP2 y TP4) para escalar throughput en múltiples chips.
- Desempaquetado a BF16 para su uso en Transformers (versión 5.22.2 o superior) mediante `python -m tensix_bfp.packed unpack`.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Inferencia local en estaciones Tenstorrent: ejecutar un MoE de gran tamaño en un TT-QuietBox 2 (1, 2 o 4 chips Blackhole) sin depender de GPU NVIDIA, usando `tensix-runner run` con el directorio `bfp4-packed`.
- Servicio de generación de texto en inglés y chino: el modelo cubre ambos idiomas y puede atender cargas de chat o completado con contexto de hasta 4.224 tokens en las configuraciones medidas.
- Evaluación de cuantización en hardware alternativo: el repositorio sirve como referencia para medir el impacto de `bfloat4_b` frente a BF16 (KL 0,093059) en un MoE real.
- Despliegue con paralelismo tensorial: en configuraciones TP4 se alcanzan 56,52 tok/s en `tg128 d0` con 164,3 W, adecuado para prototipos de servidores de inferencia de bajo consumo.
- Integración en pipelines de Transformers: tras desempaquetar los tiles a BF16, el modelo puede cargarse en Transformers 5.22.2+ para tareas de generación estándar en entornos con GPU.
- Investigación en formatos block-floating-point: útil para estudiar el compromiso entre tamaño (20,691 GB empaquetados) y fidelidad numérica en arquitecturas MoE con MLA.
- Prototipado de aplicaciones de bajo consumo energético: la medición de 2,926 J/token en TP4 trazado permite estimar costes energéticos en despliegues edge o de estación.

## Benchmarks y rendimiento

Rendimiento medido en chips Blackhole `p300c` a 180 W TDP, batch 1, decodificación simple, `max_seq=4224`:

| Configuracion | Chips | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | traced, `--kernels` | 350,83 | 44,23 | 38,67 | no disponible | no disponible |
| `bfp4-packed/` | 2 | traced, `--kernels` | 470,90 | 49,89 | 44,38 | no disponible | no disponible |
| `bfp4-packed/` | 1 | eager, `--kernels` | 353,56 | 6,74 | 7,81 | 35,2 | 3,403 |
| `bfp4-packed/` | 2 | eager, `--kernels` | 474,48 | 8,71 | 8,59 | no disponible | no disponible |
| `bfp4-packed/` | 4 | eager, `--kernels` | 531,96 | 8,12 | 8,05 | 149,8 | 18,341 |
| `bfp4` (TP4) | 4 | traced, `--kernels` | 616,40 | 56,52 | 46,78 | 164,3 | 2,926 |

Fidelidad de la cuantización: KL media de 0,093059 frente a BF16 sobre 16.288 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano). Precisión de paridad eager/trazado: PCC mínimo 0,999957 en 1 chip y 0,999934 en TP4. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: chips Tenstorrent Blackhole `p300c` (TT-QuietBox 2), en configuraciones de 1, 2 o 4 chips.
- Tamaño de pesos empaquetados: 20,691 GB en `bfp4-packed/`; el repositorio completo ocupa 20,7 GB.
- No está diseñado para GPU NVIDIA ni para ejecución en CPU; el formato de tiles es específico de Tensix.
- Software necesario: `tensix-runner` v0.2.0 o superior (decodificación trazada), `tt-metal`, `ttnn` y `tt-forge`.
- Para uso en GPU con Transformers: desempaquetar a BF16 con `python -m tensix_bfp.packed unpack` y cargar en Transformers 5.22.2+; el requisito de VRAM en ese caso no está documentado.
- Throughput medido: hasta 616,40 tok/s en prefill (pp512) y 56,52 tok/s en decodificación (tg128 d0) con TP4 trazado; 44,23 tok/s en 1 chip trazado.
- Consumo medido: 35,2 W en 1 chip eager y 164,3 W en TP4 trazado.
- Eficiencia energética: 2,926 J/token en TP4 trazado frente a 18,341 J/token en 4 chips eager.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Tenstorrent-Tensix (este) | no disponible | no disponible (pruebas a 4.224) | MIT | Tenstorrent Blackhole | Cuantizado `bfloat4_b`, 20,691 GB empaquetados |
| zai-org/GLM-4.7-Flash (base) | no disponible | no disponible | MIT (según upstream) | GPU estándar | Modelo original sin cuantizar; referencia de fidelidad (KL 0,093059) |
| Alternativas MoE cuantizadas en GPU | no disponible | no disponible | no disponible | GPU NVIDIA | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con otros modelos de la misma categoría en parámetros, contexto o benchmarks estándar.

## Limitaciones y advertencias

- El formato de pesos está empaquetado en tiles específicos de Tenstorrent Tensix; no es directamente utilizable en GPU o CPU sin desempaquetar a BF16.
- La cuantización `bfloat4_b` introduce una divergencia media de KL 0,093059 frente a BF16, lo que puede degradar tareas sensibles a precisión numérica.
- Solo se declaran inglés y chino como idiomas soportados; no hay evidencia de rendimiento en castellano.
- La longitud de contexto máxima no está documentada; las mediciones se limitan a `max_seq=4224`.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no es posible verificar capacidades de razonamiento, código o matemáticas.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Requiere `tensix-runner` v0.2.0 o superior para decodificación trazada; versiones anteriores solo soportan modo eager con throughput mucho menor (6,74 tok/s en 1 chip).
- El modelo base puede heredar sesgos y riesgos de alucinación no documentados en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/glm-4.7-flash-tenstorrent-tensix/
- Benchmarks detallados: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
