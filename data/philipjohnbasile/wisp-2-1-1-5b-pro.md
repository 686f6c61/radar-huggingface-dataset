# philipjohnbasile/Wisp-2.1-1.5B-Pro

## Resumen

Wisp-2.1-1.5B-Pro es un modelo de autocompletado de codigo (fill-in-the-middle, FIM) desarrollado por philipjohnbasile dentro de la serie "The Wisp Fieldbook". Se trata de un fine-tuning del modelo base Qwen2.5-Coder-1.5B, orientado especificamente a la generacion de codigo en el hueco (ghost-text) en entornos de edicion, con un enfoque declarado en baja latencia sobre Apple Silicon. El modelo se distribuye en BF16 (3,09 GB) y cuenta con una variante MLX de 8 bits para hardware Apple.

La propuesta del autor es un modelo pequeno (1.543.714.304 parametros) destilado a partir de un profesor de 32B, con el objetivo de ofrecer autocompletado local de calidad con latencias del orden de decenas de milisegundos. Emplea tecnicas de decodificacion especulativa EAGLE-3 en su variante MLX y esta entrenado para el formato FIM con prefijos y sufijos de contexto (PSM y SPM).

Es relevante para desarrolladores que quieran integrar autocompletado en el editor sin depender de la nube, especialmente en equipos Apple con memoria unificada. Su licencia Apache 2.0 permite uso comercial, aunque las metricas declaradas por el autor no estan verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning de Qwen2.5-Coder-1.5B |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (canonica), MLX-8bit (variante oficial) |
| Idiomas soportados | codigo (11 lenguajes en el benchmark declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); variante MLX |
| Tamano del repo | 3,1 GB |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B |
| Fecha de creacion | 2026-11-25 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) de Qwen2.5-Coder-1.5B y se presenta como un fine-tuning orientado a FIM. Segun la model card, se trata de una destilacion de un profesor de 32B, aunque no se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. El autor menciona certificacion "Stage-11" y un benchmark ciego propio ("Wisp Blind Tier-1 Repo-Context FIM") con 566 casos, 30 repositorios y 11 lenguajes, posterior a 2026-06-01, lo que sugiere un conjunto de evaluacion disenado para evitar contaminacion.

La innovacion tecnica destacada es el uso de decodificacion especulativa EAGLE-3 (v2) en la variante MLX, que el autor describe como "lossless" y que reduce la latencia a unos 30,4 ms en Apple Silicon con pesos de 1,64 GB. El modelo soporta los formatos de prompt PSM (prefix-suffix-middle) y SPM (suffix-prefix-middle) propios de las tareas FIM. No se proporcionan detalles sobre RLHF, DPO ni sobre la composicion del corpus de destilacion.

## Capacidades

- Autocompletado de codigo en el hueco (fill-in-the-middle) con contexto de repositorio, en formatos PSM y SPM.
- Generacion de codigo y completado de lineas o bloques en el editor (ghost-text).
- Soporte declarado de 11 lenguajes en el benchmark del autor (no se enumeran en la informacion disponible).
- Orientado a baja latencia en Apple Silicon mediante EAGLE-3 y cuantizacion MLX-8bit.
- Capacidad conversacional segun los tags de la model card ("conversational").
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Autocompletado en el editor (IDE): el modelo completa el hueco entre prefijo y sufijo con contexto de repositorio, adecuado para su uso como servidor local de ghost-text en VS Code, Neovim o JetBrains mediante un plugin que envie prompts PSM/SPM.
- Asistente de codigo en local para equipos Apple: con la variante MLX-8bit (1,64 GB) y EAGLE-3, permite autocompletado con latencias de decenas de milisegundos sin conexion a la nube, util en entornos con requisitos de privacidad.
- Generacion de tests unitarios a partir de firmas y contexto: el modelo puede completar el cuerpo de funciones de test cuando se le proporciona la firma y el codigo circundante como prefijo y sufijo.
- Relleno de plantillas y scaffolding: util para completar esqueletos de clases, interfaces o configuraciones en pipelines de generacion de codigo.
- Documentacion inline: completar docstrings y comentarios a partir de la firma de la funcion y el codigo existente.
- Prototipado rapido en notebooks: asistencia de completado en celdas de Jupyter o entornos interactivos donde la latencia baja es critica.
- Integracion en pipelines de CI/CD para generacion de parches triviales o completado de fragmentos marcados, siempre con revision humana dado el pass@1 declarado en repos reales (12,5%).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| Exact Match (Mixed PSM/SPM, MLX-8bit) | Wisp Blind Tier-1 Repo-Context FIM (n=566, 30 repos, 11 lenguajes) | 37,99 |
| Exact Match (SPM Warm-Cache Order) | Wisp Blind Tier-1 Repo-Context FIM (n=566) | 40,64 |
| pass@1 ejecutable (Tier-2A) | Tier-2A (n=80, 8 lenguajes) | 90,0 |
| pass@1 en repos reales (Tier-2B) | Tier-2B (n=240, 8 lenguajes) | 12,5 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,1 GB en BF16 para los pesos; en torno a 1,64 GB en MLX-8bit.
- GPU recomendadas: no se especifican; el enfoque declarado es Apple Silicon (memoria unificada). Para CUDA, una GPU con al menos 4-6 GB de VRAM deberia poder alojar los pesos BF16 con overhead de activaciones.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (por ejemplo RTX 3060, RTX 4060) en BF16, y con margen en GPUs de 8 GB o mas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag "text-generation-inference" y "endpoints_compatible"), MLX para Apple Silicon. No se confirma soporte de llama.cpp, Ollama o GGUF en la informacion disponible.
- Latencia: 30,4 ms declarados en Apple Silicon con MLX-8bit y EAGLE-3. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Wisp-2.1-1.5B-Pro | 1,5B | no disponible | FIM / autocompletado, destilado de 32B | Apache 2.0 |
| Qwen2.5-Coder-1.5B (base) | 1,5B | 32K (segun el modelo base) | Generacion de codigo general | Apache 2.0 |
| Qwen2.5-Coder-0.5B | 0,5B | 32K (segun el modelo base) | Generacion de codigo general | Apache 2.0 |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, licencia y enfoque.

## Limitaciones y advertencias

- Las metricas de benchmark son declaradas por el autor y no estan verificadas de forma independiente (campo "verified: false").
- El pass@1 en repositorios reales (Tier-2B) es del 12,5%, lo que indica que el modelo falla en la mayoria de completados complejos en codigo real; no es adecuado para generacion autonoma sin revision.
- El modelo esta especializado en FIM y codigo; su utilidad fuera de ese dominio (lenguaje natural general, razonamiento) no esta documentada.
- Solo se declara el idioma "code"; el soporte multilingue en lenguaje natural no esta disponible.
- La longitud de contexto no se especifica en la informacion disponible, lo que limita la planificacion de integraciones con repositorios grandes.
- Riesgo de alucinacion de APIs, funciones o imports inexistentes, habitual en modelos de autocompletado.
- No se documentan sesgos especificos ni evaluaciones de seguridad.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar los terminos del modelo base Qwen2.5-Coder-1.5B y de los datos de destilacion no detallados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro
- Variante MLX-8bit: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX
- Demo (playground): https://huggingface.co/spaces/philipjohnbasile/wisp-2-1-demo
- Sitio del proyecto: https://wisp.science
- Coleccion de la serie: https://huggingface.co/collections/philipjohnbasile/the-wisp-fieldbook-6b046d3efc921b5ab45b42f5
- Entrada anterior de la serie (No. 002): https://huggingface.co/philipjohnbasile/Wisp-2-0.8B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
