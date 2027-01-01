# tuhoiisa/Qwen4-35B-A3B-imatrix

## Resumen

`tuhoiisa/Qwen4-35B-A3B-imatrix` no es un modelo de lenguaje en si, sino una matriz de importancia (`imatrix`) reutilizable para `llama.cpp` generada especificamente para la arquitectura `Qwen4-35B-A3B`. La publica el usuario tuhoiisa y se emplea como entrada de `llama-quantize --imatrix` para producir cuantizaciones GGUF de menor perdida de calidad, en concreto las variantes Unsloth Dynamic v3.5 (`UD-*`) que el propio autor distribuye en su perfil.

El paquete contiene un unico fichero GGUF de 0,36 GiB (388 MB), `imatrix-Qwen4-35B-A3B-calibv3.gguf`, junto con el corpus de calibracion `calibration_datav3.txt` usado para generarlo. Su relevancia es practica: permite repetir cuantizaciones IQ/UD del modelo base `Qwen/Qwen4-35B-A3B` (MoE de 35B parametros totales y 3B activos, segun la nomenclatura del ID) sin recalcular la matriz, algo costoso en tiempo de computo.

El repo tiene un uso muy reducido (24 descargas y 1 like en el momento de la consulta) y se publica bajo licencia Apache 2.0, heredada del modelo base. No incluye pesos del modelo ni documentacion sobre arquitectura, entrenamiento o capacidades del mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto auxiliar de cuantizacion para Qwen4-35B-A3B, no un modelo) |
| Parametros totales | no disponible (metadatos del Hub: 97.245.088 tensores/elementos de pesos completos) |
| Parametros activos | no disponible (el ID sugiere 3B activos sobre 35B en el modelo base, sin confirmar en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica al artefacto; la model card muestra como ejemplo `IQ4_XS` |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (matriz de importancia); corpus de calibracion en texto plano `.txt` |

## Arquitectura y entrenamiento

El fichero es una importance matrix de `llama.cpp`: un tensor auxiliar que asigna importancias por columna/activacion obtenidas sobre un corpus de calibracion (`calibration_datav3.txt`) para guiar la cuantizacion. No contiene pesos del modelo ni informacion de entrenamiento, RLHF o DPO. El integrador la aplica durante `llama-quantize` para reducir el error de cuantizacion en capas sensibles.

Segun la model card, la matriz esta vinculada a la arquitectura MoE `Qwen4-35B-A3B` y se ha reutilizado para las releases GGUF `tuhoiisa/Swift-Qwen4-35B-A3B-UD-GGUF` y `tuhoiisa/Qwen4-35B-A3B-Uncensored-UD-GGUF` (Unsloth Dynamic v3.5 `UD-*`). No se detalla la composicion del corpus de calibracion, el numero de muestras ni los parametros exactos de generacion de la matriz.

## Capacidades

- Generacion de matrices de importancia para cuantizacion de modelos `Qwen4-35B-A3B` en `llama.cpp`.
- Uso directo con `llama-quantize --imatrix` para producir cuantizaciones como `IQ4_XS`.
- Reutilizable en cuantizaciones derivadas del modelo base (variantes `UD-*` del perfil del autor).
- No tiene capacidades de generacion de texto, codigo, vision ni tool calling por si mismo.
- No soporta tool calling ni razonamiento multi-paso: es un tensor auxiliar.

## Casos de uso

- Cuantizacion reproducible del modelo base: descargar la matriz y ejecutar `llama-quantize` sobre una copia BF16 de `Qwen4-35B-A3B` para obtener GGUF `IQ4_XS` sin recalcular importancias.
- Ahorro de tiempo en proyectos de despliegue local: evita el coste de computo de recalcular la matriz sobre un corpus de calibracion, util en entornos con GPU limitada.
- Produccion de variantes `UD-*`: la matriz sirve de base para las releases `Swift-Qwen4-35B-A3B-UD-GGUF` y `Qwen4-35B-A3B-Uncensored-UD-GGUF` en el perfil del autor.
- Evaluacion comparativa de cuantizaciones: permite cuantizar el modelo con `IQ4_XS` y otras recetas usando la misma matriz y medir la degradacion de forma consistente.
- Investigacion sobre calibracion: el corpus `calibration_datav3.txt` incluido puede usarse para estudiar el efecto de la seleccion de datos en la calidad de la cuantizacion.
- Integracion en pipelines de conversion: como paso previo a la distribucion de GGUF en entornos de despliegue con `llama.cpp`, Ollama o servidores TGI/llama-server.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia: no aplica; el artefacto es una matriz de 388 MB en disco, no un modelo ejecutable.
- Para usar con `llama-quantize`: requiere memoria suficiente para cargar el modelo BF16 de origen; no se dispone de cifras detalladas en la model card.
- GPU recomendadas: no disponibles.
- Uso en GPU de consumo: la generacion de la matriz (no la inferencia) suele requerir GPU de alta memoria; no hay datos concretos.
- Opciones de despliegue: `llama.cpp` (`llama-quantize` con `--imatrix`); el uso posterior de los GGUF derivados se realiza con `llama.cpp`, Ollama o `llama-server`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | tuhoiisa/Qwen4-35B-A3B-imatrix | Qwen/Qwen4-35B-A3B (modelo base) | Otras matrices imatrix de Qwen4-35B-A3B |
|---|---|---|---|
| Tipo | Matriz de importancia GGUF | Modelo MoE | Matriz de importancia |
| Parametros | 97.245.088 (metadatos Hub) | No disponible | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | Variable |
| Formato | GGUF (imatrix) + `.txt` | Pesos safetensors (base) | GGUF |
| Disponibilidad | 24 descargas, 1 like | Referenciado por el autor | No disponible |

No se han encontrado alternativas directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no tiene capacidades de tool calling.
- La matriz esta calibrada para la arquitectura `Qwen4-35B-A3B`; su reutilizacion con otras arquitecturas o variantes del modelo puede no ser valida.
- No se publica la composicion de `calibration_datav3.txt`, por lo que no se puede evaluar el sesgo de dominio de la calibracion.
- Uso comercial permitido por la licencia Apache 2.0, pero la responsabilidad de la cuantizacion final recae en el usuario.
- El repo tiene muy poca actividad (24 descargas, 1 like); no hay evidencia comunitaria de calidad ni mantenimiento.
- Los metadatos del Hub muestran un recuento de parametros muy inferior al esperado para un modelo de 35B, lo que confirma que el artefacto no contiene los pesos completos.
- No hay informacion sobre la fecha de actualizacion del corpus de calibracion ni sobre versiones de `llama.cpp` compatibles.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-imatrix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release GGUF relacionada: https://huggingface.co/tuhoiisa/Swift-Qwen4-35B-A3B-UD-GGUF
- Release GGUF relacionada: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-UD-GGUF
- Soporte al autor: https://buymeacoffee.com/tuhoiisa
