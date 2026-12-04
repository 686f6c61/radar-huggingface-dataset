# Thi2011/HPKIA-Qwen2.5-0.5B-p2-kd14b

## Resumen

HPKIA-Qwen2.5-0.5B-p2-kd14b es un cartucho de pesos comprimido del modelo Qwen2.5-0.5B-Instruct de Alibaba, publicado por el usuario Thi2011 bajo el motor de compresion HPKIA v2.0. No se trata de un modelo entrenado desde cero, sino de una reempaquetacion cuantizada del modelo base original, orientada a reducir el espacio en disco y habilitar inferencia eficiente en hardware modesto. El cartucho ocupa 345,42 MB frente a los aproximadamente 1 GB del modelo original en FP16, y se distribuye en un formato binario propietario (`.hpkia`) que requiere el runtime HPKIA para su uso.

El modelo subyacente, Qwen2.5-0.5B-Instruct, es un transformer decoder-only denso de 0,5 mil millones de parametros con 32.768 tokens de contexto nativo, disenado para tareas de instruccion y conversacion. La relevancia de esta publicacion reside en la tecnica de compresion: combina una transformada rapida de Walsh-Hadamard (FWHT128), cuantizacion vectorial residual asimetrica (RVQ) sobre las capas feed-forward y cuantizacion FP8 en la atencion, con un runtime Triton consciente del hardware.

La ficha se centra en las caracteristicas del cartucho y del modelo base, dado que la model card original es muy escueta y no aporta datos de entrenamiento, benchmarks ni evaluaciones de calidad tras la compresion. Cualquier dato no documentado se marca explicitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado del modelo base Qwen2.5) |
| Tipos de cuantizacion | Perfil p2: FP8 en atencion + RVQ asimetrico G=4, L=2/L=3 en FFN; V12 KD |
| Idiomas soportados | No disponible (el modelo base Qwen2.5 soporta multiples idiomas, pero la model card no lo detalla) |
| Licencia | Apache-2.0 (motor y modelo base) |
| Formato de pesos | Cartucho binario `.hpkia` v2.0 (no safetensors, no GGUF; requiere runtime HPKIA) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 24 capas y 0,5 mil millones de parametros, entrenado por Alibaba con tecnicas de post-entrenamiento que incluyen ajuste por instrucciones y preferencias. La model card de esta publicacion no aporta detalles sobre el dataset de entrenamiento, el numero de tokens ni el proceso de alineacion del modelo base.

La innovacion de esta publicacion no esta en el entrenamiento sino en la compresion. El perfil `p2` aplica una transformada rapida de Walsh-Hadamard de dimension 128 (FWHT128) para rotar los pesos, seguida de cuantizacion vectorial residual asimetrica (RVQ) con 4 grupos y dos o tres niveles de residual sobre las capas feed-forward, mientras que la atencion se cuantiza a FP8. El cartucho usa el formato binario `.hpkia` v2.0, disenado para mapeo en memoria (`mmap`) sin necesidad de deserializacion con pickle. La inferencia se ejecuta mediante un runtime Triton especifico que gestiona la cache KV en BF16 o FP8 y el prefill completo o por fragmentos de 512 tokens. No se documenta si hubo destilacion de conocimiento (KD) real ni que profesor se uso, pese a la etiqueta "KD14B".

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones en tareas de complejidad baja a media.
- Generacion de codigo y matematicas elementales, limitadas por el tamano de 0,5B parametros.
- Soporte de tool calling y function calling, segun las capacidades del modelo base (no verificado tras la compresion).
- Capacidades multilingues heredadas del modelo base (no documentadas en esta publicacion).
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).
- El cartucho esta pensado como referencia compacta para pruebas de humo y validacion de pipeline del motor HPKIA, no como modelo de produccion.

## Casos de uso

- Pruebas de humo del motor HPKIA: el cartucho de 345 MB permite validar el pipeline completo de compresion, carga y decodificacion en pocos minutos, antes de escalar a modelos mayores con el mismo motor.
- Inferencia en hardware de gama baja: con un perfil de 0,5B y cuantizacion agresiva, el modelo cabe en GPUs consumer con 8 GB o menos, lo que permite desplegar asistentes conversacionales sencillos en equipos de escritorio.
- Prototipado de agentes conversacionales: el contexto de 32.768 tokens del modelo base permite mantener conversaciones multi-turno con historial largo durante fases de desarrollo.
- Generacion de texto asistida en local: tareas de resumen, reescritura y clasificacion de textos cortos en entornos sin conectividad o con requisitos de privacidad.
- Educacion y experimentacion: comparar la calidad del modelo base frente al cartucho comprimido para medir el impacto de la cuantizacion RVQ y FP8 en tareas concretas.
- Benchmarking de latencia y throughput del runtime Triton: la model card incluye comandos para generar informes JSON de velocidad y prefill, utiles para evaluar el motor en distintas GPUs.
- Integracion en pipelines CI/CD como modelo de referencia ligero para validar flujos de inferencia antes de desplegar modelos de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona resultados observados en una RTX 5060 de 8 GB con Windows WDDM, sin cifras concretas de latencia, throughput ni calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en el perfil p2, dado el tamano del cartucho (345,42 MB) y la cache KV en BF16 o FP8.
- GPU recomendadas: cualquier GPU consumer con al menos 4-8 GB de VRAM; la model card cita una RTX 5060 de 8 GB como referencia.
- Cabe en GPU consumer: si, incluidas GTX 1060, RTX 3060, RTX 4060 y equivalentes.
- Opciones de despliegue: exclusivamente el runtime HPKIA v2.0 (`python -m engine.v2_triton`), que requiere Triton y una GPU compatible. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.hpkia` es propietario.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HPKIA-Qwen2.5-0.5B-p2-kd14b | 0,5B | 32.768 | `.hpkia` (runtime propio) | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-0.5B-Instruct (original) | 0,5B | 32.768 | safetensors | Apache-2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | safetensors | Apache-2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1,2B | 128.000 | safetensors | Llama 3.2 Community License | Hugging Face |

La ventaja del cartucho HPKIA es el tamano reducido y la posibilidad de ejecutarlo en hardware muy limitado; su desventaja es la dependencia de un runtime propietario y la ausencia de datos que cuantifiquen la perdida de calidad frente al modelo original.

## Limitaciones y advertencias

- La model card no documenta evaluaciones de calidad tras la compresion; se desconoce la degradacion real provocada por la cuantizacion RVQ y FP8.
- El modelo base de 0,5B tiene capacidad limitada para razonamiento complejo, matematicas avanzadas y generacion de codigo extensa.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, agravado por la compresion.
- El formato `.hpkia` es propietario y requiere el runtime HPKIA; no es portable a ecosistemas estandar como transformers, vLLM o llama.cpp.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento del cartucho en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria.
- No se especifican los idiomas soportados ni el impacto de la compresion en lenguas distintas del ingles.
- La etiqueta "KD14B" sugiere destilacion desde un modelo de 14B, pero no se documenta el proceso ni se aportan metricas que lo respalden.

## Enlaces

- Hugging Face: https://huggingface.co/Thi2011/HPKIA-Qwen2.5-0.5B-p2-kd14b
- Repositorio del motor HPKIA: https://github.com/thiag02011/HPKIA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
