# SZLHOLDINGS/salad-flagship55-v2

## Resumen

salad-flagship55-v2 es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base nvidia/Nemotron-Mini-4B-Instruct, un transformer denso de 4.000 millones de parametros orientado a generacion de texto e instrucciones. El adaptador se distribuye en formato safetensors dentro de la carpeta `final/` y se carga con la libreria `peft` de Hugging Face, sumandose al modelo base en lugar de sustituirlo.

La model card lo describe explicitamente como un artefacto historico y superado ("historical/superseded frontier artifact"), parte de un linaje interno del denominado "SZL Holdings estate". No hay evidencia de entrenamiento publicado, dataset, hiperparametros ni evaluacion de capacidades: la unica verificacion documentada es una ejecucion de carga y generacion en CPU con fecha 2026-12-08, cuyo resultado literal fue la cadena `'operational\n\nExplanation:'`.

Su relevancia practica es muy limitada: cero descargas y cero likes en el momento de la consulta, sin idiomas declarados y con una licencia heredada del modelo base (nvidia-open-model-license). Se documenta aqui como ficha tecnica de referencia, no como modelo recomendado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Nemotron-Mini-4B-Instruct) + adaptador PEFT/LoRA |
| Parametros totales | 4B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite bfloat16 segun el quickstart) |
| Idiomas soportados | no disponibles |
| Licencia | nvidia-open-model-license (heredada del base) |
| Formato de pesos | safetensors (adaptador PEFT en subcarpeta `final/`); requiere el base en safetensors/transformers |
| Tamano del repositorio | 3,4 GB |
| Libreria | peft |
| Modelo base | nvidia/Nemotron-Mini-4B-Instruct |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT (previsiblemente LoRA, aunque el rango y los modulos objetivo no se detallan) montado sobre Nemotron-Mini-4B-Instruct, un transformer denso de 4B parametros de NVIDIA disenado para instrucciones y generacion de texto. El quickstart oficial carga el base en `bfloat16` con `AutoModelForCausalLM` y despues aplica el adaptador con `PeftModel.from_pretrained(..., subfolder="final")`, junto con el tokenizer alojado en el mismo repositorio.

No se proporciona informacion sobre el dataset de entrenamiento del adaptador, el numero de tokens, la composicion de datos, ni si hubo RLHF, DPO o ajuste supervisado. La unica evidencia operativa es una verificacion en CPU (recibo 2026-12-08T03:09:01Z) que confirma que el adaptador y el tokenizer cargan y generan texto; la salida registrada es `'operational\n\nExplanation:'`. El repositorio contiene 489 archivos y 201 ficheros de pesos segun la auditoria interna citada en la model card, lo que sugiere multiples checkpoints o artefactos auxiliares no descritos.

## Capacidades

- Generacion de texto autoregresiva mediante el modelo base Nemotron-Mini-4B-Instruct.
- Carga y ejecucion verificadas en CPU con `transformers` + `peft` (receipt lap108).
- Capacidades de instruccion heredadas del base (no verificadas de forma independiente en el adaptador).
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas esta vacio).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Evaluacion de adaptadores PEFT sobre Nemotron-Mini-4B-Instruct: el repositorio sirve como ejemplo reproducible de carga de un adaptador en subcarpeta `final/` con `PeftModel.from_pretrained`, util para validar pipelines de despliegue de LoRA.
- Pruebas de integracion en CPU: el quickstart documentado se ejecuto en CPU, por lo que puede emplearse como smoke test de un entorno `transformers` + `peft` sin GPU.
- Arqueologia de modelos y auditoria de linaje: util para estudiar practicas de governance y trazabilidad de artefactos internos (estate index, wave-logs), no para inferencia en produccion.
- Experimentos academicos sobre adaptadores de bajo rango: permite comparar el efecto de un adaptador concreto frente al base en tareas de generacion, siempre que se documente que no hay metricas publicadas.
- Base para fine-tuning posterior: al ser un adaptador pequeno sobre un base de 4B, puede servir como punto de partida para experimentos de ajuste adicional en entornos con recursos limitados.
- Reproducibilidad de recibos: el sample de generacion registrado (`'operational\n\nExplanation:'`) permite comprobar que la carga del adaptador y del tokenizer produce el comportamiento esperado en un entorno dado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica; solo consta la verificacion de carga y una generacion de ejemplo en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 4B en `bfloat16` requiere aproximadamente 8-10 GB de VRAM (pesos mas overhead de activaciones y KV cache); el adaptador anade una cantidad marginal. No hay mediciones publicadas.
- GPU recomendadas: cualquier GPU con 10 GB o mas de VRAM (RTX 3080/4080/4090, A10, L4, A100, H100). En `bfloat16` cabe en consumer GPU de gama alta; con cuantizacion del base (no documentada para este adaptador) podria reducirse.
- Cabe en consumer GPU: si, previsiblemente en RTX 3080 10 GB o superiores, aunque no hay confirmacion oficial.
- Opciones de despliegue: `transformers` + `peft` (unico flujo documentado). vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador; requeririan fusionar el adaptador con el base o soporte especifico de PEFT.
- Latencia y throughput: no disponibles. La unica referencia es una ejecucion en CPU sin metricas de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| salad-flagship55-v2 (adaptador sobre Nemotron-Mini-4B-Instruct) | 4B (base) + adaptador | no disponible | nvidia-open-model-license | Publico en HF, 0 descargas | Artefacto historico/superado, sin benchmarks |
| nvidia/Nemotron-Mini-4B-Instruct | 4B | no disponible en esta ficha | nvidia-open-model-license | Publico en HF | Modelo base; el adaptador depende de el |
| Alternativas de 4B (p. ej. familias Llama-3.2-3B, Qwen2.5-3B) | 3-4B | 128K en algunos casos | licencias variables | Publicas en HF | No se dispone de comparativa oficial con este adaptador |

No se dispone de datos de rendimiento del adaptador que permitan una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Estado declarado como "historical/superseded frontier artifact": el propio autor indica que esta superado por la linea actual.
- Cero descargas y cero likes en el momento de la consulta; sin comunidad ni validacion externa.
- Sin benchmarks, sin dataset de entrenamiento documentado y sin hiperparametros del adaptador: imposible evaluar su calidad de forma objetiva.
- Idiomas no declarados; no se puede asumir soporte multilingue.
- Riesgo de alucinacion inherente al modelo base de 4B, agravado por la ausencia de evaluacion del adaptador.
- Licencia nvidia-open-model-license: revisar los terminos del acuerdo de NVIDIA antes de cualquier uso comercial; el adaptador hereda las restricciones del base.
- Requiere descargar el modelo base (nvidia/Nemotron-Mini-4B-Instruct) ademas del adaptador; no es un modelo autonomo.
- La model card mezcla contenido de governance interno (estate, wave-logs, lap105/lap108) con informacion tecnica, lo que dificulta distinguir afirmaciones verificables de narrativa interna.
- El sample de generacion documentado (`'operational\n\nExplanation:'`) sugiere una calidad muy limitada o un adaptador orientado a un dominio muy especifico no descrito.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-flagship55-v2
- Modelo base: https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Estate index (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organizacion en GitHub: https://github.com/szl-holdings
- Wave-logs (referenciado en la model card): https://huggingface.co/SZLHOLDINGS/wave-logs
