# Xylolabs/Ling-3.2-flash-Strata-tt-model

## Resumen

Ling-3.2-flash-Strata-tt-model es un paquete de pesos e inferencia de Xylolabs que permite ejecutar el modelo MoE Ling-3.2-flash (desarrollado por inclusionAI, 560B parametros totales y 25B activos) sobre aceleradores Tenstorrent Blackhole P300x2 con cuatro chips en configuracion TP4+EP4. No es un modelo nuevo, sino una adaptacion del modelo base al ecosistema tt-model de Tenstorrent: los pesos se empaquetan en el formato Strata y se sirven mediante tt-model-manager.

Su relevancia es practica: demuestra que un MoE de 560B puede caber en 128 GB de GDDR6 de cuatro chips Blackhole y generar a 10,4 tok/s con un consumo de 153,7 W, lo que ofrece una alternativa de hardware no NVIDIA para inferencia de modelos fronterizos en local. Las limitaciones son notables: solo texto, un unico usuario (`max_num_seqs: 1`) y un contexto maximo de 4.224 tokens.

El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc., publicada bajo licencia MIT para los pesos y Apache-2.0 para los scripts. La version actual incorpora tool calling con formato propio y la posibilidad de activar el modo de razonamiento por peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en transformer con MLA (multi-head latent attention) y KDA (kernel/decoder attention segun la nomenclatura del autor) sobre Blackhole Tensix; empaquetado Strata |
| Parametros totales | 560B |
| Parametros activos | 25B |
| Longitud de contexto | 4.224 tokens |
| Tipos de cuantizacion | Pesos empaquetados en formato Strata (compatible con tensix-bfp-gptq); no se detallan otros esquemas |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos); Apache-2.0 (scripts) |
| Formato de pesos | Strata (bundle tt-model, 139 GB en disco) |

## Arquitectura y entrenamiento

El modelo subyacente es Ling-3.2-flash de inclusionAI, un MoE de 560B parametros totales y 25B activos con mecanismos de atencion MLA y KDA, tal como indican las etiquetas de la model card (`bailing-moe`, `mla`, `kda`). Xylolabs no ha reentrenado el modelo: ha convertido y empaquetado los pesos al formato Strata para su ejecucion en Blackhole P300x2 con paralelismo tensorial (TP4) y de expertos (EP4) sobre cuatro chips.

No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion. Tampoco se detallan innovaciones de decodificacion especulativa ni de cuantizacion mas alla de la mencion al repositorio tensix-bfp-gptq. En la version del 27 de diciembre de 2026 se ha anadido soporte para tool calls en el formato nativo del modelo y activacion opcional del modo de razonamiento (etiquetas think) por peticion, ademas de actualizar la dependencia tt-strata a v0.1.5.

## Capacidades

- Generacion de texto en un unico turno o multi-turno, con un maximo de 4.224 tokens de contexto.
- Tool calling / function calling en el formato propio del modelo (soporte incorporado el 27 de diciembre de 2026).
- Modo de razonamiento (thinking) activable por peticion, con etiquetas think.
- Capacidad multilingue: no disponible como dato explicito, aunque el modelo base Ling-3.2-flash esta orientado a texto generico.
- Ejecucion en hardware Tenstorrent Blackhole P300x2 (2x p300c en anillo 1x4, 128 GB GDDR6).
- Compatibilidad con el ecosistema tt-model: `tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`.

## Casos de uso

- Inferencia local de un modelo fronterizo en hardware alternativo a NVIDIA: permite desplegar un MoE de 560B en un TT-QuietBox 2 con cuatro chips Blackhole, util para laboratorios que quieren evaluar el stack de Tenstorrent con modelos de gran escala.
- Asistentes de programacion de un solo usuario: con tool calling y modo thinking activable, el modelo puede usarse como copiloto en entornos de desarrollo monousuario donde no se requiere concurrencia.
- Pruebas de portabilidad de modelos MoE: sirve para validar pipelines de empaquetado (Strata, tensix-bfp-gptq) y detectar cuellos de botella en TP4/EP4 antes de llevar un modelo a produccion.
- Investigacion sobre cuantizacion a bajo bit (bfp): el repositorio tensix-bfp-gptq permite estudiar el comportamiento de pesos comprimidos en Blackhole frente a formatos tradicionales.
- Evaluacion energetica de inferencia: los datos publicados (14,8 J/tok, 153,7 W en cuatro chips) hacen de este paquete un caso de estudio para comparar eficiencia energetica entre aceleradores.
- Servicio de generacion de texto en un solo usuario para demostraciones internas: `tt-model serve` expone un servidor OpenAI-like en el puerto 20000, adecuado para demos controladas con un unico cliente.
- Generacion de codigo asistida de baja concurrencia: en un entorno de desarrollador individual, el modelo puede responder completions y llamadas a herramientas sin competencia por el batch.

