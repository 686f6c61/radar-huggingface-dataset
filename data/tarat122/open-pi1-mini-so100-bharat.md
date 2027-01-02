# tarat122/open-pi1-mini-so100-bharat

## Resumen

open-pi1-mini-so100-bharat es un modelo de vision-lenguaje-accion (VLA) para robotica manipulativa, publicado por tarat122 como un fine-tune de open-pi1-mini-so100 (familia open-pi) sobre el modelo de lenguajes Qwen3-1.7B-Base. El modelo esta especializado en una unica tarea sobre un unico brazo robotico SO-101: recoger una pieza de Jenga y colocarla dentro de una caja blanca. El dataset de partida es jainbharat/ugv_jenga_box_20261026_214928, con 71 grabaciones reales (66 en entrenamiento y 4 reservadas para validacion).

El modelo se empaqueta como un archivo `policy.pt` de 7.3 GB que contiene el modelo afinado junto con los rangos articulares y del gripper extraidos de las grabaciones, por lo que el servidor de inferencia no necesita archivos adicionales. La libreria de referencia es LeRobot 0.7.1, y la pila de despliegue es el servidor `sim_server.py` del repositorio open-pi del autor. La ventana de contexto del modelo base Qwen3-1.7B-Base es de 32 768 tokens, aunque en la model card no se documenta el uso concreto de la longitud de contexto para este fine-tune.

Su relevancia es doble: por un lado, demuestra que se puede especializar un modelo VLA con Hugging Face y hardware de consumo (unos 16 GB de VRAM en las pruebas del autor) a partir de un dataset propio de decenas de episodios; por otro, es un ejemplo de fine-tune VLA extremadamente narrow, que solo debe usarse con el brazo y el montaje de camaras original. El autor advierte explicitamente de que nadie ha ejecutado todavia el modelo sobre el brazo real y que la primera ejecucion en vivo es el primer test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en Qwen3-1.7B-Base + SigLIP 2 (siglip2-large-patch16-256) |
| Parametros totales | ~1.7B en el modelo de lenguajes; adicionalmente siglip2-large-patch16-256 en la parte visual; el total exacto no esta disponible en la model card |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen3-1.7B-Base permite hasta 32 768 tokens, pero la model card no describe el uso especifico) |
| Tipos de cuantizacion | no disponible (el unico artefacto publicado es `policy.pt` en su formato nativo, 7.3 GB) |
| Idiomas soportados | no disponible (el dataset de entrenamiento es en ingles: la instruccion de la tarea es "pickup jenga and place inside the white box") |
| Licencia | Apache-2.0 (base Qwen3-1.7B-Base, SigLIP 2 y dataset tambien Apache-2.0) |
| Formato de pesos | `policy.pt` (PyTorch) + `policy.pt.sha256` + `report.json`; no se publican pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue el esquema VLA de la familia open-pi: un backbone de lenguajes Qwen3-1.7B-Base que fusiona instrucciones en texto con observaciones visuales procesadas por SigLIP 2 (variante large-patch16-256) y produce comandos articulares discretizados/continuos para el brazo SO-101. El modelo base sobre el que se hace el fine-tune es un paso 110 000 de la familia open-pi1-mini-so100 (no publicado de forma independiente), entrenado previamente con grabaciones publicas de SO-100 y SO-101 y con BridgeData V2 (CC BY 4.0).

El fine-tune se realizo con `finetune.py` del repositorio open-pi, durante 2 000 pasos, con batch de 16, sobre 66 episodios (de 71; uno descartado por durar menos de dos segundos) del dataset jainbharat/ugv_jenga_box_20261026_214928. Los rangos articulares y del gripper se calculan a partir de las grabaciones y se empaquetan en `policy.pt`. El autor entrenó cuatro variantes (dos modelos base y 1 000 o 2 000 pasos) y seleccionó esta por sus resultados en 4 episodios reservados (8, 27, 44 y 62). No se documentan tecnicas de RLHF/DPO, decodificacion especulativa ni atencion lineal; la innovacion destacable es la integracion en un unico archivo `policy.pt` de pesos, rangos articulares y metadatos de control, simplificando el despliegue.

## Capacidades

