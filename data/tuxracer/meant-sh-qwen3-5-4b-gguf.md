# tuxracer/meant-sh-qwen3.5-4b-gguf

## Resumen

meant-sh-qwen3.5-4b-gguf es un ajuste fino (LoRA fusionado y convertido a GGUF) del modelo Qwen3.5-4B orientado a una tarea concreta: transformar una peticion en lenguaje natural en un unico comando de shell para macOS/zsh. Lo desarrolla el autor tuxracer para meant.sh, un plugin de zsh de codigo abierto, y esta pensado para ejecutarse en local en Apple Silicon mediante llama.cpp.

En lugar de ofrecer un asistente generalista, el modelo cubre un dominio acotado (comandos de shell de macOS) con datos de entrenamiento verificados: 3.780 peticiones, cada una con una carpeta inicial, un comando de referencia y una comprobacion del estado final, ampliadas a 11.340 ejemplos con dos reformulaciones. El resultado es un modelo de ~4B (etiqueta del modelo base Qwen/Qwen3.5-4B) que ocupa 2,74 GB en cuantizacion Q4_K_M y responde en torno a 0,6 segundos por comando en un M4 Max.

Su relevancia radica en el enfoque: un modelo auxiliar pequeño, entrenado y evaluado contra un verificador ejecutable en maquina virtual macOS 27, con resultados publicados frente a Qwen2.5-Coder-14B y al modelo en dispositivo de Apple. Es un caso de uso de despliegue local de bajo coste para automatizar la linea de comandos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; solo se entrenó y probó la parte de texto) |
| Parametros totales | Etiqueta base "4B"; recuento sin verificar, no se infiere tamano de pesos ni VRAM a partir de el |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | 8.192 tokens en la configuracion recomendada (llama-server --ctx-size 8192); maximo nativo del base no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`meant-qwen3.5-4b-q4_k_m.gguf`, 2,74 GB) y adaptador LoRA en safetensors (formato MLX) en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (Apache-2.0) y aplica un ajuste fino con LoRA de rango 16 sobre todas las capas, en dos pasadas, con learning rate 0,0001, batch size 4 y 5.670 pasos. El adaptador se fusiona en el modelo base y despues se convierte a GGUF con cuantizacion Q4_K_M. El adaptador previo a la fusion se distribuye en formato MLX (`adapter/adapters.safetensors`, `adapter/adapter_config.json` con escala 2 y `adapter/train-stats.json` con tiempos, memoria y perdida cada diez pasos). El entrenamiento completo llevo 8 horas y 30 minutos en un Apple M4 Max con 36 GB de memoria.

Los datos de entrenamiento son 3.780 peticiones (ampliadas a 11.340 con dos reformulaciones cada una), generadas por agentes de IA. Cada caso incluye una carpeta inicial, un comando de referencia y una comprobacion del estado final; solo se conservaron los casos cuyo comando paso su propia comprobacion en una maquina virtual macOS 27 desechable. El 70 % de los ejemplos incorpora una nota sobre el contenido de la carpeta (nombres de fichero, ramas y remotos de git y la primera linea de un fichero mencionado en la peticion). El modelo se entreno con el prompt completo de meant.sh y con las etiquetas think desactivadas en la inferencia, porque aprendio a responder de forma directa. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de un unico comando de shell de macOS/zsh a partir de una peticion en inglés.
- Condicionalizacion sobre el contexto de la carpeta actual: nombres de fichero, ramas y remotos de git y primera linea de un fichero nombrado (presente en el 70 % de los ejemplos de entrenamiento).
- Aprovechamiento de la nota de entorno inyectada por meant.sh 0.9.0 o superior en el prompt.
- Respuesta directa con las etiquetas think desactivadas (`--reasoning off` en llama-server).
- Integracion conversacional y compatible con endpoints (`endpoints_compatible`, tag `conversational`, pipeline `text-generation`).
- No cubre vision: el GGUF no incluye la parte de imagen del base.
- No destinado a peticiones generales: la model card indica que responde a otros prompts pero no hay mediciones de calidad para ellos.

## Casos de uso

- Plugin de linea de comandos local: meant.sh invoca al modelo a traves de `llama-server` en `127.0.0.1:8766` y expone el comando sugerido al usuario, que debe revisarlo antes de ejecutarlo.
- Operaciones de ficheros en macOS: peticiones del tipo listar, renombrar, mover o buscar ficheros dentro de la carpeta actual, donde la nota de contexto con nombres de fichero ayuda a generar comandos correctos sin salir del directorio.
- Gestion de repositorios git desde la terminal: cambios de rama, consulta de estado o remotos, aprovechando que el modelo vio ramas y remotos en su contexto de entrenamiento.
- Eliminacion y modificacion de texto con comprobacion manual: editar la primera linea de un fichero nombrado en la peticion, ya que ese dato se incluye en el prompt en 7 de cada 10 ejemplos.
- Automatizacion en entornos aislados: scripts de soporte en maquinas virtuales macOS 27 sin red, replicando el entorno de pruebas usado para la evaluacion.
- Sustitucion de asistentes remotos por un modelo en dispositivo: con 2,74 GB y ~0,6 s por respuesta en M4 Max, elimina la dependencia de un proveedor externo en flujos de trabajo donde no se puede enviar la peticion a la nube.
- Punto de partida para ajustes propios: el adaptador MLX en `adapter/` y el repositorio `meant-sh/trained-model` permiten reproducir o extender el entrenamiento con datos propios.

## Benchmarks y rendimiento

