# Xylolabs/Raon-1-nano-Tenstorrent-Tensix

## Resumen

Raon-1-nano-Tenstorrent-Tensix es una distribucion cuantizada del modelo Raon-1-nano de KRAFTON, preparada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un generador de texto de la familia Raon-1, orientado a coreano e ingles, y esta version concreta aplica cuantizacion en bloque de coma flotante (block floating point, formato `bfloat8_b`) y almacena los pesos como tiles nativos de Tensix.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue especializado: los pesos se empaquetan en `bfp8-packed/` como bytes de tile TT-NN (`tensix_pack.json`, `quant4.json`) y se descomprimen a bf16 mediante la libreria `tensix_bfp.packed` del repositorio `tensix-bfp-gptq`. El autor indica que la ejecucion completa solo se ha probado en el simulador de Blackhole, y que `tensix-runner` todavia no da soporte al modelo, por lo que no existe un comando de ejecucion publicado en la model card.

El repositorio ocupa 5,7 GB y se distribuye con licencia Apache 2.0, heredada del modelo base. Su publico objetivo son desarrolladores que trabajan con el stack `tt-metal`/`ttnn` de Tenstorrent y necesitan pesos preempaquetados en el formato de tiles del hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion MLA (multi-head latent attention) con compuerta y delta-attention; detalles completos del modelo base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point `bfloat8_b` (BFP8) en MLP, delta-attention, gated MLA (excepto `kv_b_proj`), entrada por capa y LM head; resto en bf16 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp8-packed/`, con `tensix_pack.json` y `quant4.json`); descomprimibles a bf16 para Transformers mediante `tensix_bfp.packed` |

## Arquitectura y entrenamiento

El modelo base, Raon-1-nano de KRAFTON (revision `fcf2d1d`), emplea una arquitectura transformer con atencion MLA con compuerta (gated MLA) y delta-attention, segun los modulos que la model card menciona como cuantizados. No se dispone de informacion sobre el numero de parametros, la longitud de contexto, el volumen de tokens de entrenamiento ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica de esta distribucion es el pipeline de cuantizacion de Xylolabs: los pesos se convierten a `bfloat8_b` (block floating point de 8 bits con exponente compartido por bloque) y se almacenan directamente en el layout de tiles que espera Tensix, evitando la conversion en tiempo de carga. El autor reporta una divergencia media de KL frente a bf16 de 0,0019, lo que indica una degradacion numerica muy baja. La carpeta empaquetada contiene valores identicos a la rejilla desempaquetada salvo por el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generacion de texto autoregresiva en coreano e ingles.
- Inferencia sobre hardware Tenstorrent Wormhole y Blackhole (objetivo de los pesos).
- Desempaquetado a bf16 para ejecucion en Transformers 5.22.1 o superior con `trust_remote_code=True`.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Evaluacion de cuantizacion BFP8 en hardware Tenstorrent: el artefacto permite medir la fidelidad numerica (KL 0,0019 frente a bf16) de un modelo real sobre Wormhole o Blackhole dentro del stack `tt-metal`/`ttnn`.
- Desarrollo de kernels y runners en `tensix-runner`: los pesos empaquetados sirven como caso de prueba para implementar el soporte del modelo en el runner, que aun no lo incluye.
- Prototipado en el simulador de Blackhole: al ser el unico entorno donde se ha ejecutado el modelo completo, es el escenario actual para validar cargas de tiles y flujos de descompresion.
- Generacion de texto en coreano e ingles en despliegues con aceleradores Tenstorrent: una vez disponible el soporte de runtime, el modelo cubre tareas de generacion de texto en ambos idiomas.
- Conversion y reempaquetado de checkpoints: el script `tensix_bfp.packed unpack` permite obtener un checkpoint bf16 para Transformers y usarlo en pipelines de evaluacion o fine-tuning.
- Integracion en el Model Zoo de Xylolabs: la guia de ejecucion del Model Zoo documenta el flujo de descarga y carga de este artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento numerico es la divergencia media de KL frente a bf16 (0,0019) para la carpeta `bfp8-packed/`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repo es de 5,7 GB en pesos empaquetados BFP8).
- GPU recomendadas: no aplica; los pesos estan orientados a aceleradores Tenstorrent Wormhole y Blackhole.
- Cabe en GPU consumer: no disponible; el formato de tiles Tensix no es directamente ejecutable en GPU sin desempaquetar a bf16.
- Opciones de despliegue: `tensix-runner` (soporte del modelo pendiente), simulador de Blackhole, y Transformers 5.22.1+ tras desempaquetar a bf16 con `tensix_bfp.packed`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-nano-Tenstorrent-Tensix | no disponible | no disponible | Tiles Tensix BFP8 | Apache 2.0 | Hugging Face (13 descargas) |
| KRAFTON/Raon-1-nano | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo completo solo se ha ejecutado en el simulador de Blackhole; `tensix-runner` no lo soporta todavia y la model card no publica comando de ejecucion.
- Los pesos estan en formato de tiles Tensix empaquetados; requieren desempaquetado con `tensix_bfp.packed` para usarse en Transformers.
- La cuantizacion BFP8 introduce una divergencia media de KL de 0,0019 frente a bf16, pequena pero no nula.
- El repositorio solo contiene la carpeta empaquetada `bfp8-packed/`; la carpeta desempaquetada `bfp8/` se elimino el 2026-12-12.
- Cobertura linguistica limitada a coreano e ingles.
- `trust_remote_code=True` ejecuta el archivo de modelado del modelo base; el autor recomienda leerlo antes de usarlo.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/raon-1-nano-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
