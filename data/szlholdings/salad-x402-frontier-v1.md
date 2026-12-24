# SZLHOLDINGS/salad-x402-frontier-v1

## Resumen

salad-x402-frontier-v1 es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B, orientado a generacion de texto. El repositorio contiene unicamente los pesos del adaptador (0,6 GB) distribuidos en cinco subcarpetas de checkpoint (`checkpoint-50/`, `checkpoint-100/`, `checkpoint-150/`, `checkpoint-200/` y `final/`), y no incluye pesos completos del modelo base. La licencia declarada es Apache 2.0 y la libreria de carga es `peft` con `transformers`.

El propio autor lo etiqueta como artefacto historico y sustituido ("historical/superseded frontier artifact") dentro de su linaje interno de modelos. En el momento de la consulta acumula 0 descargas y 0 likes, y la model card indica que se trata de un artefacto de uso interno con linaje gobernado por la doctrina de "measured truth" de SZL Holdings. No se documentan datos de entrenamiento, composicion del dataset ni resultados de evaluacion.

La relevancia practica es limitada: sirve como ejemplo de adaptador publicado con trazabilidad de auditoria (escaneo de secretos, recibos de verificacion en CPU) y como caso de estudio de model cards generadas automaticamente por un pipeline de auditoria. Para cargarlo es imprescindible indicar el parametro `subfolder`, ya que los ficheros de adaptador no estan en la raiz del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only Qwen/Qwen3-1.7B |
| Parametros totales | No disponible (adaptador; el base Qwen3-1.7B tiene 1,7 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-1.7B; no especificada en la card) |
| Tipos de cuantizacion | No disponible (el ejemplo de la card carga el base en `bfloat16`) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), organizado en subcarpetas `checkpoint-50/`, `checkpoint-100/`, `checkpoint-150/`, `checkpoint-200/` y `final/` |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango (PEFT/LoRA) que se acopla a Qwen/Qwen3-1.7B, un transformer decoder-only con modo de razonamiento mediante etiquetas think. La model card no describe la configuracion del adaptador (rango, alpha, modulos objetivo), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla ninguna innovacion tecnica propria mas alla del propio adaptador.

La unica evidencia de entrenamiento disponible es la existencia de checkpoints intermedios cada 50 pasos (50, 100, 150 y 200) mas una carpeta `final/`, lo que sugiere una ejecucion de ajuste supervisado de al menos 200 pasos. El autor documenta una verificacion operativa ejecutada en CPU el 2026-12-08, con carga del adaptador y del tokenizador desde el repositorio y generacion de muestra con la etiqueta de apertura think seguida de texto; el recibo completo se referencia en SZLHOLDINGS/wave-logs (lap 108). El repositorio declara 67 ficheros y 21 ficheros de pesos en total, con escaneo de secretos sobre todos los ficheros de texto y el historial de git sin hallazgos.

## Capacidades

