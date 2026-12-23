# Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix-BFP4

## Resumen

GLM-4.7-Flash-Tenstorrent-Tensix-BFP4 es una cuantizacion en bloque de punto flotante (block floating point, formato `bfloat4_b`) del modelo zai-org/GLM-4.7-Flash, preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole). El modelo base emplea la arquitectura `glm4_moe_lite`, un transformer de mezcla de expertos (MoE) orientado a generacion de texto en ingles y chino. Esta version reorganiza los pesos en tiles empaquetados (`bfp4-packed/`) con el objetivo de reducir la huella de memoria y habilitar inferencia de baja precision en hardware Tensix mediante la libreria `tensix-runner`.

La relevancia de esta publicacion radica en que demuestra un flujo de cuantizacion especifico para hardware no-GPU: las matrices de atencion MLA, las capas densas y las MLP enrutadas y compartidas se almacenan en `bfloat4_b`, mientras que el resto de tensores permanece en `bf16`/`float32`. El repositorio ocupa 20,7 GB en disco y declara una divergencia media de KL de 0,093059 frente al modelo BF16 sobre 16.288 posiciones de evaluacion en ingles y coreano, lo que permite estimar la perdida de calidad introducida por la cuantizacion.

Se trata de un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc., distribuido bajo licencia MIT y con soporte de ejecucion tanto en `tensix-runner` como, tras desempaquetar los tiles, en Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`glm4_moe_lite`) con atencion MLA |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks usan `max_seq=4224`) |
| Tipos de cuantizacion | `bfloat4_b` (block floating point) para MLA, densas y MLP enrutadas/compartidas; `bf16`/`float32` para el resto |
| Idiomas soportados | en, zh (evaluacion KL adicional sobre coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles (`bfp4-packed/`); desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo base es `zai-org/GLM-4.7-Flash`, un transformer de tipo mezcla de expertos con atencion de atencion latente multi-cabeza (MLA) y capas MLP enrutadas y compartidas, identificado en los tags como `glm4_moe_lite`. Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento en formato de punto flotante en bloque de 4 bits (`bfloat4_b`) sobre los bloques de MLA, las capas densas y las MLP enrutadas y compartidas, dejando el resto de tensores en `bf16` o `float32`. Los pesos resultantes se empaquetan en tiles alineados con la unidad de computo Tensix (`tt-metal`, `ttnn`, `tt-forge`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion tecnica destacable de esta ficha es la propia cuantizacion BFP4 empaquetada para Tensix: el autor reporta una divergencia media de KL de 0,093059 frente a BF16 medida sobre 16.288 posiciones de WikiText-2 (ingles) y Wikipedia en coreano. Los pesos pueden desempaquetarse a BF16 con `python -m tensix_bfp.packed unpack` para su uso en Transformers 5.22.2 o superior.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Razonamiento y generacion de codigo heredados del modelo base GLM-4.7-Flash (no se documentan capacidades especificas en esta ficha).
- Ejecucion de inferencia en aceleradores Tenstorrent Blackhole (`p300c`) en configuraciones de 1, 2 y 4 chips con paralelismo tensorial (TP2, TP4).
- Soporte de decodificacion trazada (`--trace`) y kernels optimizados (`--kernels`) en `tensix-runner` v0.2.0 o superior.
- Compatibilidad con Transformers tras desempaquetar los tiles a BF16.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia de bajo consumo en hardware Tenstorrent: el modelo puede desplegarse en un TT-QuietBox 2 con un chip Blackhole `p300c` a 180 W TDP, obteniendo 44,23 tok/s en decodificacion trazada (`tg128 d0`) y 350,83 tok/s en prefill (`pp512`), lo que lo hace adecuado para entornos con restricciones termicas o de potencia.
- Servicio multilingue ingles-chino: al soportar ambos idiomas de forma nativa, puede emplearse como backend de generacion de texto en aplicaciones que atiendan a usuarios en ingles y chino sin necesidad de modelos separados.
- Escalado horizontal con paralelismo tensorial: en configuracion TP2 con decodificacion trazada alcanza 49,89 tok/s en `tg128 d0` y 470,90 tok/s en `pp512`, util para servir peticiones concurrentes en un nodo de dos chips.
- Evaluacion de cuantizacion en produccion: la metrica KL de 0,093059 frente a BF16 permite a un equipo decidir si la perdida de calidad es aceptable antes de sustituir un despliegue en BF16 por la version BFP4.
- Investigacion en formatos de punto flotante en bloque: el repositorio sirve como referencia reproducible para estudiar el impacto de `bfloat4_b` en modelos MoE con atencion MLA.
- Prototipado en Transformers: tras desempaquetar los tiles con `tensix_bfp.packed unpack`, el modelo puede cargarse en Transformers 5.22.2 o superior para validar salidas o integrarlo en pipelines existentes antes de migrar a `tensix-runner`.
- Despliegue en entornos de borde con presupuesto de memoria ajustado: los 20,691 GB empaquetados del directorio `bfp4-packed/` reducen el espacio frente a una copia BF16 equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor si publica metricas de fidelidad de cuantizacion y de rendimiento en hardware Tenstorrent Blackhole `p300c` a 180 W TDP, con lote 1, decodificacion simple y `max_seq=4224`:

| Carpeta | Chips | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | traced, `--kernels` (fuente 2026-12-21) | 350,83 | 44,23 | 38,67 | - | - |
| `bfp4-packed/` | 2 | traced, `--kernels` (fuente 2026-12-21) | 470,90 | 49,89 | 44,38 | - | - |
| `bfp4-packed/` | 1 | eager, `--kernels` (fuente 2026-12-19) | 353,56 | 6,74 | 7,81 | 35,2 | 3,403 |
| `bfp4-packed/` | 2 | eager, `--kernels` (fuente 2026-12-19) | 474,48 | 8,71 | 8,59 | - | - |
| `bfp4-packed/` | 4 | eager, `--kernels` (fuente 2026-12-19) | 531,96 | 8,12 | 8,05 | 149,8 | 18,341 |
| `bfp4` (TP4) | 4 | traced, `--kernels` (fuente 2026-12-13) | 616,40 | 56,52 | 46,78 | 164,3 | 2,926 |

Fidelidad de cuantizacion:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLA, densas y MLP enrutadas/compartidas en `bfloat4_b`; resto en `bf16`/`float32` | 20,691 | 0,093059 |

La KL se midio sobre 16.288 posiciones en ingles (WikiText-2 test) y coreano (Wikipedia). El autor reporta 32/32 coincidencias entre modo eager y trazado con la fuente de `tensix-runner` del 2026-12-21, y una PCC minima de 0,999957 en 1 chip y 0,999934 en TP4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra de VRAM de GPU; el repositorio empaquetado ocupa 20,7 GB y esta disenado para memoria de aceleradores Tenstorrent, no para GPU convencionales.
- GPU recomendadas: no aplica; el formato `bfp4-packed/` requiere hardware Tenstorrent Tensix (Blackhole `p300c` en las mediciones publicadas).
- Cabe en GPU de consumo: no en su formato empaquetado; tras desempaquetar a BF16, el requisito de memoria depende del tamano real del modelo base, que no se ha verificado en esta informacion.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior (recomendado, con `--trace` y `--kernels`); Transformers 5.22.2 o superior tras `python -m tensix_bfp.packed unpack`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en 1 chip Blackhole `p300c` a 180 W TDP, 350,83 tok/s en `pp512` y 44,23 tok/s en `tg128 d0` en modo trazado; en TP2, 470,90 tok/s en `pp512` y 49,89 tok/s en `tg128 d0`. En modo eager el rendimiento de decodificacion cae a 6,74 tok/s en 1 chip, con 3,403 J/tok.
- Consumo: 35,2 W en 1 chip eager, 149,8 W en 4 chips eager y 164,3 W en 4 chips trazado TP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Tenstorrent-Tensix-BFP4 | no disponible | no disponible (`max_seq=4224` en benchmarks) | KL 0,093059 frente a BF16; 44,23 tok/s `tg128 d0` en 1 chip Blackhole | MIT | Hugging Face, 70 descargas |
| zai-org/GLM-4.7-Flash (modelo base) | no disponible | no disponible | Referencia BF16 de la comparativa KL | no disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otras cuantizaciones BFP4 para Tensix ni con modelos MoE de tamano equivalente.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia media de KL de 0,093059 frente a BF16; no se han publicado evaluaciones de tareas (razonamiento, codigo, matematicas) que cuantifiquen el impacto real en calidad.
- El formato `bfp4-packed/` esta acoplado a hardware Tenstorrent Tensix; no es ejecutable directamente en GPU NVIDIA, AMD ni en CPU sin desempaquetar a BF16.
- El rendimiento en modo eager es muy inferior al trazado (6,74 tok/s frente a 44,23 tok/s en 1 chip), por lo que el despliegue en produccion exige `--trace` y `tensix-runner` v0.2.0 o superior.
- Los benchmarks de rendimiento se midieron con lote 1 y `max_seq=4224`; el comportamiento con lotes mayores o contextos mas largos no esta documentado.
- Los idiomas declarados son ingles y chino; la evaluacion KL incluye coreano, pero no se garantiza calidad en otros idiomas.
- El recuento de parametros del repositorio no esta verificado y no debe inferirse el tamano del modelo ni los requisitos de VRAM a partir de el.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son heredados del modelo base GLM-4.7-Flash.
- Licencia MIT declarada por el modelo upstream; el archivo `NOTICE` lista la revision fuente y los cambios. Es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.
- El repositorio tiene 70 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/glm-4.7-flash-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
