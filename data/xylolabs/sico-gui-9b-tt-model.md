# Xylolabs/Sico-GUI-9B-tt-model

## Resumen

Sico-GUI-9B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo `microsoft/Sico-GUI-9B` (9.000 millones de parametros, familia Qwen3) sobre aceleradores Tenstorrent Blackhole usando el stack `ttnn` y el servidor HTTP compatible con OpenAI de `tensix-runner`. No es un modelo nuevo entrenado desde cero: es un bundle de scripts y manifiestos (Apache-2.0) que carga pesos ya convertidos a `bfp8-packed` (12,18 GB) desde el repositorio `Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix` y expone el modelo como servidor de generacion de texto.

El modelo base esta orientado a tareas de interfaz grafica y automatizacion de GUI (nombre "GUI"), con soporte de modo de razonamiento opcional mediante `enable_thinking` en `chat_template_kwargs`, y llama a herramientas (tool calling) verificado en el propio flujo de instalacion. La relevancia actual reside en que demuestra la portabilidad de pesos de un modelo de ~9B a hardware no-NVIDIA: un solo chip Blackhole P150 sirve el modelo a 28,51 tokens/s y 67,3 W, mientras que 4 chips p300c en QuietBox 2 alcanzan 78,00 tokens/s.

El paquete incluye pesos cuantizados en `bfp8`, un servidor OpenAI con `max_num_seqs = 1` y `max_model_len = 4224`, y compilacion JIT de kernels TT-NN en `.tt-cache` durante el primer arranque. La licencia de los pesos hereda la del modelo base (MIT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3 (base: `microsoft/Sico-GUI-9B`); ejecucion sobre TT-NN |
| Parametros totales | 9B (segun nombre del modelo; dato exacto no disponible en la informacion proporcionada) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | `max_model_len = 4224` en el servidor incluido |
| Tipos de cuantizacion | `bfp8-packed` (12,18 GB de pesos); otros formatos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); scripts y manifiesto del bundle Apache-2.0 |
| Formato de pesos | `bfp8-packed/` (formato nativo Tenstorrent); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo base `microsoft/Sico-GUI-9B` es un transformer denso de 9.000 millones de parametros perteneciente a la familia Qwen3, etiquetado en el repositorio como `pipeline_tag: text-generation`. Los detalles de arquitectura fina (numero de capas, dimensiones, atencion, entrenamiento, tokens, RLHF/DPO) no estan disponibles en la informacion proporcionada; solo consta la referencia al modelo base y a la familia Qwen3.

El aporte de Xylolabs no es el entrenamiento, sino la ejecucion: pesos cuantizados a `bfp8-packed` ejecutados con `tensix-runner` y `tensix-kernels` (commits fijados en `install.sh`) sobre `ttnn==0.83.0`. El runtime de Tenstorrent compila kernels TT-NN por longitud de prompt en `.tt-cache` en el primer arranque, y el servidor HTTP compatible con OpenAI opera con un maximo de una secuencia concurrente (`max_num_seqs = 1`). El soporte de `enable_thinking` permite activar un modo de razonamiento extendido por peticion.

## Capacidades

- Generacion de texto (entrada de texto, salida de texto) expuesta mediante servidor HTTP compatible con OpenAI.
- Modo de razonamiento opcional: se activa con `"chat_template_kwargs": {"enable_thinking": true}`; desactivado por defecto.
- Tool calling / function calling: el propio flujo de verificacion incluye `tt-model check --tools`, y el changelog del 30 de diciembre de 2026 indica que las llamadas a herramientas conservan los tipos de argumento.
- Soporte de streaming con listas y ocultacion de cadenas de parada (segun el changelog).
- Orientacion a tareas de interfaz grafica y automatizacion de GUI, segun el nombre y base del modelo.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponibles (el repositorio declara explicitamente "text in, text out").

## Casos de uso

