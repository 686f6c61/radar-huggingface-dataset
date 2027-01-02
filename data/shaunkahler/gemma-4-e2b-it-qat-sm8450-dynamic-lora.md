# shaunkahler/Gemma-4-E2B-it-QAT-SM8450-Dynamic-LoRA

## Resumen

Gemma-4-E2B-it-QAT-SM8450-Dynamic-LoRA es una adaptacion del modelo base google/gemma-4-E2B-it-qat-mobile-transformers, desarrollada de forma independiente por Shaun Kahler en diciembre de 2026, que permite cargar adaptadores LoRA de rango 8 en tiempo de ejecucion sobre un grafo compilado para la NPU Hexagon v69 del Snapdragon 8 Gen 1 (SM8450). El problema que resuelve es tecnico y muy concreto: en despliegues sobre NPU movil, el grafo de computacion y los layouts de tensores quedan fijados en la compilacion, de modo que aplicar un adaptador LoRA nuevo obligaba tradicionalmente a recompilar el artefacto de despliegue. Este proyecto expone las matrices del adaptador como entradas reemplazables en las firmas `prefill_128` y `decode`.

El artefacto se distribuye en formato `.litertlm` con un tamano de 2,59 GB (2,41 GiB), aproximadamente un 13 % menor que el bundle de referencia QAT para SM8450 de 2,97 GB, y amplia la grafo de 30-31 salidas a 44-66 salidas tras reparar los descriptores de tensor INT8 intercalados con las salidas de KV cache. El modelo base es un Gemma 4 E2B-it con cuantizacion QAT, orientado a inferencia de texto en ingles con una capacidad de contexto de referencia de 4.096 tokens en total entre prompt y generacion. Es relevante ahora porque demuestra un patron viable de "cabeza compilada fija + adaptadores intercambiables" sobre aceleradores moviles reales, con validacion en un Galaxy S22 fisico.

La ficha se centra en el artefacto publicado, no en la familia Gemma 4 en general; muchos detalles del entrenamiento del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B-it) con grafo compilado para NPU Hexagon v69 y adaptadores LoRA dinamicos; detalles internos del backbone no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens totales de prompt y generacion (capacidad de referencia) |
| Tipos de cuantizacion | QAT del modelo base; tensores INT8 en contextos QNN; buffers de adaptador en float32 little-endian |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); adaptadores empaquetados en `a.raw` y `b.raw`; packer acepta PEFT con `adapter_config.json` y `adapter_model.safetensors` |
| Tamano del modelo | 2,59 GB (2,41 GiB); el repo ocupa 2,6 GB |
| Plataforma objetivo | Samsung Galaxy S22, Snapdragon 8 Gen 1 (SM8450), Hexagon v69 |
| Runtime | LiteRT-LM 0.17.1, Qualcomm QNN 2.50.0, LiteRT commit `9fe5be45564c868408e6514c8aabb83e211a0911` |
| Firmas de grafo | `prefill_128`, `decode` |
| Interfaz de adaptador | Rango 8, 50 pares de proyeccion, 5,36 MB en buffers float32 empaquetados |
| Objetivos del adaptador | Proyecciones query en caps. 0-34; proyecciones value en caps. 0-14 |
| Ejecucion | Hibrida NPU/CPU; proyeccion de vocabulario en CPU |
| Modalidada | Inferencia de texto |

## Arquitectura y entrenamiento

La arquitectura es la de Gemma 4 E2B-it en su variante mobile con QAT, compilada por Qualcomm QNN para el Hexagon v69 del SM8450, y preservando la particionacion de grafo orientada a hardware del bundle de referencia. Sobre ese backbone se anaden dos entradas independientes y reemplazables de float32 little-endian en ambas firmas (`prefill_128` y `decode`): un buffer A de forma `[50, 8, 1536]` (2.457.600 bytes) y un buffer B de forma `[724992]` (2.899.968 bytes). Las matrices se aplican como correccion LoRA `(alpha/r)·B·A` con rango 8 y alpha 16, es decir, escala 2, que el packer aplica una sola vez sobre B. Los pares de proyeccion se ordenan como Q para las capas 0-34 y V inmediatamente despues de Q en las capas 0-14.

