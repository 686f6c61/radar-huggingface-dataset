# oguzserdar/nemotron-lightning-verilog-partb

## Resumen

Nemotron 3.5 Lightning Verilog: part B trial (not submitted) es un ajuste fino del modelo base `oguzserdar/nemotron-lightning-verilog-grpo`, que a su vez deriva del modelo de NVIDIA Nemotron 3.5 Lightning 30B-A3B. El autor, oguzserdar, lo publica como un experimento de prueba ("part B") dentro de su participacion en la competicion White Circle Halo, orientada a la generacion de codigo Verilog a partir de descripciones funcionales. No es el modelo enviado oficialmente a la competicion; ese es el checkpoint GRPO previo.

El modelo parte de una arquitectura Nemotron H (hibrida, con atencion y capas de estado recurrente segun la familia Nemotron) con aproximadamente 31.580 millones de parametros totales y un esquema de mezcla de expertos (MoE) con unos 3.000 millones de parametros activos, segun la nomenclatura A3B del modelo base. El repositorio ocupa 63,2 GB y los pesos estan en formato safetensors.

Su relevancia es acotada: se trata de un trial de investigacion para tareas de sintesis de hardware (Verilog), con resultados evaluados en un conjunto de desarrollo propio y sin ejecucion oficial en la competicion. Resulta util como referencia de tecnicas de ajuste fino (SFT + GRPO offline con DAPO) aplicadas a dominios de codigo especializado, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (hibrida, familia Nemotron 3.5 Lightning; MoE) |
| Parametros totales | 31.577.940.288 (aprox. 31,6 mil millones) |
| Parametros activos | aprox. 3 mil millones (esquema A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron H del modelo base de NVIDIA, una familia hibrida que combina capas de atencion con capas de estado recurrente y un esquema de mezcla de expertos con aproximadamente 3.000 millones de parametros activos sobre 31,6 mil millones totales. Sobre esa base, el autor aplico un proceso de ajuste en dos etapas partiendo del checkpoint GRPO enviado a la competicion (revision `5d918b7c`), usando la infraestructura Halo con LoRA de rango 16 sobre una unica GPU H200.

La primera etapa fue un SFT de una epoca (199 pasos) con tasa de aprendizaje 5e-5 sobre 1.958 trazas de razonamiento verificadas como correctas por el simulador Icarus Verilog, correspondientes a los tipos de tarea de test (debounce, seqdetect, randfsm). Esas trazas incluian pases del propio modelo, pases de Nemotron 3 Super y Nemotron 3 Ultra (conservando el razonamiento como etiquetas think) y trazas propias racionalizadas sin referencias a pistas. La segunda etapa fue un GRPO offline de una epoca (138 pasos) con perdida DAPO sobre 285 grupos de respuestas del modelo de la ronda 1, donde un pase puntua 1 mas un termino de longitud dentro del grupo y cualquier fallo puntua 0, descartandose los grupos sin ningun pase. Se aplico deduplicacion funcional contra los conjuntos de desarrollo y oficial.

## Capacidades

- Generacion de codigo Verilog a partir de especificaciones funcionales, entrenado especificamente en familias de tareas como debounce, seqdetect, randfsm, absdiff, gray, hamming y detectores de secuencia.
- Razonamiento previo a la respuesta mediante etiquetas think, heredado del modelo base y reforzado con trazas de modelos mayores.
- Verificacion funcional implicita: el entrenamiento se filtro con simulacion en Icarus Verilog, por lo que el modelo tiende a producir disenos sintetizables y comprobables.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modelo genera trazas de razonamiento, pero no se documenta integracion agentica.
- Capacidades multilingues: no disponibles; el dominio esta centrado en descripciones y codigo Verilog.
- Capacidades especiales: modo de razonamiento (thinking) y ajuste especifico de dominio para sintesis de hardware.

## Casos de uso

- Generacion de modulos Verilog para bloques funcionales acotados: el modelo produce codigo para tareas como antirrebote (debounce), deteccion de secuencias o maquinas de estado aleatorias, que es exactamente el dominio sobre el que se ajusto.
- Prototipado rapido de disenos digitales: un ingeniero puede describir un comportamiento y obtener un modulo candidato que luego valida con un simulador como Icarus Verilog, acelerando la fase de exploracion.
- Generacion de bancos de pruebas y casos de test: a partir de una especificacion funcional, el modelo puede proponer estimulos y comprobaciones que complementen el diseno generado.
- Asistencia en docencia de diseno digital: util para producir ejemplos de circuitos con razonamiento explicito (etiquetas think) que ayuden a entender la solucion.
- Investigacion en ajuste fino para dominios de codigo especializado: sirve como referencia reproducible de una pipeline SFT + GRPO/DAPO con verificacion por simulador.
- Evaluacion comparativa de tecnicas de RL para generacion de codigo: el modelo permite analizar como afecta el GRPO offline con recompensa binaria y termino de longitud frente al checkpoint previo.
- Generacion de variantes de un mismo circuito: el modelo puede producir implementaciones alternativas de un mismo comportamiento para comparar area, latencia o estilo de codificacion.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de la evaluacion de desarrollo con semilla 1234 sobre 213 items, comparando el trial con el modelo enviado y el base:

| Metrica | Este trial | Modelo enviado (GRPO) | Base |
|---|---|---|---|
| Aciertos totales (dev seed 1234) | 113 / 213 | 121 / 213 | 102 / 213 |
| Respuestas truncadas a 32.768 tokens | 13 | no disponible | no disponible |
| absdiff | 13 / 16 | no disponible | no disponible |
| debounce | 13 / 38 | 7 / 38 | no disponible |
| gray | 31 / 37 | no disponible | no disponible |
| hamming | 11 / 19 | no disponible | no disponible |
| randfsm | 34 / 54 | no disponible | no disponible |
| seqdetect | 11 / 49 | no disponible | no disponible |
| Puntuacion oficial | sin ejecucion oficial | 99,3 | 86,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las respuestas pueden reevaluarse con `competition/verilog/results/rescore.py`.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,6 mil millones de parametros en BF16 se requieren aproximadamente 63 GB solo para pesos, mas cache KV; en cuantizacion de 8 bits unos 32 GB y en 4 bits unos 16-18 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: el ajuste se realizo con LoRA r16 sobre una unica NVIDIA H200. Para inferencia en BF16 se recomienda H100/H200 o A100 de 80 GB; con cuantizacion 4-8 bits podria caber en A100 de 40 GB.
- GPU de consumo: en BF16 no cabe en tarjetas consumer. Con cuantizacion agresiva (4 bits) podria intentarse en RTX 4090 (24 GB) o RTX 3090, aunque el esquema MoE y la longitud de contexto efectiva condicionan el resultado.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama si se generan pesos GGUF (no publicados). El formato nativo es safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este trial (nemotron-lightning-verilog-partb) | 31,6 B (MoE, ~3 B activos) | no disponible | Verilog, ajuste SFT + GRPO | OpenMDW 1.1 | Hugging Face |
| oguzserdar/nemotron-lightning-verilog-grpo | 31,6 B (MoE, ~3 B activos) | no disponible | Verilog, checkpoint enviado | OpenMDW 1.1 | Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30 B (MoE, ~3 B activos) | no disponible | Proposito general | OpenMDW 1.1 | Hugging Face |

No se dispone de datos de benchmarks estandar para establecer comparaciones cuantitativas con alternativas de la misma categoria; la unica comparacion disponible es la de la evaluacion de desarrollo frente al checkpoint GRPO y el base.

## Limitaciones y advertencias

- No es el modelo enviado a la competicion: el autor lo etiqueta explicitamente como trial sin ejecucion oficial, por lo que su rendimiento en el conjunto oficial no esta validado.
- Rendimiento inferior al checkpoint GRPO en el conjunto de desarrollo (113 frente a 121 aciertos sobre 213), con especial caida en seqdetect (11/49) y resultados mixtos en debounce (13/38 frente a 7/38 del enviado).
- 13 respuestas truncadas al limite de 32.768 tokens, lo que indica riesgo de generaciones excesivamente largas o bucles de razonamiento.
- Dominio muy restringido: ajustado unicamente a tareas de Verilog de la competicion; su utilidad fuera de ese ambito es limitada y no documentada.
- Idiomas soportados no documentados; se espera uso principal en ingles tecnico y codigo.
- Riesgo de alucinacion en especificaciones de hardware: el modelo puede generar codigo sintacticamente valido pero funcionalmente incorrecto, por lo que requiere validacion con simulador.
- Sesgos no evaluados ni documentados por el autor.
- Licencia OpenMDW 1.1: es necesario revisar sus terminos antes de uso comercial, ya que el Hub la etiqueta como "other" y las condiciones de redistribucion y atribucion aplican al modelo base de NVIDIA.
- El proceso de entrenamiento uso datos generados por modelos de NVIDIA (Nemotron 3 Super y Ultra), lo que puede introducir dependencias de licencia adicionales.
- Fecha de creacion futura en los metadatos (2026-12-10), lo que sugiere posible error de registro; conviene verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oguzserdar/nemotron-lightning-verilog-partb
- Modelo enviado (GRPO): https://huggingface.co/oguzserdar/nemotron-lightning-verilog-grpo
- Modelo base de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio de la competicion y script de reevaluacion: `competition/verilog/results/rescore.py` (referenciado en la model card; no se proporciona URL directa)
