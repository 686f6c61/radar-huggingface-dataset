# zubairH123/fenvyr-coder-1.5b

## Resumen

Fenvyr Coder 1.5B es un ajuste fino de Qwen2.5-Coder-1.5B-Instruct orientado a la reparacion automatica de codigo (bug-fix y program repair), desarrollado por el usuario zubairH123 como modelo de soporte para Fenvyr, un asistente de programacion gratuito y offline. El modelo parte de los 1.543.714.304 parametros del modelo base (aproximadamente 1.500 millones) y se distribuye unicamente en formato GGUF para ejecucion local con llama.cpp y con la propia CLI de Fenvyr.

El problema que aborda es concreto: tomar programas pequenos con errores y devolver una version corregida sin conexion a internet. Segun la model card, mejora al modelo base en HumanEvalPack Python (88/164 frente a 54/164) y JavaScript (75/163 frente a 46/163) en una sola pasada, aunque empeora en las 24 tareas internas de Fenvyr (19/24 frente a 22/24). Es relevante ahora porque demuestra que un ajuste LoRA de bajo coste (56 minutos en dos T4) sobre un modelo de 1.5B puede mejorar tareas acotadas de reparacion de codigo, y porque su distribucion en GGUF facilita el despliegue en portatiles y equipos sin GPU dedicada.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card; no hay informacion sobre idiomas soportados ni sobre benchmarks generales mas alla de los resultados de reparacion publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct; detalles internos como atencion GQA o RoPE no disponibles en la informacion proporcionada) |
| Parametros totales | 1.543.714.304 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF; la model card menciona explicitamente q4_k_m |
| Idiomas soportados | No disponible (la model card no declara idiomas; el base es Qwen2.5-Coder) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen/Qwen2.5-Coder-1.5B-Instruct mediante LoRA de rango 16 sobre 11.949 ejemplos, con dos pasadas (epochs) y un coste de entrenamiento de 56 minutos en dos tarjetas T4 en Kaggle. La perdida sobre ejemplos no vistos bajo de 0.123 a 0.084. El dataset de entrenamiento combina commits de correccion de errores pequenos en C, C++, Rust, Go, JavaScript, React, TypeScript, Python y Java extraidos de BigCode CommitPackFT (licencia MIT), junto con programas Python de MBPP (licencia CC-BY-4.0) rotos deliberadamente. El notebook de Kaggle enlazado en la model card documenta cada paso.

No se documenta ninguna innovacion arquitectonica adicional ni tecnicas de decodificacion especulativa, atencion lineal o modos especiales de razonamiento. No hay informacion sobre RLHF, DPO ni fases SFT mas alla del ajuste LoRA descrito. Tampoco se detalla la composicion exacta del dataset por lenguaje ni el numero de tokens utilizados.

## Capacidades

- Reparacion de codigo con errores (bug fixing y program repair) en ficheros de programas pequenos, en una unica pasada en inferencia.
- Generacion de texto y codigo conversacional (heredada del modelo base Instruct).
- Cobertura de lenguajes de entrenamiento: Python, JavaScript, C, C++, Rust, Go, React, TypeScript y Java, si bien solo hay evaluacion en Python y JavaScript.
- Distribucion lista para ejecucion offline mediante GGUF y llama.cpp.
- Integracion con la CLI Fenvyr mediante el comando `/model fenvyr-coder-1.5b`.
- Compatible con endpoints (tag `endpoints_compatible` en el Hub).
- Tool calling / function calling y capacidades de agentes: no disponible (no documentadas en la model card, aunque pueden estar presentes en el base; no se afirma).
- Capacidades multilingues: no disponible.
- Modos especiales (thinking mode, vision, audio): no disponible / no documentados.

## Casos de uso

- Reparacion de scripts Python o JavaScript en local: el modelo recibe un programa con un fallo y devuelve una version corregida sin conexion a internet, usando los ficheros GGUF en llama.cpp o en Fenvyr. Adecuado por su tamano reducido para equipos sin GPU dedicada.
- Integracion en pipelines de CI/CD como primer filtro de reparacion: el modelo propone un parche y el sistema lo valida con el compilador y la suite de tests antes de aceptarlo; la model card indica que Fenvyr adopta exactamente este patron de verificacion con el compilador o test real.
- Asistente de programacion embebido en la CLI Fenvyr: el modelo actua como motor por defecto al lanzar `fenvyr` con `/model fenvyr-coder-1.5b`, dando soporte a correcciones puntuales en proyectos del usuario.
- Procesamiento por lotes offline de codigo legacy con errores sintacticos o logicos: al ejecutarse sin red, permite procesar repositorios en entornos aislados o con restricciones de confidencialidad.
- Evaluacion academica o de investigacion de tecnicas de program repair: los datos de HumanEvalPack (88/164 en Python, 75/163 en JavaScript en un solo intento) permiten reproducir la comparacion frente al base y estudiar LoRA de bajo coste sobre modelos de 1.5B.
- Generacion y correccion de ejemplos de MBPP para entrenamiento sintetico: el modelo parte de un ajuste sobre MBPP roto deliberadamente, por lo que puede reutilizarse como generador de propuestas de correctivos para ampliar datasets.
- Despliegue en dispositivos con recursos limitados (portatiles, Raspberry Pi con GGUF q4_k_m): el peso cuantizado cabe en la memoria de esos equipos sin necesitar GPU.

