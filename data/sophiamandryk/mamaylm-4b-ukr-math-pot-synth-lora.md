# sophiamandryk/mamaylm-4b-ukr-math-pot-synth-lora

## Resumen

mamaylm-4b-ukr-math-pot-synth es un adaptador LoRA (QLoRA de 4 bits) entrenado sobre el modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo derivado de Gemma 3 de 4.000 millones de parametros ajustado para ucraniano. El adaptador esta especializado en resolver problemas matematicos de enunciado verbal correspondientes al quinto curso del sistema educativo ucraniano mediante la tecnica de program-of-thought: el modelo genera un plan breve y un programa Python que almacena el resultado en la variable `answer`, y ese programa se ejecuta fuera del modelo como herramienta externa.

Lo desarrolla sophiamandryk en el marco del curso de IA de la UCU (Universidad Catolica Ucraniana) de 2026, como cuarta tarea del curso. El interes tecnico reside en la combinacion de destilacion desde un profesor (Qwen3-4B) con filtrado por ejecucion verificada, generacion de datos sinteticos validados por consenso y entrenamiento eficiente con Unsloth en una unica GPU T4, todo sin usar modelos propietarios ni datos de test.

El modelo es relevante como ejemplo reproducible de un pipeline de destilacion con verificacion programatica para un idioma de recursos limitados como el ucraniano, y como caso practico de tool use donde el calculo numerico se delega a un interprete Python en lugar de confiar en la aritmetica interna del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre proyecciones de atencion y MLP del modelo de lenguaje; torre de vision congelada |
| Parametros totales | 4.000 millones (modelo base); adaptador LoRA r=16, alpha=16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud maxima de entrenamiento: 1536 tokens) |
| Tipos de cuantizacion | base entrenado en 4 bits (QLoRA); no se documentan otras cuantizaciones del adaptador |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador LoRA compatible con transformers) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only de la familia Gemma 3 con 4.000 millones de parametros, ajustado previamente para instrucciones en ucraniano. El entrenamiento usa Unsloth con el modelo base cuantizado a 4 bits, LoRA de rango 16 y alpha 16, sin dropout, sobre todas las proyecciones de atencion y MLP del modelo de lenguaje; la torre de vision permanece congelada. Se realizaron 2 epocas con tasa de aprendizaje 0,0002, scheduler coseno, warmup del 5 %, batch efectivo de 16, longitud maxima de 1536 tokens y calculo de la perdida solo sobre los tokens del asistente. Todo el ajuste se ejecuto en una unica NVIDIA T4 en Kaggle.

Los datos de entrenamiento suman 7.781 conversaciones con tres procedencias. Las muestras de tipo teacher (2.218) son soluciones generadas por Qwen3-4B con el modo de razonamiento desactivado para 1.144 problemas del `train.csv` de la competicion, con 4 muestras por problema a temperatura 0,7; el codigo Python se ejecuto y solo se conservaron las soluciones cuyo resultado coincidia con la respuesta de referencia (maximo 2 por problema). Las muestras teacher_hint (1) cubren problemas sin ninguna muestra correcta, mostrando al profesor la respuesta correcta para que escribiera codigo que la calculara, rechazando respuestas codificadas de forma fija. Las muestras sinteticas (5.562) son problemas nuevos redactados por Qwen3-4B a partir de ejemplos de entrenamiento, conservados solo si al menos 3 de 4 programas del profesor coincidian y una cadena de pensamiento independiente del mismo modelo concordaba; se eliminaron los enunciados identicos a cualquier enunciado de validacion o test. No se emplearon modelos propietarios ni datos de test en la creacion o etiquetado.

## Capacidades

- Generacion de texto en ucraniano orientada a la resolucion de problemas matematicos de enunciado verbal de nivel de quinto curso.
- Razonamiento estructurado en dos fases: plan breve seguido de programa Python que almacena el resultado en la variable `answer`.
- Program-of-thought: el calculo aritmetico se delega a un interprete Python externo, lo que evita errores de aritmetica del propio modelo.
- Tool use implicito: el modelo produce codigo ejecutable que el entorno externo debe ejecutar para obtener la respuesta final.
- Capacidades multilingues limitadas al ucraniano para esta especializacion; el modelo base conserva las capacidades del Gemma 3 original, aunque el adaptador no las refuerza.
- No se documentan capacidades de vision operativas en el adaptador (torre de vision congelada y sin entrenamiento sobre imagenes), ni modo de razonamiento explicito, audio o agentes multi-paso generales.

## Casos de uso

