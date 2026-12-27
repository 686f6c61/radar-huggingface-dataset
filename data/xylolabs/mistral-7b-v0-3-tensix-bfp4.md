# Xylolabs/Mistral-7B-v0.3-Tensix-BFP4

## Resumen

Mistral-7B-v0.3-Tensix-BFP4 es una cuantizacion de Mistral-7B-v0.3 preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante el stack `tt-metal`/`ttnn`. Las matrices de atencion y MLP se almacenan en formato block floating point (`bfloat4_b` y `bfloat8_b`) empaquetado en tiles nativos de Tensix, mientras que el resto de tensores permanecen en BF16.

El modelo resuelve un problema practico de despliegue: llevar un transformer de 7.000 millones de parametros a hardware no-GPU con huella de memoria reducida. El repositorio ofrece dos variantes, `bfp4-packed/` (4,466 GB empaquetados, KL media de 0,01882 frente a BF16) y `bfp8-packed/` (7,956 GB, KL media de 0,00040), lo que permite elegir entre compresion agresiva y fidelidad numerica.

Su relevancia es de nicho pero tecnica: demuestra inferencia de Mistral-7B v0.3 en chips Tenstorrent con decodificacion trazada, hasta cuatro chips en paralelo (TP4) y metricas publicadas de throughput, consumo y energia por token. El repo tiene 28 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura Mistral-7B v0.3); pesos cuantizados en tiles Tensix block floating point |
| Parametros totales | No disponible (el autor no publica recuento verificado; el modelo base se denomina 7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (no declarada en la informacion proporcionada) |
| Tipos de cuantizacion | Block floating point `bfloat4_b` y `bfloat8_b` en atencion y MLP; tensores restantes en BF16 |
| Idiomas soportados | No disponibles (la evaluacion KL cubre posiciones de texto en ingles y coreano) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors; variantes `bfp4-packed/` (4,466 GB) y `bfp8-packed/` (7,956 GB), con opcion de desempaquetar a BF16 |

## Arquitectura y entrenamiento

La arquitectura es la del transformer decoder-only de Mistral-7B v0.3. No hay entrenamiento nuevo de pesos: el proceso aplicado es una cuantizacion post-entrenamiento con GPTQ (herramienta `tensix-bfp-gptq`) que transforma las matrices de atencion y MLP a formatos de coma flotante por bloques propios del bloque Tensix, empaquetados en tiles. Los demas tensores se conservan en BF16.

La validacion numerica publicada se basa en divergencia KL media frente a la version BF16 sobre 8.184 posiciones de texto plano en ingles y coreano: 0,01882 para `bfp4-packed/` y 0,00040 para `bfp8-packed/`. La decodificacion voraz coincide con Transformers en 32 de 32 casos en todas las configuraciones medidas, con un PCC minimo por capa de 0,999990. El detalle completo se remite a `BENCHMARKS.md` del propio repositorio.

## Capacidades

- Generacion de texto autoregresiva en modo `text-generation`, heredada de Mistral-7B v0.3.
- Ejecucion sobre hardware Tenstorrent Tensix mediante `tensix-runner` y `ttnn`, con decodificacion trazada.
- Escalado en paralelo de tensores (TP1, TP2 y TP4) en Blackhole `p300c`, con `FABRIC_1D_RING` en las pruebas publicadas.
- Cuantizacion configurable: BFP4 para menor huella y BFP8 para mayor fidelidad numerica.
- Desempaquetado opcional de tiles BFP a BF16 con `python -m tensix_bfp.packed unpack`.
- Capacidades adicionales de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de generacion de texto en aceleradores Tenstorrent: usar `tensix-runner run` sobre `bfp4-packed/` para servir un fluido de texto en Blackhole p300c con 134,58 tok/s sostenidos en TP4 y 1,692 J/tok, un perfil util en despliegues con presupuesto energetico estricto.
- Inferencia con fidelidad numerica prioritaria: seleccionar `bfp8-packed/` cuando la KL media de 0,00040 frente a BF16 sea requisito, por ejemplo en evaluaciones comparativas o pipelines de puntuacion de texto que penalicen desviaciones numericas.
- Despliegue multi-chip a escala de rack: configuraciones TP2/TP4 con `FABRIC_1D_RING` aportan hasta 8.946,90 tok/s en prefill (pp512) con cuatro chips en BFP4, adecuado para procesar lotes de prompts largos en entornos de investigacion.
- Experimentacion con block floating point: el repositorio y `tensix-bfp-gptq` permiten estudiar el impacto de BFP4/BFP8 en calidad frente a BF16 usando las posiciones de evaluacion en ingles y coreano.
- Integracion en pipelines de desarrollo asistidas por agentes: la model card incluye una instruccion directa para que un agente de codigo descargue y ejecute el modelo en `tensix-runner`.
- Conversiones de BF16 a tiles Tensix: usar las herramientas publicadas para empaquetar y desempaquetar pesos y verificar la coincidencia con las matrices originales.

## Benchmarks y rendimiento

Metricas publicadas en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de serie, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`). No se publican benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.008,45 | 80,51 | 70,43 | 89,21 | 86,4 | 0,969 |
| `bfp4-packed/` | 2 | 5.715,76 | 125,72 | 107,63 | 133,35 | 151,3 | 1,135 |
| `bfp4-packed/` | 4 | 8.946,90 | 125,83 | 111,72 | 134,58 | 227,7 | 1,692 |
| `bfp8-packed/` | 1 | 3.721,26 | 53,23 | 49,45 | 57,57 | 78,7 | 1,367 |
| `bfp8-packed/` | 2 | 4.988,53 | 90,56 | 80,93 | 94,26 | 155,7 | 1,652 |
| `bfp8-packed/` | 4 | 7.214,97 | 106,16 | 95,27 | 113,33 | 249,5 | 2,201 |

Calidad numerica (KL media frente a BF16, 8.184 posiciones en ingles y coreano): 0,01882 para `bfp4-packed/` y 0,00040 para `bfp8-packed/`.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Wormhole y Blackhole; las pruebas de rendimiento son sobre Blackhole p300c, 180 W TDP, por ejemplo TT-QuietBox 2).
- No esta pensado para GPU NVIDIA/AMD: los pesos estan en tiles Tensix y no son cargables directamente por vLLM, llama.cpp, Ollama o TGI.
- Huella en disco: 4,466 GB (BFP4 empaquetado) y 7,956 GB (BFP8 empaquetado); el repo completo ocupa 11,9 GB.
- Configuraciones probadas: 1, 2 y 4 chips con paralelismo de tensores.
- Software: `tensix-runner` v0.2.0 o superior, `ttnn` 0.83.0 en las mediciones publicadas, `tensix-bfp-gptq` para desempaquetar.
- Consumo y rendimiento medidos: entre 78,7 W y 249,5 W segun variante y numero de chips; el pico de decodificacion sostenida es de 134,58 tok/s (BFP4, TP4).
- VRAM estimada para GPU: no disponible, al no existir ruta de ejecucion GPU documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-Tensix-BFP4 (este) | No disponible (base ~7B) | No disponible | Tenstorrent Tensix | Apache 2.0 | Hugging Face, 28 descargas |
| mistralai/Mistral-7B-v0.3 (base) | ~7B (no verificado en esta ficha) | No disponible | GPU/CPU, BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GPTQ/AWQ de Mistral-7B | No disponible | No disponible | GPU consumer y datacenter | Apache 2.0 (heredada) | Ecosistema general |

La comparativa con cuantizaciones para GPU se limita a la categoria, ya que los artefactos Tensix no son intercambiables con formatos GGUF, GPTQ lineal o AWQ para CUDA.

## Limitaciones y advertencias

- Solo ejecutable en hardware Tenstorrent Tensix con el software especifico; no es utilizable en GPU convencional sin reconvertir.
- La variante BFP4 presenta una KL media de 0,01882 frente a BF16, unas 47 veces mayor que BFP8 (0,00040); puede degradar tareas sensibles a precision numerica.
- Calidad de idiomas evaluada solo con posiciones de texto en ingles y coreano; no hay estudio publicado para espanol ni para otros idiomas.
- No se publican datos de longitud de contexto efectiva, benchmarks de razonamiento o codigo, ni evaluaciones de sesgo o alucinacion.
- Los rendimientos reportados son de batch 1 con decodificacion trazada y MTP desactivado; el throughput en otras configuraciones puede variar.
- Proyecto comunitario independiente, sin afiliacion ni respaldo de Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas de dicha empresa.
- Licencia Apache 2.0 heredada del modelo base; conviene revisar el fichero NOTICE del repositorio para conocer los cambios aplicados y citar `mistralai/Mistral-7B-v0.3`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