El otro componente tecnico destacable es la reparacion del wrapper LiteRT/QNN: los contextos QNN compilados exponian puertos de salida internos intercalados con las salidas de KV cache, y el wrapper ahora declara los 49 descriptores adicionales de tensor INT8 en su posicion correcta, con nombres, formas, tipos de datos y metadatos de cuantizacion coincidentes. Esto eleva las salidas de decodificacion de 31 a 66 y las de prefill de 30 a 44, anadiendo 32.768 bytes de metadatos sin tocar los contextos de acelerador compilados, las firmas de grafo, las entradas y salidas originales ni el tokenizer. El packer valida rango 8, alpha 16, nombres de tensor compatibles y las 100 formas de matriz (A `[8, 1536]`, Q B `[2048, 8]` o `[4096, 8]` cuando el indice de capa modulo 5 es 4, V B `[256, 8]` o `[512, 8]` en el mismo caso) y aplica un factor de balanceo opcional para experimentos numericos con el runtime cuantizado.

No hay en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se describen innovaciones del backbone como atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en ingles con el tokenizer y la plantilla de chat originales de Gemma 4 E2B-it.
- Intercambio en caliente de adaptadores LoRA de rango 8 sin recompilar el artefacto `.litertlm`, mediante la carga de los buffers `a.raw` y `b.raw`.
- Inferencia hibrida NPU/CPU, con la proyeccion de vocabulario delegada en CPU.
- Soporte de dos firmas de grafo: `prefill_128` (prellenado por lotes de 128 tokens) y `decode` (decodificacion token a token).
- Gestion de KV cache delegada en el runner de referencia de despacho directo.
- Capacidad de comparar baseline, inferencia con adaptador y baseline restaurado en una sola ejecucion (`--compare`), lo que habilita validacion A/B de adaptadores.
- Razonamiento, codigo, matematicas, tool calling, uso de agentes, vision y audio: no disponibles en la informacion proporcionada para este artefacto.

## Casos de uso

- Personalizacion de asistentes moviles sin recompilacion: en una aplicacion Android de idioma o dominio fijo, el desarrollador puede distribuir adaptadores LoRA de rango 8 (por ejemplo, para un sector vertical o un estilo de respuesta) y cargarlos en tiempo de ejecucion sobre el mismo `.litertlm` compilado para SM8450, evitando publicar un binario nuevo por cada personalizacion.
- Experimentacion de adaptadores en dispositivo: el runner de referencia con `--compare` permite medir, en un Galaxy S22 fisico, el efecto de un adaptador frente a buffers a cero y verificar la restauracion del baseline mediante el checksum del primer logit, util para validar calidad antes de publicar un adaptador.
- Pipelines de investigacion LoRA sobre modelos cuantizados: el packer acepta directorios PEFT con `adapter_config.json` y `adapter_model.safetensors` y valida las 100 formas de matriz, lo que lo convierte en una herramienta util para comprobar compatibilidad estructural de adaptadores entrenados con PEFT antes de desplegarlos en NPU.
- Despliegue de bajo consumo en hardware movil existente: al ejecutar en la NPU Hexagon v69 con el backbone QAT y solo 5,36 MB de buffers de adaptador, el flujo es adecuado para dispositivos con bateria limitada donde no cabe un segundo modelo completo en memoria.
- Evaluacion de A/B de dominios en produccion: la capacidad de alternar adaptadores sobre el mismo modelo permite servir dos variantes de respuesta (por ejemplo, tono formal frente a tono tecnico) compilando una sola vez el grafo y tardando solo la carga de 5,36 MB de buferes.
- Formacion tecnica en compilacion para NPU: la reparacion documentada de descriptores INT8 intercalados con KV cache y el desglose de firmas de grafo sirven como caso de estudio reproducible para ingenieros que integren LiteRT-LM con QNN 2.50.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion descrita es cualitativa y de ejecucion en dispositivo: pruebas en un Galaxy S22 fisico que produjeron salida distinta con el adaptador activo y restauraron el baseline al desactivarlo, coincidencia de checksum entre el artefacto publicado y el probado en dispositivo, y validacion estatica de los 49 descriptores de tensor reparados con preservacion de los contextos QNN compilados.

