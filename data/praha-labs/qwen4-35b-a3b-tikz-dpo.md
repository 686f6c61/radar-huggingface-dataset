# Praha-Labs/Qwen4-35B-A3B-TikZ-DPO

## Resumen

Qwen4-35B-A3B-TikZ-DPO es un ajuste fino del modelo Qwen4-35B-A3B-FP8 (Qwen, arquitectura MoE) orientado a la generacion de codigo TikZ para figuras cientificas en LaTeX. Lo desarrolla Praha-Labs y se distribuye con licencia Apache 2.0. El ajuste se realiza mediante DPO con adaptadores LoRA de rango 32 sobre rollouts del propio modelo, con el objetivo de reducir errores de compilacion y solapamientos graficos en las figuras generadas.

El modelo parte de los pesos en FP8 del modelo base y conserva su tokenizador y su codificador de chat. El repositorio ocupa 60,2 GB y contiene 56.823.261.843 parametros totales en safetensors, coherentes con una arquitectura MoE de 35B activos. La model card declara una tasa de solapamiento de figuras del 29,7%, la mas baja de la familia de modelos del autor, y una puntuacion de 0,764 en la media de tres jueces VLM.

Su relevancia es de nicho: no compite como modelo generalista, sino como generador especializado de diagramas TikZ verificables por compilacion. La propia model card advierte de que el modelo denso de 9B del mismo autor obtiene una puntuacion superior (0,810), por lo que este ajuste debe evaluarse como una pieza concreta dentro de un pipeline de generacion de figuras, no como sustituto de un modelo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), derivada de Qwen4-35B-A3B, con pesos en FP8 |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 35B (segun la nomenclatura A3B del modelo base; no se detalla el reparto exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos base en FP8; adaptadores LoRA en el ajuste DPO; no se detallan otras cuantizaciones publicadas |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B en su variante FP8, con el tokenizador y el codificador de chat originales (`encoding_qwen4.py`). Sobre esa base se aplica un ajuste DPO con LoRA de rango 32, tasa de aprendizaje 3e-5, beta 0,1 y ancla SFT con `rpo_alpha` 0,5. Los pares de preferencia se construyen a partir de rollouts del propio modelo sobre prompts de estilo DaTikZ, con tres categorias: pares de compilacion (rechazado = rollout que no compila), pares de solapamiento (rechazado = rollout compilado con solapamientos detectados en el PDF) y pares de calidad (rechazado = el rollout peor puntuado, con recompensa menor o igual a 0,7). Los pares de solapamiento y calidad aplican una guarda de longitud (elegido menor o igual a 1,25 veces el rechazado) para evitar que el DPO aprenda a generar codigo mas largo.

La evaluacion se apoya en un pipeline determinista: cada respuesta se compila con pdflatex, se somete a una puerta anti-trampas (las respuestas que no pasan puntuan 0) y se puntua con tres jueces VLM de familias distintas. El conjunto de evaluacion consta de 150 prompts retenidos (100 de estilo DaTikZ y 50 de lenguaje natural general) por 3 semillas, con temperatura 0,7, top_p 0,8 y top_k 20. Dos de los jueces (Qwen3.8-27B e Inkling-2-Mini) nunca se usaron para entrenamiento, filtrado ni recompensas.

## Capacidades

- Generacion de codigo TikZ a partir de descripciones textuales de figuras cientificas.
- Produccion de codigo LaTeX compilable con pdflatex, con una tasa de compilacion del 87,8% en el benchmark del autor.
- Reduccion de solapamientos graficos: 29,7% de figuras con solapamiento detectado, frente al 35,3% del campeon MoE de 35B y el 41,1% del generador de datos con bucle de reparacion.
- Eliminacion de bucles en el codigo generado: 0,0% de bucles detectados en el benchmark.
- Generacion de texto general, heredada del modelo base Qwen4, aunque sin evaluacion especifica en la informacion disponible.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de figuras para articulos cientificos: el modelo convierte una descripcion textual de un diagrama (por ejemplo, un grafo de dependencias o un esquema de red) en codigo TikZ compilable, lo que permite integrar figuras reproducibles en el flujo de escritura LaTeX.
- Automatizacion de pipelines editoriales: al compilar el 87,8% de las salidas en el benchmark, puede insertarse en un bucle de generacion y comprobacion con pdflatex que descarte los fallos y solicite reintentos, reduciendo la intervencion manual.
- Generacion de diagramas en documentacion tecnica: para manuales y notas de ingenieria que requieren esquemas vectoriales limpios, el modelo produce codigo TikZ editable y versionable en lugar de imagenes binarias.
- Preprocesado de datasets de figuras: el modelo puede actuar como generador de candidatos en la construccion de corpus de TikZ, con filtrado posterior por compilacion y por el detector de solapamientos.
- Asistencia en entornos de edicion LaTeX: integrado en un editor o en un plugin, puede proponer bloques TikZ a partir de una frase del autor, que este revisa y ajusta antes de compilar.
- Evaluacion comparativa de generadores de codigo grafico: sirve como referencia especializada para medir la calidad de otros modelos en la tarea text-to-TikZ bajo el protocolo de tres jueces descrito en la model card.
- Generacion de esquemas para material docente: permite crear diagramas de asignaturas de matematicas, fisica o informatica en formato vectorial, con control de estilo mediante el propio codigo TikZ.

## Benchmarks y rendimiento

Resultados declarados en la model card. El benchmark consta de 150 prompts retenidos por 3 semillas (450 respuestas por modelo), temperatura 0,7, top_p 0,8 y top_k 20. La columna 3-Family es la media de las recompensas de tres jueces VLM.

| Modelo | Compilado | Puerta superada | Bucles | Solapamiento | Gemma-4-26B | Qwen3.8-27B (retenido) | Inkling-2-Mini (retenido) | 3-Family |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 35B MoE champion (Qwen3.6-35B-A3B GDPO v3) | 93,3% | 91,3% | 0,9% | 35,3% | 0,698 | 0,779 | 0,749 | 0,742 |
| Qwen4-35B-A3B + bucle de reparacion (generador de datos) | 93,8% | 93,1% | 0,7% | 41,1% | 0,757 | 0,807 | 0,794 | 0,786 |
| Qwen4-35B-A3B + LoRA DPO (A4, este modelo) | 87,8% | 87,6% | 0,0% | 29,7% | 0,734 | 0,788 | 0,770 | 0,764 |

La model card indica ademas que el modelo denso de 9B del mismo autor (`Praha-Labs/Qwen3.5-9B-TikZ-Q4mix-GDPO`) obtiene 0,810 en la misma metrica, superior a este ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 56.823.261.843 parametros en FP8, el peso de los parametros ronda los 57 GB, a lo que hay que sumar la cache KV y el overhead del runtime; el repositorio completo ocupa 60,2 GB.
- GPU recomendadas: no disponible. Por tamano de pesos en FP8, la inferencia requiere GPUs de centro de datos con memoria suficiente (A100 de 80 GB, H100, H200 o configuraciones multi-GPU); no se confirma compatibilidad con GPUs de consumo.
- Cabe en GPU de consumo: no disponible; con los datos de tamano disponibles, no es esperable que quepa en una unica GPU de consumo.
- Opciones de despliegue: la model card remite a cargar el modelo como describe la model card del modelo base Qwen4, conservando el tokenizador y el codificador de chat; no se especifican frameworks concretos (vLLM, llama.cpp, Ollama, TGI) ni se publican pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | 3-Family (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TikZ-DPO (este modelo) | 56,8B totales, 35B activos (MoE) | no disponible | 0,764 | Apache 2.0 | Hugging Face, safetensors |
| Qwen3.6-35B-A3B GDPO v3 (campeon MoE de 35B) | 35B activos (MoE) | no disponible | 0,742 | no disponible | no disponible en la informacion |
| Qwen4-35B-A3B con bucle de reparacion (generador de datos) | 56,8B totales, 35B activos (MoE) | no disponible | 0,786 | Apache 2.0 (modelo base) | no disponible como modelo publicado |
| Praha-Labs/Qwen3.5-9B-TikZ-Q4mix-GDPO | 9B densos | no disponible | 0,810 | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo obtiene una puntuacion de 3-Family (0,764) inferior a la de su propio generador de datos con bucle de reparacion (0,786) y a la del modelo denso de 9B del mismo autor (0,810); la model card lo reconoce explicitamente.
- La tasa de compilacion cae al 87,8% frente al 93,8% del generador de datos, aunque mejora en solapamiento (29,7% frente a 41,1%) y elimina los bucles (0,0%).
- El ajuste DPO se realizo sobre rollouts del propio modelo, lo que puede introducir sesgos hacia los estilos y patrones de TikZ presentes en esos rollouts y en los prompts de estilo DaTikZ.
- No se declaran idiomas soportados; el rendimiento fuera del ingles y de la generacion de TikZ no esta caracterizado.
- No se publican datos de sesgos, alucinacion ni robustez frente a prompts adversarios.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B-FP8 puede tener condiciones adicionales que deben verificarse en su propia model card.
- El modelo no ha recibido entrenamiento adicional tras el DPO; la model card indica que el ajuste se detuvo en esa fase.
- El benchmark se limita a 150 prompts y tres jueces VLM; los resultados no deben extrapolarse a otros dominios de figuras sin validacion propia.
- No se proporcionan requisitos de hardware ni guias de despliegue especificas, lo que traslada al usuario la responsabilidad de validar la inferencia en su infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Praha-Labs/Qwen4-35B-A3B-TikZ-DPO
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo denso de 9B del mismo autor: https://huggingface.co/Praha-Labs/Qwen3.5-9B-TikZ-Q4mix-GDPO
