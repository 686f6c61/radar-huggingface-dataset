# Xylolabs/GLM-5.3-Flash-Strata-tt-model

## Resumen

GLM-5.3-Flash-Strata-tt-model es un paquete de despliegue cuantizado y empaquetado por Xylolabs para ejecutar el modelo base `zai-org/GLM-5.3-Flash` sobre aceleradores Tenstorrent Blackhole, concretamente sobre una configuración `P300x2` formada por cuatro chips Blackhole. No es un modelo entrenado desde cero, sino una adaptación del modelo MoE de Z.ai con relación `base_model_relation: quantized`, pensada para servir inferencia en hardware de Tenstorrent mediante el stack `tt-strata`, `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`.

El paquete incluye scripts de instalación, un servidor HTTP compatible con la API de OpenAI y un formato de almacén propio que reduce los 328 GB de pesos originales a un store de aproximadamente 115 GB. La ejecución se distribuye con tensor parallel y expert parallel 4 (TP4+EP4) sobre los cuatro chips, con decodificación trazada y modo de un solo usuario (`max_num_seqs: 1`) y 4.224 tokens de contexto.

Su relevancia es acotada pero práctica: permite validar y servir un modelo MoE de gran tamaño en hardware no-GPU y medir rendimiento real en una QuietBox 2 (216,5 tok/s de prefill y 28,61 tok/s de generación con un prompt de 512 tokens y 128 tokens de salida, con 186,9 W y 6,53 J por token). La licencia del bundle es Apache-2.0 y los pesos mantienen la licencia MIT del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según etiquetas del repositorio; detalles internos del modelo base no disponibles en la información proporcionada) |
| Parametros totales | No disponible (el modelo base ocupa 328 GB en pesos originales) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.224 tokens en esta configuración de despliegue |
| Tipos de cuantizacion | Cuantización propia del bundle con empaquetado en store de ~115 GB (esquema exacto no disponible) |
| Idiomas soportados | No disponible |
| Licencia | MIT para los pesos del modelo base; Apache-2.0 para los scripts del bundle |
| Formato de pesos | Store propio de `tt-model`/`tt-model-manager` packeado en Tenstorrent (no GGUF ni safetensors directos) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo base como MoE (`moe`, `glm`) y el repositorio declara `base_model_relation: quantized`, lo que indica que Xylolabs no ha reentrenado el modelo, sino que ha aplicado un proceso de cuantización y empaquetado (los tags mencionan `mckp`, `thin` y la integración con `tensix-bfp-gptq`) para que los pesos puedan ejecutarse en chips Blackhole de Tenstorrent. El despliegue emplea TP4+EP4, es decir, partición tensorial y de expertos en cuatro dispositivos en anillo 1x4, sobre `ttnn==0.83.0`, con `tt-strata` v0.1.4, `tensix-runner` y `tensix-kernels` fijados por commit en `install.sh`.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni de innovaciones del modelo base. Sí se conoce la mecánica de inferencia del paquete: la decodificación reproduce un paso previamente grabado (traced decoding) y el primer arranque compila kernels para cada longitud de prompt antes de levantar el servidor, lo que explica el coste de inicio documentado (234 s con store empaquetado en una TT-QuietBox 2, frente a 1.621 s en la versión anterior).

## Capacidades

