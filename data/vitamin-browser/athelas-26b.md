# vitamin-browser/athelas-26b

## Resumen

Athelas-26B es un adaptador LoRA de rango 64 entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini` (26,4B parámetros totales, 3,4B activos, 5,4B efectivos, arquitectura Mixture-of-Experts con bucle y visión nativa de capturas). Lo desarrolla el proyecto Vitamin-Browser como pieza central de SourceMedic, una herramienta de recuperación de código fuente a partir de JavaScript empaquetado y ofuscado.

El modelo resuelve dos tareas encadenadas: la fase 1 de "Module Architect" (agrupar, dividir y nombrar módulos fuente a partir de un bundle JS) y la fase 2 de recuperación estructural (renombrar variables, funciones, clases y propiedades ofuscadas preservando equivalencia exacta de AST para emitir Source Maps v3 verificados). Es relevante porque combina visión de capturas con razonamiento sobre código y se distribuye como adaptador PEFT sobre una base Apache 2.0, con un sampler público en Tinker que permite servirlo sin GPU local.

El repositorio ocupa 22,3 GB y el adaptador se publica en formato safetensors bajo licencia Apache 2.0, con soporte declarado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con bucle (looped MoE) y visión multimodal nativa; adaptador LoRA sobre el modelo base |
| Parametros totales | 26,4B (modelo base); adaptador LoRA de rango 64 |
| Parametros activos | 3,4B (5,4B efectivos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Pipeline | image-text-to-text |
| Rango LoRA | 64 |
| SHA-256 del adaptador | 4f5df8a68f5ee82c7215c0da7e9ad2683223891e34d80e7b7af0ced5da907ca2 |
| Tamaño del repositorio | 22,3 GB |
| Descargas / likes | 188 / 1 |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un Mixture-of-Experts con bucle (looped MoE) y visión nativa de capturas de pantalla, con 26,4B parámetros totales y 3,4B activos. Athelas-26B añade un adaptador LoRA de rango 64 entrenado con la infraestructura Tinker, orientado específicamente a deobfuscación de JavaScript, arquitectura de módulos y recuperación verificada de Source Map v3.

El entrenamiento de la última ola (Wave 54, `v54-s16`) se describe como un proceso de SFT y RL directo con anclaje KL sobre 420 clústeres y 96 filas compactas de Architect de repositorios OSS reales no vistos, repartidos en 171 repositorios disjuntos en cuatro vías, sin solapamiento con el conjunto de evaluación y con un máximo de 1,00 época. La recompensa estructural se rebalanceó entre `var_f1` y `prop_f1`, partiendo de `v53-s8` y anclada a `v52-s8`. Las versiones previas (Wave 42 y Wave 27) siguieron esquemas similares de SFT y RL anclado a KL con control de contaminación mediante un registro de repositorios vistos (`r64_seen_ledger.py`).

## Capacidades

- Deobfuscación de JavaScript: recuperación de nombres idiomáticos de variables, funciones, clases y propiedades mangled.
- Recuperación de arquitectura de módulos (Module Architect): fusión y división de módulos, agrupación de subsistemas en Stage-A y nombrado de módulos limpios a partir de bundles.
- Emisión verificada de Source Map v3 con preservación de equivalencia exacta de AST.
- Visión multimodal nativa: procesa capturas de pantalla junto con texto (pipeline image-text-to-text).
- Razonamiento sobre código y estructura de proyectos JavaScript.
- Capacidad de bucle (looped) del modelo base para razonamiento iterativo.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según la model card.

## Casos de uso

- Recuperación de código fuente en auditorías de seguridad: a partir de un bundle JS ofuscado de un sitio web, el modelo reconstruye módulos y nombres legibles para facilitar la revisión de lógica maliciosa o de terceros.
- Generación de Source Maps para depuración en producción: el modelo emite Source Map v3 verificados que permiten mapear errores de pila minificados a código fuente legible sin alterar el AST.
- Integración en pipelines de CI/CD de aplicaciones Vite/Rollup: la ola Wave 42 reporta mejoras específicas en el perfil `vite_rollup_native` (53,46% vF1), lo que lo hace adecuado para reconstruir artefactos de build antes de desplegar.
- Análisis de aplicaciones de terceros en el navegador: con visión de capturas y recuperación estructural, puede asistir en la ingeniería inversa de apps web empaquetadas (minificadas, compiladas u ofuscadas).
- Herramientas de desarrollador para depuración de builds ofuscados: reconstrucción de nombres de propiedades mangled (por ejemplo, con Terser o Closure Advanced) para facilitar el mantenimiento de código legado.
- Investigación en ingeniería inversa de JavaScript: el modelo sirve como base para experimentos de recuperación estructural medibles con métricas como vF1, softF1, exact y propF1.
- Servicio remoto sin GPU local: el sampler público en Tinker permite invocar el modelo desde SourceMedic sin infraestructura propia.

## Benchmarks y rendimiento

Resultados publicados por el autor para la ola Wave 54 (`v54-s16`) frente a la versión de producción `v42b-s16`:

| Benchmark | v54-s16 | v42b-s16 (prod) | Diferencia |
|---|---|---|---|
| Module Architect (80 repos no vistos), recompensa media | 0,5445 | 0,5170 | +0,0275 |
| Bench-v2 (51 assets OSS), vF1 | 55,07% | 54,85% | +0,22 pp |
| Bench-v2, softF1 | 57,36% | 55,05% aprox. | +0,31 pp |
| Bench-v2, exact | 40,84% | 40,11% aprox. | +0,73 pp |
| Bench-v2, propF1 | 30,60% | 29,67% | +0,93 pp |
| Bench-v2, propCov | 48,64% | 48,51% aprox. | +0,13 pp |
| Wide Bench (42 assets), vF1 | 54,19% | 53,95% | +0,24 pp |
| Wide Bench, softF1 | 58,65% | 57,63% aprox. | +1,02 pp |
| Wide Bench, exact | 42,91% | 42,68% aprox. | +0,23 pp |
| Wide Bench, propCov | 91,63% | no disponible | no disponible |
| Chrome v0 (24 apps), micro F1 estricto | 56,33% | 55,93% | +0,40 pp |
| Chrome v0, macro F1 por familia | 54,71% | no disponible | no disponible |
| Chrome v0, micro exact | 49,87% | 49,53% aprox. | +0,34 pp |
| Chrome v0, cobertura de renombrado | 97,54% | no disponible | no disponible |

Desglose de Chrome v0 por tipo de ofuscación en v54-s16: minificado 56,02%, compilado 55,77%, ofuscado 57,36%.

Resultados de la ola Wave 42 (`v42b-s16`) en Module Architect: 91,25% válidos (73/80), recompensa media 0,5449, recompensa SPA 0,7332, pathF1 46,09%, score de resumen 0,8842, latencia 0,900 s, ARI 0,4653, V-Measure 0,6191.

Nota: las cifras de "aprox." se derivan de las diferencias en puntos porcentuales publicadas por el autor; los valores exactos de la versión de producción no se detallan en todos los casos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base tiene 26,4B parámetros totales con 3,4B activos, por lo que la huella depende de la cuantización elegida.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el autor ofrece un sampler público en Tinker que permite servir el modelo sin GPU local; el adaptador se distribuye como PEFT/LoRA sobre Inkling-2-Mini, por lo que requiere cargar el modelo base junto con el adaptador.
- Latencia y throughput: en Module Architect se reporta una latencia media de 0,900 s (Wave 42); en Bench-v2 se reporta un tiempo medio de pared de 26,6 s (Wave 42) y de 25,1 s en Wide Bench.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos de deobfuscación de JavaScript en la información disponible. El autor compara únicamente contra versiones anteriores del propio modelo (`v42b-s16`, `v27-s6`).

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Athelas-26B (este) | 26,4B totales / 3,4B activos | no disponible | apache-2.0 | Hugging Face + sampler Tinker |
| Inkling-2-Mini (base) | 26,4B totales / 3,4B activos | no disponible | apache-2.0 | Hugging Face |
| Alternativas de deobfuscación JS | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo especializado en código, su uso fuera de ese dominio no está evaluado.
- Riesgo de alucinación: el modelo puede generar nombres o estructuras plausibles pero incorrectas; la verificación de equivalencia de AST y la validación de Source Map v3 son controles necesarios en producción.
- Limitaciones de idioma: la model card declara únicamente inglés; no hay evidencia de rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, siempre que se respeten las condiciones de atribución de la licencia.
- Caveats de producción: los benchmarks se centran en JavaScript empaquetado (minificado, compilado y ofuscado); el rendimiento en otros lenguajes o formatos no está documentado. El adaptador requiere el modelo base Inkling-2-Mini y su carga conjunta. Los resultados de Wide Bench y Bench-v2 muestran métricas de recuperación estructural por debajo del 60% en vF1, por lo que la salida debe tratarse como propuesta sujeta a revisión.
- Dependencia de Tinker: el sampler público está alojado en la infraestructura de Tinker; el despliegue local exige cargar el adaptador PEFT sobre el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vitamin-browser/athelas-26b
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio SourceMedic: https://github.com/Vitamin-Browser/sourcemedic
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
