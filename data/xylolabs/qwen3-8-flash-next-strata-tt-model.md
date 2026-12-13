# Xylolabs/Qwen3.8-Flash-Next-Strata-tt-model

## Resumen

Qwen3.8-Flash-Next-Strata-tt-model es un paquete de despliegue publicado por Xylolabs para ejecutar el modelo Qwen/Qwen3.8-Flash-Next sobre hardware Tenstorrent Blackhole. No se trata de un modelo entrenado desde cero ni de un fine-tune con pesos propios: el repositorio no almacena copias de los pesos y estos se cargan directamente desde el modelo base de Qwen (revision `812d96e10a0d`). Lo que aporta el bundle es la pila de software (tt-strata, tensix-runner y tensix-kernels sobre `ttnn==0.83.0`) y la configuracion de paralelismo tensor y experto (TP4+EP4) necesaria para servir el modelo en cuatro chips Blackhole.

El modelo base es un transformer de tipo mezcla de expertos (MoE) de la familia Qwen3.8, orientado a generacion de texto. El paquete esta pensado para el TT-QuietBox 2, un sistema con cuatro chips Blackhole p300c conectados en anillo 1x4, y expone un servidor HTTP compatible con la API de OpenAI. Es relevante para equipos que quieran evaluar inferencia de un MoE grande en aceleradores Tenstorrent en lugar de GPU convencionales, aunque se trata de un port comunitario experimental con un unico usuario concurrente y contexto por defecto de 4.224 tokens.

La ficha se centra en lo que documenta el autor del bundle; los detalles de arquitectura, entrenamiento y benchmarks del modelo base no se detallan en la informacion disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) del modelo base Qwen3.8-Flash-Next; bundle de despliegue con paralelismo TP4+EP4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens por defecto (configuracion de servicio) |
| Tipos de cuantizacion | no disponible (pesos cargados desde el modelo base; almacen EP4 en NVMe de ~242 GB) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 para los pesos; Apache-2.0 para scripts y codigo de servidor del bundle |
| Formato de pesos | Pesos upstream de Qwen cargados directamente; almacen local Strata EP4 (~242 GB en NVMe) construido en el primer arranque |

## Arquitectura y entrenamiento

El bundle no define arquitectura propia: ejecuta el modelo base Qwen/Qwen3.8-Flash-Next, descrito por sus etiquetas como MoE, sobre la pila de Xylolabs. La ejecucion usa paralelismo tensor de grado 4 (TP4) y paralelismo de expertos de grado 4 (EP4) sobre cuatro chips Blackhole p300c en una topologia FABRIC_1D_RING 1x4, con `ttnn==0.83.0` como runtime y decodificacion trazada simple (MTP desactivado). El servidor es compatible con la API de OpenAI y se gestiona mediante `tt-model` (tt-model-manager, tt-model-cache y tt-model-catalog).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. El autor indica que el port es experimental y que pasa paridad capa por capa en CPU FP32, pero que las suites completas de tareas downstream aun no se han ejecutado. El primer arranque construye un almacen de pesos EP4 local de aproximadamente 242 GB en NVMe a partir de los pesos upstream; la carga en frio de pesos en la GDDR6 de los cuatro chips tarda unos 136 s una vez empaquetado el almacen.

## Capacidades

- Generacion de texto mediante un servidor HTTP compatible con la API de OpenAI.
- Soporte de tool calling, verificable con el comando `tt-model check --tools`.
- Servicio de un unico usuario concurrente (`max_num_seqs: 1`) con contexto por defecto de 4.224 tokens.
- Razonamiento multi-turno limitado por la ventana de contexto configurada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de hardware Tenstorrent: desplegar el modelo base Qwen3.8-Flash-Next en un TT-QuietBox 2 para medir latencia, throughput y consumo energetico reales frente a alternativas en GPU.
- Pruebas de tool calling en pipelines internos: usar `tt-model check --tools` y el endpoint compatible con OpenAI para validar flujos de function calling antes de integrarlos en produccion.
- Prototipado de asistentes de texto en entorno controlado: con un solo usuario concurrente y 4.224 tokens de contexto, sirve para demos y pruebas de concepto de generacion de texto.
- Investigacion en inferencia sobre aceleradores: estudiar el comportamiento de TP4+EP4 y del almacen Strata con cargas de prefill y decode medibles (por ejemplo, ISL 512 y OSL 128).
- Benchmarking energetico: el bundle reporta potencia y energia por token (196,4 W y 3,202 J/token en el perfil p300x2), util para comparar eficiencia entre plataformas.
- Validacion de paridad numerica: el autor documenta paridad capa por capa en CPU FP32, lo que permite usar el bundle para comprobar la correccion de la implementacion antes de escalar a tareas completas.

## Benchmarks y rendimiento

El autor publica un unico perfil de rendimiento medido en TT-QuietBox 2 (4 x Blackhole p300c, anillo 1x4, TDP de 125 W por chip, batch 1, decode trazado simple con MTP desactivado, `ttnn` 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Decode (tok/s/usuario) | Potencia (W) | Energia (J/token) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p300x2 | 512 | 128 | 1 | 1.151,2 | 444,76 | 61,34 | 196,4 | 3,202 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Cuatro chips Tenstorrent Blackhole p300c conectados en anillo 1x4 (TT-QuietBox 2 o dos p300x2).
- Linux x86_64, TT-KMD >= 2.11 y `tt-model` (tt-model-manager) instalado.
- Almacenamiento NVMe con al menos ~242 GB libres para el almacen de pesos EP4 Strata en el primer arranque.
- Memoria por chip: 25,39 GiB por chip segun la nota del perfil medido.
- Toolchain SFPI 7.96.0 (el `install.sh` lo instala en el venv del bundle si difiere del host).
- Despliegue mediante `tt-model pull` y `tt-model serve` con servidor HTTP compatible con OpenAI; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en esta informacion (la etiqueta `vllm` aparece en el repositorio, pero el procedimiento descrito usa tt-model).
- Latencia y throughput de referencia: TTFT de 1.151,2 ms, prefill de 444,76 tok/s y decode de 61,34 tok/s por usuario con ISL 512 y OSL 128.
- No cabe en GPU de consumo: requiere hardware Tenstorrent Blackhole.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables.

## Limitaciones y advertencias

- Requiere exactamente cuatro chips Blackhole en anillo 1x4; no funciona en configuraciones menores.
- El primer arranque construye un almacen de pesos de ~242 GB en NVMe, lo que exige espacio y tiempo considerables.
- Servicio solo de texto, un unico usuario concurrente (`max_num_seqs: 1`) y contexto por defecto de 4.224 tokens.
- Port comunitario experimental: la paridad capa por capa en CPU FP32 pasa, pero las suites completas de tareas downstream no se han ejecutado.
- La carga en frio de pesos tarda unos 136 s.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- Licencia de los pesos `qwen-community-1.0`, con posibles restricciones para uso comercial que deben revisarse en el enlace de licencia del modelo base; los scripts y el servidor del bundle son Apache-2.0.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-Flash-Next-Strata-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- tt-strata: https://github.com/XylolabsInc/tt-strata/tree/a5dd6a4ce54401fde6a4760b99ef5c58c6f9a60a
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/4643e3a330d8e5e4f9b9e2ecf6ba9015f36c9fa6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/d402c27338b8f267a45f9dcf790f3bef5800e62b
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
