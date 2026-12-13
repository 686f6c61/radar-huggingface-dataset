# Thox-ai/ThoxScene-4B-Q5

## Resumen

ThoxScene-4B-Q5 es un ajuste fino (fine-tune) del modelo Qwen3.5-4B de Alibaba, desarrollado por Thox-ai, orientado a la generacion de codigo Three.js y escenas 3D autocontenidas en HTML. El modelo parte de una cadena de derivacion que incluye ccore/Qwen3.5-4B-3D-Coder y el Qwen/Qwen3.5-4B original, y se distribuye en cuantizaciones GGUF Q5_K_M y Q8_0, ademas de pesos safetensors en FP16. Con 4.205.751.296 parametros, esta pensado para ejecutarse en dispositivos de borde de la propia familia THOX (ThoxMini y ThoxClip, basados en Allwinner A733 con 12 GB de RAM).

El problema que aborda es la generacion de escenas 3D completas y validas a partir de una descripcion en lenguaje natural, un caso de uso donde los modelos generalistas suelen producir codigo Three.js sintacticamente invalido o incompleto. El ajuste fino busca que el modelo devuelva un unico documento HTML autocontenido con la escena renderizable, sin preambulos de razonamiento. La ventana de contexto declarada para los builds publicados es de 32.768 tokens.

Es relevante ahora porque combina un tamano pequeno (4B) con cuantizaciones de 3,07 GB y 4,48 GB que caben en hardware de consumo y en placas ARM de bajo coste, y porque publica una evaluacion estandarizada propia (GSM8K, MATH, ARC-Challenge y function calling) con conjuntos y semillas fijos, lo que facilita la comparacion con su modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun builds para dispositivos THOX) |
| Tipos de cuantizacion | Q5_K_M, Q8_0, FP16 (safetensors) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo es un transformer denso heredado de la familia Qwen3.5, con 4.205.751.296 parametros. Sobre esa base se aplico un ajuste fino con LoRA de rango 64 (identificado como `v2-lora-r64` en la model card), partiendo de ccore/Qwen3.5-4B-3D-Coder y del Qwen/Qwen3.5-4B original. El objetivo del entrenamiento es la generacion de escenas Three.js autocontenidas en un unico documento HTML, con una convencion de respuesta directa sin preambulo de razonamiento.

La model card indica que el modelo debe servirse con el modo de razonamiento desactivado ("thinking off"), ya que ese es el contrato con el que fue entrenado: si se deja activado, el preambulo de razonamiento del modelo base desplaza la salida directa de escena que el fine-tune aprendio a producir. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La evaluacion publicada se ejecuto con Ollama 0.40.17, thinking on, semilla por item y un system prompt plano, el 2026-12-03.

## Capacidades

- Generacion de codigo Three.js: produce escenas 3D autocontenidas en HTML a partir de una descripcion en lenguaje natural.
- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.5-4B.
- Razonamiento matematico: evaluado en GSM8K y MATH niveles 1-4.
- Function calling / tool calling nativo: evaluado sobre 146 prompts retenidos, con capacidad de no invocar herramienta cuando ninguna encaja.
- Generacion de codigo en sentido amplio, segun la etiqueta `code-generation` del repositorio.
- Capacidades conversacionales multi-turno (etiqueta `conversational`).
- Ejecucion en dispositivo (on-device) mediante llama.cpp y Ollama.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Capacidad especial: modo de escena 3D directa, pensado para operar con thinking desactivado.

## Casos de uso

- Generacion de escenas 3D para prototipado web: el modelo recibe una descripcion textual y devuelve un HTML autocontenido con Three.js, adecuado para maquetas rapidas de visualizacion sin escribir el codigo a mano.
- Herramientas de autoria 3D en el navegador: integrado en un editor que envia la descripcion del usuario y renderiza la respuesta del modelo, aprovechando su formato de salida unico y completo.
- Asistentes de codigo especializados en graficos: el modelo puede completar o corregir fragmentos de Three.js en un IDE o plugin, dado su ajuste especifico sobre esa libreria.
- Ejecucion en dispositivos de borde: con builds Q5_K_M de 3,07 GB y un pico de RAM medido de 9.593 MB, encaja en placas Allwinner A733 con 12 GB (ThoxMini, ThoxClip), lo que permite escenas 3D generadas localmente sin conexion.
- Automatizacion de function calling en agentes: con un 91,8% de llamadas nativas y un 94,0% de abstención cuando ninguna herramienta encaja, sirve como capa de enrutamiento de herramientas en pipelines de agentes ligeros.
- Evaluacion y docencia: su conjunto de benchmarks publicado (GSM8K, MATH, ARC-C, tool calls) y su tamano contenido lo hacen util para comparar tecnicas de fine-tuning en entornos con recursos limitados.
- Generacion de demos interactivas para documentacion tecnica: a partir de una frase, producir un fragmento HTML con una escena 3D embebible en paginas de producto o tutoriales.

