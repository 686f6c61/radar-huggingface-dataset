# philippesic/Qwen3-4B-Chained-Adapters

## Resumen

Qwen3-4B-Chained-Adapters es un conjunto de adaptadores LoRA de rango 8 publicados por el usuario philippesic sobre el modelo base Qwen/Qwen3-4B (Apache-2.0). No es un modelo completo, sino cuatro checkpoints de adaptadores de 57,8 MB cada uno (bf16 safetensors) que implementan un mecanismo de conmutacion de especialistas a mitad de respuesta dentro de una unica cache KV compartida, sin entrenamiento conjunto entre especialistas.

El proyecto propone dos especialistas enrutados: `thinker/` (activo solo dentro de las etiquetas think) para razonamiento matematico y codigo, y `writer-genz/` (activo solo en prosa visible fuera de bloques de codigo y llamadas a herramientas) para estilo de escritura Gen Z. La relevancia tecnica reside en la composicion sin entrenamiento conjunto: cargar ambos adaptadores en dos ranuras de un mismo Qwen3-4B congelado mantiene las ganancias de razonamiento del primero y la adherencia de estilo del segundo, algo que los controles estaticos no consiguen.

Requiere el runtime propietario chained-transformer (repositorio en GitHub del mismo autor), probado en Linux x86-64 con Python 3.11.15 y GPU NVIDIA RTX 5080. No son adaptadores PEFT estaticos fusionables en todos los tokens: fusionar `writer-genz/` en todos los tokens colapsa la precision Mixed-Code del 78,8% al 0,0%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 8 sobre Qwen/Qwen3-4B (transformer decoder-only) en q_proj, o_proj, gate_proj, up_proj y down_proj de las 36 capas (180 pares de adaptadores) |
| Parametros totales | Modelo base Qwen3-4B; cada adaptador 57,8 MB en bf16 |
| Parametros activos | No es MoE; conmutacion de adaptadores por ranura (think / prose / always) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | No disponible; los adaptadores se publican en bf16 safetensors |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), estructura de adaptador LoRA por carpetas (thinker/, writer-genz/, controls/) |

## Arquitectura y entrenamiento

El sistema se compone de adaptadores LoRA de rango 8 insertados en cinco proyecciones lineales de las 36 capas del Qwen3-4B congelado. El runtime chained-transformer enruta cada token a una ranura de adaptador segun la region sintactica: la ranura `think` se activa solo dentro de las etiquetas think, la ranura `prose` solo en prosa visible fuera de bloques de codigo cercados y de spans de llamada a herramientas, y la ranura `always` aplica el adaptador de forma estatica como control experimental. La innovacion clave es que la conmutacion ocurre a mitad de respuesta sobre una unica cache KV compartida, sin reentrenar ni fusionar pesos.

El entrenamiento es independiente por especialista y con datos pequenos y auditados en licencia. `thinker/` (run `think_3e4`) se entreno con 305 trazas de razonamiento matematico y Python verificadas por ejecucion (best-of-3, la mas corta), derivadas de bigcode/self-oss-instruct-sc2-exec-filter-50k. `writer-genz/` (run `prose_8e4`) se entreno con 768 reescrituras de prosa Gen Z protegidas con marcadores de posicion, a partir de nvidia/OpenCodeInstruct y OpenAssistant/oasst2. El modelo base esta fijado al snapshot `1cfa9a7208912126459214e8b04321603b3df60c`. Se publican controles estaticos del mismo conjunto de datos (`controls/writer-genz-static/`, `controls/thinker-static/`) para reproducir todas las comparaciones.

## Capacidades

- Generacion de texto con razonamiento matematico y resolucion de problemas (MATH500).
- Generacion y ejecucion de codigo Python (HumanEval+), con bloques de codigo cercados que excluyen el enrutado de prosa.
- Seguimiento de instrucciones con formato (IFEval).
- Conmutacion de estilo de escritura en prosa visible (adherencia Gen Z medida en 0,951).
- Composición de dos especialistas en una misma generacion con cache KV compartida (precision Mixed-Code del 81,2% en la condicion `compose`).
- Persistencia de estilo a lo largo de 4 turnos consecutivos (voz Gen Z de 0,956 en composicion).
- Soporte de spans de llamada a herramientas (`<tool_call>`) con exclusión del enrutado de prosa, segun la descripcion del enrutado.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Modo de pensamiento: si, mediante las etiquetas think, con el especialista `thinker/` activo solo dentro de ellas.

## Casos de uso

- Razonamiento matematico asistido: el especialista `thinker/` reduce la longitud de pensamiento en MATH500 un 21,5% (de 3.470 a 2.723 tokens) y sube la precision 7,2 puntos, util en pipelines donde el coste por token de razonamiento importa.
- Generacion de codigo en produccion: HumanEval+ sube 3,7 puntos (72,6% a 76,2%) con el especialista de pensamiento y Mixed-Code alcanza 81,2% en composicion, adecuado para asistentes de programacion que alternan explicacion en prosa y codigo.
- Asistentes conversacionales con voz de marca: `writer-genz/` mantiene 0,951 de adherencia de estilo con cero fuga de etiquetas think, aplicable a chatbots con requisitos de tono especificos.
- Evaluacion de mecanismos de conmutacion de adaptadores: los controles estaticos publicados permiten reproducir la comparacion enrutado frente a estatico sin reentrenar.
- Experimentacion en investigacion de LoRA composicional: la condicion `compose` demuestra que dos adaptadores entrenados por separado pueden combinarse en ranuras sin entrenamiento conjunto.
- Seguimiento de instrucciones estructuradas: IFEval sube de 81,2% a 87,5% con `thinker/`, relevante para tareas de formato estricto.
- Despliegue en GPU de consumo: el modelo base de 4B mas adaptadores de 57,8 MB cabe en una RTX 5080 (configuracion probada por el autor).