- Generacion de comandos de control para un brazo robotico SO-101 a partir de images (camara superior y camara de muñeca) y una instruccion textual en ingles fija ("pickup jenga and place inside the white box").
- Percepcion visual multimodal (dos camaras simultaneas) mediante SigLIP 2.
- Seguimiento de una unica tarea de pick-and-place: coger la pieza de Jenga y colocarla dentro de una caja blanca.
- Salida de posiciones objetivo articulares (cinco articulaciones del brazo y gripper) en grados.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta thinking mode ni etiquetas think en la model card.
- Capacidades multilingues: solo se documenta el prompt en ingles; no se han validado otros idiomas.

## Casos de uso

- Replicacion academica de un pipeline VLA: sirve como referencia reproducible para estudiar como un modelo Qwen3-1.7B-Base pasa a ser un VLA con ~66 episodios y 2 000 pasos de fine-tune, usando LeRobot y el repositorio open-pi.
- Banco de pruebas de despliegue en hardware de consumo: el modelo cabe en ~16 GB de VRAM y puede servir como caso de demostracion de un servidor VLA local en RTX 4090 o similar, sin cluster.
- Prototipo de automatizacion de pick-and-place con un brazo SO-101: aunque la tarea es fija, el flujo (`--dry-run`, preview `seen.jpg`, `--seconds 5`, `--seconds 60`) permite desarrollar la infraestructura de control segura para un brazo real antes de invertir en modelos mas generales.
- Validacion de seguridad y teleoperacion: el cliente aplica limites de velocidad (25° por defecto, maximo 90° por segundo, con arranque lento los primeros 2,5 segundos) y comportamiento de parada en Ctrl+C; util para disenar protocolos de seguridad en laboratorios con manipuladores.
- Entrenamiento de SVM de recompensas/validacion comparativa: los 4 episodios reservados y `report.json` sirven como punto de partida para metodologias de evaluacion de modelos VLA con metricas de correlacion de trayectoria y error angular.
- Investigacion en pocos datos: el caso demuestra que con decenas de episodios (no miles) se pueden obtener correlaciones de 0,86 sobre grabaciones reservadas, lo que puede orientar experimentos de fine-tune de VLA en dominios donde solo hay datos escasos.
- Pruebas de integracion con LeRobot 0.7.1 y servidores remotos por SSH: el flujo documentado (servidor en un equipo con GPU, cliente en el equipo del brazo via tunel SSH) es directamente adaptable a laboratorios donde el robot no tiene GPU.

## Benchmarks y rendimiento

El autor solo publica una evaluacion sobre 4 episodios reservados (8, 27, 44 y 62), comparando la trayectoria predicha con la humana. No hay benchmarks estandar (MMLU, HumanEval, GSM8K, LIBERO, etc.).

| Modelo / baseline | Correlacion de la trayectoria (1 = perfecto) | Error medio del brazo (5 articulaciones) |
|---|---|---|
| Quedarse quieto | 0,00 | 18,0° |
| Basal "tabla simple sin imagenes" | 0,75 | 15,1° |
| Modelo base antes del fine-tune | 0,54 | 17,1° |
| **open-pi1-mini-so100-bharat (este modelo)** | **0,86** | **10,1°** |

