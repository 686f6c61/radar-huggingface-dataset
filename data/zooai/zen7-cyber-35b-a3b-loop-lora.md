# zooai/zen7-cyber-35b-a3b-loop-lora

## Resumen

`zooai/zen7-cyber-35b-a3b-loop-lora` es un paquete de adaptadores LoRA y de recurrencia publicado por Zoo Labs Foundation como edición distribuida del modelo canónico `zenlm/zen7-cyber-35b-a3b-loop-lora`, a su vez un fine-tune de Zen 7 35B-A3B orientado a ciberseguridad y AppSec. El repositorio no incluye los pesos base: solo contiene dos ficheros `safetensors` de adaptadores que suman 44.592.110 bytes (unos 44,6 MB), lo que lo convierte en una distribución ligera destinada a aplicarse sobre los pesos del modelo padre.

La nomenclatura 35B-A3B indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, combinada con una estructura de transformer con recurrencia (looped transformer) mediante un adaptador específico. Está empaquetado para la librería MLX de Apple, lo que lo hace especialmente relevante para ejecución e investigación en hardware Apple Silicon, dentro de la iniciativa de investigación abierta de Zoo Labs Foundation (DeAI y DeSci) y del ecosistema de Zen LM y Hanzo AI.

Su relevancia ahora es doble: por un lado, ofrece una vía para especializar un MoE de 35B en tareas de seguridad de aplicaciones con un consumo de almacenamiento mínimo; por otro, documenta de forma explícita la procedencia (commits exactos de los repositorios upstream) y acredita el componente de recurrencia a un tercero (`sliderforthewin/Looped-Zen 7 35B-A3B`, MIT), algo poco habitual y relevante para trazabilidad de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con adaptadores de recurrencia (looped transformer); el repo solo contiene adaptadores LoRA y de recurrencia |
| Parametros totales | Aproximadamente 35.000 millones en el modelo base (según nomenclatura 35B); los adaptadores suman 44.592.110 bytes |
| Parametros activos | Aproximadamente 3.000 millones (según nomenclatura A3B; no confirmado por spec de configuración en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Prefijo del modelo padre: MLX 3-bit (repositorio `zenlm/zen7-35b-a3b-mlx-3bit`); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 para el adaptador; componente de recurrencia atribuido a `sliderforthewin/Looped-Zen 7 35B-A3B` bajo MIT |
| Formato de pesos | Safetensors: `adapters.safetensors` (20.076.542 bytes) y `loop_adapter_mlx.safetensors` (24.515.568 bytes) |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo transformer con aproximadamente 35B de parámetros totales y ~3B activos, en la familia Zen 7 de Zen LM. Sobre él se añaden dos adaptadores: un adaptador LoRA de propósito específico para ciberseguridad/AppSec (`adapters.safetensors`, 20,08 MB) y un adaptador de recurrencia (`loop_adapter_mlx.safetensors`, 24,52 MB) que implementa un esquema de transformer con bucles iterativos (looped transformer), atribuido en el NOTICE a `sliderforthewin/Looped-Zen 7 35B-A3B` (MIT). La configuración de ambos está en `adapter_config.json` y `loop_adapter_mlx.json`.

La procedencia declarada es explícita: el modelo base apunta a Zen 7 35B-A3B en el commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`, y el repo original identifica la revisión `0616102dbedf4746b6f5174344029de1a59f9a6e` de `zenlm/zen7-35b-a3b-mlx-3bit`, que es la versión MLX 3-bit de los pesos. Los datos, configuraciones y runner de entrenamiento proceden de `hanzoai/zen-agentic-dataset` en el commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`, un dataset de carácter agéntico. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO. El card advierte explícitamente de que el paquete no incluye benchmarks independientes del modelo combinado y de que la certificación en formatos emparejados (paired-format) está sin verificar.

## Capacidades

- Generación de texto con fines de ciberseguridad y AppSec (análisis de código, razonamiento sobre vulnerabilidades), inferido de los tags y del nombre del modelo.
- Razonamiento en múltiples pasospotenciado por el adaptador de recurrencia (looped transformer), orientado a flujos agénticos.
- Uso de tool calling / function calling coherente con el dataset de entrenamiento agéntico (`hanzoai/zen-agentic-dataset`).
- Soporte de agentes autónomos, al estar empaquetado como adaptador sobre un MoE con 3B activos, lo que reduce el coste por paso en despliegues agénticos.
- Ejecución nativa en Apple Silicon vía MLX (`library_name: mlx`).
- Capacidades multilingües: no disponibles en la información del repositorio.
- Modo de razonamiento extendido («thinking mode»): no disponible en la información del repositorio.

## Casos de uso

- Revisión automática de código en pipelines de CI/CD: aplicar el LoRA AppSec sobre el MoE base para identificar vulnerabilidades (inyección, deserialización, autorización) en pull requests de forma local con MLX en hardware Apple.
- Asistente de triaje de vulnerabilidades: clasificación y priorización de hallazgos de SAST/SCA con contexto agéntico, aprovechando el tool calling para consultar bases de datos de CVEs.
- Generación de pruebas de seguridad: redacción de PoCs y tests de regresión con el adaptador de ciberseguridad como fine-tune específico del dominio.
- Flujos agénticos multi-paso en red teaming: el adaptador de recurrencia permite desplegar bucles iterativos de reconocimiento, explotación controlada y documentación con el coste de activación reducido (~3B activos) frente a un denso de 35B.
- Investigación federada en `zoo.network`: distribución para evolución colectiva sobre Zen 7, con trazabilidad de commits y hashes (`SHA256SUMS`) que facilita reproducibilidad en trabajos de DeAI/DeSci.
- Análisis de seguridad de aplicaciones en entornos con datos sensibles: despliegue local en Apple Silicon que evita enviar código propietario a servicios externos al ejecutarse íntegramente en dispositivo.
- Evaluación de arquitecturas recurrentes (looped transformers): comparar variantes sobre el mismo MoE base usando el adaptador de recurrencia como factor aislado en experimentos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El card indica explícitamente que el paquete no incluye benchmarks independientes del modelo combinado.

## Requisitos de hardware

- VRAM/unified memory para inferencia del modelo combinado: no disponible, porque depende del modelo base Zen 7 35B-A3B en formato MLX 3-bit. Como referencia, un MoE de 35B totales en 3-bit ronda los 13-15 GB de memoria, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: hardware Apple Silicon (macOS con MLX); no hay recomendaciones explícitas para GPUs NVIDIA o AMD en el repositorio.
- Ejecución en GPU de consumo: viable en Apple Silicon con fase de memoria unificada adecuada (p. ej., Macs con 48-64 GB), a confirmar con el modelo base.
- Opciones de despliegue: MLX (`library_name: mlx`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este paquete de adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `zooai/zen7-cyber-35b-a3b-loop-lora` | ~35B totales / ~3B activos (base) | No disponible | Apache-2.0 (adaptador) + MIT (recurrencia) | Solo adaptadores (44,6 MB); no incluye weights |
| `zenlm/zen7-cyber-35b-a3b-loop-lora` (canónico) | Igual que el anterior | No disponible | No especificada en la información | Origen del paquete distribuido |
| `zenlm/zen7-35b-a3b-mlx-3bit` | ~35B totales / ~3B activos | No disponible | No disponible | Versión MLX 3-bit que sirve como base |
| `sliderforthewin/Looped-Zen 7 35B-A3B` | ~35B / ~3B (Zen 7) | No disponible | MIT | Fuente declarada del adaptador de recurrencia |

No se han encontrado en la información proporcionada modelos comparables fuera del ecosistema Zen 7; no disponible.

## Limitaciones y advertencias

- El repositorio no incluye los pesos base. Aplicar los adaptadores sobre otra revisión distinta de la indicada (`0616102dbedf4746b6f5174344029de1a59f9a6e` de `zenlm/zen7-35b-a3b-mlx-3bit`) puede producir degradación o comportamiento no previsto.
- El card declara que no existe certificación «paired-format» verificada, lo que introduce incertidumbre sobre compatibilidad con otras herramientas además de MLX.
- Riesgo de alucinación en tareas de seguridad: los hallazgos deben validarse manualmente o con herramientas deterministas (SAST, fuzzers) antes de actuar sobre ellos en producción.
- Sesgos y cobertura lingüística: no disponibles en la información proporcionada.
- Licencia: los adaptadores se declaran Apache-2.0, pero el repositorio no incluye LICENSE standalone; el componente de recurrencia está bajo MIT. La licencia del modelo base (Zen 7 35B-A3B) no aparece en la información disponible y debe comprobarse antes de uso comercial.
- La nomenclatura «35B-A3B» sugiere MoE con 3B activos, pero no hay confirmación en la spec de la información proporcionada; conviene validarlo en la configuración del modelo base.
- Sin benchmarks publicados para el modelo combinado: cualquier decisión de despliegue debe basarse en evaluación propia.
- 0 descargas y 0 likes a fecha de publicación: el modelo no cuenta todavía con validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zooai/zen7-cyber-35b-a3b-loop-lora
- Modelo base canónico: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-loop-lora
- Zen 7 MLX 3-bit (weights base referenciados): https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Dataset de entrenamiento: `hanzoai/zen-agentic-dataset` (commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`)
- Looped-Zen 7 35B-A3B (fuente del adaptador de recurrencia, MIT): `sliderforthewin/Looped-Zen 7 35B-A3B`
- SHA256SUMS de verificación: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-loop-lora/raw/main/SHA256SUMS
- NOTICE: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-loop-lora/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation (501(c)(3)): https://zoo.ngo
- Plataforma de investigación federada: https://zoo.network
