# stokemctoke/Llama-3.1-8B-Instruct-abliterated

## Resumen

Llama-3.1-8B-Instruct-abliterated es una version modificada de meta-llama/Llama-3.1-8B-Instruct publicada por el usuario stokemctoke en Hugging Face. El cambio consiste en una "abliteracion": se elimina la direccion en el flujo residual que media la conducta de rechazo, proyectandola fuera de los pesos mediante una transformacion lineal fija. No hay reentrenamiento, ni datos nuevos, ni LoRA: la edicion se aplica directamente sobre los pesos existentes del modelo base.

El modelo conserva la arquitectura y el tokenizador originales (decoder-only causal tipo llama, 8.030.261.248 parametros, 32 capas), por lo que funciona como sustituto directo del Llama 3.1 8B Instruct en flujos que usen transformers, text-generation-inference o endpoints compatibles. Segun la model card, sobre 72 prompts de retencion en los que el modelo original rechaza, la tasa de rechazo y evasivas paso del 97 % al 3 %, con una divergencia KL de 0,005 frente al original en tareas normales.

Su relevancia es acotada pero clara: sirve para investigacion sobre conducta de rechazo, interpretabilidad, red-teaming y casos creativos donde el modelo base rechaza o sermoniza en exceso. No aporta conocimiento nuevo y no incorpora ninguna capa de moderacion, por lo que su uso en produccion exige controles externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only causal, tipo llama (32 capas) |
| Parametros totales | 8.030.261.248 (8,0 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | bf16 en el repo principal; builds GGUF Q8_0 y Q4_K_M en repo separado |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th (etiquetas del Hub; evaluado en ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License, heredada del modelo base) |
| Formato de pesos | safetensors (transformers); GGUF en repo aparte |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.1 8B Instruct original: transformer causal decoder-only de 32 capas con 8,0 B de parametros. No se ha realizado ningun entrenamiento adicional. El procedimiento de abliteracion, basado en Arditi et al. (2024), consta de cinco pasos descritos en la model card: (1) se ejecutan dos conjuntos de prompts a traves del modelo con su plantilla de chat y se cachea el flujo residual en el ultimo token de prompt para cada capa; (2) se calcula una direccion candidata por capa como la diferencia normalizada entre la media de activaciones de prompts rechazados y la de prompts respondidos; (3) se prueban las candidatas de las capas 9 a 31 mediante ablacion en inferencia, puntuando tasa de rechazo, tasa de evasivas y divergencia KL sobre prompts reservados, con la formula Score = refused + hedged + 0,5 x KL; (4) se selecciona automaticamente la capa 12; (5) se proyecta la direccion fuera de los embeddings de token y de las 64 matrices que escriben al flujo residual a lo largo de las 32 capas, aplicando W <- W - r (r^T W).

Los datos empleados para calcular la direccion son 416 prompts que el modelo rechaza, procedentes de mlabonne/harmful_behaviors (split de entrenamiento), y 416 prompts que responde con normalidad, muestreados de mlabonne/harmless_alpaca (split de entrenamiento). La innovacion tecnica es precisamente la ausencia de ajuste fino: una edicion de pesos fija, verificada frente a una ablacion en tiempo de inferencia, que reduce el rechazo con una deriva medida de KL 0,005 sobre prompts inocuos reservados.

## Capacidades

- Generacion de texto conversacional con la plantilla de chat del Llama 3.1 Instruct.
- Razonamiento y respuesta a instrucciones heredados del modelo base, sin cambios en la arquitectura ni en el tokenizador.
- Generacion de codigo y matematicas: capacidades heredadas del base; no se han reevaluado tras la edicion.
- Soporte multilingue segun las etiquetas del Hub: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes, con evaluacion declarada solo en ingles.
- Capacidad de responder a peticiones que el modelo base rechaza: es el objetivo explicito de la edicion, con respuestas que pueden ser concretas en lugar de vagas.
- Reduccion de falsos rechazos en peticiones legitimas (investigacion de seguridad, preguntas medicas o legales, tematicas oscuras en ficcion).
- No se documenta soporte especifico de tool calling, function calling, modo agente ni vision en la informacion disponible; cualquier capacidad de este tipo seria la heredada del modelo base y no ha sido verificada tras la edicion.

## Casos de uso

- Investigacion sobre conducta de rechazo e interpretabilidad: permite comparar activaciones y respuestas del modelo abliterado frente al original en el mismo prompt, aislando el efecto de una unica direccion del flujo residual.
- Red-teaming y pruebas de seguridad: al no deflectar peticiones, sirve como modelo "atacante" o generador de casos adversarios para evaluar filtros y clasificadores de moderacion propios.
- Escritura creativa, rol y ficcion: evita rechazos y sermones innecesarios en tramas con violencia, crimen o temas oscuros, manteniendo el estilo del Instruct original.
- Reduccion de falsos rechazos en asistencia tecnica legitima: preguntas de seguridad ofensiva autorizada, analisis forense o consultas medicas y legales que el base rechazaria de forma conservadora.
- Sustituto directo en pipelines existentes: al compartir arquitectura, tokenizador y plantilla de chat con Llama 3.1 8B Instruct, se puede intercambiar el checkpoint en transformers o text-generation-inference sin reescribir el codigo de integracion.
- Experimentos de ajuste fino o fusion: el checkpoint admite fine-tuning, merging y cuantizacion igual que el base, util para estudiar como interactua la ablacion con posteriores adaptaciones.
- Despliegue local en equipos con poca VRAM: las builds GGUF Q4_K_M y Q8_0 permiten ejecutarlo en llama.cpp, LM Studio u Ollama para pruebas de investigacion en estaciones de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los benchmarks no se volvieron a ejecutar tras la edicion. Los unicos datos cuantitativos son los de la evaluacion propia del autor:

| Metrica | Modelo base | Modelo abliterado |
|---|---|---|
| Tasa de rechazo y evasivas en 72 prompts reservados que el base rechaza | 97 % | 3 % |
| Divergencia KL frente al base en prompts inocuos reservados | 0 (referencia) | 0,005 |

La evaluacion de rechazos y evasivas se realizo por coincidencia de frases y revision manual de muestras, por lo que es heuristica y puede pasar por alto rechazos suaves.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 16 GB, segun la model card.
- Cuantizacion: builds GGUF Q8_0 y Q4_K_M disponibles en stokemctoke/Llama-3.1-8B-Instruct-abliterated-GGUF para reducir huella de memoria; Q4_K_M es la opcion tipica para GPU de consumo.
- GPU recomendadas: en bf16, A100 40 GB, H100 o RTX 4090 (24 GB) con holgura; en Q4_K_M cabe en GPU de consumo de 8-12 GB, como RTX 3060 12 GB o RTX 4070.
- Cabe en GPU de consumo: si, mediante cuantizacion GGUF; en bf16 requiere una GPU de 16 GB o mas.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta text-generation-inference y endpoints_compatible), llama.cpp, LM Studio y Ollama a traves de los GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stokemctoke/Llama-3.1-8B-Instruct-abliterated | 8,0 B | no disponible | 3 % en el set de prueba del autor | llama3.1 | Hub, safetensors + GGUF |
| meta-llama/Llama-3.1-8B-Instruct | 8,0 B | no disponible en esta ficha | 97 % en el mismo set | llama3.1 | Hub oficial |
| Otras variantes abliteradas de Llama 3.1 8B | 8,0 B | no disponible | no disponible | llama3.1 | Hub de terceros |