- Generación de texto de un solo turno y en modo usuario único (`max_num_seqs: 1`), orientada a evaluaciones y pruebas de concepto.
- Razonamiento y generación de texto en inglés: la medición de rendimiento se ha realizado con prosa en inglés, pero no hay declaración explícita de idiomas soportados.
- Servidor HTTP compatible con la API de OpenAI, lo que permite usarlo con clientes y SDK estándar.
- Integración con el ecosistema Tenstorrent: `tt-model-manager`, `tt-model-cache`, `tt-model-catalog` y el Model Zoo de Xylolabs.
- Verificación rápida mediante el comando `tt-model check` incluido en el flujo de arranque.
- No se documentan capacidades de visión, audio, tool calling, function calling, agentes o modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Validación de hardware Tenstorrent: este paquete permite comprobar que una QuietBox 2 con P300x2 puede servir un MoE grande con TP4+EP4 y medir TTFT, throughput y consumo (186,9 W, 6,53 J/token) antes de comprometerse con una migración.
- Prototipado de aplicaciones con API compatible OpenAI: un equipo puede lanzar `tt-model serve` y apuntar clientes existentes al puerto 20000 para probar prompts sobre un modelo GLM sin GPU.
- Evaluación de cuantización: comparar las respuestas del paquete empaquetado (~115 GB) con la versión original de 328 GB para estimar la pérdida de calidad introducida por la cuantización.
- Investigación en inferencia no-GPU: sirve como punto de partida para estudiar el coste de compilación de kernels por longitud de prompt y el efecto del traced decoding.
- Demostraciones de eficiencia energética: el ratio de J/token medido lo hace adecuado para presentar métricas de eficiencia frente a aceleradores convencionales.
- Pruebas de integración de pipelines de despliegue: el flujo `pull`, `serve`, `check`, `stop` encaja en automatizaciones de CI que deban verificar que el bundle arranca y responde en un entorno dado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo aporta mediciones de inferencia:

| Profile | ISL | OSL | Users | TTFT | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 2,36 s | 216,5 tok/s | 28,61 tok/s | 186,9 W | 6,53 | 4 chips TP4+EP4, traced; d4096: 28,24 tok/s, 191,8 W; 27,37 GiB/chip |

Condiciones de medida indicadas: TT-QuietBox 2 (180 W por chip), batch 1, MTP desactivado, CPU anfitrión Ryzen 9 9950X sin boost (4,3 GHz), prompt de prosa en inglés y decodificación con reproducción de paso grabado.

## Requisitos de hardware

- Cuatro chips Tenstorrent Blackhole en anillo 1x4 (configuración P300x2, 2x p300c, 128 GB de GDDR6).
- Linux x86_64 y TT-KMD >= 2.11.
- Espacio en disco: primera descarga de 328 GB de pesos originales y empaquetado en un store de aproximadamente 115 GB.
- Consumo medido: 186,9 W totales en el perfil documentado (180 W por chip en la QuietBox 2).
- No cabe en GPU de consumo (RTX 4090 y similares) ni se soporta despliegue con vLLM, llama.cpp, Ollama o TGI: el stack es específico de Tenstorrent (`ttnn==0.83.0`, `tt-strata`, `tensix-runner`, `tensix-kernels`).
- Arranque: el primer inicio compila kernels para cada longitud de prompt; 234 s con store empaquetado y menos de 2 minutos en inicios posteriores en una TT-QuietBox 2.
- Throughput y latencia: TTFT de 2,36 s, prefill de 216,5 tok/s y generación de 28,61 tok/s con ISL 512 y OSL 128 y un solo usuario.

## Comparativa con modelos similares

No disponible. La información proporcionada solo describe este paquete y su modelo base `zai-org/GLM-5.3-Flash`, sin datos de otros modelos comparables ni de sus métricas.

## Limitaciones y advertencias

- Requiere hardware muy específico: 4 chips Blackhole en anillo 1x4; no es ejecutable en GPUs convencionales ni en CPU.
- Modo de un solo usuario (`max_num_seqs: 1`) y contexto limitado a 4.224 tokens, lo que descarta cargas concurrentes o conversaciones largas.
- Solo texto; no se documentan capacidades multimodales ni de tool calling.
- El primer arranque exige descargar 328 GB y empaquetarlos, con un coste de tiempo y disco considerable (store de ~115 GB) y compilación de kernels antes de aceptar peticiones.
- El rendimiento publicado se ha medido con decodificación trazada que reproduce un paso grabado, con MTP desactivado y prompt en inglés; no debe extrapolarse a otras condiciones sin volver a medir.
- La cuantización y el empaquetado pueden introducir degradaciones de calidad frente al modelo base original; no hay evaluación publicada al respecto.
- Licencias: los scripts y el servidor del bundle son Apache-2.0 y los pesos conservan la licencia MIT de `zai-org/GLM-5.3-Flash`; conviene revisar los términos del modelo base antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- No hay información sobre sesgos, tasas de alucinación ni rendimiento multilingüe en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-5.3-Flash-Strata-tt-model
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/glm-5.3-flash-strata-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tt-strata: https://github.com/XylolabsInc/tt-strata
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
