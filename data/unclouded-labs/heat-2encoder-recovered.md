# Unclouded-Labs/Heat-2Encoder-recovered

## Resumen

Heat-2Encoder-recovered es un artefacto de investigación publicado por Unclouded-Labs que contiene, en forma de código C fuente, un programa de resolución de la ecuación del calor recuperado a partir de un binario ELF previamente entrenado y del que solo se disponía de una versión "stripped". No es un modelo de lenguaje ni una red neuronal en el sentido habitual: es una adaptación portable del grafo C recuperado, con los coeficientes aprendidos, los codificadores y las rutas de intervención terminal retenidos, más una lectura en FP64, que se compila como biblioteca compartida y se compara contra el sujeto original mediante un replay en Python estándar.

El interés del artefacto es metodológico: documenta un experimento de recuperación de programas ejecutables en el que se sustituye el kernel de activación original por `tanhf` de libm y se mide el impacto exacto de ese cambio sobre las palabras de salida. La adaptación pública coincide en 6.231 de 6.244 palabras en 20 casos, con 13 palabras distintas concentradas en dos casos y un error absoluto máximo de 1,1920928955078125e-7, sin umbral de aprobación aproximado. Un build independiente con GCC 14.2.0 reproduce los mismos recuentos y el mismo error máximo.

Es relevante ahora porque ejemplifica una práctica emergente: publicar no solo el resultado de un modelo científico, sino la evidencia reproducible de su recuperación y de la sensibilidad numérica de su implementación. El sujeto entrenado mantiene un error relativo de física del 49,344 %, dato que el autor declara explícitamente y que debe tenerse en cuenta antes de reutilizar el programa como solver.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo C recuperado de un ELF; dos codificadores y rutas de intervención terminal, con lectura FP64 |
| Parametros totales | no disponible (coeficientes aprendidos retenidos, sin recuento publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; precisión FP64 en la lectura y `tanhf` como activación |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | código C fuente compilable como biblioteca compartida; replay en Python estándar |

## Arquitectura y entrenamiento

El artefacto no es un transformer ni un modelo generativo. Se trata de un programa C que implementa un solver de la ecuación del calor con dos codificadores, coeficientes aprendidos y rutas de intervención terminal, recuperado de un sujeto sintético entrenado de forma independiente con semilla 612131. La recuperación se realizó sobre un ELF stripped entregado a un decodificador congelado; el "lift" privado exacto incluía el kernel de activación original y superó las 6.244 palabras del replay aislado. La versión pública sustituye ese kernel por `tanhf` de libm para hacer el programa portable.

No hay información sobre el dataset de entrenamiento del sujeto original, el número de tokens ni el procedimiento de optimización (no se documenta RLHF, DPO ni fine-tuning). La innovación técnica destacable es la propia metodología de recuperación y verificación: comparación palabra a palabra entre la implementación exacta y la adaptación pública, sin umbral aproximado, con réplica independiente en dos cadenas de compilación (Clang y GCC 14.2.0).

## Capacidades

- Resolución numérica de la ecuación del calor sobre campos sintéticos, con lectura en FP64.
- Ejecución como biblioteca compartida con ABI nativo gestionado por el llamador.
- Replay en Python estándar para comparar campos retenidos contra el sujeto original.
- Verificación de fidelidad palabra a palabra frente a la implementación exacta archivada.
- Análisis de sensibilidad numérica: permite medir cómo cambia la salida al sustituir una primitiva matemática.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de visión, audio ni modo de pensamiento.

## Casos de uso

- Estudio de recuperación de programas: compilar la biblioteca y ejecutar el replay para reproducir los 6.244 recuentos de palabras y verificar la coincidencia de 6.231, como base para investigar técnicas de lifting de binarios.
- Análisis de sensibilidad numérica: comparar la salida con `tanhf` frente al kernel original para cuantificar el efecto de una primitiva distinta en un pipeline científico, usando el error máximo de 1,19e-7 como referencia.
- Docencia en ingeniería de software científico: usar el par código C más replay Python como ejemplo de verificación reproducible con dos compiladores independientes.
- Auditoría de artefactos de investigación: revisar la evidencia exacta y la réplica GCC enlazadas para evaluar la trazabilidad de un resultado publicado.
- Pruebas de portabilidad de ABI nativo: integrar la biblioteca compartida en un harness propio y comprobar el comportamiento del buffer interface descrito en BUILD.md.
- Referencia negativa en benchmarks de solvers: emplear el error relativo de física del 49,344 % como caso de estudio de cuándo un programa recuperado no es apto para producción.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Palabras coincidentes (adaptación libm, 20 casos) | 6.231 de 6.244 |
| Palabras distintas | 13, concentradas en 2 casos |
| Error absoluto máximo | 1,1920928955078125e-7 |
| Replica independiente GCC 14.2.0 | mismos recuentos y mismo error máximo |
| Lift exacto privado (replay aislado) | 6.244 de 6.244 palabras |
| Error relativo de física del sujeto retenido | 49,344 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, y no aplican a este artefacto.

## Requisitos de hardware

- VRAM: no aplica; no es un modelo neuronal desplegable en GPU.
- CPU: cualquier arquitectura con toolchain C (Clang o GCC 14.2.0) y libm con `tanhf`.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo de desarrollo convencional; el repositorio ocupa 0,0 GB según Hugging Face.
- Despliegue: compilación como biblioteca compartida más replay en Python estándar; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el tamaño del problema queda fijado por el sujeto entrenado y el ABI nativo.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada artefactos comparables de recuperación de programas con evidencia de replay publicada; las alternativas habituales (solvers PDE como FEniCS o modelos científicos tipo NeuralOperator) no son equivalentes en propósito ni en formato.

## Limitaciones y advertencias

- El error relativo de física del sujeto retenido es del 49,344 %, por lo que el programa no es fiable como solver de la ecuación del calor en producción.
- La adaptación pública no reproduce exactamente el comportamiento original: 13 palabras difieren en 2 de 20 casos.
- El sujeto es fijo y único (semilla 612131); no generaliza a otros problemas ni configuraciones.
- El ABI nativo lo gestiona el llamador, lo que traslada la responsabilidad de memoria y tipos al integrador.
- La licencia no está disponible, así que no puede confirmarse el uso comercial.
- No hay información sobre sesgos, alucinación o cobertura idiomática porque el artefacto no procesa lenguaje.
- Depende de la implementación de `tanhf` de la libm del sistema; distintas plataformas pueden alterar los resultados.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa más allá de la evidencia del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Unclouded-Labs/Heat-2Encoder-recovered
- Guía de compilación e interfaz de buffer: BUILD.md (incluido en el repositorio)
- Replay público con Clang: public-clang-replay.json (incluido en el repositorio)
- Replay independiente con GCC: https://github.com/Unclouded-Labs/L-Wave/blob/main/evidence/2026-12-04/heat/public-gcc-replay.json
- Evidencia del lift exacto: https://github.com/Unclouded-Labs/L-Wave/tree/7bc8230107e6d8f1ce823684ed0b44898ddd0785/evidence/2026-12-04/heat