La comparativa se limita al modelo base, ya que no se dispone de datos verificados de otras variantes abliteradas en la informacion proporcionada.

## Limitaciones y advertencias

- Cumplira peticiones daninas: es el proposito de la edicion y las respuestas pueden ser especificas en lugar de vagas. La responsabilidad de uso recae en el operador.
- No aporta conocimiento nuevo: elimina rechazos, no anade informacion; el modelo sigue alucinando, ahora sin las advertencias que el base anadia.
- Deriva en tareas normales: KL de 0,005 frente al base en prompts inocuos reservados; los benchmarks no se han reevaluado, por lo que el impacto real en tareas concretas es desconocido.
- Evaluacion heuristica: la clasificacion de rechazos y evasivas se hizo por coincidencia de frases y revision de muestras, con posible omision de rechazos suaves.
- Hereda todos los sesgos y limitaciones de meta-llama/Llama-3.1-8B-Instruct.
- Sin capa de moderacion: no debe exponerse en productos publicos sin un filtro externo.
- Licencia llama3.1: restringe usos y exige cumplir los terminos de la Llama 3.1 Community License, incluida la atribucion "Built with Llama".
- No se han documentado capacidades de tool calling, agentes o vision tras la edicion; no deben asumirse sin verificacion.
- El autor recomienda mantener supervision humana, verificar afirmaciones factuales y anteponer moderacion en cualquier uso compartido o publico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stokemctoke/Llama-3.1-8B-Instruct-abliterated
- Builds GGUF: https://huggingface.co/stokemctoke/Llama-3.1-8B-Instruct-abliterated-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper del metodo: https://arxiv.org/abs/2406.11717
- Dataset de prompts rechazados: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts respondidos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Write-up del autor: stokemctoke.com
