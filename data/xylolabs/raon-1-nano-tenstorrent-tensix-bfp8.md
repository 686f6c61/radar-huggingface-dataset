# Xylolabs/Raon-1-nano-Tenstorrent-Tensix-BFP8

## Resumen

Raon-1-nano-Tenstorrent-Tensix-BFP8 es una cuantizacion del modelo base KRAFTON/Raon-1-nano (revision `fcf2d1d`) realizada por Xylolabs para hardware Tenstorrent, en concreto los aceleradores Wormhole y Blackhole con nucleos Tensix. El modelo se distribuye en formato de bloques de coma flotante (`bfloat8_b`, BFP8) empaquetado en tiles Tensix propios de TT-NN, listo para su carga en el stack `tt-metal`/`ttnn`.

La cuantizacion aplica BFP8 a las proyecciones MLP, a la atencion por delta (delta-attention), a la atencion MLA con compuerta (gated MLA) excepto `kv_b_proj`, y a la proyeccion de entrada por capa y a la LM head; el resto de pesos permanece en bf16. Segun la model card, la divergencia media medida en KL respecto al modelo en BF16 es de 0,0019, un valor muy bajo que indica una degradacion numerica minima.

Es relevante porque ejemplifica el ecosistema emergente de cuantizaciones especificas para aceleradores no-GPU (Tenstorrent) y porque el modelo base es un transformer con atencion MLA y delta-attention, dos mecanismos poco habituales en modelos abiertos. El proyecto es comunitario e independiente de Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con gated MLA y delta-attention (segun la model card del cuantizado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`) en tiles Tensix; resto en bf16 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desempacables a safetensors/bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base, KRAFTON/Raon-1-nano, es un transformer de la familia Raon-1 con atencion multi-cabeza latente con compuerta (gated MLA) y delta-attention, segun se desprende de las capas cuantizadas en la model card. La cuantizacion de Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento en bloques de coma flotante de 8 bits (BFP8) sobre las proyecciones MLP, delta-attention, gated MLA (salvo `kv_b_proj`), la proyeccion de entrada por capa y la LM head, manteniendo el resto en bf16.

Los pesos cuantizados se almacenan como bytes de tiles Tensix de TT-NN y se desempacan a bf16 mediante `tensix_bfp.packed` del repositorio `tensix-bfp-gptq`. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO; esos datos corresponden a la model card de KRAFTON/Raon-1-nano, no incluida en la informacion disponible.

## Capacidades

- Generacion de texto en coreano e ingles.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no verificadas en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a ko y en segun los metadatos.
- Capacidad especial: cuantizacion BFP8 optimizada para tiles Tensix de Tenstorrent (Wormhole y Blackhole).

## Casos de uso

- Despliegue en aceleradores Tenstorrent Wormhole y Blackhole: el modelo esta empaquetado en tiles Tensix y se carga con `ttnn`/`tt-metal`, por lo que es adecuado para entornos con hardware Tenstorrent donde no se dispone de GPU NVIDIA.
- Evaluacion de cuantizacion BFP8: permite medir el impacto numerico de BFP8 frente a BF16 (KL media de 0,0019) en un transformer con MLA y delta-attention.
- Generacion de texto en coreano e ingles en entornos de borde o servidores con aceleradores Tensix, aprovechando el tamano reducido del checkpoint empaquetado (5,66 GB).
- Investigacion sobre atencion MLA y delta-attention: el modelo base emplea estos mecanismos, por lo que sirve para estudiar su comportamiento en inferencia cuantizada.
- Prototipado en el simulador de Blackhole: la model card indica que el modelo completo solo se ha ejecutado en el simulador de Blackhole, por lo que es util para validar pipelines antes de disponer de hardware fisico.
- Conversion y flujo de trabajo con Transformers: el checkpoint puede desempacarse a bf16 y cargarse con Transformers 5.22.1 o superior usando `trust_remote_code=True`, lo que permite integrarlo en pipelines existentes de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la divergencia media KL respecto al modelo en BF16: 0,0019 para la carpeta `bfp8-packed/`.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repo es de 5,7 GB y la carpeta empaquetada `bfp8-packed/` ocupa 5,66 GB.
- GPU recomendadas: no aplica; el modelo esta empaquetado para aceleradores Tenstorrent Wormhole y Blackhole (nucleos Tensix).
- Cabe en consumer GPU: no disponible; el formato de pesos es especifico de Tensix y requiere desempacado a bf16 para su uso en GPU.
- Opciones de despliegue: `tensix-runner` (repositorio de Xylolabs) para hardware Tenstorrent; Transformers 5.22.1 o superior tras desempacar a bf16 con `tensix_bfp.packed`.
- Latencia y throughput estimados: no disponible. La model card indica que el modelo completo solo se ha ejecutado en el simulador de Blackhole y que `tensix-runner` aun no soporta este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Raon-1-nano-Tenstorrent-Tensix-BFP8 | no disponible | no disponible | Apache 2.0 | Hugging Face (13 descargas) |
| KRAFTON/Raon-1-nano (base) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones BFP8 para Tensix | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo completo solo se ha ejecutado en el simulador de Blackhole; no hay evidencia de ejecucion en hardware fisico Wormhole o Blackhole.
- `tensix-runner` no soporta este modelo a fecha de la ultima actualizacion (2026-12-22); la model card retiro el comando de ejecucion.
- El formato de pesos es especifico de Tensix (`tensix_pack.json`, `quant4.json`) y requiere desempacado a bf16 para usarse con Transformers.
- `trust_remote_code=True` ejecuta el archivo de modelado del modelo base; la model card recomienda leerlo antes de usarlo.
- Idiomas limitados a coreano e ingles; no hay soporte documentado de otros idiomas.
- No hay datos de sesgos, riesgo de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Licencia Apache 2.0 heredada del modelo base; los cambios se documentan en `NOTICE`.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/raon-1-nano-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
