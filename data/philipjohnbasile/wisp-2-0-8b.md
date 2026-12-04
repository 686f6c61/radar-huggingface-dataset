# philipjohnbasile/Wisp-2-0.8B

## Resumen

Wisp-2-0.8B es un modelo de lenguaje especializado en autocompletado de codigo (fill-in-the-middle, FIM) desarrollado por philipjohnbasile dentro de la serie "The Wisp Fieldbook". Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-0.8B-Base, con 752 millones de parametros reales segun los pesos en safetensors, y esta disenado especificamente para predecir codigo en la posicion del cursor en editores e IDE. Su propuesta central es ofrecer completado de codigo local de baja latencia, con una edicion de 8 bits en MLX orientada a Apple Silicon.

El modelo incorpora innovaciones orientadas a velocidad de inferencia: prediccion multi-token (multi-token prediction) y decodificacion especulativa, que segun el autor permiten generar 2,88 tokens por paso en MLX. La model card reporta una latencia de 27,5 ms por pulsacion de tecla en caliente ("warm keystroke") sobre MLX, lo que lo situa en el rango de herramientas de autocompletado interactivo. Su licencia Apache 2.0 facilita la integracion en productos comerciales.

La relevancia actual del modelo reside en la tendencia a ejecutar asistentes de codigo en local, sin depender de APIs en la nube, especialmente en equipos Apple Silicon. Con un tamano inferior a 1.000 millones de parametros y un repo de 1,6 GB, es un candidato realista para integrarse en editores de codigo de escritorio. El autor ha publicado ya una edicion posterior (Wisp-2.1-1.5B-Pro) que mejora las metricas de este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (tag `qwen3_5`), con atencion Gated DeltaNet segun tags del autor |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (edicion MLX-8bit); pesos BF16 en el repo principal |
| Idiomas soportados | Codigo (tag `language: code`); idiomas naturales no especificados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); edicion MLX-8bit separada |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base y se especializa mediante fine-tuning para tareas de fill-in-the-middle. Los tags del autor mencionan `gated-deltanet` y `qwen3_5`, lo que sugiere una arquitectura hibrida con componentes de atencion lineal tipo DeltaNet junto a mecanismos transformer convencionales, aunque la model card no detalla la composicion exacta de capas ni el balance entre atencion completa y lineal.

El entrenamiento se orienta a completado de codigo en contexto de repositorio, con soporte para los formatos PSM (prefix-suffix-middle) y SPM (suffix-prefix-middle). La model card menciona tambien multi-token prediction y decodificacion especulativa como tecnicas integradas para acelerar la generacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Completado de codigo fill-in-the-middle (FIM) en formatos PSM y SPM.
- Autocompletado en la posicion del cursor, optimizado para baja latencia en editores.
- Prediccion multi-token: genera varios tokens por paso de decodificacion.
- Decodificacion especulativa para acelerar la inferencia.
- Generacion de texto orientada a codigo (pipeline `text-generation`).
- Soporte de contexto de repositorio en la evaluacion FIM del autor (30 repos, 11 lenguajes en el benchmark).
- Ejecucion local en Apple Silicon mediante la edicion MLX-8bit.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Capacidades multilingues en lenguaje natural: no disponible (solo se declara el idioma `code`).
- Vision o audio: no disponible.

## Casos de uso

- Autocompletado en IDE de escritorio: el modelo predice el fragmento de codigo en la posicion del cursor con latencias declaradas de 27,5 ms por pulsacion en MLX, adecuado para sugerencias en tiempo real sin salir del equipo.
- Asistente de codigo local en Apple Silicon: la edicion MLX-8bit permite desplegar el modelo en portatiles Mac sin conexion a la nube, reduciendo la exposicion de codigo propietario a servicios externos.
- Relleno de funciones incompletas: gracias al entrenamiento FIM en formato PSM/SPM, puede completar el cuerpo de una funcion a partir del prefijo y el sufijo, util en refactorizaciones y stubs.
- Integracion en pipelines de generacion de tests: el modelo puede proponer el cuerpo de tests unitarios a partir de la firma y el contexto del repositorio, acelerando la cobertura en proyectos con muchos ficheros.
- Soporte en editores tipo Vim/Neovim o VS Code mediante plugins que consuman un servidor local: el tamano de 752 M de parametros y el repo de 1,6 GB permiten empaquetarlo en extensiones de escritorio.
- Completado multi-lenguaje en repositorios poliglotas: el benchmark del autor cubre 11 lenguajes, por lo que es util en monorepos con mezcla de lenguajes.
- Prototipado de herramientas de ensenanza de programacion: un autocompletado local y de baja latencia puede integrarse en entornos educativos sin coste de API.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Wisp Blind Tier-1 Repo-Context FIM (post-2026-06-01, n=566, 30 repos, 11 lenguajes) | Exact Match (100% PSM, MLX-8bit) | 32,86 |
| Wisp Blind Tier-1 Repo-Context FIM (post-2026-06-01, n=566, 30 repos, 11 lenguajes) | Exact Match (100% SPM, MLX-8bit) | 30,56 |