- Automatizacion de agentes de GUI en escritorio: el modelo base esta orientado a interfaces graficas y el bundle conserva tool calling, de modo que puede invocarse desde un agente que emita acciones sobre pantalla mediante herramientas, con 4224 tokens de ventana por peticion.
- Inferencia on-premise en hardware Tenstorrent: el bundle elimina la dependencia de GPU NVIDIA; un solo Blackhole P150 sirve el modelo con 67,3 W de consumo, adecuado para entornos donde el consumo energetico o la disponibilidad de GPU son restricciones.
- Servicios de generacion de texto autoalojados: el servidor compatible con OpenAI permite sustituir llamadas a APIs en la nube por un endpoint local bajo `tt-model serve ... --port 20000`, manteniendo el formato de peticiones y respuestas.
- Evaluacion de portabilidad de modelos Qwen3 a aceleradores Tensix: util para investigadores que comparan latencia y consumo entre P150 (28,51 tokens/s) y configuraciones multi-chip p300c (47,83 y 78,00 tokens/s).
- Prototipos de asistentes con razonamiento activable: al poder alternar `enable_thinking` por peticion, sirve para comparar respuestas directas frente a razonamiento extendido en un mismo despliegue.
- Pipelines de CI/CD de agentes con herramientas: los scripts de `tt-model` (`pull`, `serve`, `check`, `check --tools`, `stop`) permiten automatizar la validacion de despliegues completos en un job de integracion.
- Despliegue en formato "QuietBox 2": con 4 chips p300c se obtiene la mayor tasa de generacion (78,00 tokens/s) con 238,3 W, adecuado para carga de un unico usuario con baja latencia (TTFT de 101,7 ms).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos publicados son metricas de rendimiento de inferencia medidas en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 235,4 | 2.175,2 | 28,51 | 67,3 | 2,328 | 1 chip bfp8-packed (d4096: 27,80) |
| p300 | 512 | 128 | 1 | 145,5 | 3.518,2 | 47,83 | 126,5 | 2,560 | 2 chips bfp8-packed (d4096: 47,45) |
| p300x2 | 512 | 128 | 1 | 101,7 | 5.033,9 | 78,00 | 238,3 | 2,916 | 4 chips bfp8-packed (d4096: 76,94) |

El repositorio de pesos `Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix` es la referencia indicada para datos de divergencia KL y precision de comprobacion de respuestas.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole obligatorio: el bundle declara soporte para `P150` (1 chip); las metricas cubren tambien `p300` (2 chips) y `p300x2` (4 chips) en QuietBox 2.
- Sistema operativo y software: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0` y `tt-model-manager`; `install.sh` instala SFPI `7.96.0` en el venv del bundle si es necesario.
- Memoria: los pesos `bfp8-packed` ocupan 12,18 GB; la memoria de dispositivo necesaria por chip no esta disponible en la informacion proporcionada.
- No es ejecutable en GPU de consumo NVIDIA ni AMD con este bundle: la ruta de despliegue documentada es TT-NN sobre Blackhole. La ejecucion en llama.cpp, Ollama, vLLM estandar o TGI no esta disponible.
- Despliegue: `tt-model pull Xylolabs/Sico-GUI-9B-tt-model --with-weights`, `tt-model serve ... --port 20000`, verificacion con `tt-model check` y `tt-model check --tools`.
- Latencia y throughput medidos (ISL 512, OSL 128, 1 usuario): TTFT de 235,4 ms en P150, 145,5 ms en p300 y 101,7 ms en p300x2; generacion de 28,51, 47,83 y 78,00 tokens/s respectivamente; 2,328, 2,560 y 2,916 J/token.
- El servidor limita la concurrencia a `max_num_seqs = 1`, por lo que no esta pensado para servir a multiples usuarios simultaneos.
- El primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que incrementa la latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Throughput publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sico-GUI-9B-tt-model (Xylolabs) | 9B | 4224 (servidor incluido) | Tenstorrent Blackhole P150/p300 | 28,51 tok/s (P150); 78,00 tok/s (4 chips) | MIT (pesos), Apache-2.0 (bundle) | Hugging Face, 0 descargas, 0 likes en la informacion disponible |
| microsoft/Sico-GUI-9B | 9B | no disponible | GPU convencional | no disponible | MIT | Hugging Face (modelo base) |
| Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix | 9B | no disponible | Tenstorrent | no disponible (solo pesos bfp8) | no disponible en la informacion proporcionada | Hugging Face (repositorio de pesos) |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria (9B de automatizacion de GUI o portes equivalentes a Tenstorrent).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el modelo base de 9B de la familia Qwen3, los sesgos del modelo base aplican sin que se documenten mitigaciones especificas.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad ni tasas de alucinacion en este repositorio; deben consultarse en el repositorio de pesos Tensix.
- Contexto limitado a 4224 tokens en el servidor incluido, lo que restringe conversaciones largas y documentos extensos.
- Concurrencia limitada a una sola secuencia (`max_num_seqs = 1`): no apto para cargas multiusuario sin capas adicionales de encolado.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Requiere hardware especifico Tenstorrent Blackhole, Linux x86_64 y TT-KMD >= 2.11; no es desplegable en GPU NVIDIA/AMD ni en CPU con este bundle.
- La compilacion de kernels TT-NN por longitud de prompt en el primer arranque implica latencias altas en arranques en frio y consumo de disco en `.tt-cache`.
- El bundle no es un proyecto oficial de Tenstorrent: es un proyecto comunitario independiente, sin afiliacion ni patrocinio, segun el propio aviso de marcas.
- Los pesos siguen la licencia MIT del modelo base; los scripts y el manifiesto son Apache-2.0, por lo que el uso comercial esta permitido con atribucion, pero conviene revisar `LICENSE` y `LICENSE-MODEL` en los repositorios.
- Estado de adopcion minimo en la informacion disponible: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-tt-model
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-9b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
