# san-digital/Qwen3.8-Flash-Next-DFlash2

## Resumen

DFlash2 para Qwen3.8 Flash-Next es un modelo *drafter* (borrador) de decodificación especulativa publicado por san-digital. No es un modelo generativo autonomo, sino un componente auxiliar de 603 millones de parametros que propone tokens candidatos para acelerar la inferencia del modelo base Qwen3.8 Flash-Next. Se distribuye como un unico fichero `model.safetensors` de 1,21 GB (81 tensores en BF16), que se reduce a unos 788 MB al cuantizarlo en tiempo de carga.

El modelo se ha afinado en dos etapas a partir del drafter de incoai, con datos de conversaciones en japones, razonamiento y codigo, y una segunda fase que toma los estados ocultos del verificador Q4_K de tokspur. Su proposito es reducir la latencia de generacion en Macs con Apple Silicon mediante el runtime tokspur, que verifica hasta 7 sugerencias por ronda en el preset de velocidad (ampliable a 15).

Es relevante porque ejemplifica la tendencia a publicar drafters especializados y ligeros que mejoran el throughput de modelos grandes sin tocar sus pesos, y porque su ecosistema esta atado a un runtime concreto (tokspur) y a hardware Apple Silicon con al menos 128 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer *drafter* para decodificacion especulativa (DFlash2); tamano de bloque de 16 tokens |
| Parametros totales | 603.065.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base opera con prompts de 2.048 tokens en las pruebas) |
| Tipos de cuantizacion | BF16 nativo; cuantizacion en carga a ~788 MB; el verificador asociado es Q4_K |
| Idiomas soportados | japones, multilingue (sin listado oficial); vocabulario CJK ampliado opcional (`cjk64k`) |
| Licencia | Qwen Community License 1.0 (partes derivadas de Qwen) y Apache 2.0 (partes derivadas de incoai) |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El drafter sigue el esquema DFlash2 de decodificacion especulativa por bloques: propone hasta 16 tokens por bloque y el modelo verificador (Qwen3.8 Flash-Next) acepta o rechaza las sugerencias. En modo greedy el verificador conserva una sugerencia si coincide con su propia eleccion; con muestreo se aplica *rejection sampling*. El preset de velocidad puede alterar la respuesta final, lo que conviene tener en cuenta en produccion. El fichero contiene 81 tensores BF16 y un `config.json` con los ajustes del drafter, incluido el tamano de bloque.

El entrenamiento se hizo en dos fases sobre el drafter de incoai. La primera uso 2.013 conversaciones y unos 1,75 millones de tokens generados de japones, razonamiento y codigo. La segunda entreno 500 pasos sobre 248 conversaciones adicionales, tomando los estados ocultos del verificador Q4_K de tokspur. En 32 prompts de codigo reservados, el numero medio de propuestas aceptadas por ronda subio de 2,45 (checkpoint anterior) a 2,73 (este checkpoint con el *horizon schedule*).

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa sobre Qwen3.8 Flash-Next.
- Aceleracion de inferencia en Apple Silicon mediante Metal y el runtime tokspur.
- Soporte de vocabulario CJK ampliado (`cjk64k`) para chino, japones y coreano.
- Modo de busqueda hibrida (`--dflash2-lookup hybrid`) para el drafter.
- Compatibilidad con cache de prefijo compartida (`--shared-prefix-cache`).
- Ajuste de horizonte de propuestas (hasta 7 en preset de velocidad, ampliable a 15).
- No es un modelo autonomo: no genera texto por si mismo sin el modelo base y el runtime.

## Casos de uso

- Aceleracion de inferencia local en Mac: desplegar Qwen3.8 Flash-Next con este drafter en un Mac con 128 GB de memoria unificada para reducir la latencia de generacion en tareas interactivas.
- Generacion de codigo en IDE: usar el preset de velocidad con verificacion de compilador para autocompletado de Rust y otros lenguajes, donde se midieron 230,5 tokens/s.
- Asistentes conversacionales en japones: activar el vocabulario `cjk64k` para mantener calidad en chino, japones y coreano con latencia reducida.
- Servicio HTTP con prompts repetidos: aprovechar `--shared-prefix-cache` cuando muchas peticiones comparten un mismo prefijo de 2.048 tokens.
- Prototipado de pipelines de decodificacion especulativa: usar el drafter como referencia para evaluar el impacto del *horizon schedule* y del numero de propuestas por ronda.
- Evaluacion comparativa de drafters: medir tokens aceptados por ronda (2,73 frente a 2,45) para decidir que checkpoint desplegar en un entorno de investigacion.

