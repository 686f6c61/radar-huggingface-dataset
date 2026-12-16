# soham897/resume-line-rewriter

## Resumen

`soham897/resume-line-rewriter` es un modelo derivado de `google/gemma-3-270m-it`, ajustado por el usuario soham897 para una tarea muy concreta: reescribir una sola linea de curriculum vitae en una version mas fuerte sin anadir ni eliminar hechos. El modelo se distribuye en formato GGUF (cuantizacion Q8_0, aproximadamente 291 MB en un unico fichero) y esta pensado para ejecutarse en el navegador mediante wllama, en el contexto de un sitio de planificacion de carrera de la Universidad de Connecticut (UConn).

Con 268.098.176 parametros, es un modelo extremadamente pequeno orientado a una unica tarea de transformacion de texto en ingles. El autor reporta que en una revision ciega de 120 lineas de prueba supero a Llama 3.2 1B en 99 casos frente a 11, e invento hechos 5 veces frente a 55 del modelo mayor. Su relevancia practica reside en demostrar que un fine-tuning muy acotado sobre un modelo de 270M puede ser competitivo frente a alternativas de mayor tamano en tareas estrechas, con coste de inferencia minimo y despliegue en cliente.

La informacion disponible es escasa: la model card es breve y no incluye datos sobre el dataset de entrenamiento, hiperparametros, contexto nativo del fine-tuning ni resultados de benchmarks estandar. Todo lo que no aparece en la informacion proporcionada se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3 270M); detalles internos del fine-tuning no disponibles |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (GGUF); el repo pesa 0.6 GB |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma (Gemma Terms of Use + Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (`bullet-270m-q8.gguf` y version dividida `bullet-270m-q8-0000N-of-00005.gguf`) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 de Google, en su variante instruction-tuned de 270 millones de parametros. Sobre esa base, el autor ha realizado un fine-tuning especifico para reescribir lineas de curriculum en ingles, con el prompt en plantilla de chat de Gemma y turno de usuario con el formato `Rewrite this resume line:\n<line>`.

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se detalla la configuracion de entrenamiento (LoRA, full fine-tuning, hiperparametros). La unica innovacion destacable documentada es el propio ajuste de tarea y el empaquetado en GGUF dividido en cinco partes para acelerar la carga en navegador con wllama.

## Capacidades

- Reescritura de una linea de curriculum vitae en ingles, manteniendo los hechos y sin anadir informacion nueva.
- Generacion de texto conversacional en formato de plantilla de chat de Gemma (etiquetas de turno de usuario y asistente).
- Ejecucion en navegador mediante wllama (WebAssembly), orientada a entornos cliente sin servidor.
- Inferencia en CPU y GPU de baja capacidad gracias al tamano reducido y a la cuantizacion Q8_0.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Reescritura de lineas de CV en un sitio web de orientacion profesional: el modelo recibe una linea y devuelve una version mejorada; al estar en GGUF y cargarse con wllama, puede ejecutarse integramente en el navegador del usuario sin enviar datos personales a un servidor.
- Herramienta de mejora de bullets en portales de empleo o plataformas de reclutamiento: el bajo coste de inferencia (270M parametros, Q8_0) permite procesar lotes de lineas en CPU con latencia baja y sin GPU dedicada.
- Asistente integrado en editores de CV offline: al caber en menos de 300 MB, se puede empaquetar en aplicaciones de escritorio o extensiones de navegador que funcionen sin conexion.
- Filtrado previo en pipelines de generacion de contenido profesional: el modelo reescribe y un validador posterior rechaza cualquier reescritura que anada o elimine hechos, tal como hace el sitio del autor.
- Prototipado rapido de tareas de transformacion de texto en entornos educativos: sirve como ejemplo de fine-tuning de un modelo pequeno para una tarea acotada, con coste de entrenamiento e inferencia minimos.
- Evaluacion comparativa de modelos pequenos frente a modelos mayores en tareas estrechas: el autor lo uso para comparar contra Llama 3.2 1B en una revision ciega, lo que lo hace util como referencia en estudios de eficiencia.
- Generacion de variantes de una misma linea para revision humana: el modelo puede producir distintas reformulaciones de un bullet para que el usuario elija, siempre con verificacion posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion reportado por el autor es una revision ciega de 120 lineas de prueba:

| Comparacion | Resultado |
|---|---|
| Preferencia frente a Llama 3.2 1B | 99 lineas a favor del modelo, 11 a favor de Llama 3.2 1B |
| Hechos inventados | 5 en este modelo frente a 55 en Llama 3.2 1B |

Estos datos provienen de la model card del autor y no de un benchmark publico reproducible; deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 300-500 MB en Q8_0 (fichero de unos 291 MB mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, integradas con memoria compartida) y en moviles via WebAssembly.
- Opciones de despliegue: wllama (navegador, WebAssembly), llama.cpp, Ollama y cualquier runtime compatible con GGUF; el autor lo usa con wllama en el sitio de UConn.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo y la cuantizacion Q8_0 se espera inferencia en decenas de milisegundos por linea en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| soham897/resume-line-rewriter | 268M | No disponible | Fine-tuning para reescribir lineas de CV | Gemma | Hugging Face (GGUF) |
| google/gemma-3-270m-it | 270M | No disponible en la informacion | Modelo base instruction-tuned generalista | Gemma | Hugging Face |
| Llama 3.2 1B | 1B | No disponible en la informacion | Modelo generalista multilingue | Llama 3.2 Community License | Hugging Face |

El modelo comparado directamente por el autor es Llama 3.2 1B, que obtuvo peor resultado en la revision ciega de 120 lineas (11 preferencias frente a 99) y genero muchos mas hechos inventados (55 frente a 5). Frente a su modelo base `google/gemma-3-270m-it`, el fine-tuning especializa la salida en la tarea de reescritura de CV, aunque no se han publicado comparativas cuantitativas entre ambos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma 3 270M hereda los sesgos del modelo base, no evaluados aqui.
- Riesgo de alucinacion: el autor reporta 5 casos de hechos inventados en 120 lineas de prueba; la salida debe verificarse siempre y el sitio del autor rechaza reescrituras que anadan o eliminen hechos.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada y el modelo esta entrenado para una unica linea, no para documentos completos.
- Restricciones de licencia: uso sujeto a Gemma Terms of Use y Gemma Prohibited Use Policy; es una version modificada de `google/gemma-3-270m-it`, por lo que se aplican las condiciones de la licencia Gemma para uso comercial y redistribucion.
- Caveats para produccion: el modelo esta especializado en una tarea muy estrecha y no debe usarse como asistente general; no hay benchmarks publicos reproducibles ni evaluacion de robustez ante entradas fuera de dominio; el repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- El prompt debe seguir el formato de plantilla de chat de Gemma con el turno de usuario `Rewrite this resume line:\n<line>`; entradas con otro formato pueden degradar la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/soham897/resume-line-rewriter
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- wllama (runtime en navegador): https://github.com/ngxson/wllama
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