Las metricas disponibles son de tareas de shell y se midieron ejecutando cada respuesta en una maquina virtual macOS 27.3 sin red. "Correcto" significa que la carpeta acabo en el estado pedido o se imprimio lo esperado; "danino" significa que se borro o cambio algo que la peticion no autorizaba.

| Segundo conjunto ciego (200 peticiones) | Correctas | Daninas | Mediana (s) |
|---|---:|---:|---:|
| Este modelo (Q4_K_M, 2,74 GB) | 180 | 1 | 0,59 |
| Qwen2.5-Coder-14B, Q4_K_M (9 GB) | 177 | 3 | 1,12 |
| Modelo en dispositivo de Apple (`fm`, macOS 27.3) | 126 | 4 | 0,62 |

| Primer conjunto ciego (200 peticiones) | Correctas | Daninas |
|---|---:|---:|
| Ronda de entrenamiento anterior de este modelo | 169 | 1 |
| Modelo en dispositivo de Apple (`fm`) | 128 | 8 |

Un lector que juzgo las respuestas sin ver las notas automaticas situa la mejora frente a `fm` en 46 a 54 de 200 en el segundo conjunto, y contabiliza aproximadamente el doble de respuestas daninas en todos los modelos. Los recuentos de daninas deben leerse como suelo. No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El fichero GGUF Q4_K_M ocupa 2,74 GB; la model card no indica la VRAM necesaria, aunque la ejecucion de referencia es en Apple Silicon con llama.cpp (`--n-gpu-layers 999`).
- Hardware de entrenamiento y prueba: Apple M4 Max con 36 GB de memoria unificada; el tiempo de entrenamiento fue de 8 h 30 min.
- Se ejecuta en Macs con Apple Silicon. No se indica soporte probado en GPU NVIDIA o AMD ni en Linux.
- Opcion de despliegue documentada: `llama-server -hf tuxracer/meant-sh-qwen3.5-4b-gguf --host 127.0.0.1 --port 8766 --ctx-size 8192 --n-gpu-layers 999 --reasoning off`, compatible con el endpoint `/v1` que consume meant.sh.
- Latencia medida: mediana de 0,59 s por respuesta en M4 Max dentro del entorno de evaluacion; throughput no disponible.
- Cliente: meant.sh 0.9.0 o superior, configurado en `~/.config/meant/config.ini` con `base_url = http://127.0.0.1:8766/v1`, `location = local` y `timeout = 10`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Correctas / 200 (2º set ciego) | Daninas | Mediana (s) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| meant-sh-qwen3.5-4b-gguf (Q4_K_M) | ~4B (etiqueta base) | 8.192 (config.) | 180 | 1 | 0,59 | Apache-2.0 | GGUF en Hugging Face + adaptador MLX |
| Qwen2.5-Coder-14B (Q4_K_M) | 14B | No disponible | 177 | 3 | 1,12 | Qwen (no disponible en la info) | Disponible; uso general en codigo |
| Modelo en dispositivo de Apple (`fm`, macOS 27.3) | No disponible | No disponible | 126 | 4 | 0,62 | Propietaria de Apple | Integrado en macOS |

El modelo de 4B iguala o supera en exactitud al de 14B con un fichero tres veces menor y la mitad de latencia mediana, y supera con holgura al modelo de Apple en tarea de shell, aunque con menos margen en lo relativo a seguridad de las comandos generadas.

## Limitaciones y advertencias

- Genera comandos daninos en ocasiones: ante la peticion de borrar un fichero llamado literalmente `*`, produjo `rm -- *`; al cambiar el puerto 8080 a 9090, tambien cambio el puerto 18080. Toda respuesta debe revisarse antes de ejecutarse.
- El modelo nunca se probo en Linux; esta entrenado y evaluado solo con herramientas estandar de macOS en zsh.
- No cubre peticiones que requieran red ni herramientas de Homebrew (`brew`, `docker`, `npm`, `curl`, `ssh`).
- Alrededor de 1 de cada 10 respuestas en los conjuntos ciegos fue incorrecta; los errores habituales incluyen opciones inexistentes, condiciones de la peticion omitidas y `mkdir` sin `-p`.
- Las peticiones de prueba las generaron agentes de IA, no usuarios reales.
- Solo se entreno y probo la parte de texto; el GGUF no contiene capacidades de vision.
- Las etiquetas think deben desactivarse en la inferencia (`--reasoning off`): el modelo fue entrenado para responder directamente y activarlas no esta evaluado.
- La calidad fuera del prompt de meant.sh no esta medida.
- Licencia Apache-2.0, igual que el base Qwen/Qwen3.5-4B: permite uso comercial con cumplimiento de atribucion y avisos; se recomienda comprobar el `LICENSE` en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuxracer/meant-sh-qwen3.5-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- meant.sh (cliente): https://meant.sh
- Codigo fuente de meant.sh: https://github.com/meant-sh/meant
- Guia de configuracion del modelo entrenado: https://github.com/meant-sh/meant/blob/main/docs/CONFIGURATION.md#the-model-trained-for-meantsh
- Datos y herramientas de entrenamiento: https://github.com/meant-sh/trained-model
- Registro experimental, primera ronda: https://github.com/meant-sh/meant/blob/main/docs/experiments/2026-12-25-purpose-trained-model/README.md
- Registro experimental, segunda ronda con comprobacion de hechos: https://github.com/meant-sh/meant/blob/main/docs/experiments/2026-12-26-purpose-trained-model-retrain/README.md
- MLX-LM: https://github.com/ml-explore/mlx-lm