## Benchmarks y rendimiento

Evaluado sobre Qwen/Qwen3-4B (snapshot `1cfa9a72`, RTX 5080, bf16, seed=0, temperature=0,6, top_p=0,95, top_k=20) en splits de desarrollo:

| Condicion | Mixed-Code (n=160) | Voz MC | Fuga think | HumanEval+ (n=164) | MATH500 (n=125) | Pensamiento MATH (tope) | IFEval (n=32) | Persona (n=96) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `base` | 68,1% | 0,086 | 0,116 | 72,6% | 73,6% | 3.470 (33) | 81,2% | 0,058 |
| `prompted` (Gen Z) | 65,6% | 0,259 | 0,151 | 75,6% | 83,2% | 2.219 (19) | 62,5% | 0,727 |
| `writer-genz/` (`prose_8e4`) | 78,8% | 0,951 | 0,114 | 69,5% | 71,2% | 3.524 (35) | 59,4% | 0,470 |
| `answer_8e4` (conmutacion unica) | 78,8% | 0,953 | 0,114 | 70,1% | 71,2% | 3.524 | no disponible | no disponible |
| `compose` (thinker + writer-genz) | 81,2% | no disponible | no disponible | 76,2% | 80,8% | no disponible | no disponible | no disponible |

Datos adicionales de la model card: `thinker/` reduce la longitud de pensamiento en MATH500 un 21,5% (3.470 a 2.723 tokens, topes de 33 a 24), sube MATH500 +7,2 puntos (73,6% a 80,8%), HumanEval+ +3,7 puntos (72,6% a 76,2%) e IFEval de 81,2% a 87,5%. `compose` sostiene voz Gen Z de 0,956 en 4 turnos persistentes (0,66 / 0,80 / 0,69 / 0,80). Con `--route always` sobre los mismos pesos de `writer-genz/`, Mixed-Code colapsa a 0,0%.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es Qwen3-4B en bf16 (aproximadamente 8 GB de pesos) mas 57,8 MB por adaptador cargado.
- GPU recomendadas: probado por el autor en NVIDIA RTX 5080 con PyTorch 2.14.0+cu130.
- GPU de consumo: si, cabe en consumer GPU de gama alta; no se detalla el minimo exacto.
- Opciones de despliegue: runtime chained-transformer (Linux x86-64, Python 3.11.15, uv), con demo interactivo `python -m chained_transformer.demo`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Chained-Adapters | Base 4B + 4 adaptadores LoRA rango 8 (57,8 MB cada uno) | No disponible | MATH500 80,8%, HumanEval+ 76,2%, Mixed-Code 81,2% (compose) | Apache-2.0 | Hugging Face + runtime GitHub |
| Qwen/Qwen3-4B (base) | 4B | No disponible | MATH500 73,6%, HumanEval+ 72,6%, Mixed-Code 68,1% | Apache-2.0 | Hugging Face |
| `prompted` (Gen Z, sin adaptadores) | 4B base | No disponible | MATH500 83,2%, IFEval 62,5%, Persona 0,727 | Apache-2.0 | Condicion de evaluacion, no checkpoint publicado |

No se dispone de datos de otros modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia obligatoria del runtime chained-transformer: no funciona como adaptador PEFT estandar; fusionar `writer-genz/` en todos los tokens provoca fuga inmediata de jerga dentro de las etiquetas think y colapsa Mixed-Code de 78,8% a 0,0%.
- Estado experimental `v0.1.0-alpha`, con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en produccion.
- Datos de entrenamiento muy pequenos (305 filas para `thinker/`, 768 para `writer-genz/`), lo que limita la generalizacion fuera de los dominios evaluados.
- `writer-genz/` degrada rendimiento fuera de su especialidad: HumanEval+ baja a 69,5%, MATH500 a 71,2% e IFEval a 59,4% frente al base.
- El estilo Gen Z puede no ser adecuado para contextos profesionales o regulados; la voz de persona cae a 0,470 con el adaptador enrutado frente a 0,727 con prompting.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de seguridad.
- Idiomas soportados no disponibles; los benchmarks son en ingles.
- Restricciones de licencia: Apache-2.0, uso comercial permitido sujeto a los terminos del modelo base Qwen3-4B y del runtime chained-transformer.
- Los benchmarks se han medido en splits de desarrollo con una unica semilla (seed=0); los splits finales no se han tocado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philippesic/Qwen3-4B-Chained-Adapters
- Runtime chained-transformer: https://github.com/philippesic/chained-transformer
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset bigcode/self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
