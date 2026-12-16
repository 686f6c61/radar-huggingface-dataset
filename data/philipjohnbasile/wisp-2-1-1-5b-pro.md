# philipjohnbasile/Wisp-2.1-1.5B-Pro

## Resumen

Wisp-2.1-1.5B-Pro es un modelo de autocompletado de codigo (fill-in-the-middle) desarrollado por Wisp Science Lab (philipjohnbasile) como ajuste fino de Qwen/Qwen2.5-Coder-1.5B, destilado a partir del profesor Qwen/Qwen2.5-Coder-32B. El modelo esta disenado especificamente para la edicion de codigo en el editor, con una ventana de contexto orientada a repositorios y una arquitectura Qwen2 de 1,54 mil millones de parametros.

Su principal innovacion es la integracion de un sidecar de decodificacion especulativa EAGLE-3 v2 (Pre-Norm 3-Tap), con el que el autor declara 30,4 ms de latencia p50 en caliente y 74,4 ms p95 en Apple Silicon con MLX a 8 bits, lo que supone 1,65x de aceleracion frente a su propia decodificacion autorregresiva. El modelo se distribuye bajo licencia Apache-2.0 y esta orientado a tareas de code completion, autocomplete y FIM en entornos de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (decoder-only), con sidecar de decodificacion especulativa EAGLE-3 v2 |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 8 bits certificado; otros no disponibles |
| Idiomas soportados | Codigo (11 lenguajes en el benchmark declarado); texto conversacional segun etiquetas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); edicion MLX para Apple Silicon |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B y se ha obtenido mediante destilacion desde Qwen/Qwen2.5-Coder-32B (ambos Apache-2.0), realizado por el autor en un unico Mac. El tronco es un transformer decoder-only de la familia Qwen2 con 1,54B de parametros, orientado a tareas de completado de codigo en modo FIM (fill-in-the-middle), con soporte para formatos de prompt PSM (prefix-suffix-middle) y SPM (suffix-prefix-middle).

