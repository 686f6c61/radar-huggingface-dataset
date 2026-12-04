# nickzhu52/agent2-escrow-qwen2.5-coder-7b-lora

## Resumen

El repositorio `nickzhu52/agent2-escrow-qwen2.5-coder-7b-lora` contiene un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `Qwen/Qwen2.5-Coder-7B-Instruct`. Lo desarrolla el usuario nickzhu52 en el marco de un proyecto de curso (Columbia IEOR 4011, Team 8) cuyo objetivo es transformar acuerdos de servicio en lenguaje natural en contratos de escrow por hitos escritos en Solidity. El adaptador sustituye localmente al modelo alojado que el proyecto usaba como "Agent 2", el componente que redacta el codigo fuente Solidity a partir de una especificacion ya confirmada.

No se trata de un modelo de proposito general ni de un modelo especializado en Solidity en sentido amplio: esta entrenado para un prompt y una interfaz concretos del proyecto, y produce una unica salida JSON con el formato `{"source": "<Solidity>"}`. El interes practico esta en que demuestra como un adaptador pequeno (0,2 GB de repositorio) puede convertir un modelo base de 7B que falla sistematicamente en una tarea estructurada en uno que la resuelve en 30 de 30 casos del conjunto de prueba del proyecto.

El modelo base Qwen2.5-Coder-7B-Instruct es un transformer decoder-only de 7 mil millones de parametros de Alibaba Qwen, con licencia Apache 2.0. El adaptador hereda esa licencia y anade velocidad de entrenamiento (unos 10 minutos en una NVIDIA L40S) y bajo coste de despliegue, ya que se carga sobre el modelo base cuantizado en 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only (Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7B en el modelo base; el adaptador LoRA anade un conjunto reducido de pesos de bajo rango (r=16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | base en 4-bit NF4 con doble cuantizacion durante el entrenamiento; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se obtiene por separado |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA: el modelo base se carga en 4 bits (NF4) y se anaden matrices de bajo rango en los modulos de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Los hiperparametros son rango 16, alpha 32, dropout 0,05, 3 epocas, tasa de aprendizaje 1e-4 con calentamiento lineal y decrecimiento lineal, 4 ejemplos por paso de optimizador y semilla 4011. El entrenamiento completo se ejecuto en una NVIDIA L40S en Modal durante aproximadamente 10 minutos, con un pico de memoria GPU de 10,1 GB. La perdida de validacion tras las epocas 1, 2 y 3 fue de 0,0440, 0,0392 y 0,0367 respectivamente.

Los datos de entrenamiento son 109 ejemplos (13 de validacion) generados de forma sintetica a partir de semillas aleatorias fijas; ninguno proviene de acuerdos reales ni de codigo Solidity publico. Un modelo profesor (`gpt-5.6-luna`) redacto los contratos y solo se conservaron los que un validador independiente acepto (compilacion, Slither y pruebas de clausulas). Treinta de los 109 ejemplos son de reparacion: el prompt incluye un codigo fuente fallido y el informe del validador, y la respuesta es el codigo final correcto. El conjunto de prueba son 30 especificaciones sinteticas (15 v1 con aprobacion por hito y 15 v2 con periodo de revision) que no estan en el entrenamiento.

## Capacidades

- Generacion de codigo Solidity para contratos de escrow por hitos a partir de una especificacion confirmada del proyecto.
- Salida estructurada en JSON con el formato exacto `{"source": "<Solidity>"}`.
- Reparacion de codigo a partir de un informe de validador (compilacion, Slither, pruebas de clausulas).
- Seguimiento de una interfaz de contrato concreta definida en el prompt del proyecto.
- Generacion de texto y conversacion (pipeline `text-generation`, tag `conversational`), heredadas del modelo base.
- No es un modelo general de Solidity: fuera del prompt y la interfaz del proyecto no hay garantia de comportamiento.

## Casos de uso

- Generacion de contratos de escrow en un pipeline de prototipado: el adaptador produce el codigo fuente Solidity a partir de una especificacion ya validada, y un validador independiente decide si el contrato es aceptable. Es adecuado porque el proyecto ya integra ese flujo generate-validate-repair.
- Reparacion automatica de contratos fallidos: dado un codigo que no compila y el informe de Slither, el adaptador devuelve una version corregida. Util en un bucle de CI que ejecuta el validador tras cada intento.
- Demostracion docente de fine-tuning con QLoRA: el repositorio incluye el procedimiento completo (datos, hiperparametros, hardware) y sirve como ejemplo reproducible de adaptacion de un modelo de 7B en menos de una hora.
- Sustitucion local de un modelo alojado en un agente multi-paso: el proyecto expone un servidor (`finetune.serve`) que se puede apuntar con las variables `AGENT2_BASE_URL` y `AGENT2_MODEL`, eliminando la dependencia de un proveedor externo.
- Investigacion sobre generacion de codigo estructurado: permite estudiar como un adaptador de bajo rango corrige fallos de formato (JSON mal escapado, bloques de codigo Markdown) del modelo base.
- Evaluacion de validadores de contratos: al generar contratos sinteticos de forma controlada, sirve para probar herramientas de analisis estatico (Slither) y suites de pruebas de clausulas.

## Benchmarks y rendimiento

Conjunto de prueba: 30 especificaciones sinteticas (15 v1, 15 v2), una ejecucion por modelo el 2026-12-02, flujo normal de Agent 2 (generar, validar y hasta 3 reparaciones).

| Medida | Modelo base | Modelo base sin bloque de codigo | Este adaptador |
|---|---|---|---|
| Respuesta aceptada por el parser | 0 de 30 | 2 de 30 | 30 de 30 |
| Compila en el primer intento | 0 de 30 | 0 de 30 | 25 de 30 |
| Validado en el primer intento | 0 de 30 | 0 de 30 | 25 de 30 |
| Validado tras reparacion | 0 de 30 | 0 de 30 | 25 de 30 (v1 15 de 15, v2 10 de 15) |
| Hallazgos bloqueantes de Slither | sin codigo fuente | 0 | 0 |

Una ejecucion distinta en una RTX 5080 (2026-11-28) con los mismos datos y ajustes produjo 26 de 30, pero genero un adaptador diferente; las cifras de la tabla corresponden al adaptador de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento uso 10,1 GB de pico en 4-bit NF4; la inferencia con el adaptador y el base en 4 bits cabe en torno a 6-8 GB, aunque el dato exacto no esta en la informacion proporcionada.
- GPU recomendadas: NVIDIA L40S (usada en entrenamiento), A100 o H100 para mayor throughput; RTX 5080 valida para entrenamiento segun el autor.
- Cabe en GPU de consumo: si, con el base cuantizado en 4 bits (por ejemplo RTX 4090, RTX 5080 o superiores); no se especifica el minimo exacto.
- Opciones de despliegue: `peft` + `transformers` con `BitsAndBytesConfig` (4-bit NF4), y el servidor del proyecto `python -m finetune.serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Agent 2 escrow) | 7B base + LoRA r=16 | no disponible | 30 de 30 aceptados; 25 de 30 validados | apache-2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | no disponible | 0 de 30 aceptados; 2 de 30 sin bloque de codigo | apache-2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct con decodificacion guiada | 7B | no disponible | el autor indica que podria mejorar el resultado del base, sin cifras | apache-2.0 | Hugging Face |

No se dispone de datos de otros adaptadores o modelos especializados en Solidity en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- Aviso explicito del autor: es un resultado de investigacion; no usar los contratos generados con fondos reales. Un contrato solo es correcto si el validador independiente del proyecto lo acepta.
- Los 5 fallos del conjunto de prueba son todos especificaciones v2; cada codigo fallido usa un miembro inexistente (error de compilador 9582) y las 3 reparaciones no lo corrigieron.
- En los contratos v1, las partes y los importes son argumentos del constructor, por lo que un contrato v1 correcto depende poco de la especificacion; el 15 de 15 no debe interpretarse como habilidad general en Solidity.
- Los datos de entrenamiento y de prueba son sinteticos y provienen de un unico generador; no se han medido resultados sobre acuerdos reales.
- El profesor y los datos de entrenamiento provienen de un solo modelo; el adaptador puede copiar fallos del profesor que el validador no detecta.
- El conjunto de prueba es pequeno y hay una sola ejecucion por modelo.
- El adaptador esta entrenado solo para el prompt y la interfaz del proyecto; fuera de ese contexto no es un modelo general de Solidity.
- Idioma: solo ingles (`en`); no se declara soporte multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el propio flujo del proyecto exige validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nickzhu52/agent2-escrow-qwen2.5-coder-7b-lora
- Codigo, datos y procedimiento: https://github.com/qiaoyan11/Plain-language-to-smart-contracts (carpeta `finetune/`)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
