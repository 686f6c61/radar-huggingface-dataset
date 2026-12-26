# Xylolabs/clef-flash-Tensix-BFP4

## Resumen

Clef-Flash Tensix BFP4 es una version cuantizada de Cloudflare/clef-flash, publicada por Xylolabs, pensada para ejecutar el modelo sobre hardware Tenstorrent (arquitectura Tensix, en particular Blackhole). El original es un modelo de decision y clasificacion de texto (tag `decision-model`, `classification`) que puntua opciones etiquetadas en lugar de generar texto libre; esta variante conserva esa funcion pero redistribuye los pesos en tiles Tensix con formato de coma flotante por bloques (`bfloat4_b`).

La cuantizacion no es uniforme: las matrices de atencion, DeltaNet y MLP se almacenan en `bfloat4_b`, mientras que el resto de tensores permanece en BF16. El autor reporta una divergencia media de KL de 0,008462 frente al modelo BF16 original sobre 152 a 16.384 tokens de contexto. El paquete empaquetado ocupa 9,14 GB y se distribuye como tiles Tensix que consumen `tensix-runner` (v0.2.0 o posterior) o la herramienta `tensix_bfp.packed unpack` del repositorio tensix-bfp-gptq.

Es relevante porque permite servir el modelo sobre aceleradores Tenstorrent con decodificacion trazada, alcanzando 64 tok/s sostenidos en un chip Blackhole p300c con 69,9 W y 1,09 J/token, y escalando a 132 tok/s en cuatro chips, lo que abre una alternativa de bajo consumo energetico para clasificacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificacion/decision con atencion, capas DeltaNet y MLP (segun el autor); no se detalla si es transformer hibrido o SSM |
| Parametros totales | No disponible (el recuento del campo de parametros de Hugging Face no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | Validado hasta 16.384 tokens (rango evaluado: 152 a 16.384 tokens) |
| Tipos de cuantizacion | `bfloat4_b` (block floating point, tiles Tensix) en atencion, DeltaNet y MLP; tensores restantes en BF16 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 (heredada de Cloudflare/clef-flash) |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`), configuracion `custom-code` con `ttnn` / `tt-metal`; convertible a BF16 mediante unpack |

## Arquitectura y entrenamiento

La arquitectura combina bloques de atencion con capas DeltaNet y MLP, segun la descripcion del autor. Los pesos estan cuantizados con esquema de punto flotante por bloques `bfloat4_b`, especifico de Tenstorrent, preservando las capas 0, 16 y 31 con una correlacion de Pearson (PCC) de al menos 0,999951 respecto al modelo original.

No se proporcionan detalles de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible. Tampoco se detalla si existe decodificacion especulativa o atencion lineal; si se menciona que la decodificacion en hardware se ejecuta con MTP desactivado y trazas de decodificacion (traced decode) para reducir overhead.

## Capacidades

- Clasificacion de texto y toma de decisiones: el modelo puntua conjuntos de opciones etiquetadas (distribuciones sobre opciones permitidas, evaluadas sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas).
- Razonamiento de opcion multiple en ingles y coreano.
- Evaluacion de preguntas etiquetadas (labeled questions) con contexto de hasta 16.384 tokens.
- Inferencia en hardware Tenstorrent via `tensix-runner`, con tensor paralelismo (TP2, TP4).
- Compatibilidad con el pipeline de `transformers` para referencia, y comprobado su alineamiento con la salida de Transformers (32/32 en 1 chip, 31+1/32 en 2 y 4 chips).
- No hay soporte de tool calling, agentes, vision, audio ni generacion libre de texto descrito en la informacion disponible.

## Casos de uso

- Clasificacion de documentos largos: con contexto validado de hasta 16.384 tokens, el modelo puede puntuar opciones sobre informes extensos sin truncar, usando la distribucion sobre opciones como resultado final.
- Enrutamiento de solicitudes en produccion: dado un conjunto de categorias, el modelo devuelve distribuciones de probabilidad sobre opciones etiquetadas, lo que facilita integrarlo como clasificador en pipelines de backend.
- Moderacion o triaje de contenido en ingles y coreano: su soporte de ambos idiomas permite compartir un mismo modelo para clasificar entradas en ambas lenguas.
- Clasificacion de bajo consumo energetico en edge: en un único chip Blackhole p300c con 69,9 W y 1,09 J/token, la inferencia sostenida es viable en entornos con restricciones energeticas.
- Despliegue escalable con tensor paralelismo: el autor reporta 86-95 tok/s en 2 chips y 110-132 tok/s en 4 chips, adecuado para cargas de clasificacion de alto volumen con hardware Tenstorrent.
- Banco de pruebas para cuantizacion BFP4: util para investigadores que quieran comparar la fidelidad de `bfloat4_b` frente a BF16 con una metrica de referencia (KL media de 0,008462).
- Integracion en pipelines de evaluacion de modelos: su naturaleza de decision-model permite usarlo como juez o evaluador de opciones en tareas etiquetadas.

## Benchmarks y rendimiento

El autor reporta la divergencia media de KL frente al modelo en BF16 (0,008462) y comparaciones detalladas en BENCHMARKS.md sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas.

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, reloj nominal, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `bfp4-packed/` | 1 | 3.032,29 | 60,01 | 59,52 | 64,13 | 69,9 | 1,090 |
| `bfp4-packed/` | 2 | 4.326,19 | 88,19 | 86,32 | 94,83 | 134,1 | 1,414 |
| `bfp4-packed/` | 4 | 5.112,71 | 118,95 | 109,09 | 131,99 | 236,9 | 1,794 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El paquete empaquetado ocupa 9,14 GB (`bfp4-packed/`), sin datos oficiales de VRAM estimada para inferencia; al ser tiles Tensix no esta pensado para GPU convencional.
- Hardware principal: Tenstorrent Blackhole p300c, probado en configuraciones de 1, 2 y 4 chips (TT-QuietBox 2).
- No hay informacion sobre compatibilidad con GPU NVIDIA o AMD en la ficha; talla y requisitos de VRAM no disponibles.
- Despliegue: `tensix-runner` v0.2.0 o posterior; `python -m tensix_bfp.packed unpack` (repositorio tensix-bfp-gptq) para desempaquetar a BF16; libreria `transformers` para referencia del modelo original.
- Latencia y throughput: ver tabla de benchmarks; 64,13 tok/s sostenidos con 1 chip y 131,99 tok/s con 4 chips en decodificacion de 128 tokens con profundidad 0 y 4.096, respectivamente.
- Se recomienda `ttnn 0.83.0` y las versiones concretas de tensor paralelismo indicadas por el autor (TP2/TP4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware/Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/clef-flash-Tensix-BFP4 | No disponible | Validado hasta 16.384 tokens | Apache 2.0 | Tiles Tensix `bfloat4_b`, 9,14 GB | Version cuantizada del modelo base |
| Cloudflare/clef-flash (modelo base) | No disponible | No disponible | Apache 2.0 | BF16, no disponible | Referencia de fidelidad para BFP4 |
| Otros clasificadores de texto | No disponible | No disponible | no disponible | no disponible | No se han identificado alternativas comparables en la informacion disponible |

No se dispone de datos para una comparativa mas amplia: los modelos comparables de la misma categoria (clasificacion de opciones) no estan identificados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se reportan analisis de sesgos en la informacion disponible; al heredar la licencia y datos de Cloudflare/clef-flash, los sesgos del modelo base se conservan.
- El modelo esta disenado para clasificacion/decisión, no para generacion libre; su uso como modelo conversacional puede producir resultados inesperados.
- El rango de idiomas se limita a ingles y coreano; no hay soporte documentado de castellano.
- La evaluacion de fidelidad cubre hasta 16.384 tokens; no hay datos sobre comportamiento mas alla de esa longitud.
- Requiere hardware o herramientas especificas Tenstorrent (`tensix-runner`, `ttnn` 0.83.0); no es un checkpoint utilizable directamente en GPU convencional sin desempaquetar a BF16.
- Licencia Apache 2.0 heredada del modelo base; el autor incluye avisos de cambios en NOTICE y una licencia adicional para el codigo auxiliar (CODE_LICENSE); revisar antes de uso comercial.
- El recuento de parametros oficial de Hugging Face no esta verificado; no debe inferirse el tamano de pesos ni VRAM a partir de el.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinacion: no aplicable de forma directa al ser un modelo de decision, pero las probabilidades sobre opciones pueden ser erroneas si las categorias no estan bien definidas en el prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Guia de ejecuucion del Model Zoo: https://modelzoo.xylolabs.com/m/clef-flash-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: BENCHMARKS.md (referenciado en la model card, repositorio no disponible en la informacion)
- Versiones citadas de la variante Tensix: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix (referencia dentro de la model card)