Datos de latencia declarados en la model card: 27,5 ms por pulsacion en caliente y 2,88 tokens por paso en MLX. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,5 GB solo para pesos (752 M de parametros a 2 bytes), mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: alrededor de 0,8 GB para pesos, lo que permite ejecucion en GPUs consumer de gama baja y en memoria unificada de Apple Silicon.
- GPUs recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para BF16; RTX 3060/4060 o superiores son suficientes. Para lotes grandes o contexto largo se recomienda A100/H100, aunque el modelo no esta pensado para cargas de servidor.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas en BF16, y con 2 GB en 8 bits.
- Opciones de despliegue: transformers (libreria declarada), MLX para Apple Silicon (edicion MLX-8bit), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no confirmado en la informacion disponible). vLLM y TGI no estan confirmados.
- Latencia y throughput: 27,5 ms por pulsacion en caliente y 2,88 tokens por paso en MLX segun el autor; no hay datos de throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wisp-2-0.8B | 752 M | no disponible | FIM / autocompletado local | Apache 2.0 | Hugging Face |
| Wisp-2.1-1.5B-Pro (mismo autor) | 1,5 B (segun nombre) | no disponible | FIM / autocompletado local | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3.5-0.8B-Base (modelo base) | 0,8 B (segun nombre) | no disponible | LLM generalista | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otros autores (por ejemplo, variantes FIM de CodeLlama o StarCoder) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en codigo: el tag de idioma es `code`, por lo que su rendimiento en lenguaje natural no esta documentado y probablemente sea limitado.
- Exact Match en FIM del 32,86% (PSM) y 30,56% (SPM): alrededor de dos tercios de las predicciones no coinciden exactamente, lo que exige tolerancia a errores en el editor.
- Resultados declarados por el autor y no verificados de forma independiente (`verified: false` en el model-index).
- No se detallan sesgos conocidos, composicion del dataset de entrenamiento ni procesos de alineacion, lo que dificulta evaluar riesgos de sesgo en el codigo generado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir APIs inexistentes o fragmentos sintacticamente validos pero semanticamente incorrectos.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en repositorios grandes o ficheros muy largos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B-Base.
- Existe una edicion posterior (Wisp-2.1-1.5B-Pro) con mejores metricas declaradas (37,99% EM Tier-1, 90,0% ejecutable Tier-2A), por lo que este modelo puede considerarse una version anterior de la serie.
- La optimizacion principal esta en MLX/Apple Silicon; el rendimiento en otras plataformas no esta cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Wisp-2-0.8B
- Edicion Apple Silicon MLX-8bit: https://huggingface.co/philipjohnbasile/Wisp-2-0.8B-MLX-8bit
- Playground: https://huggingface.co/spaces/philipjohnbasile/wisp-2-demo
- Coleccion The Wisp Family Fieldbook: https://huggingface.co/collections/philipjohnbasile/the-wisp-family-fieldbook-series-6b046d3efc921b5ab45b42f5
- Edicion posterior Wisp-2.1-1.5B-Pro (MLX): https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX
- Edicion posterior Wisp-2.1-1.5B-Pro (BF16): https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro
- Playground de Wisp-2.1: https://huggingface.co/spaces/philipjohnbasile/wisp-2-1-demo
- Sitio del proyecto: https://wisp.science
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