## Benchmarks y rendimiento

Resultados de la evaluacion estandar THOX (150 items por conjunto, Ollama 0.40.17, thinking on, semilla por item, ejecucion del 2026-12-03):

| Test | Base | ThoxScene-4B-Q5 |
|---|---|---|
| GSM8K accuracy | no medido | 78,7% |
| MATH L1-4 accuracy | no medido | 64,7% |
| ARC-Challenge accuracy | no medido | 92,0% |
| Tool calls: llamada nativa realizada | no medido | 91,8% |
| Tool calls: coincidencia exacta | no medido | 50,7% |
| Sin llamada cuando no encaja herramienta | no medido | 94,0% |
| GSM8K tokens medianos de respuesta | no medido | 798 |
| MATH tokens medianos de respuesta | no medido | 1.186 |
| ARC tokens medianos de respuesta | no medido | 396 |

Evaluacion de render retenida (mismos pesos que ThoxScene-4B): validez de render 70,8% frente a 20,8% del base upstream; validez sintactica 91,7%; truncamiento 4,2%; clase THOX 5/6.

La model card advierte que los conjuntos son pequenos (±4 puntos a 150 items, ±7 a 50) y medidos en un solo PC, por lo que diferencias cercanas deben tratarse como empates. No hay columna de base porque no se encontro tag publico en Ollama ni GGUF del modelo base.

## Requisitos de hardware

- VRAM/RAM para inferencia: Q5_K_M ocupa 3,07 GB en disco y un pico de RAM medido de 9.593 MB con contexto de 32.768; Q8_0 ocupa 4,48 GB; FP16 safetensors ocupa 9,08 GB.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU con al menos 6-10 GB de VRAM puede alojar los builds cuantizados.
- Cabe en GPU de consumo: si, con los builds Q5_K_M y Q8_0 en tarjetas de gama media con suficiente VRAM; el build FP16 requiere alrededor de 10 GB o mas.
- Dispositivos de borde validados: ThoxMini y ThoxClip (Allwinner A733, 12 GB de RAM), con Ollama.
- Opciones de despliegue: Ollama (`Thox-ai/thoxscene-4b:q5_k_m`), llama.cpp (build reciente con soporte Qwen3.5), LM Studio (desactivar MTP para esta familia) y safetensors FP16 para stacks propios.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxScene-4B-Q5 | 4,21B | 32.768 | apache-2.0 | GGUF, safetensors, Ollama | Fine-tune para escenas Three.js; benchmarks THOX publicados |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | no disponible | safetensors | Base upstream; sin benchmarks THOX medidos en esta ficha |
| ccore/Qwen3.5-4B-3D-Coder | ~4B | no disponible | no disponible | no disponible | Base intermedio orientado a codigo 3D |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo esta entrenado para responder sin preambulo de razonamiento; con thinking activado, la salida de escena se degrada. Debe servirse con thinking desactivado (en Ollama, `"think": false`).
- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta evaluado.
- La evaluacion se hizo con conjuntos pequenos (150 items) y en un unico equipo, con margenes de ±4 a ±7 puntos; las diferencias cercanas no son concluyentes.
- La coincidencia exacta en tool calling es del 50,7%, lo que limita su uso en pipelines donde la llamada deba ser precisa al caracter.
- Riesgo de alucinacion en codigo Three.js no verificado: la validez sintactica es del 91,7% y la validez de render del 70,8%, de modo que una parte de las salidas no renderiza correctamente.
- La model card marca el estado como "DOCUMENTED BASELINE": el build no alcanzo los umbrales de promocion pre-registrados del programa, aunque supera al base upstream en todas las metricas.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y del derivado 3D-Coder.
- El repositorio ocupa 34,0 GB e incluye multiples artefactos; conviene descargar solo el build necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxScene-4B-Q5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base intermedio: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Ejecucion via Ollama: `ollama run Thox-ai/thoxscene-4b:q5_k_m`
- Assets de la model card (badges, graficas): https://huggingface.co/Thox-ai/ThoxScene-4B-Q5/resolve/main/assets/