## Requisitos de hardware

- Plataforma objetivo: Samsung Galaxy S22 con Snapdragon 8 Gen 1 (SM8450) y Hexagon v69, con LiteRT-LM 0.17.1, QNN 2.50.0 y Python nativo arm64 de Android (por ejemplo, Termux).
- Almacenamiento: 2,59 GB para el `.litertlm` y 5,36 MB adicionales por adaptador empaquetado.
- Memoria: no disponible la cifra exacta de VRAM/RAM requerida; el diseno híbrido coloca la proyeccion de vocabulario en CPU y el resto en NPU, por lo que la compilacion esta pensada para el presupuesto de memoria de un movil de gama alta.
- GPU de escritorio: no aplicable en la informacion disponible; el artefacto es especifico de SM8450/Hexagon v69 y no se documenta ejecucion en A100, H100 ni RTX 4090.
- Opciones de despliegue: LiteRT-LM con el runner de despacho directo incluido en `runtime/`; no se describe soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-E2B-it-QAT-SM8450-Dynamic-LoRA (este) | No disponible | 4.096 tokens | `.litertlm`, SM8450 / Hexagon v69 | Apache-2.0 | LoRA dinamico en NPU, 2,59 GB |
| google/gemma-4-E2B-it-qat-mobile-transformers (base) | No disponible | No disponible en la informacion | Transformers / mobile QAT | No disponible en la informacion | Modelo base sin interfaz de adaptador dinamico |
| Bundle de referencia QAT para SM8450 de la comunidad | No disponible | No disponible | QAT compilado para SM8450 | No disponible en la informacion | 2,97 GB, un 13 % mayor que este artefacto |

No se han identificado en la informacion proporcionada otros modelos comparables con las mismas caracteristicas de adaptador LoRA dinamico sobre NPU movil.

## Limitaciones y advertencias

- El artefacto esta compilado para SM8450 / Hexagon v69 con QNN 2.50.0 y LiteRT-LM 0.17.1; otros SoC o versiones de runtime no estan soportados segun la documentacion del autor.
- Solo ingles (`en`) como idioma declarado.
- Capacidad de contexto de referencia limitada a 4.096 tokens totales entre prompt y generacion.
- La interfaz de adaptador es rigida: rango 8, alpha 16, exactamente 50 pares de proyeccion, query en capas 0-34 y value en capas 0-14, con formas de matriz fijadas y dependientes del indice de capa modulo 5.
- El packer aplica la escala alpha/r una sola vez sobre B; un adaptador mal empaquetado puede degradar la salida sin aviso, ya que la validacion es estructural (formas y nombres), no de calidad.
- La proyeccion de vocabulario se ejecuta en CPU, lo que puede limitar la tasa de generacion frente a una ejecucion totalmente en NPU.
- El modelo puede alucinar; no se han publicado evaluaciones de sesgo, seguridad ni robustez para este artefacto.
- El proyecto se describe como ingenieria independiente y se distribuye con licencia Apache-2.0 sobre un trabajo derivado de un modelo base de Google; el autor no publica garantias de soporte ni mantenimiento.
- Cuando los buffers del adaptador se dejan a cero, la inferencia debe reproducir el baseline; cualquier discrepancia indica un problema de empaquetado o de integracion del wrapper QNN.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shaunkahler/Gemma-4-E2B-it-QAT-SM8450-Dynamic-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
- Revision del tokenizer del modelo base: `dd693ff40353f057ca5f07e945ad867f4afbf2ec` (https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers/tree/dd693ff40353f057ca5f07e945ad867f4afbf2ec)
- Commit de LiteRT fijado por LiteRT-LM 0.17.1: `9fe5be45564c868408e6514c8aabb83e211a0911`