El autor advierte de que esta metrica es sobre grabaciones, no una tasa de exito en vivo, y de que las cuatro variantes entrenadas empataban en el rango 0,84-0,86 y 10,1°-11,0°, por lo que la seleccion puede deberse al azar y las cifras pueden estar ligeramente sesgadas al alza.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 16 GB segun las pruebas del autor (`policy.pt` de 7,3 GB mas activaciones y KV cache).
- GPUs recomendadas: tarjetas NVIDIA con al menos 16 GB de VRAM; el autor menciona explicitamente NVIDIA GPU. Una RTX 4090 (24 GB) o una A100 40 GB serian suficientes; H100 tambien.
- Cabida en GPUs de consumo: si, en RTX 4090 (24 GB) y, con margen ajustado, en tarjetas de 16 GB como RTX 4080/5070 Ti; no se confirma en GPUs AMD ni en Apple Silicon.
- Opciones de despliegue: servidor `stages/02-base-vla/sim_server.py` del repositorio open-pi (commit `ab3d47e`, rama `v2-preflight`), cliente `tools/so100_kit/so100_client.py` con LeRobot 0.7.1 y `lerobot[feetech]==0.7.1`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la model card, salvo el limite de seguridad de 25° por segundo por defecto y 90° por segundo maximo.
- Dependencias adicionales: `uv` (Astral), `huggingface_hub`; opcionalmente un tunel SSH si el servidor corre en otra maquina.

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| open-pi1-mini-so100-bharat (este modelo) | Qwen3-1.7B-Base + SigLIP 2 | no disponible | pick-and-place Jenga en SO-101 | Apache-2.0 | HF, archivo `policy.pt` |
| open-pi1-mini-so100-tarat122 (familia open-pi) | Qwen3-1.7B-Base | no disponible | general SO-100/SO-101 y BridgeData V2 | Apache-2.0 | HF, mismo repositorio del autor |
| π0 / π0.5 (Physical Intelligence) | no disponible en la informacion | no disponible | VLA generales de manipulacion | no disponible | no disponible |
| OpenVLA (referencia) | Llama 2.7B | no disponible | manipulacion general | no disponible | no disponible |

La comparacion con otros VLA queda limitada a datos de la model card, que solo menciona open-pi1-mini-so100, BridgeData V2 y SO-100/SO-101 como antecedentes; no se publican numeros comparativos con π0, OpenVLA ni Octo en la informacion disponible.

## Limitaciones y advertencias

- **Nunca se ha ejecutado en el brazo real**: el autor afirma que una persona todavia no ha probado el modelo en fisico y que la primera ejecucion en vivo es el primer test.
- **Solo valido para un brazo y una configuracion de camaras**: se entreno con un SO-101 concreto y las camaras en la posicion de las grabaciones; con otro brazo o camaras movidas los resultados seran malos.
- **Tarea unica y prompt fijo**: la instruccion en ingles "pickup jenga and place inside the white box" debe mantenerse exactamente; el modelo no generaliza a otras tareas.
- **Error angular notable**: 10,1° de error medio en las cinco articulaciones, lo que puede provocar fallos al alcanzar la pieza.
- **Riesgo de sobreajuste al benchmark de seleccion**: los 4 episodios reservados se usaron tambien para elegir entre cuatro variantes de fine-tune, por lo que las cifras estan ligeramente infladas.
- **Dependencia de LeRobot 0.7.1**: el cliente rechaza otras versiones.
- **Seguridad fisica**: mantener la mano cerca del interruptor de corriente; Ctrl+C no detiene el brazo de inmediato (se mantiene un segundo, vuelve a la posicion inicial y luego se desactiva); el cliente no conoce la posicion de la mesa ni de la caja; mantener los dedos fuera de las pinzas; no superar el limite de velocidad recomendado (`--max-step-deg` maximo 18).
- **Licencia**: Apache-2.0, con componentes base Qwen3-1.7B-Base, SigLIP 2 y el dataset tambien en Apache-2.0; no se mencionan restricciones de uso comercial en la model card, pero el autor no documenta un analisis legal completo.
- **Idiomas**: el prompt es en ingles; no hay datos sobre otros idiomas.
- **Sesgos**: no hay analisis de sesgos en la model card; dada la naturaleza robotica y el dataset de una sola tarea, el riesgo de sesgo contextual se limita a las condiciones de captura (iluminacion, posicion de la caja y de la pieza).

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/tarat122/open-pi1-mini-so100-bharat
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Encoder visual: https://huggingface.co/google/siglip2-large-patch16-256
- Dataset de fine-tune: https://huggingface.co/datasets/jainbharat/ugv_jenga_box_20261026_214928
- Modelo de la misma familia: https://huggingface.co/tarat122/open-pi1-mini-so100
- Repositorio de codigo open-pi (rama `v2-preflight`, commit `ab3d47e`): https://github.com/TarunTomar122/open-pi
- Guia completa del cliente SO-101: https://github.com/TarunTomar122/open-pi/blob/ab3d47e/tools/so100_kit/README.md
- Dataset preentrenamiento BridgeData V2: https://rail-berkeley.github.io/bridgedata/
- Documentacion de `uv`: https://docs.astral.sh/uv/