- Correccion automatica de deberes de matematicas en ucraniano: el modelo recibe el enunciado y devuelve plan y programa; el sistema ejecuta el codigo en un sandbox y compara el valor de `answer` con la solucion del profesor, lo que permite verificar la respuesta de forma determinista.
- Generacion de ejercicios con solucion verificable: a partir de un problema semilla se pueden producir variantes con nuevos numeros y contexto, y validar cada una ejecutando el programa generado antes de incorporarla a un banco de ejercicios.
- Tutoria educativa con explicacion del procedimiento: el plan intermedio sirve como explicacion paso a paso para el alumno, mientras que el codigo asociado actua como comprobacion objetiva del resultado.
- Evaluacion de modelos en ucraniano: el adaptador sirve como linea base especializada para medir la calidad de modelos generales en problemas matematicos de enunciado verbal en un idioma de recursos limitados.
- Pipeline de destilacion reproducible: el repositorio y el codigo asociado documentan el flujo completo (generacion del profesor, filtrado por ejecucion, sintesis validada por consenso, QLoRA con Unsloth), reutilizable para otros dominios o idiomas.
- Integracion en asistentes de resolucion de problemas con ejecucion de codigo: el modelo encaja en arquitecturas de tipo code interpreter donde el LLM propone el programa y un runtime aislado lo ejecuta y devuelve el resultado.
- Prototipado en hardware modesto: al ser un adaptador LoRA sobre una base de 4.000 millones de parametros cuantizada a 4 bits, permite experimentar en una unica GPU de gama consumer o en una T4 de cloud.

## Benchmarks y rendimiento

La model card incluye una tabla de exactitud de validacion sobre las 382 filas del `train.csv` estratificadas por habilidad, pero los tres valores estan marcados como pendientes (TODO): base MamayLM con el mejor prompting, este modelo con decodificacion greedy y este modelo con self-consistency. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,2 GB; el modelo base de 4.000 millones de parametros en 4 bits requiere aproximadamente 2,5-3 GB de VRAM, y en fp16 en torno a 8 GB.
- GPU recomendadas: NVIDIA T4 (la usada en entrenamiento), RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en fp16 y desde aproximadamente 4 GB en cuantizacion de 4 bits.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador LoRA; llama.cpp u Ollama si se fusiona el adaptador con la base y se convierte a GGUF; vLLM o TGI para servir la base fusionada en produccion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mamaylm-4b-ukr-math-pot-synth | 4.000 M (base) + LoRA r=16 | no disponible (entrenamiento a 1536) | Matematicas de enunciado verbal en ucraniano, program-of-thought | gemma | Hugging Face, 0 descargas |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4.000 M | no disponible | Instrucciones generales en ucraniano | gemma | Hugging Face |
| Qwen3-4B | 4.000 M | no disponible | Instrucciones generales y razonamiento, multilingue | no disponible en la informacion | Hugging Face |

La comparacion con alternativas especializadas en matematicas para ucraniano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo problemas de matematicas de enunciado verbal de quinto curso en ucraniano; el rendimiento fuera de ese ambito no esta documentado.
- Dependencia de ejecucion externa: la respuesta final solo es valida si un interprete Python ejecuta el codigo generado; sin ese paso el modelo no produce la solucion numerica de forma fiable.
- Riesgo de codigo incorrecto o inseguro: el programa generado debe ejecutarse en un sandbox con limites de recursos, ya que no se garantiza su correccion ni su seguridad.
- Riesgo de alucinacion en el plan y en el codigo: aunque el filtrado por ejecucion reduce errores en entrenamiento, en inferencia pueden aparecer programas que no calculan lo pedido.
- Sesgos y cobertura: los datos sinteticos provienen de un unico profesor (Qwen3-4B) y de un conjunto de problemas de competicion, lo que puede limitar la diversidad de estilos y tipos de enunciado.
- Limitacion idiomatica: el adaptador esta entrenado solo en ucraniano; no se documenta comportamiento en otros idiomas.
- Restricciones de licencia: hereda la licencia Gemma, con las condiciones de uso de Google para modelos derivados; debe revisarse antes de un uso comercial.
- Estado del proyecto: repositorio con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026, con la tabla de resultados de validacion sin completar; no debe considerarse un modelo validado para produccion.
- Longitud de contexto: el entrenamiento se limita a 1536 tokens, lo que restringe enunciados y planes largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sophiamandryk/mamaylm-4b-ukr-math-pot-synth
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Codigo del proyecto: https://github.com/Sophiamandryk/hw4-ukr-math
