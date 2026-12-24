# Xylolabs/granite-4.2-8b-Tenstorrent-Tensix

## Resumen

Granite 4.2 8B para Tenstorrent Tensix es una cuantizacion especifica de `ibm-granite/granite-4.2-8b` publicada por Xylolabs, pensada para ejecutarse sobre las matrices de nucleos Tensix de los aceleradores de Tenstorrent (familia Blackhole, como TT-QuietBox 2). El paquete redistribuye los pesos del modelo base en dos formatos empaquetados de punto flotante por bloques (`bfloat4_b` y `bfloat8_b`), con el resto de tensores en BF16, y se carga mediante `tensix-runner` y las capas de software `tt-metal`/`ttnn`.

Resuelve un problema muy concreto: no existian pesos de un modelo abierto de 8.000 millones de parametros ya cuantizados y empaquetados para el formato nativo de Tensix, de modo que ejecutar Granite 4.2 en hardware de Tenstorrent exigia conversiones manuales. Con esta publicacion, la inferencia se reduce a una descarga y un comando, con metricas de KL reportadas frente al modelo original.

La relevancia es practica: amplia el catalogo de modelos de texto abiertos (licencia Apache 2.0, 12 idiomas, jerarquia de contexto amplia segun el modelo base) que pueden desplegarse fuera de GPUs NVIDIA, con cifras medidas de rendimiento, potencia y energia sobre chips Blackhole `p300c`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `ibm-granite/granite-4.2-8b`), cuantizado en formato de punto flotante por bloques para Tensix |
| Parametros totales | 8B (heredados del modelo base; el repo ocupa 14,6 GB en total, 10,119 GB en bfp8 y 6,135 GB en bfp4) |
| Parametros activos | No aplica / no disponible para un modelo denso de 8B |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base `granite-4.2-8b`) |
| Tipos de cuantizacion | Atencion y MLP en `bfloat4_b` o `bfloat8_b`, resto de capas en BF16 (formato block-floating-point `bfloatX_b`) |
| Idiomas soportados | Checeo, neerlandes, chino, ingles, frances, aleman, italiano, japones, coreano, portugues, espanol, arabigo (12) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (`bfp4-packed/`, `bfp8-packed/`), desempacables a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base es `ibm-granite/granite-4.2-8b`, un transformer denso de 8.000 millones de parametros. Sobre ese modelo no hay entrenamiento adicional: Xylolabs aplica una cuantizacion GPTQ en formato de punto flotante por bloques (`battle4_b`/`bfloat8_b`) disenada para el flujo de datos de Tensix, y publica dos variantes en carpetas separadas. La fidelidad se mide con la divergencia KL sobre 16.216 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia coreana), tanto en texto plano como dentro de la plantilla de chat.

Las cifras clave de la cuantizacion son: `bfp4-packed/` obtiene una KL media de 0,13995 con 6,135 GB empaquetados, y `bfp8-packed/` baja a 0,00487 con 10,119 GB. El desempacado a BF16 se realiza con la utilidad `tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`. El repositorio tambien incluye un `NOTICE` con el detalle de los cambios respecto al modelo original y un `BENCHMARKS.md` con detalles adicionales. No se informa de RLHF, DPO ni otros pasos de ajuste en esta publicacion; el pipeline es solo de cuantizacion.

## Capacidades

- Generacion de texto en 12 idiomas, incluidos checo, neerlandes, chino, ingles, frances, aleman, italiano, japones, coreano, portugues, espanol y arabigo.
- Inferencia configurada con plantilla de chat (las metricas KL se miden tanto en texto plano como en plantilla de chat).
- Decodificacion arrancada/trazada de bajo overhead ("plain traced decode") y uso opcional de multi-token prediction (MTP), desactivado en las mediciones publicadas.
- Ejecucion en paralelismo de tensor entre chips: la variante `bfp8-packed` se ha medido con 1, 2 y 4 chips Blackhole.
- El modelo base suele incluir capacidades de razonamiento, generacion de codigo y llamadas a herramientas; no obstante, esta model card no publica una lista de capacidades adicionales de esa capa.
- No se mencionan capacidades de vision, audio, agentes ni razonamiento multi-paso en la documentacion suministrada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: descargar `bfp8-packed/` y ejecutar `tensix-runner` sobre un TT-QuietBox 2 con 1 a 4 chips Blackhole permite servir el modelo sin tocar GPUs, con consumos medidos de 67,1 W (1 chip, bfp4) a 180,9 W (4 chips, bfp8) en las pruebas publicadas.
- Servicio de chat en produccion con requisitos de memoria de VRAM/DRAM reducidos: la variante `bfp4-packed` ocupa 6,135 GB empaquetados y aun conserva una KL media de 0,13995, util cuando el presupuesto de memoria impide cargar BF16.
- Investigacion sobre cuantizacion de bajo bit en formato de punto flotante por bloques: las dos variantes, con sus cifras KL y su fidelidad por capa (PCC minimo de 0,999865 en la variante bfp8), permiten reproducir experimentos controlados frente al modelo base.
- Evaluacion de eficiencia energetica: las metricas de joules por token (2,220 J/tok en bfp4 a 1 chip; 3,309 J/tok a 2 chips; 5,307 J/tok a 4 chips) sirven para estimar coste operativo de un despliegue en Blackhole.
- Entornos con 4 idiomas no ingleses como coreano, arabe o checo: el modelo abre la puerta a tareas de generacion de texto en idiomas menos cubiertos, revisando antes la KL reportada para coreano.
- Integracion como componente de inferencia detras de un servidor de aplicacion: el comando `tensix-runner run ... --chips 4` actua como entrada estandar de texto y devuelve una respuesta de chat, facilitando pruebas de integracion end-to-end con `BENCHMARKS.md` como referencia.
- Validacion de modelos antes de produccion: la salida de `tensix-runner` con 4 chips, decodificacion a 31,75 tok/s con d=4096, sirve para dimensionar el numero de chips necesarios segun la longitud de prompt esperada.

