# Ronin48LLC/Lamarck-Qwen3.8-27B

## Resumen

Lamarck-Qwen3.8-27B es un adaptador LoRA publicado por Ronin48LLC sobre el modelo base Qwen/Qwen3.8-27B. Se ha generado mediante preentrenamiento continuado con QLoRA (base cuantizada en 4 bits NF4 y computo en bf16), con rango 16, alpha 32 y aproximadamente 117 millones de parametros entrenables, lo que representa un 0,77 % del modelo base. Los pesos originales de Qwen3.8-27B permanecen intactos: el adaptador se carga encima y cualquiera que combine base y adaptador hereda el ajuste.

El objetivo declarado es especializar el comportamiento del modelo base en dominios tecnicos (las evaluaciones usan sondas tipo MMLU HardSec y SecQA v2, orientadas a seguridad y conocimiento tecnico) reduciendo la perplejidad en conjuntos de texto mantenidos fuera del entrenamiento, sin degradar de forma apreciable las capacidades generales. Es un artefacto de investigacion, no un modelo listo para produccion, y su utilidad principal es demostrar el flujo base congelada mas adaptador pequeno con metrica de control.

La relevancia actual esta en el patron de distribucion: un repositorio de 0,7 GB que modifica a un modelo de 27B sin redistribuir los pesos base, compatible con PEFT y con versiones tanto en safetensors como en GGUF. La model card esta redactada en ingles y chino, y las etiquetas de idioma declaradas son en y zh.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.8-27B; el base es Qwen3_5ForConditionalGeneration |
| Parametros totales | No disponible para el adaptador; ~117M parametros entrenables (0,77 % del base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; artefactos en safetensors y GGUF |
| Idiomas soportados | en, zh (segun etiquetas del repositorio) |
| Licencia | No disponible |
| Formato de pesos | safetensors, GGUF (adaptador LoRA; requiere cargar el modelo base) |

## Arquitectura y entrenamiento

El adaptador se ha obtenido por preentrenamiento continuado con QLoRA: el modelo base Qwen3.8-27B se congela y se cuantiza a 4 bits en formato NF4, mientras el adaptador se entrena en bf16 con rango 16 y alpha 32. El conjunto de parametros entrenables asciende a unos 117 millones, aproximadamente el 0,77 % del total del modelo base. No se modifica ningun peso del modelo original, de modo que la inferencia requiere cargar Qwen/Qwen3.8-27B y aplicar el adaptador con PeftModel.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La informacion disponible indica un enfasis en contenido tecnico y de seguridad, a juzgar por las sondas de evaluacion empleadas (MMLU HardSec, SecQA v2, CyberMetric), con un conjunto de control matematico (GSM8K) usado para detectar deriva. El autor justifica el nombre por la herencia lamarckiana: el modelo base actua como linea germinal congelada y el adaptador como caracter adquirido que se transmite a quien lo carga. Se requiere una version reciente de `transformers`, ya que el base usa la clase `Qwen3_5ForConditionalGeneration`.

## Capacidades

- Generacion de texto en ingles y chino, heredada del modelo base Qwen3.8-27B.
- Razonamiento y conocimiento tecnico y de seguridad, con mejoras medidas en sondas MMLU HardSec y SecQA v2.
- Razonamiento matematico basico, con resultados en GSM8K ligeramente superiores al base.
- Reduccion de perplejidad en textos tecnicos mantenidos fuera: entre un 8 % y un 10,9 % en los conjuntos de texto 1 y 2.
- Compatibilidad con el ecosistema PEFT: el adaptador se aplica y se retira sin tocar los pesos base.
- Distribucion en GGUF, lo que permite despliegue en entornos con llama.cpp u Ollama una vez combinado con el base cuantizado.
- Capacidades de tool calling, agentes o vision: no disponibles en la informacion proporcionada. No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Ajuste ligero sobre un modelo ya desplegado: equipos que ya sirven Qwen3.8-27B en produccion pueden superponer este adaptador de 0,7 GB para mejorar el ajuste a dominio tecnico sin volver a descargar ni reentrenar el modelo completo, y retirarlo en caliente si el resultado no convence.
- Investigacion sobre preentrenamiento continuado: el caso mas directo. El par de metricas (perplejidad en texto mantenido frente a control matematico) sirve como plantilla metodologica para estudiar como un adaptador de bajo rango modifica la distribucion del base sin colapsar capacidades generales.
- Evaluacion de deriva de capacidades: el autor incluye comprobaciones fuera de distribucion (CyberMetric, MMLU HardSec, SecQA v2) con control matematico; un investigador puede reutilizar estas sondas para medir el coste cruzado de cualquier ajuste de dominio en modelos Qwen.
- Tareas de contenido tecnico y ciberseguridad documental: el enfasis medido en CyberMetric (-18,8 % de perplejidad) sugiere mejor ajuste a textos de ese dominio, por lo que puede usarse en tareas de resumen o completado de documentacion tecnica en ingles y chino, siempre con verificacion humana.
- Prototipado rapido con pocos requisitos de almacenamiento: el repositorio pesa 0,7 GB frente a las decenas de gigabytes del base, lo que facilita intercambiar adaptadores especializados en un mismo servidor sin duplicar el modelo.
- Generacion de codigo y texto generico: el adaptador no muestra degradacion apreciable en las sondas MCQ (variaciones de +0,005 a +0,020), por lo que puede mantenerse activo en un modelo generalista que atiende consultas mixtas, a expensas de una ligera perdida de ajuste en tareas matematicas (+2,9 % de perplejidad en el control).

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando base y adaptador sobre los mismos elementos. Las dos primeras tablas usan exactitud en preguntas de eleccion multiple (mas alto es mejor) y perplejidad en conjuntos mantenidos (mas bajo es mejor).

| Sonda | Base | Adaptador | Delta |
|---|---:|---:|---:|
| MMLU HardSec (n=200), exactitud | 0,835 | 0,840 | +0,005 |
| GSM8K (n=150), exactitud | 0,920 | 0,940 | +0,020 |
| SecQA v2 (n=100), exactitud | 0,970 | 0,980 | +0,010 |
| Perplejidad texto mantenido 1 (n=100) | 5,855 | 5,219 | -10,9 % |
| Perplejidad texto mantenido 2 (n=100) | 5,728 | 5,269 | -8,0 % |
| Perplejidad control matematico (n=100) | 6,228 | 6,412 | +2,9 % |

Comprobacion fuera de distribucion (perplejidad, mas bajo es mejor):

| Benchmark | Base | Adaptador | Delta |
|---|---:|---:|---:|
| CyberMetric (n=200) | 21,801 | 17,693 | -18,8 % |
| MMLU HardSec (n=200) | 8,470 | 7,816 | -7,7 % |
| SecQA v2 (n=100) | 4,784 | 4,385 | -8,3 % |
| Control matematico GSM8K (n=100) | 6,228 | 6,412 | +2,9 % |

El propio autor advierte que se trata de mediciones de investigacion y no de una declaracion de capacidad. No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia: el adaptador no se ejecuta de forma autonoma; hay que cargar Qwen/Qwen3.8-27B completo y superponer los ~117M parametros entrenables. La VRAM depende del base y de su cuantizacion, dato no disponible en la informacion proporcionada.
- El repositorio del adaptador ocupa 0,7 GB en disco, lo que anade un coste marginal frente al modelo base.
- El entrenamiento original uso QLoRA con base en 4 bits NF4 y computo en bf16, por lo que un flujo similar cabria en GPUs con memoria moderada, aunque no se publican cifras de VRAM ni horas de entrenamiento.
- GPUs recomendadas: no disponibles en la informacion proporcionada.
- Opciones de despliegue: PEFT con `transformers` (carga base y adaptador por separado) y, para los artefactos GGUF, llama.cpp u Ollama tras combinar el adaptador con el base cuantizado. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lamarck-Qwen3.8-27B | ~117M entrenables (0,77 % del base) | No disponible | No disponible | safetensors, GGUF (LoRA) | Adaptador sobre Qwen3.8-27B, evaluacion propia frente al base |
| Qwen/Qwen3.8-27B | 27B (nominal) | No disponible | No disponible | safetensors | Modelo base; sin adaptador no incorpora la especializacion |
| Otros adaptadores LoRA sobre Qwen | No disponible | No disponible | No disponible | safetensors | No se dispone de datos de comparacion en la informacion proporcionada |

No se dispone de benchmarks frente a modelos comparables en la informacion proporcionada, por lo que la unica comparacion cuantitativa disponible es la que el autor publica entre el adaptador y su base.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor indica explicitamente que hay que verificar las salidas y que no garantiza la idoneidad para ningun proposito concreto.
- Degradacion medida en el dominio de control: la perplejidad matematica sube un 2,9 % con el adaptador, senal de pequeno coste cruzado.
- Licencia no disponible: no se especifican condiciones de uso comercial; antes de cualquier despliegue en produccion hay que confirmar la licencia tanto del adaptador como la del modelo base Qwen3.8-27B.
- Idiomas limitados a ingles y chino segun las etiquetas; no hay informacion sobre el rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no documentada para el adaptador; depende del base.
- Repositorio con muy poca traccion (156 descargas, 2 likes), sin validacion independiente publicada.
- El recuento de parametros del repositorio figura como no verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Riesgo de alucinacion: no se documentan evaluaciones especificas de fidelidad factual, solo perplejidad y exactitud en MCQ.
- Requiere cargar el modelo base completo; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/Ronin48LLC/Lamarck-Qwen3.8-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio transformers: https://github.com/huggingface/transformers
