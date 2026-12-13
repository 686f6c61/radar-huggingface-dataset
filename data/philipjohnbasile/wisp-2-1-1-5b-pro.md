# philipjohnbasile/Wisp-2.1-1.5B-Pro

## Resumen

Wisp-2.1-1.5B-Pro es un modelo de autocompletado de codigo (fill-in-the-middle, FIM) desarrollado por Wisp Science Lab. Se trata de un derivado por destilacion de Qwen2.5-Coder-1.5B, cuyo maestro es Qwen2.5-Coder-32B, ambos bajo licencia Apache-2.0. El objetivo es ofrecer latencia de tecleo (keystroke) casi instantanea en el editor, algo que un modelo de 32B no puede alcanzar en hardware de consumo.

El modelo combina un tronco transformer Qwen2 denso de 1.540 millones de parametros con un sidecar de decodificacion especulativa EAGLE-3 v2 (Pre-Norm, 3-Tap), lo que permite generar rafagas de 3 tokens por pasada de verificacion. Segun el autor, alcanza 30,4 ms de latencia p50 en caliente y 74,4 ms p95 en Apple Silicon con MLX en 8 bits, con 0 errores de paridad sobre 1.189 comparaciones frente a la decodificacion autorregresiva.

Su relevancia radica en el nicho: completado de codigo en el editor con ventana de contexto de repositorio, soporte de formato PSM/SPM y un bundle de solo 1,64 GB. No es un modelo conversacional generalista, sino una pieza de infraestructura para asistentes de codigo de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (tronco Pure-FA) + sidecar de decodificacion especulativa EAGLE-3 v2 |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX 8 bits (certificado); otros formatos no disponibles |
| Idiomas soportados | codigo (11 lenguajes en el benchmark; lista completa no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); edicion MLX separada |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B y se obtiene por destilacion desde Qwen2.5-Coder-32B como maestro, segun indica el autor, realizada en un unico Mac. El tronco es un transformer denso Qwen2 estandar; la innovacion principal es el acoplamiento con un sidecar EAGLE-3 v2 de tipo Pre-Norm 3-Tap, que actua como cabezal de borrador especulativo. En cada paso de verificacion (T=5) el modelo propone rafagas de 3 tokens mas una segunda rama raiz (esquema TREE_5_T5), que se validan de forma conjunta.

El autor declara 13/13 puertas de certificacion Stage-11 y 0/1.189 discrepancias de paridad codiciosa frente a la decodificacion autorregresiva, lo que respalda que la decodificacion especulativa es sin perdida. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. El modelo esta especializado en tareas FIM con contexto de repositorio y soporta los formatos PSM (prefix-suffix-middle) y SPM.

## Capacidades

- Completado de codigo fill-in-the-middle (FIM) en formato PSM y SPM, orientado a autocompletado en editor.
- Generacion de codigo en al menos 11 lenguajes segun el benchmark declarado (Rust, entre otros; lista completa no disponible).
- Completado con contexto de repositorio (repo-context FIM), es decir, condicionado por fragmentos del proyecto.
- Decodificacion especulativa EAGLE-3 v2 con paridad codiciosa sin perdida.
- Auto-stop limpio tras completar la sugerencia (segun los ejemplos de la model card).
- Compatible con text-generation-inference y endpoints compatibles (segun tags del modelo).
- Capacidades conversacionales genericas: no documentadas; el modelo esta optimizado para completado, no para dialogo.
- Tool calling, agentes y razonamiento multi-paso: no documentados en la informacion disponible.
- Vision y audio: no soportados.

## Casos de uso

- Autocompletado en IDE de baja latencia: el modelo esta disenado para emitir sugerencias en decenas de milisegundos (30,4 ms p50 declarados), lo que permite mostrarlas mientras el desarrollador escribe sin interrumpir el flujo.
- Extension de editor con contexto de repositorio: al aceptar contexto FIM de proyecto, puede completar llamadas a APIs internas y firmas de funciones coherentes con el codigo circundante.
- Completado en macOS con Apple Silicon: la edicion MLX en 8 bits y el sidecar EAGLE-3 permiten ejecutarlo localmente en un Mac sin GPU dedicada, con un bundle de 1,64 GB.
- Relleno de funciones incompletas en refactorizaciones: el formato SPM/PSM encaja con tareas de insertar el cuerpo de una funcion entre cabecera y resto del fichero.
- Asistente de codigo en entornos con requisitos de privacidad: al ser un modelo de 1,5B con licencia Apache-2.0, puede desplegarse on-premise sin enviar codigo a terceros.
- Generacion de tests o snippets cortos en pipelines de CI: el autor declara 90,0% pass@1 en su benchmark Tier-2A ejecutable (n=80, 8 lenguajes), lo que lo hace apto para tareas de completado verificable en entornos controlados.
- Servicio de autocompletado multi-tenant: por su tamano reducido, permite multiples instancias concurrentes en una sola GPU consumer, aunque no se han publicado cifras de throughput.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| Wisp Blind Tier-1 Repo-Context FIM (post-2026-06-01, n=566, 30 repos, 11 lenguajes) | Exact Match (PSM/SPM mixto, MLX-8bit) | 37,99% |
| Wisp Blind Tier-1 (mismo conjunto) | Exact Match (SPM warm-cache) | 40,64% |
| Tier-2A ejecutable (n=80, 8 lenguajes) | pass@1 | 90,0% |
| Tier-2B repo real (n=240, 8 lenguajes) | pass@1 | 12,5% |

