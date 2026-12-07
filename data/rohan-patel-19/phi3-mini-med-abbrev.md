# rohan-patel-19/phi3-mini-med-abbrev

## Resumen

phi3-mini-med-abbrev es un adaptador LoRA de rango 16 entrenado por el usuario rohan-patel-19 sobre el modelo base microsoft/Phi-3-mini-4k-instruct. Su proposito es concreto y acotado: expandir abreviaturas y jerga clinica (shorthand medico) a definiciones en ingles sencillo. No es un modelo completo, sino un conjunto de pesos PEFT que debe cargarse junto al modelo base para funcionar.

El modelo base Phi-3-mini-4k-instruct es un transformer denso de 3.800 millones de parametros desarrollado por Microsoft, con una ventana de contexto de 4.096 tokens y ajuste por instrucciones. El adaptador hereda esa arquitectura y ese contexto, y anade una especializacion en terminologia medica abreviada mediante ajuste fino supervisado.

La relevancia de esta ficha es limitada pero clara: se trata de un artefacto muy reciente (publicado en diciembre de 2026), con cero descargas y un unico like, sin documentacion sobre el dataset de entrenamiento ni evaluaciones publicas. Resulta util como ejemplo de adaptacion ligera de un modelo pequeno a una tarea de dominio, pero no debe considerarse un modelo listo para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-3-mini) con adaptador LoRA de rango 16 |
| Parametros totales | 3.800 millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador PEFT se publica en precision de entrenamiento; el modelo base admite cuantizacion a 8 y 4 bits mediante herramientas externas) |
| Idiomas soportados | No disponible; el modelo base esta orientado principalmente al ingles |
| Licencia | MIT |
| Formato de pesos | Adaptador PEFT (libreria peft); el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Phi-3-mini-4k-instruct, un transformer decoder-only denso con 3.800 millones de parametros, 32 cabezas de atencion, 32 capas y una dimension oculta de 3.072, entrenado originalmente por Microsoft con una combinacion de datos web filtrados y datos sinteticos orientados a razonamiento. El adaptador es un LoRA de rango 16, lo que implica que solo se entrenan matrices de baja dimensionalidad inyectadas en las capas del modelo base, manteniendo congelados los pesos originales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset clinico utilizado, ni si hubo etapas de RLHF o DPO. El unico dato de entrenamiento publicado es la perdida de evaluacion (eval loss) de 0,67, que sugiere un ajuste razonable sobre el conjunto de validacion del autor, aunque sin detalle sobre el tamano o la naturaleza de dicho conjunto. No se documentan innovaciones tecnicas adicionales mas alla del ajuste fino supervisado con LoRA.

## Capacidades

- Expansion de abreviaturas y jerga clinica a definiciones en ingles sencillo, que es la tarea objetivo del adaptador.
- Generacion de texto general y razonamiento basico heredados del modelo base Phi-3-mini-4k-instruct.
- Seguimiento de instrucciones en formato conversacional, gracias al ajuste por instrucciones del modelo base.
- Soporte de tool calling y function calling limitado, heredado del modelo base, no validado especificamente tras el ajuste.
- Capacidades multilingues limitadas y no documentadas para este adaptador; el modelo base esta centrado en ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Normalizacion de notas clinicas: el adaptador puede recibir fragmentos de historia clinica con abreviaturas (por ejemplo, siglas de exploracion o diagnostico) y devolver la forma expandida en texto legible, lo que facilita la revision por personal no especializado.
- Preprocesamiento para sistemas de codificacion medica: expandir abreviaturas antes de enviar el texto a un codificador CIE-10 o SNOMED reduce errores de mapeo derivados de siglas ambiguas.
- Formacion de personal sanitario: generar explicaciones en lenguaje llano de terminos abreviados presentes en informes, util para material docente o glosarios internos.
- Limpieza de corpus de investigacion: transformar registros clinicos abreviados en texto expandido para facilitar busquedas y analisis de texto posteriores.
- Asistencia a la documentacion: integrado en un editor de informes, puede sugerir la expansion de una abreviatura mientras el profesional escribe, reduciendo ambiguedades en el registro.
- Prototipado de asistentes clinicos: al ser un adaptador ligero sobre un modelo de 3.800 millones de parametros, permite experimentar en una sola GPU consumer antes de escalar a un modelo mayor o a un ajuste mas profundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perdida de evaluacion de 0,67 reportada por el autor, sin comparacion con otros modelos ni detalle del conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en FP16 requiere aproximadamente 7,6 GB; en cuantizacion de 8 bits, unos 4 GB; en 4 bits, unos 2,5 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: A100 o H100 para despliegues de produccion con alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en FP16, y en tarjetas de 4-6 GB con cuantizacion a 4 bits.
- Opciones de despliegue: vLLM y TGI para servidores; llama.cpp y Ollama para entornos locales (requieren fusionar el adaptador con el modelo base o cargarlo como LoRA compatible); transformers con peft para integracion directa.
- Latencia y throughput estimados: no disponibles para este adaptador; en el modelo base, un despliegue en A100 suele alcanzar decenas de tokens por segundo por peticion, pero no se aportan mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phi3-mini-med-abbrev | 3.800 M (base) + LoRA r16 | 4.096 | Expansion de abreviaturas clinicas | MIT | Hugging Face, 0 descargas |
| microsoft/Phi-3-mini-4k-instruct | 3.800 M | 4.096 | Instrucciones generales | MIT | Hugging Face, ampliamente usado |
| Modelos medicos de dominio publico de tamano similar | No disponible | No disponible | Terminologia clinica | Variable | No disponible |

No se dispone de informacion sobre alternativas especificas de expansion de abreviaturas clinicas con las que comparar directamente este adaptador.

## Limitaciones y advertencias

- El adaptador no ha sido validado con benchmarks publicos ni con conjuntos de evaluacion clinicos independientes; la unica metrica es la perdida de evaluacion del autor.
- Riesgo de alucinacion: al tratarse de un modelo pequeno ajustado sobre un dominio especializado, puede generar expansiones plausibles pero incorrectas de abreviaturas poco frecuentes o ambiguas.
- Sesgos conocidos: no documentados; el modelo base puede arrastrar sesgos de sus datos de entrenamiento originales, y el ajuste clinico podria amplificarlos en terminologia medica.
- Limitaciones de idioma: no se documenta soporte multilingue; se espera un rendimiento optimo solo en ingles.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad clinica del adaptador.
- Caveat para produccion: no debe usarse como unico sistema en entornos clinicos reales sin supervision humana y validacion por expertos; la ausencia de documentacion sobre el dataset de entrenamiento impide auditar su comportamiento.
- El adaptador requiere cargar el modelo base completo, por lo que no reduce los requisitos de memoria respecto a Phi-3-mini.

## Enlaces

- Hugging Face: https://huggingface.co/rohan-patel-19/phi3-mini-med-abbrev
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Libreria PEFT: https://github.com/huggingface/peft
