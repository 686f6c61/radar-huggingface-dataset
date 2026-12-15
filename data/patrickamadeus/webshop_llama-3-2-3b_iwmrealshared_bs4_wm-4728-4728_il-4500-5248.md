# patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.4500.5248

## Resumen

`webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.4500.5248` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus` en Hugging Face. No es un modelo de proposito general, sino un checkpoint experimental entrenado para la tarea WebShop (compra online simulada), dentro de un estudio sobre modelos del mundo ("imagined experience") en el que se entrena al modelo primero para predecir la siguiente observacion a partir de un estado y una accion, y despues con datos de expertos.

El modelo tiene 3.606.752.256 parametros (3,6 mil millones) en formato safetensors, con un tamano de repositorio de 7,2 GB. El nombre codifica las dos etapas de entrenamiento: una primera etapa de world model (`WM.4728.4728`, 4.728 pasos sobre 18.911 filas, completada) y una segunda etapa de imitation learning (`IL.4500.5248`, snapshot en el paso 4.500 de una agenda de 5.248 pasos).

Su relevancia es acotada: se trata de un artefacto de investigacion reproducible (incluye `resume/` con configuracion, hashes de datos y commit) con 25 descargas y 0 likes en el momento de la consulta, orientado a evaluar si el preentrenamiento con transiciones imaginadas mejora el rendimiento en tareas de agente. No esta pensado para uso general ni para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada durante el entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en bf16, es convertible a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados en la ficha) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3,6 mil millones de parametros, y se somete a un ajuste fino completo (no LoRA) con LlamaFactory SFT. La configuracion es: learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0.

El entrenamiento consta de dos etapas secuenciales. La primera (`WM.4728.4728`) entrena al modelo como world model con 18.911 filas de pares (estado, accion) -> siguiente observacion, combinando transiciones expertas con la observacion real siguiente y alternativas propuestas por el propio Llama-3.2-3B-Instruct junto al resultado que devolvio el entorno real; se completa 1,00 epoch en 4.728 pasos con batch efectivo de 4 filas. La segunda (`IL.4500.5248`) entrena con 15.678 filas expertas del conjunto `osunlp/early-experience` (`webshop/expert_sft.jsonl`), alcanzando 1,15 epochs; el checkpoint publicado es un snapshot en el paso 4.500 de una agenda de 5.248, por lo que la etapa no esta terminada. El estado del optimizador no se publica, solo los pesos; el directorio `resume/` contiene la configuracion exacta, los hashes de los datasets y el commit de git.

## Capacidades

- Generacion de texto y razonamiento en el dominio de WebShop: seleccion de acciones de compra a partir de observaciones textuales del entorno.
- Prediccion de la siguiente observacion del entorno (world model) como habilidad entrenada en la primera etapa.
- Seguimiento de instrucciones heredado del modelo base Instruct.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada; depende de lo que herede del base.
- Soporte de agentes y razonamiento multi-paso: si, orientado a episodios de hasta 15 pasos en WebShop.
- Capacidades multilingues: no disponibles / no declaradas.
- Capacidades especiales: no se declara modo thinking, vision ni audio.

## Casos de uso

- Evaluacion de investigacion en agentes web: reproducir el experimento de "imagined experience" cargando el checkpoint y ejecutando episodios de WebShop con las semillas y ajustes indicados (256 episodios, 15 pasos, temperatura 0,4) para comparar con la linea base.
- Estudio de world models para planificacion: usar la primera etapa del entrenamiento como referencia para analizar como la prediccion de la siguiente observacion afecta al comportamiento posterior del agente.
- Generacion de datos sinteticos de transiciones: el modelo puede proponer observaciones alternativas tras una accion, utiles para aumentar datasets de entornos simulados.
- Baseline en experimentos de imitation learning: sirve como punto de comparacion para metodos de SFT sobre el conjunto `osunlp/early-experience` en WebShop.
- Analisis de sensibilidad al checkpoint: al publicarse un snapshot intermedio (paso 4.500 de 5.248), permite estudiar la curva de aprendizaje y el efecto de interrumpir el entrenamiento.
- Prototipado de agentes de compra en entornos simulados: integrable en un bucle de agente que reciba observaciones textuales y devuelva acciones, siempre que el entorno sea compatible con el formato de WebShop.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| WebShop | Success rate | 46,5 | 256 episodios, semillas 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4 |
| WebShop | Score | 67,0 | Misma configuracion; pesos en el paso 4.500 de 5.248 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas cache KV y activaciones; en la practica, entre 8 y 10 GB para contextos moderados.
- En cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,2 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servicio; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas en bf16, y en tarjetas de 6-8 GB con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers; el formato safetensors requiere conversion a GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.4500.5248`) | 3,6 B | 4.096 | Success 46,5 / Score 67,0 | llama3.2 | Hugging Face, 25 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3,6 B | 128.000 (nominal) | no disponible en la informacion | llama3.2 | Hugging Face, ampliamente disponible |
| Otros checkpoints de `patrickamadeus/imagined-experience` (otras arms) | 3,6 B | 4.096 | no disponible en la informacion | llama3.2 | Hugging Face, no verificado |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio: la segunda etapa esta en el paso 4.500 de 5.248, por lo que el modelo no ha completado su agenda de entrenamiento.
- Dominio muy restringido: entrenado exclusivamente para WebShop; su comportamiento fuera de ese entorno no esta caracterizado y probablemente degrade las capacidades generales del modelo base.
- Riesgo de alucinacion: alto en tareas abiertas, ya que el ajuste fino completo sobre datos de un entorno simulado puede desplazar la distribucion del modelo base.
- No se declaran idiomas soportados ni evaluaciones multilingues.
- Restricciones de licencia: hereda la Llama 3.2 Community License, con sus condiciones de uso comercial, atribucion y politicas de uso aceptable; conviene revisar los terminos antes de cualquier uso en produccion.
- El estado del optimizador no se publica, lo que limita la reanudacion exacta del entrenamiento.
- Uso en produccion no recomendado: se trata de un artefacto de investigacion con 25 descargas y sin soporte declarado.
- No se han publicado evaluaciones de sesgo ni de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.4500.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de expertos: `osunlp/early-experience` (`webshop/expert_sft.jsonl`), referenciado en la model card
- Entorno WebShop: no se proporciona enlace en la informacion disponible
