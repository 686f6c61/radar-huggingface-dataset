# twistqj/Supra2.5-Ultra-Base-GGUF

## Resumen

Supra2.5-Ultra-Base-GGUF es un repositorio de cuantizaciones GGUF del modelo SupraLabs/Supra2.5-Ultra-Base, publicado por el usuario twistqj. Se trata de un modelo base preentrenado (no ajustado por instrucciones) de arquitectura tipo Qwen3, con 148.864.256 parametros totales segun los pesos en safetensors del modelo original, lo que lo situa en la categoria de modelos pequenos (aproximadamente 0,15 mil millones de parametros). El repositorio incluye varias cuantizaciones (F16, Q8_0, Q6_K, Q4_K_M, Q4_0, Q3_K y Q2_K) con sus valores de perplejidad medidos sobre el conjunto wikitest-2.

La relevancia de esta ficha radica en que permite ejecutar el modelo en hardware de consumo mediante llama.cpp u otros runners compatibles con GGUF, con un tamano de repositorio de 0,9 GB. El autor modifica la plantilla de chat respecto al repositorio original para que el modelo pueda usarse correctamente en completaciones de texto sin necesidad de proporcionar una plantilla personalizada.

La licencia es Apache 2.0 y el unico idioma declarado es el ingles. Al ser un modelo base, no incorpora alineamiento por instrucciones ni mecanismos de seguridad conversacional, por lo que su uso directo en produccion requiere ajuste fino o tecnicas de prompting especificas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (segun tags del repositorio) |
| Parametros totales | 148.864.256 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q4_K_M, Q4_0, Q3_K, Q2_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Qwen3, segun los tags del repositorio, y es un modelo base preentrenado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. El repositorio es exclusivamente de cuantizaciones: el autor no entrena el modelo, sino que convierte los pesos del modelo original SupraLabs/Supra2.5-Ultra-Base a formato GGUF con distintos niveles de precision.

La innovacion destacable de este repositorio es la modificacion de la plantilla de chat respecto al modelo fuente, de modo que el modelo puede utilizarse para completaciones de texto sin tener que suministrar una plantilla personalizada. Las cuantizaciones incluyen desde F16 (practicamente sin perdida) hasta Q2_K, con un salto notable de perplejidad en esta ultima (69,3156 frente a 17,6212 en F16), lo que indica que las cuantizaciones de 2 bits degradan severamente la calidad.

## Capacidades

- Generacion de texto y completaciones: al ser un modelo base, su funcion principal es la prediccion del siguiente token y la continuacion de texto.
- Razonamiento y conocimiento general: capacidades derivadas del preentrenamiento, sin garantias de alineamiento.
- Codigo y matematicas: no se documentan capacidades especificas ni resultados que las respalden.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; al ser un modelo base, no incorpora entrenamiento para uso agentico.
- Capacidades multilingues: limitadas al ingles segun el campo language del repositorio.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Completacion de texto en local: el modelo puede ejecutarse con llama.cpp u Ollama en equipos de consumo gracias a su tamano reducido (0,9 GB el repositorio completo) y a la plantilla de chat modificada para completaciones sin plantilla personalizada.
- Prototipado de pipelines de generacion: util como modelo de pruebas para validar infraestructura de inferencia GGUF antes de escalar a modelos mayores.
- Experimentacion academica con modelos base: permite estudiar el comportamiento de un modelo preentrenado pequeno y comparar el efecto de distintas cuantizaciones sobre la perplejidad.
- Ajuste fino posterior (fine-tuning): al ser un modelo base con licencia Apache 2.0, puede servir como punto de partida para tareas especificas en ingles.
- Evaluacion de cuantizaciones: el repositorio publica perplejidades por cuantizacion, lo que facilita estudiar el compromiso entre tamano y calidad en despliegues con recursos limitados.
- Generacion de texto en entornos con VRAM muy limitada: las variantes Q4_K_M y Q3_K permiten ejecucion en GPUs de gama baja o incluso en CPU, con la salvedad de la degradacion en Q2_K.

## Benchmarks y rendimiento

El repositorio unicamente publica perplejidad sobre el conjunto wikitest-2 para cada cuantizacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Perplejidad (wikitest-2) | +/- |
|---|---|---|
| F16 | 17,6212 | 0,12789 |
| Q8_0 | 17,6785 | 0,12834 |
| Q6_K | 18,0423 | 0,13163 |
| Q4_K_M | 19,1646 | 0,13968 |
| Q4_0 | 21,6225 | 0,15862 |
| Q3_K | 22,7443 | 0,16950 |
| Q2_K | 69,3156 | 0,53852 |

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 0,9 GB; una cuantizacion individual Q4_K_M de un modelo de 148 millones de parametros ronda los 100-150 MB, y F16 alrededor de 300 MB.
- GPU recomendadas: cualquier GPU moderna con al menos 1-2 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual (RTX 3060, RTX 4060, GTX 1650, etc.) e incluso en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y runners compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en hardware moderno, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Supra2.5-Ultra-Base-GGUF | 148.864.256 | no disponible | Apache 2.0 | GGUF | Modelo base pequeno, solo ingles |
| Qwen3 (variantes pequenas) | no disponible | no disponible | no disponible | safetensors/GGUF | Arquitectura de referencia segun tags |
| Modelos base de ~150M parametros | ~150M | no disponible | variable | variable | Categoria comparable por tamano |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo base, no esta alineado por instrucciones ni incorpora mecanismos de rechazo o seguridad conversacional; puede generar contenido inapropiado.
- Riesgo elevado de alucinacion y de continuaciones incoherentes sin prompting cuidadoso.
- Solo soporta ingles segun la informacion del repositorio.
- La cuantizacion Q2_K presenta una perplejidad muy superior (69,3156) al resto, lo que indica una degradacion severa de calidad; no se recomienda para uso real.
- No hay informacion sobre la longitud de contexto soportada, lo que limita la planificacion de despliegues con entradas largas.
- La licencia Apache 2.0 permite uso comercial, pero el autor del repositorio no ofrece garantias sobre el modelo original ni sobre las cuantizaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/twistqj/Supra2.5-Ultra-Base-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra2.5-Ultra-Base
