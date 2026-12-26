# Xylolabs/flint-Tenstorrent-Tensix

## Resumen
flint-Tenstorrent-Tensix es una version cuantizada de RecursiveSI/flint, un modelo de generacion de texto publicado por Xylolabs y optimizada especificamente para los aceleradores NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo parte de los pesos originales de RecursiveSI/flint y aplica cuantizacion mediante block floating point, en concreto el formato bfloat4_b, sobre las capas de atencion, MLP y expertos (routed y shared), manteniendo el resto de pesos en bf16. El repo ocupa 23,3 GB en su version empaquetada en el directorio bfp4-packed.

La relevancia de esta publicacion reside en que permite ejecutar un modelo de la familia flint sobre hardware NPU de Tenstorrent usando el stack tt-metal, ttnn y tt-forge, y en que el proceso de cuantizacion esta documentado con una metrica de fidelidad frente al modelo en BF16 (KL medio de 0,374 sobre 16.320 posiciones). El modelo se publica con licencia Apache 2.0, lo que facilita el uso comercial, y esta orientado a generacion de texto en produccion sobre aceleradores especializados en lugar de GPU convencionales.

No se dispone de informacion en la model card sobre parametros totales, arquitectura interna, longitud de contexto ni idiomas soportados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base RecursiveSI/flint; cuantizacion BFP4 sobre atencion, MLP y expertos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block floating point (bfloat4_b) en atencion, MLP y expertos routed/shared; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles (directorio bfp4-packed/), con conversion a rejilla BF16 mediante tensix_bfp |

## Arquitectura y entrenamiento
La model card incluye metadatos que apuntan a una arquitectura de tipo mixture-of-experts, al mencionar capas de atencion, MLP y expertos routed y shared. No obstante, no se detalla en la informacion disponible el numero de capas, dimensiones, numero de expertos, tokens de entrenamiento ni si el modelo base paso por fases de RLHF, DPO o ajuste por instrucciones. El modelo base es RecursiveSI/flint y esta ficha solo describe la version cuantizada publicada por Xylolabs.

En cuanto al proceso de cuantizacion, se aplica block floating point con el formato bfloat4_b, un formato de bloque de 4 bits con exponente compartido, sobre las capas de atencion, MLP y los expertos routed y shared, dejando el resto de parametros en bf16. El proceso se documenta con dos scripts de Xylolabs bajo licencia Apache 2.0: pack_tensix.py para empaquetar en tiles y verify_grid.py para verificar la rejilla. La fidelidad frente al modelo en BF16 se mide con un KL medio de 0,374 sobre 16.320 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat), con un limite de KL medio de 1,5 veces la referencia Q4_K_M. Dispone de un script de desempaquetado (tensix_bfp.packed unpack) que reconstruye una rejilla BF16 compatible con Transformers.

## Capacidades
- Generacion de texto en modo base (pipeline_tag: text-generation).
- Inferencia sobre NPUs Tensix de Tenstorrent (Wormhole y Blackhole) mediante tt-metal, ttnn y tt-forge.
- Compatibilidad con el ecosistema Transformers 5.22.2 o superior tras desempaquetar los pesos a una rejilla BF16.
- Cobertura de dos idiomas documentada en la evaluacion de cuantizacion: ingles y coreano.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No se documenta el soporte de agentes ni de razonamiento encadenado.

