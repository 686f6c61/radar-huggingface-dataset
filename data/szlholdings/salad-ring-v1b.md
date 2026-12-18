# SZLHOLDINGS/salad-ring-v1b

## Resumen

salad-ring-v1b es un adaptador PEFT (LoRA/QLoRA, segun la libreria declarada) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B. No es un modelo completo con pesos propios, sino un conjunto de pesos de adaptador que debe cargarse junto al modelo base para realizar generacion de texto. El repositorio ocupa 1,2 GB e incluye el adaptador en la subcarpeta `final/` junto con el tokenizador.

El modelo se presenta en su model card como un artefacto historico o sustituido ("historical/superseded frontier artifact") dentro del denominado "SZL Holdings estate", con una gobernanza interna basada en registros de auditoria (SZLHOLDINGS/wave-logs, laps 105 y 108). La verificacion declarada por el autor consiste en una carga y generacion ejecutada en CPU el 2026-12-08, con una muestra de salida trivial que incluye etiquetas think vacias seguidas de texto truncado.

Su relevancia practica es limitada: se trata de un adaptador sin descargas publicas en el momento de la auditoria, sin benchmarks publicados y con documentacion centrada en procedencia y gobernanza mas que en capacidades tecnicas. Resulta util principalmente como ejemplo de adaptador PEFT sobre Qwen3-1.7B o como artefacto de linaje interno, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT sobre transformer decoder-only (modelo base Qwen/Qwen3-1.7B) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-1.7B tiene 1,7 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | No disponible; el quickstart usa bfloat16 para el modelo base |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT en subcarpeta `final/`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT cargado mediante `PeftModel.from_pretrained` sobre el modelo base Qwen/Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parametros. La model card no especifica el rango LoRA, los modulos objetivo, la tasa de aprendizaje, el numero de pasos ni el dataset de entrenamiento utilizado. Tampoco se documenta si hubo fases de RLHF, DPO o ajuste supervisado.

La unica evidencia tecnica aportada por el autor es una ejecucion de verificacion en CPU (registro de 2026-12-08) que carga el adaptador y el tokenizador desde la subcarpeta `final/` y genera una salida de muestra. Esa salida contiene etiquetas think vacias seguidas de un fragmento de texto truncado ("Per szl-h"), lo que sugiere un adaptador con comportamiento muy limitado o mal convergido. No se describen innovaciones tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen3-1.7B.
- Carga como adaptador PEFT sobre el modelo base mediante la libreria `peft` y `transformers`.
- Tokenizador incluido en el repositorio (subcarpeta `final/`).
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del ingles declarado.
- No se documentan capacidades de vision, audio ni modo de razonamiento especial; la muestra de generacion incluye etiquetas think vacias, pero no se describe un modo de pensamiento funcional.

## Casos de uso

- Evaluacion de adaptadores PEFT sobre Qwen3-1.7B: el repositorio sirve como ejemplo reproducible de carga de un adaptador con `PeftModel.from_pretrained` y subcarpeta `final/`, util para probar pipelines de ajuste fino ligero en entornos de investigacion.
- Auditoria de linaje y procedencia: dado que la model card documenta auditorias internas (lap105, lap108) y escaneos de secretos, el artefacto puede usarse como caso de estudio de gobernanza de modelos dentro de un "estate" corporativo.
- Pruebas de integracion de PEFT en CPU: el quickstart se ejecuto en CPU con bfloat16, por lo que sirve para validar flujos de carga en hardware sin GPU.
- Base para experimentos de ajuste adicional: al ser un adaptador pequeno sobre un modelo de 1,7B, puede emplearse como punto de partida para experimentos de fine-tuning en tareas de generacion de texto en ingles.
- Docencia sobre adaptadores LoRA: el repositorio ilustra la estructura tipica de un adaptador PEFT (carpeta `final/`, tokenizador, safetensors) para explicar como se compone un modelo base con un adaptador.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes autonomos ni tareas que requieran contexto largo, dado que no hay evidencia de rendimiento ni benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en bfloat16 requiere aproximadamente 3,4 GB de VRAM (1,7B parametros x 2 bytes), mas el overhead del adaptador y del runtime; en cuantizacion de 4 bits podria reducirse a alrededor de 1 GB, aunque no se documentan cuantizaciones del adaptador.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base en bfloat16; el autor verifico la carga en CPU.
- Cabe en GPU consumer: si, en GPUs con 4 GB o mas de VRAM para el modelo base en bfloat16.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado en el quickstart); no se documentan vLLM, llama.cpp, Ollama ni TGI, y el formato de adaptador PEFT limita el uso directo en algunos servidores de inferencia.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-ring-v1b (adaptador sobre Qwen3-1.7B) | Adaptador PEFT; base 1,7B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas en auditoria |
| Qwen/Qwen3-1.7B (modelo base) | 1,7B | No disponible en esta ficha | Benchmarks del modelo base no incluidos aqui | Apache 2.0 | Hugging Face, ampliamente disponible |
| Adaptadores PEFT genericos sobre Qwen3-1.7B | Variable | Heredado del base | Variable, sin benchmarks estandar | Segun autor | Hugging Face |

La comparativa se limita al modelo base y a adaptadores PEFT genericos, ya que no se dispone de datos de rendimiento del adaptador ni de alternativas equivalentes documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el comportamiento del modelo base Qwen3-1.7B, puede presentar los sesgos de este, pero no hay analisis publicado.
- Riesgo de alucinacion: alto en la practica, dado que no hay evaluaciones de calidad y la unica muestra de generacion es truncada y poco informativa.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no se especifica y depende del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende de los terminos del modelo base Qwen3-1.7B, que deben verificarse por separado.
- Caveats para produccion: el autor marca el artefacto como historico o sustituido; no hay benchmarks, no hay descargas publicas y la documentacion se centra en gobernanza interna. La muestra de generacion incluye etiquetas think vacias, lo que sugiere un adaptador sin comportamiento funcional demostrado. No se recomienda su despliegue en produccion sin una evaluacion propia.
- El repositorio contiene 145 archivos y 41 archivos de pesos segun la auditoria interna, lo que indica una estructura mas compleja que un adaptador minimo; conviene revisar el contenido antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-ring-v1b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Indice del estate (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organizacion en GitHub: https://github.com/szl-holdings
