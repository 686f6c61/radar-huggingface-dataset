# Zesearch/Zevo-Legal-L1

## Resumen

Zevo-Legal-L1 (publicado en el repositorio como `Zesearch/Zevo-Legal-L1` y titulado "Zevo-Law-L1" en la model card) es un adaptador LoRA de tipo SFT para tareas legales, desarrollado por Zesearch mediante un proceso de "evolucion autonoma de modelos" en nivel de autonomia L1. El adaptador se monta sobre `meta-llama/Llama-3.1-8B-Instruct` (revision `0e9e39f249a16976918f6564b8830bc894c89659`) y no redistribuye los pesos base: el repositorio ocupa 0,4 GB y contiene unicamente el adaptador, el tokenizer y los metadatos de evaluacion.

El modelo resuelve preguntas legales de opcion multiple (estilo MMLU-Law, MMLU-Pro-Law y CaseHOLD) con un prompt de sistema que fuerza un razonamiento IRAC (Issue, Rule, Application, Conclusion) y una linea final `Final Answer: <letra>`. Su relevancia es metodologica: documenta un checkpoint seleccionado por validacion (iteracion 3) dentro de un run publico con journal de ejecucion, y compara su rendimiento frente a una linea base inicial y a un checkpoint de referencia disenado por humanos.

Al estar construido sobre Llama 3.1 8B Instruct, hereda una ventana de contexto de 128 000 tokens y soporte multilingue del modelo base, aunque la evaluacion y los datos declarados son exclusivamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 8 000 millones en el modelo base; el adaptador LoRA no declara su numero de parametros entrenables (no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada de Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser un adaptador LoRA, la cuantizacion depende del modelo base (por ejemplo, 4 y 8 bits con bitsandbytes) |
| Idiomas soportados | Ingles (declarado en la model card); el modelo base soporta varios idiomas, pero no se evalua en ellos |
| Licencia | Llama 3.1 Community License (etiqueta `llama3.1`), sujeta a los terminos del modelo base |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar los pesos base de Llama 3.1 8B Instruct por separado |

Datos adicionales del repositorio: biblioteca `peft`, pipeline `text-generation`, tamano del repo 0,4 GB, 53 descargas y 0 likes en el momento de la consulta, creado el 2026-12-06 y actualizado el 2026-12-15.

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante SFT (supervised fine-tuning) sobre `meta-llama/Llama-3.1-8B-Instruct`. La arquitectura subyacente es un transformer decoder-only con atencion por grupos (GQA), RoPE y 128 000 tokens de contexto, caracteristico de la familia Llama 3.1. El adaptador se selecciono en la iteracion 3 del run `95bff91d-5d65-4b04-8e60-fa79bae5c5fc`, que corresponde al checkpoint retenido por validacion y no necesariamente al ultimo iterado. Los resultados de test se evaluaron de forma independiente y no se usaron para elegir el checkpoint.

El proceso de entrenamiento forma parte de un marco de "evolucion autonoma de modelos" de Zevo en nivel de autonomia L1: el sistema elige los detalles de ejecucion (iteraciones, metodos, hiperparametros), mientras que el usuario especifica los datos de entrenamiento, el metodo y el modelo base. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible en el material proporcionado. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla del propio protocolo de evolucion autonoma descrito en el paper asociado.

## Capacidades

- Generacion de texto y respuesta a preguntas legales de opcion multiple en ingles.
- Razonamiento estructurado IRAC (Issue, Rule, Application, Conclusion) inducido por el prompt de sistema de la model card.
- Formato de salida controlado: linea final `Final Answer: <letra>` para facilitar la evaluacion automatica.
- Conversacion multi-turno mediante el chat template de Llama 3.1 incluido en el repositorio.
- Clasificacion de holding legal (CaseHOLD) y conocimiento juridico general (MMLU-Law, MMLU-Pro-Law).
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- Capacidades multilingues no evaluadas; el modelo base las soporta, pero el adaptador se entrena y evalua solo en ingles.

## Casos de uso

- Evaluacion de investigacion en evolucion autonoma de modelos: el adaptador sirve como checkpoint reproducible de un run publico con journal de ejecucion, util para comparar metodos de seleccion de checkpoint y protocolos de evaluacion legal.
- Clasificacion de holdings judiciales (benchmark CaseHOLD): el modelo puede etiquetar la regla juridica aplicable a un supuesto de hecho, con un 60,24 % en test, adecuado como linea base en pipelines de analisis jurisprudencial.
- Respuesta a preguntas de conocimiento legal (MMLU-Law y MMLU-Pro-Law): util para generar respuestas razonadas con formato IRAC en tareas de opcion multiple, con 60,74 % y 36,24 % en test respectivamente.
- Generacion de borradores de analisis juridico con estructura IRAC: el prompt de sistema de la model card produce explicaciones concisas y trazables, aprovechables como primer borrador en herramientas de asistencia legal interna.
- Fine-tuning incremental sobre dominio legal: al ser un adaptador LoRA de 0,4 GB, se puede combinar o continuar entrenando con nuevos datos juridicos sin duplicar los 8 000 millones de parametros del modelo base.
- Despliegue en entornos con recursos limitados: el adaptador se carga sobre Llama 3.1 8B cuantizado en 4 u 8 bits, lo que permite ejecutarlo en una unica GPU consumer de 16-24 GB para prototipos y evaluaciones internas.
- Investigacion comparativa de checkpoints: la model card publica resultados de validacion y test por separado, lo que permite estudiar la brecha entre conjuntos de evaluacion en tareas legales.

## Benchmarks y rendimiento

Los resultados publicados en la model card son porcentajes; las medias de suite ponderan por igual cada benchmark dentro de cada split. Validacion y test usan conjuntos distintos y no son intercambiables.

| Metrica | Valor (%) |
|---|---:|
| Media de suite en validacion | 50,80 |
| Media de suite en test | 52,41 |
| Linea base inicial en test (comparacion del paper) | 51,27 |
| Referencia humana en test (comparacion del paper) | 48,63 |

Benchmarks de validacion:

| Benchmark | Valor (%) |
|---|---:|
| CaseHOLD | 60,96 |
| MMLU-Law | 56,47 |
| MMLU-Pro-Law | 34,97 |

Benchmarks de test:

| Benchmark | Valor (%) |
|---|---:|
| MMLU-Law | 60,74 |
| MMLU-Pro-Law | 36,24 |
| CaseHOLD | 60,24 |

Notas de interpretacion: la "referencia humana" (Human Ref.) denota un checkpoint de referencia entrenado con diseno humano, no precision humana; las comparaciones pueden implicar modelos base distintos. La linea base inicial se promedia sobre sus evaluaciones de referencia y excluye la linea base marcada de Medicine L2. El adaptador supera a la linea base inicial en test (52,41 frente a 51,27) y a la referencia humana (48,63).

## Requisitos de hardware

- VRAM estimada para inferencia: unos 16 GB en FP16/BF16 para el modelo base de 8 000 millones de parametros, mas una sobrecarga minima del adaptador LoRA (0,4 GB en disco). En cuantizacion de 8 bits, aproximadamente 8-9 GB; en 4 bits, aproximadamente 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para servicio en produccion con contexto largo; RTX 4090 (24 GB) o RTX A6000 (48 GB) para inferencia en FP16 y desarrollo.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en FP16 con contexto moderado, y en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) si se cuantiza el modelo base a 8 o 4 bits.
- Opciones de despliegue: `transformers` + `peft` (ejemplo oficial de la model card), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, y llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El ejemplo de la model card usa `max_new_tokens=512` con decodificacion greedy (`do_sample=False`), pero no publica tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento legal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Legal-L1 | 8B (LoRA sobre Llama 3.1 8B Instruct) | 128 000 tokens | Test: MMLU-Law 60,74; MMLU-Pro-Law 36,24; CaseHOLD 60,24; media 52,41 | Llama 3.1 Community License | Hugging Face (adaptador, 53 descargas) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128 000 tokens | Linea base inicial del paper: 51,27 en test (media de suite) | Llama 3.1 Community License | Hugging Face (pesos completos) |
| Checkpoint de referencia humana del paper | No disponible | No disponible | 48,63 en test (media de suite) | No disponible | No disponible |
| Zevo-Legal-L1 en su iteracion 3 frente a otras iteraciones del run | 8B (LoRA) | 128 000 tokens | Solo se publica el checkpoint seleccionado | Llama 3.1 Community License | Run publico en Zevo Console |