La innovacion tecnica destacada es un sidecar de decodificacion especulativa EAGLE-3 v2 con arquitectura Pre-Norm 3-Tap. Segun el autor, el modelo borrador emite rafagas de 3 tokens y una segunda rama raiz dentro de una unica pasada de verificacion T=5 (configuracion TREE_5_T5), lo que permite alcanzar 30,4 ms p50 en caliente y 74,4 ms p95 con 0 errores de paridad greedy sobre 1.189 muestras. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Completado de codigo fill-in-the-middle (FIM) con formatos PSM y SPM.
- Autocompletado en editor con latencia baja en caliente (30,4 ms p50 declarados en MLX 8 bits).
- Generacion de codigo en 11 lenguajes segun el benchmark declarado (Tier-1 y Tier-2 con 8 lenguajes).
- Decodificacion especulativa integrada (EAGLE-3 v2) con verificación en arbol T=5.
- Ejecucion optimizada en Apple Silicon mediante MLX.
- Conversacion y generacion de texto segun las etiquetas del repositorio (pipeline text-generation).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se documenta soporte explicito de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado en IDE: el modelo emite sugerencias de codigo en modo FIM con latencias declaradas de 30,4 ms p50, adecuadas para ghost typing en editores como VS Code o Neovim mediante extensiones que consuman un endpoint local.
- Completado consciente de repositorio: el benchmark Tier-1 se define como "Repo-Context FIM" sobre 30 repositorios, por lo que el modelo esta pensado para completar codigo con contexto de ficheros cercanos en proyectos reales.
- Asistentes de codigo en local para Apple Silicon: la edicion MLX 8 bits y el sidecar EAGLE-3 permiten ejecutar el modelo en un Mac sin GPU dedicada, con un bundle declarado de 1,64 GB.
- Relleno de plantillas y scaffolding de codigo: el soporte PSM/SPM lo hace util para generar cuerpos de funciones o bloques entre marcadores de prefijo y sufijo en pipelines de generacion de codigo.
- Integracion en pipelines CI/CD para generacion de parches o tests: el modelo puede usarse como generador de fragmentos de codigo en scripts automatizados, aunque la tasa de acierto en repositorios reales (12,5% pass@1 en Tier-2B) limita su uso sin revision humana.
- Prototipado de asistentes conversacionales sobre codigo: las etiquetas "conversational" y "text-generation" sugieren uso en dialogos tecnicos breves, aunque no hay benchmarks declarados para esa tarea.
- Evaluacion e investigacion de decodificacion especulativa: el modelo y su sidecar EAGLE-3 v2 sirven como referencia reproducible para estudiar latencia y paridad en decodificacion especulativa sobre modelos pequenos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (todos marcados como no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Exact Match (PSM/SPM mixto, MLX 8 bits certificado) | Wisp Blind Tier-1 Repo-Context FIM (post-2026-06-01, n=566, 30 repos, 11 lenguajes) | 37,99 |
| Exact Match (orden SPM con cache caliente) | Wisp Blind Tier-1 Repo-Context FIM | 40,64 |
| pass@1 ejecutable (Tier-2A) | n=80, 8 lenguajes | 90,0 |
| pass@1 en repositorios reales (Tier-2B) | n=240, 8 lenguajes | 12,5 |

Datos de latencia declarados por el autor en Apple Silicon con MLX 8 bits y EAGLE-3 v2:

| Medida | Valor |
|---|---|
| Latencia p50 en caliente | 30,4 ms |
| Latencia p95 | 74,4 ms |
| Aceleracion frente a AR propio | 1,65x |
| Errores de paridad greedy | 0 / 1.189 |
| Escalado a ficheros de 3K tokens | 41,2 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en pesos completos en fp16/bf16 (tamano del repo 3,1 GB); alrededor de 1,6 GB en cuantizacion de 8 bits (bundle MLX declarado de 1,64 GB).
- GPU recomendadas: Apple Silicon (M-series) con MLX, donde el autor declara las mediciones; en GPU NVIDIA, cualquier tarjeta con al menos 4 GB de VRAM para fp16 y 2 GB para 8 bits.
- Cabe en GPU de consumo: si, en RTX 3060/4060 y superiores, y en cualquier Mac con Apple Silicon.
- Opciones de despliegue: transformers, text-generation-inference, endpoints compatibles, MLX (edicion especifica Apple Silicon). No se mencionan llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: 30,4 ms p50 y 74,4 ms p95 en caliente con MLX 8 bits y EAGLE-3 v2 en Apple Silicon; 41,2 ms para ficheros de 3K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wisp-2.1-1.5B-Pro | 1,54B | No disponible | 37,99% EM Tier-1; 90% pass@1 Tier-2A; 30,4 ms p50 | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B (base) | 1,5B | No disponible | 51,6 ms p50 en la comparativa del autor | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-32B (profesor) | 32B | No disponible | 252,1 ms p50 en la comparativa del autor | Apache-2.0 | Hugging Face |
| JetBrains Mellum-4B | 4B | No disponible | 229,5 ms p50 en la comparativa del autor | No disponible | No disponible |
| DeepSeek-V2-Lite 16B | 16B (MoE) | No disponible | 90,9 ms p50 en la comparativa del autor | No disponible | No disponible |

Las cifras de latencia de los modelos comparados provienen de la propia model card del autor y no de fuentes independientes.

## Limitaciones y advertencias

- Todos los resultados de benchmarks y latencia estan declarados por el autor y marcados como no verificados; no hay evaluacion independiente disponible.
- La tasa de acierto en repositorios reales es baja (12,5% pass@1 en Tier-2B), lo que limita su uso en produccion sin revision humana.
- El modelo esta orientado a codigo y FIM; su rendimiento en tareas generales de lenguaje natural no esta documentado.
- La longitud de contexto no esta especificada en la informacion disponible.
- El sidecar EAGLE-3 v2 y las mediciones de latencia se han certificado en Apple Silicon con MLX 8 bits; el comportamiento en otras plataformas no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen2.5-Coder-1.5B y Qwen2.5-Coder-32B, por lo que conviene revisar las condiciones de los modelos base.
- El repositorio registra 0 likes y 1.370 descargas en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos para este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro
- Edicion Apple Silicon (MLX): https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX
- Playground: https://huggingface.co/spaces/philipjohnbasile/wisp-2-1-demo
- Coleccion Wisp family: https://huggingface.co/collections/philipjohnbasile/the-wisp-family-fieldbook-series-6b046d3efc921b5ab45b42f5
- Wisp Science Lab: https://wisp.science/
- Pagina de modelos: https://wisp.science/models/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen2.5-Coder-32B