## Benchmarks y rendimiento

Datos publicados por el autor en el perfil p300x2 (batch 1, host Ryzen 9 9950X con boost desactivado a 4,3 GHz, prompt en prosa inglesa):

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 17,3 s | 29,5 tok/s | 10,40 tok/s | 153,7 W | 14,79 | 4 chips TP4+EP4, traced (d4096: 10,36 tok/s, 159,9 W; 31,57 GiB/chip) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a `BENCHMARKS.md` para longitudes de prompt y comprobaciones adicionales, pero no se han incluido en la card. La longitud de prompt por defecto es de 512 tokens de entrada y 128 de salida.

## Requisitos de hardware

- VRAM equivalente: 31,57 GiB por chip en configuracion d4096, sobre un total de 128 GB GDDR6 repartidos entre los cuatro chips Blackhole P300x2 (2x p300c).
- Almacenamiento: 139 GB en disco para los pesos empaquetados en Strata; el primer arranque los descarga salvo que se indique `--store`.
- GPU/aceleradores recomendados: Tenstorrent Blackhole P300x2 (2x p300c, anillo 1x4) en TT-QuietBox 2 con 180 W por chip. No es compatible con NVIDIA ni AMD, ya que el bundle usa kernels Tensix.
- Consumo en reposo del TT-QuietBox 2: 153,7 W para el conjunto de cuatro chips a 10,4 tok/s.
- Requisitos de software: Linux x86_64, TT-KMD >= 2.11, tt-model-manager y tt-strata v0.1.5.
- Tiempo de arranque: el primer arranque compila kernels para cada longitud de prompt antes de exponer el servidor; arranques posteriores tardan unos 3 minutos.
- Despliegue: exclusivamente mediante `tt-model` (pull, serve, check, stop). No se contemplan vLLM, llama.cpp, Ollama ni TGI por incompatibilidad de formato.
- Latencia y throughput: TTFT de 17,3 s para 512 tokens de entrada, prefill a 29,5 tok/s y decoding a 10,40 tok/s con un unico usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash-Strata-tt-model | 560B / 25B activos | 4.224 | 10,4 tok/s (4x Blackhole) | MIT | tt-model, TT-QuietBox 2 |
| inclusionAI/Ling-3.2-flash | 560B / 25B activos | No disponible | No disponible | MIT | Hugging Face (modelo base original) |
| Xylolabs/Ling-3.2-flash-Strata | 560B / 25B activos | No disponible | Pesos empaquetados para Strata | MIT | Hugging Face |

El modelo base original y el bundle Strata comparten arquitectura y licencia; las diferencias son de formato y de soporte de ejecucion. No hay informacion en la card sobre modelos comparables de la misma categoria ejecutados en hardware Tenstorrent.

## Limitaciones y advertencias

- Contexto maximo de 4.224 tokens: insuficiente para tareas de razonamiento largo, agentes multi-turno complejos o documentos extensos.
- Monousuario (`max_num_seqs: 1`): no apto para servicio concurrente ni para cargas con varios clientes.
- Solo texto: sin capacidad multimodal (vision, audio).
- No se detallan los idiomas soportados; el modelo base esta orientado principalmente a texto generico y hay riesgo de degradacion en idiomas distintos del ingles y el chino.
- Riesgo de alucinacion inherente a modelos de gran escala; no se documentan evaluaciones de fiabilidad factual.
- No se publican benchmarks academicos en la card, por lo que la calidad frente a modelos de 560B no puede verificarse.
- La compilacion de kernels en el primer arranque implica tiempos de inicializacion largos y dependencia del entorno de compilacion.
- Es un proyecto comunitario independiente: no hay soporte oficial de Tenstorrent Inc. y las marcas Tensix, Blackhole y Wormhole pertenecen a esa empresa.
- Requiere hardware especifico Blackhole P300x2: no hay portabilidad trivial a otras plataformas.
- Licencia MIT para pesos y Apache-2.0 para scripts: permite uso comercial, pero conviene revisar el archivo `LICENSE-MODEL` del repositorio para confirmar condiciones.
- El paquete no incluye garantias de actualizacion ni backwards compatibility; la version actual incluye cambios de formato en tool calls y thinking que pueden romper integraciones previas.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Ling-3.2-flash-Strata-tt-model
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Pesos empaquetados Strata: https://huggingface.co/Xylolabs/Ling-3.2-flash-Strata
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ling-3.2-flash-Strata-tt-model/blob/main/BENCHMARKS.md
- LICENSE-MODEL: https://huggingface.co/Xylolabs/Ling-3.2-flash-Strata-tt-model/blob/main/LICENSE-MODEL
