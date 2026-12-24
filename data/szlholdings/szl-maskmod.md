# SZLHOLDINGS/szl-maskmod

## Resumen

`sZL-maskmod` (ID `SZLHOLDINGS/szl-maskmod`) no es un modelo de lenguaje: es un repositorio puntero publicado por SZL Holdings que, segun la propia model card auditada el 2026-12-21, no contiene ni pesos ni codigo ejecutable. El listado del repositorio son 12 ficheros y 632.509 bytes en total, limitados a model card, licencia, avisos, recursos graficos y recibos de auditoria; el tamano declarado del repo es 0,0 GB. El propio autor indica que "nada de este repositorio puede cargarse como modelo ni ejecutarse como codigo".

El nombre remite a un kernel publicado en el espacio `kernels` de Hugging Face (`kernels/SZLHOLDINGS/szl-maskmod`) y desarrollado en GitHub (`szl-holdings/szl-maskmod`), que se carga mediante la libreria `kernels` (version 0.17.2 o posterior) con `get_kernel`. Su relevancia ahora es, por tanto, metodologica: documenta un caso real de desplazamiento de artefactos desde un repo de "modelo" hacia el repositorio de kernels, y sirve de advertencia para pipelines que resuelven por nombre de repo sin verificar que existan pesos descargables.

Al no existir ficha tecnica de modelo propiamente dicha, los apartados siguientes recogen esta situacion y marcan como "no disponible" todos los parametros que la informacion proporcionada no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene pesos de modelo; apunta a un kernel de `kernels/SZLHOLDINGS/szl-maskmod`) |
| Parametros totales | No disponible (0,0 GB de artefactos en el repo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (recursos graficos: CC BY 4.0) |
| Formato de pesos | Ninguno (sin safetensors, GGUF ni pesos en otro formato) |
| Tamano del repositorio | 0,0 GB; 12 ficheros, 632.509 bytes |
| Libreria declarada | `kernels` (0.16 o posterior para el espacio de kernels) |
| Fecha de creacion | 2026-11-26 |
| Ultima actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura, datos de entrenamiento, procesos de alineacion (RLHF, DPO) o innovaciones tecnicas. El repositorio es de tipo `szl-kind:card-only`, es decir, solo contiene material de documentacion y auditoria, sin artefactos consumibles por un runtime de inferencia.

Lo unico documentado es el mecanismo de distribucion: el kernel se aloja en `kernels/SZLHOLDINGS/szl-maskmod` y se invoca con `get_kernel("SZLHOLDINGS/szl-maskmod", version=1, trust_remote_code=True)` tras instalar `kernels>=0.17.2` y `torch`. El flujo `hf-kernel-publish` del repositorio de GitHub compila el kernel, lo verifica a traves de `get_kernel` y actualiza este puntero; los commits de este repo de modelo no corresponden a revisiones del kernel.

## Capacidades

- Generacion de texto, razonamiento, codigo: no disponible.
- Vision, audio, matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidad especial verificable: el repositorio funciona como puntero documental hacia un kernel, no como artefacto ejecutable.

## Casos de uso

- Verificacion de integridad en pipelines de datos: antes de descargar, un job de ingesta puede comprobar el campo `szl-kind:card-only` y el recuento de ficheros (12) para descartar repos sin pesos y evitar errores de carga en produccion.
- Auditoria de catalogo de modelos: el repo incluye el tag `szl-audit:2026-12-21` y remite al informe de auditoria de los 401 repositorios de la organizacion en `SZLHOLDINGS/wave-logs` (`mesh/2026-12-21/org-model-audit/`), util como muestra repetible de clasificacion de repositorios por tipo de artefacto.
- Trazabilidad de kernels: quien necesite el kernel puede seguir el flujo documentado con `kernels>=0.17.2`, `get_kernel` y `trust_remote_code=True`, revalidando la revision concreta del espacio `kernels`.
- Formacion de desarrolladores: ejemplo de migracion de un artefacto de un repo de modelo a un repositorio de kernels y de las implicaciones de versionado (los commits del repo de modelo no equivalen a revisiones del kernel).
- Deteccion de confusion de nombres en busquedas: util para depurar scripts que asumen que todo repo de modelos de Hugging Face contiene un `config.json` y pesos descargables.
- Control de licencias y atribucion: la model card documenta Apache-2.0 para el paquete y CC BY 4.0 para el material grafico, con aviso de marca, lo que permite construir plantillas de cumplimiento para repositorios de tipo documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos que cargar.
- GPU recomendadas: no aplica; el artefacto ejecutable (kernel) vive en otro repositorio y sus requisitos no estan en la informacion disponible.
- GPU de consumo: no aplica para este repositorio.
- Opciones de despliegue: `kernels>=0.17.2` con `torch` para el kernel referenciado, via `get_kernel("SZLHOLDINGS/szl-maskmod", version=1, trust_remote_code=True)`. No hay soporte vLLM, llama.cpp, Ollama ni TGI porque no existen pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no hay un modelo de la misma categoria con el que comparar parametros, contexto o rendimiento, ya que el repositorio no contiene un modelo.

| Aspecto | `SZLHOLDINGS/szl-maskmod` | Repos tipicos de modelos | Alternativas comparables |
|---|---|---|---|
| Contenido | 12 ficheros documentales, 632.509 bytes | Pesos + config + tokenizer | No disponible |
| Parametros | No aplica | Variable | No disponible |
| Contexto | No disponible | Variable | No disponible |
| Licencia | Apache-2.0 / CC BY 4.0 (graficos) | Variable | No disponible |
| Uso comercial | Permitido por licencia para el material incluido | Variable | No disponible |

## Limitaciones y advertencias

- No contiene pesos ni codigo ejecutable: cualquier intento de cargarlo como modelo fallara.
- El nombre puede inducir a confundirlo con un modelo; el propio autor lo desmiente en la seccion inicial de auditoria.
- `trust_remote_code=True` en el flujo documentado implica ejecutar codigo de terceros; conviene auditar la revision del kernel antes de usarlo en produccion.
- Los commits del repositorio de modelo no son revisiones del kernel: no deben usarse como referencia de version.
- Descargas: 0; likes: 0. No hay evidencia de adopcion ni de mantenimiento continuado mas alla de la ultima actualizacion del 2026-12-21.
- Idiomas, contexto y sesgos: no disponibles, por lo que no se pueden evaluar riesgos de alucinacion ni cobertura linguistica.
- Las restricciones de uso del material grafico vienen de CC BY 4.0 y del aviso de marca; no afectan al codigo bajo Apache-2.0, pero deben respetarse en republicacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-maskmod
- Kernel referenciado: https://huggingface.co/kernels/SZLHOLDINGS/szl-maskmod
- Repositorio de codigo fuente: https://github.com/szl-holdings/szl-maskmod
- Informe de auditoria de la organizacion: `SZLHOLDINGS/wave-logs`, ruta `mesh/2026-12-21/org-model-audit/`
- Recursos de marca: https://github.com/szl-holdings/szl-brand
- Licencia del material grafico: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/LICENSE
- Aviso de marca: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/NOTICE
- Imagen de tarjeta: https://huggingface.co/SZLHOLDINGS/szl-maskmod/resolve/main/og-card.png