- Generacion de texto autoregresiva heredada de Qwen/Qwen3-1.7B.
- Modo de razonamiento mediante etiquetas think, segun la muestra de generacion incluida en la card.
- Carga y ejecucion en CPU verificadas (carga del base en `bfloat16`, adaptador mediante `PeftModel`).
- Multiples puntos de restauracion seleccionables (`checkpoint-50`, `checkpoint-100`, `checkpoint-150`, `checkpoint-200`, `final`).
- Soporte de tool calling, agentes, vision, audio, matematicas o codigo: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Evaluacion de adaptadores LoRA sobre modelos pequenos: usar el repositorio como referencia para medir el efecto de comparar los distintos checkpoints (`checkpoint-50` a `checkpoint-200`) sobre el mismo base, cargando cada subcarpeta por separado.
- Auditoria de cadena de suministro de modelos: el repositorio incluye un escaneo de secretos documentado y recibos de verificacion, por lo que puede emplearse como plantilla de trazabilidad para artefactos internos.
- Pruebas de integracion de PEFT en CI: el ejemplo de carga con `subfolder` y la ejecucion en CPU permiten validar pipelines de carga de adaptadores sin GPU dedicada.
- Prototipado en CPU de generacion de texto en castellano o ingles a baja escala: al partir de un modelo de 1,7 mil millones de parametros, el adaptador puede ejecutarse en estaciones de trabajo sin acelerador, siempre que se confirme el comportamiento real del adaptador.
- Experimentos de comparacion de checkpoints: servir como artefacto de estudio de sobreajuste o deriva de calidad a lo largo del entrenamiento, comparando las salidas de los cinco subfolders.
- Base para reentrenamiento o fusion de adaptadores: por su formato safetensors compatible con PEFT, puede fusionarse con Qwen3-1.7B o combinarse con otros adaptadores en flujos de investigacion.
- Reproduccion de la verificacion documentada: ejecutar el quickstart de la card para reproducir el recibo del 2026-12-08 sobre un adaptador publicado con linaje gobernado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica medicion documentada es la verificacion en CPU de carga y generacion (recibo 2026-12-08T03:08:17Z), sin metricas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; el modelo base Qwen3-1.7B en `bfloat16` ocupa aproximadamente 3,4 GB de pesos, a lo que se suman las activaciones y la cache KV segun la longitud de contexto.
- GPU recomendadas: no especificadas por el autor. Por el tamano del base, una GPU consumer de 8 GB o mas en `bfloat16` (por ejemplo, RTX 3060 Ti/4070/4080/4090) seria suficiente para inferencia; el ejemplo de la card se ejecuto en CPU.
- Cabe en GPU consumer: si, condicionado al tamano del modelo base (1,7 mil millones de parametros) y a cuantizacion opcional mediante llama.cpp/Ollama del base (el adaptador LoRA no es cuantizable directamente sin fusion).
- Opciones de despliegue: `transformers` + `peft` (verificado por el autor), fusion del adaptador con el base para usar vLLM o TGI, o conversion del base cuantizado a GGUF con llama.cpp/Ollama (requiere fusionar el adaptador previamente).
- Latencia y throughput estimados: no disponibles.
- Nota de carga: es obligatorio indicar `subfolder` (`checkpoint-100`, `checkpoint-200` o `final`, entre otros); una carga desde la raiz del repo falla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-x402-frontier-v1 | Adaptador sobre 1,7B | No disponible | PEFT safetensors | apache-2.0 | 0 descargas, autor SZLHOLDINGS |
| Qwen/Qwen3-1.7B | 1,7 mil millones | No especificado en la info | transformers safetensors | No especificada en la info | Modelo base requerido |
| Adaptadores PEFT de la comunidad sobre Qwen3-1.7B | Adaptador | Heredado | PEFT safetensors | Variable | No comparado en la info |

No se dispone de comparativas publicadas con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto marcado por el propio autor como historico y sustituido ("historical/superseded frontier artifact"); no debe asumirse como linea vigente.
- 0 descargas y 0 likes en el momento de la consulta; no hay adopcion ni validacion externa.
- No se documentan datos de entrenamiento, composicion del dataset ni procedimiento de ajuste (RLHF/DPO/instruccion), por lo que el comportamiento del adaptador es dificil de caracterizar.
- La card incluye referencias contradictorias: en un punto recomienda cargar el base como `Qwen/Qwen3.5-9B` y en otros como `Qwen/Qwen3-1.7B`; el autor indica que debe usarse el base id registrado en `adapter_config.json`.
- Los archivos de adaptador estan en subcarpetas: cargar la raiz del repositorio falla si no se pasa `subfolder`.
- Riesgo de alucinacion no evaluado ni documentado.
- Sesgos linguisticos y culturales desconocidos; no se declaran idiomas soportados.
- La muestra de generacion documentada solo reproduce etiquetas think y un fragmento; no acredita calidad en tareas concretas.
- Aunque la licencia es Apache 2.0, el uso del adaptador esta sujeto ademas a la licencia y condiciones del modelo base Qwen3-1.7B, que no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-x402-frontier-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio del autor: https://github.com/szl-holdings
- Registros de auditoria referenciados: SZLHOLDINGS/wave-logs (lap 105 y lap 108)
