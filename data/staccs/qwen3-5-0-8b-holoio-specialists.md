# staccs/Qwen3.5-0.8B-HoloIO-Specialists

## Resumen

Qwen3.5-0.8B HoloIO Specialists es un conjunto de 15 adaptadores LoRA de bajo rango (rango 8, alpha 16, escala 2.0) construidos sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por el autor staccs dentro del proyecto HoloIO Lab. Cada adaptador esta especializado en una categoria concreta (agent-harness, coding, finance, legal, structured-output, entre otras) y se almacena en un formato propio de HoloIO (`adapter.safetensors` + `manifest.json`), no en el formato estandar de PEFT.

El objetivo es disponer de un enrutador multiexperto ("Arrow router") que dirija cada consulta al adaptador de la categoria correspondiente, aplicando un LoRA ligero sobre un modelo de 0,8B de parametros en lugar de desplegar varios modelos completos. La relevancia practica radica en el bajo coste de inferencia (un unico modelo base cargado en memoria) y en la posibilidad de activar o desactivar expertos por categoria.

El autor reporta mejoras en 14 de las 15 categorias frente al modelo base en una evaluacion propia de 60 items retenidos por categoria. Los propios datos son autoevaluados (`canonical: false`) y el autor advierte explicitamente de que no existe un verificador independiente, por lo que las cifras deben tomarse como indicativas y no como benchmarks de terceros. El repositorio ocupa 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA de bajo rango (rango 8, alpha 16, escala 2.0) sobre el modelo base Qwen/Qwen3.5-0.8B; el modelo base es un transformer de tipo Qwen3.5 |
| Parametros totales | No disponible de forma explicita; el modelo base es de 0,8B de parametros. Los adaptadores LoRA son de rango 8 sobre 114 modulos objetivo, por lo que anaden una fraccion muy pequeña de parametros |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el formato propio de HoloIO (`adapter.safetensors`) no documenta cuantizacion |
| Idiomas soportados | No disponibles (el campo de idiomas del repositorio aparece como no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter.safetensors` + `manifest.json` en formato MultiLoRA propio de HoloIO (`<module>.a`, `<module>.b`); no compatible con `PeftModel` de PEFT de forma directa |
| Tamano del repositorio | 0,2 GB |
| Categorias/adaptadores | 15 adaptadores en esta version (v2); 18 en el repositorio v3 separado |
| Modulos objetivo | 114 modulos en 8 tipos de proyeccion: q, k, v, o, out, gate, up y down |
| Libreria | `custom` |

## Arquitectura y entrenamiento

El modelo no es una arquitectura nueva, sino un conjunto de 15 adaptadores LoRA independientes que se montan sobre el modelo base Qwen/Qwen3.5-0.8B. Cada adaptador usa rango 8, alpha 16 y escala 2.0, con 114 modulos objetivo repartidos entre 8 tipos de proyeccion (q, k, v, o, out, gate, up y down). Los tensores se almacenan en un archivo `adapter.safetensors` cuyas claves siguen la nomenclatura propia de HoloIO (`<module>.a`, `<module>.b`), acompanado de un `manifest.json` que documenta los modulos, hiperparametros, las precisiones de base y tras el adaptador, y el sha256 del adaptador.

El entrenamiento se realizo por categoria con 260 items de entrenamiento generados por plantilla (`train_hfindex_specialists.gen_example`) y 60 items retenidos por categoria, con semilla 8401, 220 pasos de optimizador, batch 4, tasa de aprendizaje 2e-4, rango 8, alpha 16 y escala 2.0. La evaluacion fue autoejecutada (sin verificador externo) con `canonical: false`. El autor documenta los sha256 de cada adaptador en `evidence/specialist_speedrun_v2.json` y describe dos scripts: `scripts/train_hfindex_specialists.py` como entrenador y `scripts/serve_holoio_ladder.py` como enrutador/servidor. El enrutamiento en produccion se realiza mediante un clasificador "Arrow+trust" de dos saltos que selecciona experto por consulta, con 16 expertos sin gate; `dialogue-care` y `legal` estan en gate (desactivados del enrutado automatico porque el modelo base ya puntuaba 1,0). No se reportan datos sobre RLHF, DPO ni mezcla de dataset mas alla de la generacion por plantilla descrita.

## Capacidades

- Generacion de texto especializada por categoria: el repositorio cubre 15 dominios distintos, cada uno con su adaptador LoRA dedicado.
- Categorias disponibles en esta version (v2): agent-harness, alignment-research, coding, creative-style, crypto, finance, knowledge-citation, language, legal, multimodal, reasoning-decision, retrieval-embedding, science-medical, security y structured-output.
- Enrutado de consultas por categoria mediante el "Arrow router" de HoloIO, con 16 expertos activos y dos categorias con gate (`legal` y `dialogue-care`).
- Soporte de llamadas a herramientas y agentes: la categoria `agent-harness` puntua 1,000 tras el adaptador frente a 0,750 del base, segun la evaluacion propia.
- Razonamiento y toma de decisiones: la categoria `reasoning-decision` pasa de 0,433 a 1,000.
- Salidas estructuradas: la categoria `structured-output` pasa de 0,000 a 1,000.
- Capacidades multilingues: el campo de idiomas del repositorio es "no disponible"; la categoria `language` mejora de 0,433 a 1,000 en la evaluacion propia.
- Capacidades multimodales: existe un adaptador `multimodal` (0,533 -> 0,983), pero no se detalla que modalidades concretas soporta.
- Cumplimiento normativo y legal: adaptador `legal` (1,000 -> 1,000, sin mejora; en gate).
- Seguridad: adaptador `security` (0,517 -> 1,000).
- Recuperacion y embeddings: adaptador `retrieval-embedding` (0,517 -> 0,850).
- No se documentan modos de razonamiento extendido (etiquetas think), vision detallada, audio ni capacidades adicionales fuera de las categorias listadas.

## Casos de uso

- Enrutado de consultas por dominio en un asistente unico: cargando el modelo base Qwen3.5-0.8B una sola vez en memoria y activando el adaptador correspondiente segun la categoria detectada por el Arrow router, se evita desplegar varios modelos completos y se mantiene una huella de inferencia baja (modelo base de 0,8B mas LoRA de rango 8).
- Generacion de codigo asistida y tareas de programacion sobre un modelo muy pequeno: el adaptador `coding` mejora de 0,017 a 0,567 en la evaluacion del autor, aunque con margen claro de mejora; adecuado para entornos con restricciones fuertes de VRAM o para prototipado local.
- Generacion de salidas estructuradas (JSON, XML) en pipelines de extraccion de datos: el adaptador `structured-output` pasa de 0,000 a 1,000, lo que lo hace util como primer eslabon de un pipeline que valide despues la salida con un schema formal.
- Agentes y automatizacion de tareas multi-paso: la categoria `agent-harness` alcanza 1,000 frente a 0,750 del base, lo que permite construir bucles de agente con llamadas a herramientas sobre un modelo compacto.
- Analisis financiero y cumplimiento normativo en herramientas internas: los adaptadores `finance` (0,017 -> 0,917) y `legal` (1,000 -> 1,000) cubren consultas de ese ambito, aunque `legal` esta en gate y requiere invocacion explicita.
- Clasificacion y enriquecimiento documental con citas de conocimiento: el adaptador `knowledge-citation` pasa de 0,000 a 1,000, siendo util para tareas donde cada respuesta debe ir acompanada de una referencia.
- Filtrado de seguridad y revision de contenido: el adaptador `security` (0,517 -> 1,000) puede integrarse en un pipeline de validacion previa de prompts o salidas en un servidor propio (el proyecto publica un registro en vivo con 140 modelos y 131 entradas de especialistas).
- Prototipos de investigacion sobre enrutado de expertos LoRA: el repositorio incluye scripts de entrenamiento (`train_hfindex_specialists.py`) y de servidor/enrutador (`serve_holoio_ladder.py`), utiles para reproducir o extender el esquema MultiLoRA con 18 categorias en la version v3.

## Benchmarks y rendimiento

Los unicos datos son los de la evaluacion propia del autor (60 items retenidos por categoria, semilla 8401, autoejecutada, `canonical: false`, sin verificador independiente).

| Categoria | Precision base | Precision post-adaptador | Mejora | sha256 del adaptador (prefijo) |
|---|---|---|---|---|
| agent-harness | 0,750 | 1,000 (60/60) | si | 4f74580b4657 |
| alignment-research | 0,683 | 1,000 (60/60) | si | 235d1e69c3dd |
| coding | 0,017 | 0,567 (34/60) | si | 6b1e294a1cdf |
| creative-style | 0,617 | 1,000 (60/60) | si | 3d9831188c57 |
| crypto | 0,000 | 0,050 (3/60) | si | 927c44c37dc4 |
| finance | 0,017 | 0,917 (55/60) | si | 3046dd9fbe13 |
| knowledge-citation | 0,000 | 1,000 (60/60) | si | 4a2a6bf517e0 |
| language | 0,433 | 1,000 (60/60) | si | 1680a76bb4b8 |
| legal | 1,000 | 1,000 (60/60) | no | 4e3bef769679 |
| multimodal | 0,533 | 0,983 (59/60) | si | 9c7dbbcf60cb |
| reasoning-decision | 0,433 | 1,000 (60/60) | si | 56d360655a49 |
| retrieval-embedding | 0,517 | 0,850 (51/60) | si | eec346a2bd92 |
| science-medical | 0,000 | 0,617 (37/60) | si | 1eb1a359030f |
| security | 0,517 | 1,000 (60/60) | si | 3010169baf3d |
| structured-output | 0,000 | 1,000 (60/60) | si | 7205c2326b76 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 0,8B de parametros y el repositorio completo ocupa 0,2 GB (adaptadores LoRA). En fp16, un modelo de 0,8B requiere aproximadamente 1,6 GB solo para pesos, mas memoria para el contexto y el runtime; en cuantizaciones de 4 bits el requisito de pesos baja a unos 400-500 MB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no disponible. Un modelo de 0,8B cabe con holgura en cualquier GPU consumer moderna (RTX 30/40/50, incluso GPUs integradas o CPU para cuantizaciones bajas), pero el autor no publica configuraciones de referencia.
- Cabe en GPU consumer: si, por el tamano del modelo base (0,8B) y el formato LoRA de rango 8.
- Opciones de despliegue: el autor proporciona `scripts/serve_holoio_ladder.py` (servidor y enrutador propio) y un servicio en vivo en `https://rpc.holosol.xyz` con endpoints `/holoio/ladder/specialist` y `/holoio/ladder/route`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el formato de adaptador (`adapter.safetensors` propio) no es directamente legible por PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B HoloIO Specialists (este modelo) | Base 0,8B + 15 LoRA de rango 8 | No disponible | Apache 2.0 | Hugging Face (staccs) | Especializacion por categoria con enrutado propio; evaluacion autoejecutada |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible en la informacion | Hugging Face | Modelo base sin adaptadores; fuera de las categorias especializadas |
| Qwen3.5-0.8B HoloIO Specialists v3 | Base 0,8B + 18 LoRA | No disponible | Apache 2.0 | Hugging Face (`staccs/Qwen3.5-0.8B-HoloIO-Specialists-v3`) | Version posterior con 18 categorias y 16/18 mejoras; conformance documentada en `results/specialist_v3_conformance.json` |
| Qwen4-35B-A3B HoloIO Specialists | Base 35B (MoE, A3B) | No disponible | No disponible en la informacion | Hugging Face (`staccs/Qwen4-35B-A3B-HoloIO-Specialists`) | Misma familia de especialistas sobre un modelo base mucho mayor; 15 categorias |
| HoloIO-1 a HoloIO-4 | No disponible | No disponible | No disponible en la informacion | Hugging Face (staccs) | Modelos de la misma linea "byte-native, verifiable I/O"; no son comparables directamente por tamano |

No se dispone de datos de terceros sobre modelos equivalentes con LoRA por categoria, por lo que la comparativa se limita a los artefactos publicados por el mismo autor y al modelo base.

## Limitaciones y advertencias

- Evaluacion no independiente: los resultados (60 items por categoria, generados por plantilla con `train_hfindex_specialists.gen_example`) son autoejecutados y el autor marca `canonical: false` y la ausencia de verificador externo.
- Categorias debiles: `crypto` con 0,050 (3/60), `coding` con 0,567 (34/60) y `science-medical` con 0,617 (37/60). No son fiables para uso en produccion sin validacion adicional.
- `legal` no mejora respecto al base (1,000 -> 1,000) y esta en gate, fuera del enrutado automatico; solo funciona con invocacion explicita.
- Formato de adaptador propietario: `adapter.safetensors` usa claves `<module>.a` y `<module>.b` y no es directamente cargable con `PeftModel` de PEFT; requiere los scripts de HoloIO.
- Riesgo de alucinacion: no se documenta un analisis especifico; al tratarse de un modelo base pequeno (0,8B) y adaptadores de rango 8 entrenados sobre datos generados por plantilla, el riesgo de generalizacion deficiente a dominios fuera de la plantilla es alto.
- Idiomas: el campo de idiomas del repositorio es "no disponible"; no hay garantia documentada de cobertura multilingue fuera de la categoria `language`.
- Licencia Apache 2.0: permisiva para uso comercial, pero el autor no documenta condiciones adicionales ni restricciones especificas de HoloIO.
- Sin datos de benchmarks estandar (MMLU, HumanEval, GSM8K), ni de latencia/throughput, ni de cualizacion soportada: cualquier cifra de rendimiento debe obtenerse por evaluacion propia antes de decidir su uso.
- El modelo se sirve desde un registro en vivo (`rpc.holosol.xyz`) con 140 modelos/131 entradas de especialistas; la disponibilidad de ese servicio es responsabilidad del autor y no hay SLA publicado.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3.5-0.8B-HoloIO-Specialists
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de codigo y evidencia: https://github.com/staccDOTsol/holoio
- Coleccion HoloIO Lab: https://huggingface.co/collections/staccs/holoio-lab-6b23317ef521ad6f1d8c5e5e
- Registro de modelos en vivo: https://rpc.holosol.xyz/v1/models
- Endpoint de especialistas: https://rpc.holosol.xyz/holoio/ladder/specialist
- Endpoint de enrutado Arrow: https://rpc.holosol.xyz/holoio/ladder/route
- Version v3 (18 categorias): https://huggingface.co/staccs/Qwen3.5-0.8B-HoloIO-Specialists-v3
- Especialistas Qwen4-35B-A3B: https://huggingface.co/staccs/Qwen4-35B-A3B-HoloIO-Specialists
- Modelos HoloIO-1: https://huggingface.co/staccs/HoloIO-1
- Modelos HoloIO-2: https://huggingface.co/staccs/HoloIO-2
- Modelos HoloIO-3: https://huggingface.co/staccs/HoloIO-3
- Modelos HoloIO-4: https://huggingface.co/staccs/HoloIO-4
