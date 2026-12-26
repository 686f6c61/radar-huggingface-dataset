# Xylolabs/flint-v1.1-Tenstorrent-Tensix

## Resumen

Flint 1.1 para Tenstorrent Tensix es una variante cuantizada del modelo Recursive Flint 1.1, un transformer decoder-only de tipo mixture-of-experts (MoE) desarrollado por Recursive y orientado a agentes de programacion. La version publicada por Xylolabs adapta los pesos del checkpoint BF16 original al formato de bloque flotante bfloat4_b que emplean los aceleradores Tensix de Tenstorrent, empaquetandolos para su ejecucion con TT-NN y tt-metal.

El modelo base cuenta con 39,8 mil millones de parametros totales y unos 2,5 mil millones activos por token, repartidos en 49 capas (2 densas y 47 MoE) con 256 expertos enrutados por capa y 6 seleccionados por token. Su foco es el uso en agentes de codigo: investigacion de repositorios, correccion de errores, implementacion de funcionalidades y escritura de tests mediante tool calling multi-turno.

La relevancia de esta ficha reside en que demuestra una via para ejecutar un MoE de casi 40B en hardware no NVIDIA (Tensix, Blackhole/Wormhole) con cuantizacion de 4 bits por bloques, manteniendo una divergencia KL media de 0,809 frente a BF16 en 16.320 posiciones de texto en ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE (49 capas: 2 densas + 47 MoE; 35 capas de atencion de ventana deslizante y 14 de atencion completa) |
| Parametros totales | 39,8B |
| Parametros activos | Aproximadamente 2,5B por token (incluyendo la cabeza de salida) |
| Longitud de contexto | No disponible en la informacion proporcionada (ventana deslizante de 513 tokens en 35 capas; 14 capas de atencion completa) |
| Tipos de cuantizacion | bfloat4_b (block floating point, GPTQ) en atencion, MLP y expertos enrutados/compartidos; bf16 en el resto de tensores |
| Idiomas soportados | No disponible (evaluacion KL en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/` para TT-NN |
| Tamano del repositorio | 23,3 GB (carpeta `bfp4-packed/`) |
| Cabezas de atencion | 32 cabezas query, 4 cabezas key/value, dimension de cabeza 128 |
| Expertos por capa MoE | 256 expertos enrutados, 6 seleccionados por token, mas expertos compartidos |
| Codificacion posicional | RoPE en capas de ventana deslizante; sin codificacion posicional en capas de atencion completa |
| Normalizacion | QK RMSNorm por cabeza y attention sinks aprendidos por cabeza |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con mezcla de expertos: 49 capas en total, de las cuales las dos primeras son densas y las 47 restantes son MoE con 256 expertos enrutados por capa, seleccionando 6 por token, ademas de expertos compartidos. La atencion combina 35 capas de ventana deslizante de 513 tokens (token actual mas 512 previos) con 14 capas de atencion completa sin codificacion posicional; las capas de ventana usan RoPE. Cada cabeza incorpora QK RMSNorm y attention sinks aprendidos.

El checkpoint liberado por Xylolabs no reentrena el modelo: aplica una cuantizacion GPTQ a 4 bits en formato block floating point (bfloat4_b) sobre los tensores de atencion, MLP y expertos, manteniendo bf16 para el resto, y empaqueta el resultado para TT-NN 0.81.1. La model card del modelo base menciona evaluacion con temperature 1.0, top-p 0.95 y top-k 20, pero no detalla el numero de tokens de entrenamiento ni la composicion del dataset. Tampoco se especifica si hubo RLHF o DPO en el entrenamiento del modelo original.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento (etiquetas think) y respuestas en plantilla de chat.
- Uso de herramientas multi-turno (tool calling / function calling) disenado para harnesses de agentes de codigo.
- Razonamiento agente multi-paso: exploracion de repositorios, edicion de ficheros, ejecucion de comandos y verificacion de resultados.
- Generacion y correccion de codigo, escritura de tests y resolucion de incidencias en bases de codigo reales.
- Capacidades multilingues limitadas en la informacion disponible: la evaluacion KL cubre ingles y coreano, sin listado oficial de idiomas.
- Robustez a cuantizacion de 4 bits documentada por el autor: caida de 1,2 puntos en tasa de exito con NVFP4 simulado (92,0% a 90,8%) frente a 3,4 puntos en Flint.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Agentes de programacion autonomos en CI/CD: el modelo puede recibir una incidencia, inspeccionar el repositorio mediante tool calling, aplicar un parche y ejecutar tests, con tasas de exito del 91,0% al 93,5% en seis harnesses de codigo evaluados por el autor.
- Revision de codigo automatizada en pull requests: con 14 capas de atencion completa y ventana deslizante de 513 tokens en el resto, puede analizar diffs y ficheros relacionados invocando herramientas de lectura del repositorio.
- Migracion y refactorizacion de bases de codigo: el soporte de multi-turn tool use permite iterar sobre busquedas, ediciones y compilaciones sin salir del bucle agente.
- Despliegue en hardware Tenstorrent: el formato bfloat4_b empaquetado para TT-NN permite servir el modelo en aceleradores Tensix (Blackhole/Wormhole) con un peso de 23,3 GB, reduciendo la huella frente al checkpoint BF16.
- Generacion de tests unitarios a partir de especificaciones o codigo existente, usando la plantilla de chat y el modo de razonamiento del modelo.
- Asistentes de desarrollo integrados en IDE con harnesses tipo Claude Code, Cline o Codex: el autor reporta menos del 0,4% de errores de tool call no ejecutables en esos entornos.
- Busqueda y sintesis de informacion tecnica en repositorios y documentacion (WideSearch, 66,6% de Item F1 segun el autor).

## Benchmarks y rendimiento

Resultados del modelo base Flint 1.1 reportados por Recursive (temperature 1.0, top-p 0.95, top-k 20; pass@1 medio sobre 5 intentos salvo indicacion):

| Benchmark | Resultado |
|---|---|
| Terminal-Bench 2.1 (Terminus 2) | 64,5% |
| SWE-bench Pro v2 (mini-swe-agent) | 91,5% |
| SWE-bench Verified (mini-swe-agent) | 76,6% |
| MCP-Atlas (filtrado, pass@0.75) | 66,8% |
| WideSearch (Item F1) | 66,6% |
| IFEval | 96,2% |
| Tasa de exito en 6 harnesses de codigo (200 tareas cada uno, 1 intento) | 91,0%–93,5% |
| Errores de tool call no ejecutables | <=0,4% |

Cuantizacion de esta variante (Xylolabs BFP4, `bfp4-packed/`):

| Metrica | Valor |
|---|---|
| KL media frente a BF16 (16.320 posiciones, ingles y coreano) | 0,809 |
| Limite de KL media del autor | 1,5 veces la referencia Q4_K_M |
| Tamano empaquetado | 23,330 GB |

No se han publicado en la informacion disponible resultados de benchmarks especificos de la variante Tenstorrent Tensix (latencia, throughput en dispositivo).

## Requisitos de hardware

- VRAM/DRAM estimada: 23,3 GB para los pesos empaquetados en bfloat4_b; el checkpoint BF16 del modelo base no esta incluido en este repositorio.
- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole y Wormhole, segun las marcas mencionadas en la model card) con TT-NN 0.81.1 y el emulador ttsim para validacion.
- El verificador de rejilla (`verify_grid.py`) usa PyTorch y safetensors, por lo que requiere entorno Python con esas dependencias; el empaquetado (`pack_tensix.py`) requiere TT-NN 0.81.1.
- No se documenta compatibilidad con GPU NVIDIA o AMD en esta variante concreta; el modelo base menciona variantes cuantizadas separadas para NVIDIA y Apple Silicon.
- Transformers 5.22.2 o superior para el quickstart.
- Latencia y throughput en dispositivo: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Flint 1.1 (BF16, Recursive) | 39,8B totales / ~2,5B activos | No disponible (ventana deslizante de 513 tokens + 14 capas completas) | Agentes de codigo MoE | Apache 2.0 |
| Flint 1.1 Tenstorrent Tensix (esta ficha) | 39,8B totales / ~2,5B activos | Igual que el base | Agentes de codigo MoE cuantizado a bfloat4_b | Apache 2.0 |
| Flint (version anterior) | No disponible | No disponible | Agentes de codigo MoE | Apache 2.0 |

No se dispone de datos de terceros comparables en la informacion proporcionada; el autor solo compara Flint 1.1 con su version anterior Flint en robustez a cuantizacion NVFP4 (caida de 1,2 puntos frente a 3,4 puntos en tasa de exito sobre 6 harnesses).

## Limitaciones y advertencias

- El checkout de esta variante esta cuantizado a 4 bits por bloques; la divergencia KL media de 0,809 frente a BF16 implica degradacion numerica no nula en generacion libre.
- Solo se documenta evaluacion KL en ingles y coreano; el rendimiento en castellano u otros idiomas no esta verificado.
- Proveedor de pesos independiente (Xylolabs), sin afiliacion con Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- La ejecucion requiere TT-NN 0.81.1 y un flujo de empaquetado manual (descarga, verificacion de rejilla y empaquetado) que puede introducir errores operativos si no se sigue la version exacta de las herramientas.
- Riesgo de alucinacion y errores de tool call inherente a los modelos de agentes, aunque el autor reporta <=0,4% de tool calls no ejecutables en sus harnesses.
- Licencia Apache 2.0: permite uso comercial con atribucion y mantenimiento del NOTICE con los cambios.
- No se especifican politicas de seguridad, filtros de contenido ni evaluaciones de sesgo en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es nulo y el mantenimiento no esta garantizado.

## Enlaces

- [Hugging Face: Xylolabs/flint-v1.1-Tenstorrent-Tensix](https://huggingface.co/Xylolabs/flint-v1.1-Tenstorrent-Tensix)
- [Modelo base: RecursiveSI/flint-v1.1](https://huggingface.co/RecursiveSI/flint-v1.1)
- [Repositorio tensix-bfp-gptq (v0.5.0)](https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.5.0)
- [Instrucciones de instalacion de TT-NN y ttsim](https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.5.0#install)
- [Perfil de Hugging Face de Recursive](https://huggingface.co/RecursiveSI)
- [Motor local Recursive](https://github.com/recursive-oss/rec)
- [Documentacion de Recursive](https://docs.recursive.com/getting-started)