## Benchmarks y rendimiento

No se publican benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas publicadas son de fidelidad de cuantizacion y de rendimiento en hardware Blackhole `p300c`:

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.176,00 | 31,80 | 29,20 | 30,27 | 67,1 | 2,220 |
| `bfp8-packed/` | 1 | 4.348,24 | 28,00 | 26,38 | 27,92 | 69,7 | 2,497 |
| `bfp8-packed/` | 2 | 5.411,88 | 30,92 | 28,82 | 30,63 | 101,4 | 3,309 |
| `bfp8-packed/` | 4 | 5.357,07 | 34,31 | 31,75 | 34,09 | 180,9 | 5,307 |

Y de fidelidad de cuantizacion:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`, resto BF16 | 6,135 | 0,13995 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`, resto BF16 | 10,119 | 0,00487 |

Las mediciones se realizaron con lote 1, decodificacion trazada simple y MTP desactivado, sobre `ttnn 0.83.0` y `tensix-runner` en versiones concretas indicadas en la model card (bfp8: fuente de 2026-12-19 a 180 W TDP, TP4 con `FABRIC_1D_RING`, PCC minimo por capa de 0,999865; bfp4: fuente de 2026-12-12 a 125 W TDP, 32/32 capas).

## Requisitos de hardware

- Acelerador objetivo: chips Tenstorrent Blackhole `p300c` (equipo TT-QuietBox 2). No se ha probado ni documentado en GPUs NVIDIA o AMD.
- Memoria: los pesos empaquetados ocupan 6,135 GB (bfp4) y 10,119 GB (bfp8); el desempacado a BF16 amplia el espacio necesario.
- Escalado: la variante bfp8 se ha ejecutado con 1, 2 y 4 chips; la bfp4 solo se ha probado con 1 chip.
- Caben en un solo chip Blackhole; no aplica el concepto de GPU de consumo (RTX 4090, etc.) con este software.
- Software necesario: `tensix-runner` >= v0.2.0, `ttnn 0.83.0`, utilidades `tensix-bfp-gptq` para desempacar.
- Rendimiento: PP512 de 4.176 a 5.412 tok/s segun configuracion; decodificacion de 26,38 a 34,31 tok/s con contexto 4096; consumo de 67,1 a 180,9 W.
- El paralelo de tensor en 4 chips requiere un anillo `FABRIC_1D_RING`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-Tenstorrent-Tensix | 8B | No disponible | `bfloat4_b` / `bfloat8_b` + BF16, KL 0,13995 / 0,00487 | Blackhole `p300c` | Apache 2.0 | Hugging Face, 31 descargas |
| ibm-granite/granite-4.2-8b | 8B | No disponible | BF16 y cuantizaciones de terceros | GPU NVIDIA/AMD | Apache 2.0 | Hugging Face, ampliamente usado |
| Ejecuciones de 8B en GPU de consumo (RTX 4090) | 8B | No disponible | GGUF 4-bit y similares | GPU NVIDIA | Varia segun autores | Ecosistema llama.cpp/Ollama |

No hay datos de benchmarks de calidad para el modelo base en la informacion proporcionada. La comparacion tecnica se limita a formato, hardware y fidelidad de cuantizacion.

## Limitaciones y advertencias

- Solo funciona en aceleradores Tenstorrent con la pila `ttnn`/`tt-metal` y `tensix-runner` >= v0.2.0; no es portable a GPUs sin reconversion manual a BF16 y posterior cuantizacion.
- La variante `bfp4-packed` tiene una KL media de 0,13995, tres ordenes de magnitud mayor que `bfp8-packed`; puede degradar la precision en tareas sensibles.
- El modelo esta limitado al idioma y al contexto del modelo base; no se detalla la ventana de contexto en esta model card.
- Las metricas de rendimiento se midieron en configuraciones concretas (lote 1, decodificacion trazada, MTP desactivado, versiones especificas de software); extrapolar a otras configuraciones requiere medir localmente.
- Riesgo de alucinacion y sesgos tipicos del modelo base, no evaluados en esta publicacion.
- El proyecto es de comunidad: no esta afiliado, patrocinado ni avalado por Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- Licencia Apache 2.0 heredada del modelo base; el `NOTICE` recoge los cambios. Revisar este archivo antes de distribuir derivados.
- El modelo predeterminado del pipeline es generacion de texto sin cargas adicionales (no multimodal).
- No hay pruebas de produccion a batch alto; el lote medido es 1.

## Enlaces

- Pagina en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/granite-4.2-8b-tenstorrent-tensix/
- Repositorio del runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo (enlace no proporcionado en la informacion disponible)
