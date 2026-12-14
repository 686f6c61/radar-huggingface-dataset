# sultthegreat/candle-r5x-src

## Resumen

candle-r5x-src no es un modelo de lenguaje, sino un snapshot del codigo fuente de un fork de Candle (el framework de tensores e inferencia en Rust desarrollado originalmente por Hugging Face). Lo publica el usuario sultthegreat y corresponde exactamente al arbol de codigo empleado para compilar los binarios de motor que se distribuyen en tres repositorios de modelos: `sultthegreat/ising-35b-r10x`, `sultthegreat/gemma4-31b-r10x` y `sultthegreat/dory-4b-r5x`.

El repositorio resuelve un problema de reproducibilidad y trazabilidad: permite reconstruir los ejecutables `r5x-ising-engine`, `r5x-gemma4-engine` y `dory-engine` a partir del mismo estado de codigo con el que se generaron. Incluye el core de tensores y kernels CUDA, las implementaciones de modelos (`gemma4`, `r5x_ising_35b`, `dory`), el gate de servicio `lazarus-mesh-gate` y el cuantizador `r10x`.

Es relevante para desarrolladores que quieran auditar, recompilar o adaptar esos motores de inferencia, ya que expone contratos de motor de "Tier-2" y parches concretos (por ejemplo, alias de variables de entorno en el motor de Gemma 4). No contiene pesos de modelo ni una model card de un LLM: el tamano del repo es de 0.0 GB y no declara pipeline, idiomas ni parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de codigo fuente de un fork de Candle, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizador R10X incluido en el workspace (`r10x/`); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT (terminos de Candle upstream); los pesos de los modelos referenciados mantienen sus propias licencias |
| Formato de pesos | no disponible (el repo no contiene pesos; los motores consumen los pesos de los repos de modelo) |

## Arquitectura y entrenamiento

El contenido es un arbol de workspace en Rust compuesto por varios crates: `candle-core` y `candle-kernels` (tensores y kernels CUDA descritos como "0-FMUL"), `candle-transformers` (implementaciones de modelos, entre ellas `gemma4`, `r5x_ising_35b` y `dory`), `candle-nn` y `candle-examples` (capas y ejemplos que producen los binarios distribuidos), `lazarus-mesh-gate` (gate de servicio con stencil UDP y proxy HTTP) y `r10x` (cuantizador).

La procedencia declarada es el repositorio `~/candle` en el commit `afd1e7e4` (contratos de motor Tier-2) mas el estado no commiteado del arbol de trabajo a fecha de 2026-12-12, incluyendo el parche de alias de entorno plano para `r5x-gemma4-engine` y cambios en `candle-transformers/src/models/gemma4/text.rs`. Las rutas absolutas de la maquina de compilacion se han sustituido por marcadores (`<weights>/`, `<workspace>/`), por lo que es obligatorio pasar rutas explicitas. No hay informacion sobre datos de entrenamiento, tokens ni tecnicas de alineacion, porque no se trata de un modelo entrenado.

## Capacidades

- Compilacion de tres motores de inferencia en Rust con soporte CUDA: `r5x-ising-engine`, `r5x-gemma4-engine` y `dory-engine`.
- Build con `cargo build --release --features cuda --example <motor>`, requiriendo Rust estable, CUDA 12.4 y driver de NVIDIA.
- Implementaciones de modelos dentro de `candle-transformers`: `gemma4`, `r5x_ising_35b` y `dory`.
- Compatibilidad de variables de entorno en el motor de Gemma 4: alias planos `DENSE_LAZY` y `KV_REUSE`, con aceptacion de los nombres legacy `QNEST_...`.
- Servicio mediante `lazarus-mesh-gate`, que combina stencil UDP y proxy HTTP.
- Cuantizacion mediante el crate `r10x`.
- No incluye pesos, tokenizadores ni capacidades de generacion por si mismo.

## Casos de uso

- Reproducibilidad de builds: recompilar los binarios exactos distribuidos en los repos de modelo para verificar que el ejecutable publicado corresponde al codigo fuente declarado.
- Auditoria de seguridad: revisar los kernels CUDA y las implementaciones de modelos antes de desplegar los motores en infraestructura propia.
- Desarrollo de motores personalizados: partir de este fork para anadir modelos o modificar las implementaciones existentes de `gemma4`, `r5x_ising_35b` o `dory`.
- Integracion en pipelines de CI: usar los comandos de build documentados para generar artefactos reproducibles con CUDA 12.4 en imagenes de integracion continua.
- Despliegue de servicio de inferencia: emplear `lazarus-mesh-gate` como capa de proxy HTTP y comunicacion UDP delante de los motores.
- Investigacion sobre cuantizacion: utilizar el crate `r10x` para estudiar o adaptar el esquema de cuantizacion aplicado a los modelos referenciados.
- Migracion de configuracion: aprovechar los alias de entorno planos para actualizar despliegues que aun usan los nombres legacy `QNEST_...`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Toolchain: Rust estable, CUDA 12.4 (toolkit y runtime) y driver de NVIDIA para compilar con `--features cuda`.
- VRAM estimada para inferencia: no disponible (depende de los modelos referenciados, no incluidos en este repo).
- GPU recomendadas: no disponible; el unico requisito documentado es una GPU NVIDIA con CUDA 12.4.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: binarios propios generados con Cargo (`target/release/examples/`) y el gate `lazarus-mesh-gate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| candle-r5x-src | Fork de Candle (codigo fuente) | no aplica | no aplica | MIT | Motores R5X/R10X y cuantizador |
| Candle upstream (Hugging Face) | Framework de inferencia en Rust | no aplica | no aplica | MIT/Apache-2.0 | Base sobre la que se construye este fork; sin motores R5X |
| Repos de modelo `ising-35b-r10x`, `gemma4-31b-r10x`, `dory-4b-r5x` | Pesos y binarios de modelo | 35B, 31B y 4B segun nombre | no disponible | no disponible | Consumen los motores compilados desde este repo |

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, tokenizadores ni configuracion de inferencia; no puede usarse directamente para generar texto.
- El estado del codigo incluye cambios no commiteados del 2026-12-12, por lo que el snapshot no equivale a un commit limpio del repositorio original.
- Las rutas por defecto estan saneadas a marcadores; es obligatorio pasar rutas explicitas de pesos y workspace o los motores fallaran.
- Requiere CUDA 12.4 y driver de NVIDIA; no se documenta soporte para CPU, ROCm ni Metal.
- La licencia MIT cubre el codigo, pero los pesos de los modelos referenciados mantienen sus propias licencias, que no se detallan aqui.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline ni idiomas declarados; no hay evidencia externa de validacion por terceros.
- Riesgo de alucinacion, sesgos y limitaciones de contexto: no aplicables al ser codigo fuente, y no disponibles para los modelos referenciados en esta informacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sultthegreat/candle-r5x-src
- Modelo referenciado: https://huggingface.co/sultthegreat/ising-35b-r10x
- Modelo referenciado: https://huggingface.co/sultthegreat/gemma4-31b-r10x
- Modelo referenciado: https://huggingface.co/sultthegreat/dory-4b-r5x
- Candle upstream: https://github.com/huggingface/candle
