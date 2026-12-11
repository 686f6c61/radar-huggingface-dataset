# vitamin-browser/athelas-26b

## Resumen

Athelas-26B es un adaptador LoRA de rango 32 especializado en desobfuscación de JavaScript y recuperación de source maps, desarrollado por vitamin-browser como componente del proyecto SourceMedic. No es un modelo independiente: se monta sobre el modelo base thinkingmachines/Inkling-2-Mini, un Mixture-of-Experts multimodal con vision nativa (26,4B parámetros totales, 3,4B activos, 5,4B efectivos) bajo licencia Apache 2.0. El adaptador añade capacidades específicas para reconstruir nombres de variables, funciones, clases y propiedades ofuscadas a partir de código minificado, con el objetivo de emitir Source Maps v3 válidos y verificables.

El problema que resuelve es concreto: los pipelines modernos de bundling (Vite, Rollup, Webpack 5, esbuild, SWC) y los ofuscadores (javascript-obfuscator, js-confuser, Closure ADVANCED) destruyen la trazabilidad del código en producción. Athelas-26B se integra en SourceMedic para generar mapas de vuelta al código original preservando equivalencia AST exacta, lo que permite depurar y auditar aplicaciones SPA reales en producción.

Su relevancia actual radica en que combina un modelo base multimodal con un adaptador ligero (8,9 GB de repo en safetensors) y ofrece un checkpoint público alojado en Tinker, lo que permite servir el sistema sin GPU local. La model card reporta mejoras medibles frente a la release anterior y frente al modelo base sin adaptar en métricas de F1 de subtokens y coincidencia exacta de identificadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre Inkling-2-Mini, transformer Mixture-of-Experts multimodal con vision nativa (image-text-to-text) |
| Parametros totales | 26,4B (modelo base); adaptador LoRA de rango 32 sobre el base |
| Parametros activos | 3,4B activos / 5,4B efectivos (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); checkpoint servible en Tinker |

## Arquitectura y entrenamiento

El adaptador se construye como LoRA de rango 32 sobre thinkingmachines/Inkling-2-Mini, un Mixture-of-Experts multimodal con vision nativa (capturas de pantalla) y arquitectura "looped" según la model card. El pipeline declarado es image-text-to-text, lo que permite que el modelo consuma tanto el código ofuscado como capturas de la aplicación en ejecución para guiar la reconstrucción de nombres.