## Benchmarks y rendimiento

Tabla de resultados publicados en la model card (reparacion real, un intento, evaluada con tests no vistos por el modelo):

| Tarea | Qwen2.5-Coder-1.5B-Instruct | Fenvyr Coder 1.5B |
|---|---|---|
| HumanEvalPack, Python (reparados) | 54/164 | 88/164 |
| HumanEvalPack, JavaScript (reparados) | 46/163 | 75/163 |
| Tareas internas Fenvyr, 24 retenidas, varios intentos | 22/24 | 19/24 |
| Total en el examen del autor (327 programas) | 100/327 | 163/327 |

Segun la model card, el ajuste convirtio en correctos 84 programas que antes fallaban y en incorrectos 21 que antes funcionaban. No se publican resultados de benchmarks generales como MMLU, GSM8K u otros; para esas metricas: no disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion q4_k_m el repo ocupa 1.0 GB, por lo que el modelo cabe aproximadamente en 1 a 2 GB de VRAM/RAM; con cuantizaciones mayores (no listadas en la card) el requisito crecera proporcionalmente al tamano de pesos.
- GPU recomendadas: por el tamano, cualquier GPU con al menos 2 GB de memoria libre es suficiente; no hay datos especificos de A100, H100 o RTX 4090 en la informacion proporcionada.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090, etc.) con el fichero q4_k_m, y tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (explicito en la model card), Fenvyr (CLI con `npm install -g fenvyr`), cualquier programa que abra GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados, aunque no se detallan.
- Latencia y throughput: no disponibles.
- Entrenamiento (referencia): LoRA rank 16 sobre 11.949 ejemplos con dos pasadas en dos T4 de Kaggle, 56 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Reparacion HumanEvalPack (Python / JS, 1 intento) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fenvyr Coder 1.5B | 1.543.714.304 | No disponible | 88/164 / 75/163 | Apache-2.0 | GGUF, Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | Aproximadamente 1.5B (mismo base) | No disponible en la informacion proporcionada | 54/164 / 46/163 | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Modelos de program repair de mayor tamano (por ejemplo, variantes de 7B) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos cuantitativos es contra el modelo base; no hay datos de otros modelos de reparacion de codigo en la informacion proporcionada.

## Limitaciones y advertencias

- En las 24 tareas retenidas dentro de Fenvyr el modelo rinde peor que el base (19/24 frente a 22/24), con perdidas en Rust y Go; el autor mantiene el modelo original como predeterminado en Fenvyr hasta aclarar la causa.
- El examen publicado solo cubre Python y JavaScript; no se ha medido nada en C, C++, Java, TypeScript ni React pese a estar en los datos de entrenamiento.
- Los programas evaluados son cortos; proyectos reales de mayor envergadura son mas dificiles y quedan fuera del alcance medido.
- Riesgo de alucinacion: la model card advierte explicitamente de que el modelo puede equivocarse con seguridad; recomienda verificar cada cambio o dejar que Fenvyr valide con el compilador y los tests.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion; la model card no impone restricciones adicionales.
- No hay informacion sobre idiomas humanos soportados ni sobre seguridad frente a prompts maliciosos; usar con cautela en entornos expuestos.
- El ajuste LoRA se realizo con un volumen reducido de ejemplos (11.949) y dos pasadas, por lo que la mejora parece especifica de la tarea de reparacion y no necesariamente transferible a generacion general de codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zubairH123/fenvyr-coder-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Fichero GGUF q4_k_m: https://huggingface.co/zubairH123/fenvyr-coder-1.5b/resolve/main/fenvyr-coder-1.5b-q4_k_m.gguf
- Repositorio Fenvyr: https://github.com/Zubair-hussain/FENVYR
- Notebook de entrenamiento en Kaggle: https://www.kaggle.com/code/zubairhussain786/fenvyr-coder-1-5b
- Dataset CommitPackFT: https://huggingface.co/datasets/bigcode/commitpackft
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
