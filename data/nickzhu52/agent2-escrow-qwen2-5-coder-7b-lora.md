# nickzhu52/agent2-escrow-qwen2.5-coder-7b-lora

## Resumen

El repositorio `nickzhu52/agent2-escrow-qwen2.5-coder-7b-lora` contiene un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `Qwen/Qwen2.5-Coder-7B-Instruct`. No es un modelo completo, sino un conjunto de pesos de bajo rango que especializan al modelo base en una tarea muy concreta: transformar una especificación confirmada de un acuerdo de servicios en un contrato escrow por hitos escrito en Solidity. El adaptador forma parte de un proyecto de curso (Columbia IEOR 4011, Team 8) y actua como sustituto local del modelo alojado que el proyecto usa como "Agent 2".

La relevancia es acotada pero clara: el modelo base, sin ajuste, es incapaz de producir la salida JSON que el pipeline espera (0 de 30 respuestas aceptadas por el parser). El adaptador eleva esa cifra a 30 de 30 y consigue que 25 de 30 contratos compilen y validen en el primer intento dentro del conjunto de prueba sintetico. Es, por tanto, un ejemplo de especializacion estrecha mediante LoRA sobre un modelo de codigo de 7B, con un coste de entrenamiento muy bajo (unos 10 minutos en una L40S).

El tamano del repositorio es de 0,2 GB, coherente con un adaptador LoRA y no con un modelo completo. La licencia declarada es Apache 2.0, heredada del modelo base. El autor advierte explicitamente de que es un resultado de investigacion y de que los contratos generados no deben usarse con fondos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer decoder-only (Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Base entrenado en 4-bit NF4 (QLoRA); el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre el modelo base cuantizado en 4-bit NF4. La configuracion de LoRA es rango 16, alpha 32 y dropout 0,05, aplicada a los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Se entrenan 3 epocas con tasa de aprendizaje 1e-4, calentamiento lineal y decrecimiento lineal, con 4 ejemplos por paso del optimizador y semilla 4011. El entrenamiento se ejecuto en una unica NVIDIA L40S en Modal, con una duracion aproximada de 10 minutos y un pico de memoria GPU de 10,1 GB.

Los datos de entrenamiento son 109 ejemplos y 13 de validacion, todos sinteticos y generados por un script con semillas fijas. Ningun dato proviene de acuerdos reales ni de codigo Solidity publico. Un modelo profesor (`gpt-5.6-luna`) redacto los contratos y un ejemplo solo se incluyo si el validador del proyecto lo aceptaba (compilacion, Slither y pruebas de clausulas). Treinta de los 109 ejemplos son de reparacion: el prompt contiene un fuente fallido y el informe del validador, y la respuesta es el fuente final correcto. La perdida de validacion tras las epocas 1, 2 y 3 fue de 0,0440, 0,0392 y 0,0367 respectivamente.

## Capacidades

- Generacion de contratos escrow en Solidity a partir de una especificacion confirmada (partes, importes por hito y, opcionalmente, periodo de revision).
- Produccion de salida estrictamente en formato JSON `{"source": "<Solidity>"}`, que es el contrato de interfaz que espera el pipeline del proyecto.
- Reparacion de codigo a partir de un fuente fallido y del informe del validador (capacidad entrenada, aunque con limitaciones documentadas).
- Generacion de codigo Solidity limitada al dominio escrow y a la interfaz del proyecto; no es un modelo general de Solidity.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla del bucle generate-validate-repair del proyecto.
- Capacidad multilingue limitada al ingles.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Generacion de contratos escrow en un pipeline de investigacion: el adaptador recibe la especificacion confirmada y devuelve el fuente Solidity en JSON, integrándose en el flujo generate-validate-repair del proyecto. Es adecuado porque esta entrenado exactamente para ese prompt y esa interfaz.
- Prototipado de acuerdos de servicios por hitos: util para generar borradores de contratos escrow a partir de descripciones en lenguaje natural antes de una revision humana, dado que el modelo produce fuentes que compilan y pasan Slither en la mayoria de los casos sinteticos.
- Evaluacion comparativa de tecnicas de ajuste: sirve como caso de estudio reproducible de QLoRA sobre un modelo de codigo de 7B, con datos sinteticos y un validador automatizado como criterio de aceptacion.
- Reparacion asistida de codigo Solidity en un entorno controlado: el adaptador incorpora ejemplos de reparacion con informe de compilador y Slither, aunque el autor advierte de que no debe confiarse en el mecanismo de reparacion.
- Docencia e investigacion en generacion de contratos inteligentes: el repositorio incluye codigo, datos y procedimiento, lo que permite reproducir el entrenamiento en una GPU consumer o profesional de gama media.
- Despliegue local sin dependencia de un modelo alojado: sustituye al modelo hospedado de Agent 2 en el proyecto, lo que reduce costes y dependencias externas durante el desarrollo.

## Benchmarks y rendimiento

Conjunto de prueba sintetico: 30 especificaciones (15 v1 con aprobacion por hito, 15 v2 con periodo de revision). Cada especificacion ejecuta el flujo normal de Agent 2 (generar, validar y un maximo de 3 reparaciones), una ejecucion por modelo, el 2026-12-02.

| Medida | Modelo base | Base sin valla de codigo | Este adaptador |
|---|---|---|---|
| Respuesta aceptada por el parser | 0 de 30 | 2 de 30 | 30 de 30 |
| Compila en el primer intento | 0 de 30 | 0 de 30 | 25 de 30 |
| Validado en el primer intento | 0 de 30 | 0 de 30 | 25 de 30 |
| Validado tras reparacion | 0 de 30 | 0 de 30 | 25 de 30 (v1 15 de 15, v2 10 de 15) |
| Hallazgos bloqueantes de Slither | sin fuente | 0 | 0 |

Resultados en casos reales de escrow:

| Conjunto de prueba | Ejecuciones | Modelo base | Este adaptador |
|---|---|---|---|
| 16 acuerdos de servicio reales (split de desarrollo, 2026-12-03) | 16 casos x A/B/C x 1 | 0 de 48 | 48 de 48 |
| 26 casos de escrow de Smart Invoice (split final congelado `eval-v1`) | Adaptador: 26 casos x A/B/C x 3; base: 26 casos x A/B/C x 1 | 0 de 78 | 234 de 234 |

En los 26 casos finales, el adaptador supero todas las pruebas de puntuacion en el primer intento en cada ejecucion, con 0 rondas de reparacion. Cada ejecucion del modelo base se detuvo porque la respuesta no era el objeto JSON que el parser acepta; en un experimento separado se devolvio el error del parser al modelo base como retroalimentacion de reparacion (52 ejecuciones, 3 rondas cada una) sin obtener ninguna respuesta aceptada.

## Requisitos de hardware

- El adaptador en si ocupa 0,2 GB; el modelo base Qwen2.5-Coder-7B-Instruct requiere aproximadamente 14-15 GB en FP16 y unos 4-5 GB en cuantizacion 4-bit.
- Entrenamiento documentado: una NVIDIA L40S con pico de 10,1 GB de memoria GPU. Otra ejecucion en una RTX 5080 produjo un adaptador distinto con 26 de 30 aciertos.
- Inferencia: cabe en GPUs consumer con al menos 8-12 GB de VRAM si se usa el modelo base cuantizado en 4-bit; en FP16 se recomienda una RTX 4090 (24 GB) o una A100/H100 para mayor throughput.
- Opciones de despliegue: PEFT sobre transformers para cargar el adaptador; llama.cpp, Ollama o vLLM para servir el modelo base fusionado con el adaptador, segun el formato de pesos elegido.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-Coder-7B-Instruct) | 7B base + LoRA r16 | No disponible | Escrow en Solidity, interfaz JSON concreta | Apache 2.0 | Hugging Face (38 descargas, 0 likes) |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible | Codigo general, instrucciones | Apache 2.0 | Hugging Face |
| Adaptadores LoRA genericos de Solidity | No disponible | No disponible | Codigo Solidity general | Variable | Variable |