El entrenamiento se orienta a una tarea de recuperación de identificadores con verificación estricta: el modelo debe producir renombrados que preserven equivalencia AST exacta para poder emitir Source Maps v3 válidos. La model card menciona evaluación end-to-end a través de SourceMedic con paridad de comportamiento en Chromium headless, y reporta métricas sobre conjuntos estrictamente no vistos (splits `v0` y `dev-unseen`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. El checkpoint público está alojado en Tinker (`tinker://f43627e1-9152-5107-b9a1-925cae1a1892:train:0/sampler_weights/athelas-26b`).

## Capacidades

- Desobfuscación de JavaScript: recuperación de nombres idiomáticos de variables, funciones, clases y propiedades mangled a partir de código minificado, bundleado, code-split y ofuscado.
- Recuperación de source maps: emisión de Source Maps v3 válidos con equivalencia AST exacta verificada.
- Preservación de paridad de comportamiento: el código renombrado mantiene paridad de carga en runtime y paridad de comportamiento en Chromium headless.
- Manejo de perfiles de compilador y ofuscador: Terser, Terser `--mangle-props`, esbuild, SWC ES5, Closure SIMPLE y ADVANCED, Webpack 5 con exports mangled, javascript-obfuscator (6 perfiles) y js-confuser.
- Capacidad multimodal: el pipeline image-text-to-text permite usar capturas de pantalla como entrada adicional.
- Modo de razonamiento opcional: la model card menciona un modo híbrido de chain-of-thought inspeccionable activable con `--effort 0.5`.
- Integración con tooling: se sirve a través de SourceMedic con backend Tinker o despliegue local.
- Idioma: inglés únicamente.

## Casos de uso

- Depuración de aplicaciones SPA en producción: a partir de bundles minificados de Vite, Rollup o Webpack 5, el modelo reconstruye nombres y emite source maps que permiten mapear stack traces de producción al código fuente original, gracias a la paridad de runtime verificada en la model card.
- Auditoría de seguridad de código ofuscado: análisis de bundles protegidos con javascript-obfuscator o js-confuser para recuperar estructura y nombres de propiedades, facilitando la revisión de lógica y la detección de comportamiento malicioso.
- Recuperación de código fuente perdido: cuando no se dispone del repositorio original pero sí del bundle desplegado, el modelo genera mapas de vuelta a identificadores legibles preservando equivalencia AST.
- Integración en pipelines de CI/CD: SourceMedic puede ejecutarse con backend Tinker sin GPU local, lo que permite automatizar la generación de source maps como paso de build o de post-procesado en entornos con `TINKER_API_KEY`.
- Análisis de dependencias de terceros: reconstrucción de nombres en librerías bundleadas de proveedores para evaluar su comportamiento y facilitar la sustitución o el parcheo.
- Investigación en reverse engineering de frontend: estudio de técnicas de minificación y ofuscación comparando perfiles (Terser, Closure ADVANCED, esbuild) con métricas de F1 reportadas por perfil.
- Formación y documentación técnica: generación de versiones legibles de ejemplos ofuscados para material didáctico o documentación de arquitectura de aplicaciones legacy.

## Benchmarks y rendimiento

Resultados reportados en la model card (no verificados de forma independiente):

Bench-v2 (51 assets, 4.243 bindings):

| Metrica | Athelas-26B (actual) | Release anterior |
|---|---:|---:|
| Source maps válidos estrictos | 51/51 (100,0%) | 51/51 (100,0%) |
| Paridad de comportamiento en Chromium headless | 32/32 (100,0%) | 32/32 (100,0%) |
| Paridad de carga en runtime | 51/51 (100,0%) | 51/51 (100,0%) |
| Bindings renombrados | 94,8% | 88,5% |
| Verified Subtoken F1 (vF1) | 50,7% | 46,3% |
| Semantic Soft Subtoken F1 (softF1) | 53,2% | 48,9% |
| Coincidencia exacta de identificador | 36,7% | 34,4% |
| Mangled Property F1 (propF1) | 25,1% | 25,1% |
| SPAs de producción reales (oss-spa-native) | 53,1% vF1 | 46,9% vF1 |

Wide Bench (42 assets, 2.589 bindings):

| Metrica | Athelas-26B | Base Inkling-2-Mini | opencode (base) | pi (base) |
|---|---:|---:|---:|---:|
| Mapa válido byte-exacto | 42/42 (100,0%) | 42/42 (100,0%) | 36/42 (85,7%) | 30/42 (71,4%) |
| Paridad de carga en runtime | 42/42 (100,0%) | — | — | — |
| Verified Subtoken F1 (vF1) | 55,2% | 46,0% | 17,9% | 17,3% |
| Semantic Soft Subtoken F1 (softF1) | 59,0% | — | — | — |
| Coincidencia exacta de identificador | 44,8% | 32,3% | 10,4% | 10,8% |
| Mangled Property F1 (propF1) | 36,5% | 31,3% | 0,0% | 0,0% |
| Unique Property-Family F1 (uPropF1) | 24,2% | — | — | — |
| Bindings renombrados | 96,0% | 93,7% | 48,4% | 40,6% |
| Turnos de reparación requeridos | 66 | 164 | — | — |
| Tiempo medio por asset | 22,4 s | 68,8 s | 144,9 s | 71,1 s |

Splits estrictamente no vistos: `v0` (17 apps) 52,7% vF1 y 40,8% propF1; `dev-unseen` (13 apps) 26,9% vF1 y 28,1% propF1 en `closure_advanced`. En la prueba end-to-end `/v1/map` con 24 apps y Chrome headless: 24/24 (100,0%) de paridad, 96,2% de bindings renombrados y 52,1% de vF1 estricto.

## Requisitos de hardware

- El adaptador LoRA ocupa 8,9 GB en safetensors; el modelo base Inkling-2-Mini (26,4B totales, 3,4B activos) requiere memoria adicional no especificada en la información disponible.
- Opción sin GPU local: servicio alojado en Tinker con `TINKER_API_KEY`, recomendado en la model card para ejecutar SourceMedic de inmediato.
- Despliegue local: el repo indica backend Tinker; no se detallan en la información disponible configuraciones para vLLM, llama.cpp, Ollama o TGI, ni VRAM estimada por cuantización.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? no disponible; el tamaño del modelo base (26,4B totales) y la ausencia de datos de cuantización impiden confirmarlo.
- Latencia y throughput: la model card reporta 22,4 s de tiempo medio por asset en Wide Bench a través de SourceMedic, frente a 68,8 s del base y 144,9 s de opencode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (vF1 Wide Bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athelas-26B | 26,4B (LoRA r32 sobre Inkling-2-Mini) | no disponible | 55,2% | Apache 2.0 | HF + Tinker |
| Inkling-2-Mini (base) | 26,4B totales / 3,4B activos | no disponible | 46,0% | Apache 2.0 | HF |
| opencode (base, tooled) | no disponible | no disponible | 17,9% | no disponible | no disponible |
| pi (base, tooled) | no disponible | no disponible | 17,3% | no disponible | no disponible |

No se dispone en la información proporcionada de otros adaptadores especializados en desobfuscación de JavaScript con los que comparar directamente.

## Limitaciones y advertencias

- Idioma limitado a inglés: la model card declara únicamente `en`, lo que restringe su uso sobre bases de código con comentarios o documentación en otros idiomas.
- Rendimiento moderado en propiedades mangled: propF1 de 25,1% en Bench-v2 y 36,5% en Wide Bench; la reconstrucción de nombres de propiedades sigue siendo el punto más débil.
- Caída en dominios no vistos: en `dev-unseen` el vF1 baja a 26,9%, muy por debajo del 55,2% de Wide Bench, lo que indica sensibilidad a perfiles de ofuscación no cubiertos en entrenamiento.
- Dependencia del modelo base: requiere cargar Inkling-2-Mini (26,4B) además del adaptador; el coste de inferencia no es el de un modelo de 26B denso pero tampoco trivial.
- Riesgo de alucinación: la generación de nombres puede producir identificadores plausibles pero incorrectos; la verificación estricta de AST y la paridad de runtime son necesarias antes de confiar en los mapas generados.
- Sesgos: no documentados en la información disponible.
- Uso comercial: licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y las condiciones del servicio Tinker para despliegues alojados.
- Madurez: 48 descargas y 0 likes en el momento de la consulta; proyecto joven con un único mantenedor aparente, lo que implica riesgo de soporte a largo plazo.
- Fechas de creación y actualización del repo (diciembre de 2026) posteriores a la fecha actual de referencia; conviene verificar la vigencia del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vitamin-browser/athelas-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio SourceMedic: https://github.com/Vitamin-Browser/sourcemedic
- Tinker (servicio de inferencia): https://thinkingmachines.ai/tinker/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