Latencia declarada en Apple Silicon con MLX 8 bits y EAGLE-3 v2:

| Medida | Valor |
|---|---|
| Latencia p50 en caliente | 30,4 ms |
| Latencia p95 | 74,4 ms |
| Aceleracion frente a AR propio | 1,65x |
| Errores de paridad codiciosa | 0 / 1.189 |
| Ficheros de 3K tokens | 41,2 ms |

Comparaciones de latencia declaradas por el autor en M5 Max: Qwen2.5-Coder-1.5B (padre) 51,6 ms; DeepSeek-V2-Lite 16B 90,9 ms; JetBrains Mellum-4B 229,5 ms; Qwen2.5-Coder-32B 252,1 ms. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 3,1 GB de pesos mas overhead (unos 4-5 GB en total); en 8 bits, alrededor de 1,6 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para FP16 (RTX 3060/4060 en adelante); A100, H100 o L40S para despliegue concurrente a escala.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y en Apple Silicon (edicion MLX).
- Opciones de despliegue: transformers, text-generation-inference (tag endpoints_compatible), MLX para Apple Silicon; soporte de vLLM, llama.cpp u Ollama no confirmado en la informacion disponible.
- Latencia: 30,4 ms p50 y 74,4 ms p95 en caliente en Apple Silicon con MLX 8 bits y EAGLE-3 v2 (datos del autor). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| Wisp-2.1-1.5B-Pro | 1,54B | no disponible | FIM + EAGLE-3 v2 | Apache-2.0 | 30,4 ms p50 declarados en MLX; 37,99% EM Tier-1 |
| Qwen2.5-Coder-1.5B (padre) | 1,5B | 32K (segun el modelo base) | Codigo generalista | Apache-2.0 | 51,6 ms declarados en la misma prueba; sin sidecar especulativo |
| JetBrains Mellum-4B | 4B | no disponible | FIM | no disponible | 229,5 ms declarados en la prueba del autor |
| DeepSeek-V2-Lite 16B | 16B (MoE) | no disponible | Codigo generalista | no disponible | 90,9 ms declarados en la prueba del autor |

La comparativa se limita a los datos de latencia publicados por el autor; no hay resultados de benchmarks estandar comparables entre estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Modelo especializado en FIM y autocompletado; su rendimiento en generacion libre, dialogo o razonamiento no esta documentado y probablemente sea limitado.
- Los benchmarks son propios del autor (Wisp Blind Tier-1, Tier-2A, Tier-2B), no verificados de forma independiente y marcados como `verified: false` en el model-index.
- El pass@1 en repos reales (Tier-2B) es solo del 12,5%, lo que indica que el completado en codigo de produccion complejo sigue siendo fragil.
- No se detalla la longitud de contexto soportada ni la composicion del dataset de entrenamiento, lo que dificulta evaluar sesgos y cobertura de lenguajes.
- Riesgo de alucinacion en APIs o funciones inexistentes al completar codigo; conviene validar las sugerencias con tests.
- La certificacion de latencia y paridad se realizo en Apple Silicon con MLX 8 bits; el comportamiento en otras plataformas (CUDA, ROCm) no esta documentado.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se distribuye tal cual.
- Solo se declara el idioma "code"; capacidades multilingues en lenguaje natural no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro
- Edicion Apple Silicon (MLX): https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX
- Playground (Space): https://huggingface.co/spaces/philipjohnbasile/wisp-2-1-demo
- Coleccion Wisp family: https://huggingface.co/collections/philipjohnbasile/the-wisp-family-fieldbook-series-6b046d3efc921b5ab45b42f5
- Wisp Science Lab: https://wisp.science/
- Pagina de modelos de Wisp: https://wisp.science/models/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Modelo maestro (destilacion): https://huggingface.co/Qwen/Qwen2.5-Coder-32B