No se dispone de datos de otros modelos legales comparables (por ejemplo, adaptadores LoRA legales de la misma familia) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo; al heredar el modelo base y entrenarse solo en ingles, puede reflejar sesgos del corpus juridico anglosajon.
- Riesgo de alucinacion: la model card advierte explicitamente de que las salidas pueden ser incorrectas o sesgadas; no es un sustituto del juicio legal profesional.
- Limitaciones de contexto e idioma: el adaptador se evalua unicamente en ingles y en tareas de opcion multiple; no hay evidencia de generalizacion a otros idiomas ni a preguntas abiertas.
- Restricciones de licencia: uso sujeto a la Llama 3.1 Community License y a los terminos del modelo base; el acceso a `meta-llama/Llama-3.1-8B-Instruct` requiere aceptar las condiciones en Hugging Face. No se redistribuyen los pesos base.
- Caveats para produccion: los resultados describen la suite de evaluacion reportada y no establecen fiabilidad en entradas arbitrarias; la seleccion del checkpoint se hizo por validacion (iteracion 3), no por test; validacion y test no son comparables entre si; el repositorio contiene solo el adaptador, el tokenizer y metadatos, y excluye el estado del optimizador y los logs internos de ejecucion.
- Dependencia de versiones: la carga requiere versiones recientes de `transformers`, `torch`, `accelerate` y `peft`, y el modelo base debe cargarse en la revision exacta `0e9e39f249a16976918f6564b8830bc894c89659`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Zesearch/Zevo-Legal-L1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper: https://arxiv.org/pdf/2612.22933
- Run publico en Zevo Console: https://console.zevoai.dev/runs/95bff91d-5d65-4b04-8e60-fa79bae5c5fc?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Law: https://huggingface.co/collections/Zesearch/zevo-law-6b14a9ed55c6efc2c72165ff