## Casos de uso
- Despliegue en NPUs Tenstorrent en centros de datos y entornos de investigacion: el modelo esta empaquetado para ejecutarse sobre Wormhole y Blackhole con el stack tt-metal/ttnn/tt-forge, de modo que se puede integrar en nodos con NPUs Tensix sin requerir GPU NVIDIA.
- Servicios de generacion de texto en ingles y coreano: la evaluacion de fidelidad cubre estos dos idiomas, por lo que es adecuado para cargas base de texto en esos idiomas, con menor pudding de fidelidad en otros.
- Evaluacion comparativa de cuantizacion en hardware especializado: el modelo incluye datos de KL frente a BF16 y un script de verificacion (verify_grid.py) que permite reproducir la validacion de la rejilla empaquetada en pipelines de investigacion.
- Pipeline de cuantizacion reproducible: los scripts pack_tensix.py y verify_grid.py, junto con el desempaquetado a BF16, permiten a un equipo adaptar y validar el mismo formato bfloat4_b en otros modelos de la familia.
- Generacion de texto en modo batch con Transformers: tras ejecutar tensix_bfp.packed unpack, el modelo puede cargarse en Transformers 5.22.2+ y usarse en pipelines habituales de inferencia sobre el repo empaquetado.
- Prototipado con agentes de codigo: la model card incluye una ruta de inicio rapido pensada para que un agente de programacion descargue, desempaquete y ejecute el modelo según la seccion "Slowstart for humans".

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica publicada es la fidelidad de cuantizacion frente al modelo en BF16:

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 | 0,374 |
| Posiciones evaluadas | 16.320 |
| Corpus | WikiText-2 test (ingles) y Wikipedia coreano, texto plano y plantilla de chat |
| Tamano empaquetado | 23,330 GB |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El repo empaquetado ocupa 23,3 GB y la rejilla desempaquetada a BF16 sera del orden del doble, pero la model card no proporciona cifras de memoria en tiempo de ejecucion.
- GPU recomendadas: no aplica al objetivo de diseno. El modelo esta cuantizado para NPUs Tenstorrent (Wormhole y Blackhole), no para GPU NVIDIA o AMD.
- Encaje en GPU de consumo: no disponible. La unica via documentada de ejecucion es sobre NPU Tensix o, tras desempaquetar a BF16, sobre Transformers; no se indica el comportamiento en consumer GPU.
- Opciones de despliegue: tt-metal, ttnn y tt-forge para las NPUs Tensix; runner XylolabsInc/tensix-runner; Transformers 5.22.2+ para la version desempaquetada a BF16; utilidades tensix_bfp para desempaquetar.
- Latencia y throughput: no disponibles.
- Stack de compilacion y ejecucion: se indica que la version rapida requiere Transformers 5.22.2 o superior y que el desempaquetado a rejilla BF16 se hace con tensix_bfp.packed unpack.

## Comparativa con modelos similares
No se identifican en la informacion disponible modelos comparables de la misma categoria (mismo tamano en un accelerador Tensix o misma tarea de cuantizacion BFP4 para NPU). La referencia interna de calidad es el modelo base sin cuantizar (RecursiveSI/flint) en BF16.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/flint-Tenstorrent-Tensix | no disponible | no disponible | KL 0,374 frente a BF16 | Apache 2.0 | Hugging Face |
| RecursiveSI/flint | no disponible | no disponible | referencia BF16 | no disponible en la informacion proporcionada | Hugging Face |
| Referencia Q4_K_M citada en la card | no disponible | no disponible | limite de 1,5x el KL medio | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; la model card no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factua ni tasas de alucinacion.
- Idiomas: solo consta la evaluacion de fidelidad de cuantizacion sobre ingles y coreano; no se declara la lista oficial de idiomas soportados, por lo que en otros idiomas el comportamiento y la calidad no estan garantizados.
- Restriccion de hardware: esta version esta empaquetada para NPUs Tensix y no se garantiza su ejecucion directa en GPU sin pasar por el desempaquetado a BF16 y la conversion a Transformers.
- Perdida de fidelidad por cuantizacion: la cuantizacion a bfloat4_b introduce un KL medio de 0,374 frente al modelo en BF16; conviene validar tareas concretas antes de llevarlo a produccion.
- Restricciones de licencia: Apache 2.0, como el modelo base; los cambios de cuantizacion se listan en el NOTICE. No se indican restricciones adicionales, pero conviene revisar el NOTICE al redistribuir.
- Marcas registradas: el proyecto es independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc., lo que afecta a la forma de referenciar el modelo en materiales publicos.
- Madurez y adopcion: 33 descargas y 1 like en el momento de la consulta, con ultima actualizacion el 24 de diciembre de 2026; es un proyecto comunitario con bajo volumen de uso documentado.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/flint-tenstorrent-tensix/
- Repositorio runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia: LICENSE y NOTICE (en el repositorio de Hugging Face)