## Benchmarks y rendimiento

| Prueba | Configuracion | Resultado |
|---|---|---|
| Tokens/s (4 completados Rust, tokspur 0.7.0) | M5 Max 40 nucleos, 128 GB, vocab 32K | 230,5 tokens/s |
| Tokens/s (4 completados Rust, tokspur 0.7.0) | M5 Max 40 nucleos, 128 GB, vocab 8K | 231,1 tokens/s |
| Tokens/s (16 prompts de codigo, tokspur 0.6.0) | cambio de drafter y schedule | 95,5 tokens/s (antes 88,0) |
| Tokens/s (16 prompts japoneses, tokspur 0.6.0) | sin cambios | 67,9 tokens/s |
| Propuestas aceptadas por ronda (32 prompts codigo) | checkpoint anterior | 2,45 |
| Propuestas aceptadas por ronda (32 prompts codigo) | este checkpoint + horizon schedule | 2,73 |

Las 12 respuestas de las 3 configuraciones de la prueba de Rust pasaron las comprobaciones del compilador.

## Requisitos de hardware

- Memoria unificada: al menos 128 GB en el Mac (requisito del modelo base Flash-Next, no solo del drafter).
- Hardware: Apple Silicon; aceleracion Metal 4 NAX en M5 requiere macOS 27 o posterior.
- Sistema: macOS 26 o posterior; tokspur 0.8.0 o posterior.
- Drafter: 1,21 GB en disco, ~788 MB cuantizado en carga.
- Despliegue: exclusivamente mediante el runtime tokspur (no se documentan vLLM, llama.cpp, Ollama ni TGI).
- Throughput observado: 230,5 tokens/s en M5 Max de 40 nucleos con 4 completados Rust.

## Comparativa con modelos similares

| Modelo | Parametros | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|
| DFlash2 (este) | 603 M | Drafter especulativo para Qwen3.8 Flash-Next | Qwen CL 1.0 + Apache 2.0 | Hugging Face + tokspur |
| incoai/Qwen3.8-Flash-Next-DFlash2 | no disponible | Drafter upstream | no disponible | Hugging Face |
| Qwen3.8 Flash-Next (base) | no disponible | Modelo generativo verificado | Qwen CL 1.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen3.8 Flash-Next y el runtime tokspur para funcionar.
- El preset de velocidad puede cambiar la respuesta respecto a la generacion sin drafter.
- Dependencia de hardware y sistema concretos: Apple Silicon, macOS 26+ y 128 GB de memoria unificada.
- El rendimiento medido corresponde a un unico equipo (M5 Max de 40 nucleos); no hay datos para otros chips.
- No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K); solo metricas de velocidad y aceptacion.
- Licencia mixta: las partes Qwen se rigen por Qwen Community License 1.0, con terminos comerciales en las secciones 1 y 2; las partes de incoai, por Apache 2.0.
- El soporte multilingue esta orientado a japones y CJK; no hay listado oficial de idiomas.
- Riesgo de alucinacion y sesgos del modelo base no documentados en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/34567a4712bc9766c4449e2e98e4468bfa24d915
- Drafter upstream de incoai: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2/tree/a22a1744e85c17364dcc54a6a420af7135d4c7f6
- Version GGUF Q4_K para tokspur: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF
- Guia de inicio de tokspur: https://tokspur.com/get-started/
- Documentacion de configuracion del drafter: https://tokspur.com/docs/configuration/
- Condiciones de las pruebas: https://tokspur.com/results/#flash-next-rust
- Repositorio tokspur en GitHub: https://github.com/san-digital/tokspur
- Licencia Qwen: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2/blob/main/LICENSE
- Licencia Apache: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2/blob/main/LICENSE-APACHE
- Creditos: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2/blob/main/NOTICE