No se dispone de datos de benchmarks comparativos con otros adaptadores de Solidity en la informacion proporcionada.

## Limitaciones y advertencias

- Resultado de investigacion: el autor advierte explicitamente de que no deben usarse los contratos generados con fondos reales.
- La correccion de un contrato solo se garantiza si el validador independiente del proyecto lo acepta; siempre hay que ejecutar el validador.
- Las 5 fallas del conjunto sintetico son todas especificaciones v2 y corresponden a fuentes que leen `.length` de un mapping (error de compilador 9582); el prompt de reparacion contenia el mensaje exacto pero cada borrador de reparacion fue identico al anterior. No debe confiarse en la reparacion con este adaptador.
- En los contratos v1, las partes y los importes son argumentos del constructor, por lo que un contrato v1 correcto depende poco de la especificacion; el 15 de 15 no debe interpretarse como habilidad general en Solidity.
- El resultado del modelo base es fundamentalmente un problema de formato: en una muestra de tres respuestas, una vez escribio Solidity sin JSON y otra vez JSON con comillas sin escapar. Un servidor con decodificacion guiada podria mejorar el resultado del modelo base.
- Los datos de entrenamiento son sinteticos y provienen de un unico generador; aunque los casos de la seccion 5.1 son reales, la entrada es la especificacion confirmada, no el acuerdo original.
- El adaptador esta entrenado solo para el prompt y la interfaz del proyecto; no es un modelo general de Solidity.
- Idioma limitado al ingles.
- No se documentan sesgos especificos mas alla de los heredados del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nickzhu52/agent2-escrow-qwen2.5-coder-7b-lora
- Codigo, datos y procedimiento: https://github.com/qiaoyan11/Plain-language-to-smart-contracts (carpeta `finetune/`)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
